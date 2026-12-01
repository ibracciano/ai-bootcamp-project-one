import time
from fastapi import HTTPException, status

from src.config import settings


def check_rate_limit(client_id: str):
    """Check if the client has exceeded the rate limit.

    Args:
        client_id (str): The unique identifier for the client.

    Raises:
        HTTPException: If the client has exceeded the rate limit.
    """
    current_time = time.time()
    window_start = current_time - settings.rate_limit_window
    if not hasattr(check_rate_limit, "client_requests"):
        check_rate_limit.client_requests = {}
    if client_id not in check_rate_limit.client_requests:
        check_rate_limit.client_requests[client_id] = []
    request_times = check_rate_limit.client_requests[client_id]
    request_times = [t for t in request_times if t > window_start]
    if len(request_times) >= settings.rate_limit:
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="Rate limit exceeded"
        )
    request_times.append(current_time)
    check_rate_limit.client_requests[client_id] = request_times
