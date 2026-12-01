import asyncio


async def fake_llm_service(prompt: str) -> str:
    """Simulate a call to a large language model (LLM) service.

    Args:
        prompt (str): The input prompt for the LLM.

    Returns:
        str: The generated response from the LLM.
    """

    await asyncio.sleep(2)  # Simulate some processing delay

    return f"Generated response for prompt: {prompt}"


async def call_llm_with_retry(prompt: str, retries: int = 3) -> str:
    """Call the LLM service with retry logic.

    Args:
        prompt (str): The input prompt for the LLM.
        retries (int): The number of retry attempts in case of failure.

    Returns:
        str: The generated response from the LLM.
    """
    for attempt in range(1, retries + 1):
        try:
            response = await fake_llm_service(prompt)
            return response
        except Exception as e:
            if attempt == retries:
                raise e
            await asyncio.sleep(2 ** attempt)  # Exponential backoff


async def stream_llm_response(prompt: str):
    """Simulate streaming response from the LLM service.

    Args:
        prompt (str): The input prompt for the LLM.

    Yields:
        str: Chunks of the generated response from the LLM.
    """
    response = await fake_llm_service(prompt)
    for chunk in response.split():
        await asyncio.sleep(0.5)  # Simulate streaming delay
        yield chunk
