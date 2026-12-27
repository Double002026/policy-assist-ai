import logging

from fastapi import Request
from fastapi.responses import JSONResponse

from openai import (
    OpenAIError,
    APIConnectionError,
    APITimeoutError,
    RateLimitError
)

logger = logging.getLogger("uvicorn.error")


async def handle_openai_error(
    request: Request,
    exc: OpenAIError
):
    logger.error(
        "AI provider error: %s",
        type(exc).__name__
    )

    if isinstance(exc, APITimeoutError):
        status_code = 504
        message = "AI request timed out."

    elif isinstance(exc, APIConnectionError):
        status_code = 503
        message = "AI service is unavailable."

    elif isinstance(exc, RateLimitError):
        status_code = 503
        message = "AI service capacity exceeded."

    else:
        status_code = 502
        message = "AI service request failed."

    return JSONResponse(
        status_code=status_code,
        content={"detail": message}
    )