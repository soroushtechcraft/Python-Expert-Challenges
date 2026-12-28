"""Async token-bucket rate limiter."""
from __future__ import annotations

import asyncio
import time
from typing import Optional


class AsyncTokenBucket:
    """
    Token-bucket rate limiter for asyncio.

    - rate: tokens added per second
    - capacity: maximum burst size
    - acquire(n=1) waits until n tokens are available
    """

    def __init__(self, rate: float, capacity: float) -> None:
        if rate <= 0 or capacity <= 0:
            raise ValueError("rate and capacity must be positive")
        self._rate = rate
        self._capacity = capacity
        self._tokens = capacity
        self._updated = time.monotonic()
        self._lock = asyncio.Lock()

    def _refill(self) -> None:
        now = time.monotonic()
        elapsed = now - self._updated
        self._tokens = min(self._capacity, self._tokens + elapsed * self._rate)
        self._updated = now

    async def acquire(self, tokens: float = 1.0) -> None:
        if tokens <= 0:
            raise ValueError("tokens must be positive")
        while True:
            async with self._lock:
                self._refill()
                if self._tokens >= tokens:
                    self._tokens -= tokens
                    return
                needed = tokens - self._tokens
                wait = needed / self._rate
            await asyncio.sleep(wait)

    @property
    def tokens(self) -> float:
        """Current token count (approximate, for diagnostics)."""
        return self._tokens
