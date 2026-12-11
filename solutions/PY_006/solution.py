"""A thread-safe one-shot result cell."""
from __future__ import annotations

import math
import threading
import time
from typing import Generic, TypeVar, cast

T = TypeVar("T")
_EMPTY = object()


class ResultCell(Generic[T]):
    """Publish once; readers wait until publication or timeout."""

    def __init__(self) -> None:
        self._condition = threading.Condition()
        self._value: object = _EMPTY

    def publish(self, value: T) -> bool:
        with self._condition:
            if self._value is not _EMPTY:
                return False
            self._value = value
            self._condition.notify_all()
            return True

    def get(self, timeout: float | None = None) -> T:
        if timeout is not None and (not math.isfinite(timeout) or timeout < 0):
            raise ValueError("timeout must be finite and non-negative")
        deadline = None if timeout is None else time.monotonic() + timeout
        with self._condition:
            while self._value is _EMPTY:
                remaining = None if deadline is None else deadline - time.monotonic()
                if remaining is not None and remaining <= 0:
                    raise TimeoutError("result was not published before timeout")
                self._condition.wait(remaining)
            return cast(T, self._value)
