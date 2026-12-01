import asyncio
import json
import uvicorn
from pathlib import Path
from uuid import uuid4

from fastapi import (
    FastAPI,
    Request,
    Response,
    Depends,
    Header,
    BackgroundTasks,
    HTTPException
)

from fastapi.responses import HTMLResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates


from src.config import settings
from src.models import ChatRequest, ChatResponse
from src.security import verify_api_key
from src.rate_limiter import check_rate_limit
from src.services.llm_service import call_llm_with_retry, stream_llm_response

# Initialize the FastAPI application
app = FastAPI(
    title=settings.app_name,
    description="An AI-powered chat application",
    version="1.0.0"
)

# Define the base directory for the project
BASE_DIR = Path(__file__).resolve().parent

# Mount static files and set up templates
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

# Set up Jinja2 templates for rendering HTML responses
templates = Jinja2Templates(directory=BASE_DIR / "templates")


#  SIMPLE IN MEMORY INDEMPOTENCY STORE
# Production use should replace this with a persistent store : Redis or Database
idempotency_store: dict[str, ChatResponse] = {}

# Backend configuration
BACKEND_TIMEOUT = 90  # seconds
MAX_RETRIES = 3


def save_chat_log(message: str, response: str) -> None:
    with open(
        BASE_DIR / "chat_logs.txt",
        "a",
        encoding="utf-8"
    ) as f:

        f.write(
            json.dumps({"message": message, "response": response},
                       ensure_ascii=False) + "\n"
        )


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "app_name": settings.app_name,
            "environment": settings.environment
        }
    )


@app.get("/health")
async def health_check():
    return {"status": "ok", "app": settings.app_name, "environment": settings.environment}


@app.post("/api/chat")
async def chat(
    request: ChatRequest,
    idempotency_key: str = Header(None),
    x_forwarded_for: str = Header(None),
    background_tasks: BackgroundTasks = BackgroundTasks()
):
    """Chat endpoint that processes user messages and returns AI responses

    Features:
    - Idempotence: Same idempotency_key returns same response
    - Rate limiting: Prevents abuse
    - Timeout: Prevents hanging requests
    - Background logging: Saves logs asynchronously
    """

    # Rate limiting check
    client_ip = x_forwarded_for.split(
        ",")[0].strip() if x_forwarded_for else "unknown"
    try:
        check_rate_limit(client_ip)
    except Exception as e:
        raise HTTPException(status_code=429, detail="Rate limit exceeded")

    # Idempotence check
    if idempotency_key and idempotency_key in idempotency_store:
        return idempotency_store[idempotency_key]

    try:
        # Execute LLM call with timeout
        response_text = await asyncio.wait_for(
            call_llm_with_retry(request.message),
            timeout=BACKEND_TIMEOUT
        )

        # Create response object
        chat_response = ChatResponse(
            answer=response_text,
            model="gpt-3.5-turbo",
            cached=False
        )

        # Store for idempotence
        if idempotency_key:
            idempotency_store[idempotency_key] = chat_response

        # Save chat log in background (non-blocking)
        background_tasks.add_task(
            save_chat_log, request.message, response_text)

        return chat_response

    except asyncio.TimeoutError:
        return ChatResponse(
            answer="Request timeout: Backend took too long to respond. Please try again.",
            model="error",
            cached=False
        )
    except Exception as e:
        return ChatResponse(
            answer=f"Error processing your request: {str(e)}",
            model="error",
            cached=False
        )


if __name__ == "__main__":
    uvicorn.run(app="app:app", host="0.0.0.0", port=8000, reload=True)
