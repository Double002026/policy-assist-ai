import time
from collections import deque
from threading import Lock

from fastapi import HTTPException

MAX_REQUESTS = 5
WINDOW_SECONDS = 60

request_times = deque()
lock = Lock()


def check_rate_limit():
    now = time.monotonic()

    with lock:
        while request_times and (
            now - request_times[0] >= WINDOW_SECONDS
        ):
            request_times.popleft()

        if len(request_times) >= MAX_REQUESTS:
            raise HTTPException(
                status_code=429,
                detail="Rate limit exceeded. Try again later."
            )

        request_times.append(now)