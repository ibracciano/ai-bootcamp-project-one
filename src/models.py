from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    """Chat request model for sending messages to the chat model

    Args:
        BaseModel (_type_): _description_
    """

    # user message cannot be empty
    message: str = Field(
        min_length=1,
        max_length=500,
        description="The message to send to the chat model"
    )

    # temperature for the chat model response
    temperature: float = Field(
        default=0.7,
        ge=0.0,
        le=1.0,
        description="The temperature for the chat model response"
    )


class ChatResponse(BaseModel):
    """Chat response model for receiving messages from the chat model

    Args:
        BaseModel (_type_): _description_
    """

    answer: str
    model: str
    cached: bool = False
