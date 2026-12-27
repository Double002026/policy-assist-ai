
import logging
import time

from fastapi import Request

logger = logging.getLogger("uvicorn.error")


async def monitor_requests(request: Request, call_next):

    start_time = time.perf_counter()
    status_code = 500

    try:
        response = await call_next(request)

        status_code = response.status_code

        duration = time.perf_counter() - start_time

        response.headers["X-Process-Time"] = (
            f"{duration:.4f}"
        )

        return response

    finally:
        duration = time.perf_counter() - start_time

        logger.info(
            "%s %s | Status: %s | Duration: %.4fs",
            request.method,
            request.url.path,
            status_code,
            duration
        )
