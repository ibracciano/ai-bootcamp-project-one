from fastapi import Depends, HTTPException, status
from fastapi.security import APIKeyHeader

from src.config import settings

api_key_header = APIKeyHeader(
    name="X-API-Key",
    auto_error=False
)


# verify api key function
def verify_api_key(api_key: str | None = Depends(api_key_header)):
    """Verify the provided API key against the configured API key.

    Args:
        api_key (str | None, optional): The API key provided in the request header. Defaults to Depends(api_key_header).

    Raises:
        HTTPException: If the API key is invalid or not provided.

    Returns:
        str: The validated API key.
    """
    if api_key is None:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, detail="API Key missing")

    if api_key != settings.api_key:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, detail="Invalid API Key")
    return api_key
