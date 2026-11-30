import time
from collections import defaultdict, deque
from threading import Lock
from fastapi import HTTPException
from math import ceil

requests_log = defaultdict(deque)
lock = Lock()


def check_rate_limit(key, limit, window=60):

    with lock:
        now = time.monotonic()
        timestamps = requests_log[key]

        while timestamps and now - timestamps[0] >= window:
            timestamps.popleft()

        if len(timestamps) >= limit:

            retry_after = max(
                1, ceil(window - (now - timestamps[0]))
            )

            raise HTTPException(
                status_code=429,
                detail="Too many requests. Please try again later.",
                headers={"Retry-After": str(retry_after)}
            )

        timestamps.append(now)
