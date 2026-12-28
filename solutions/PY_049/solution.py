"""Bounded thread-safe work queue with graceful shutdown."""
from __future__ import annotations

import threading
import time
from collections import deque
from typing import Generic, TypeVar

T = TypeVar("T")


class BoundedWorkQueue(Generic[T]):
    """
    Thread-safe bounded queue.

    - put blocks when full (or raises if timeout expires)
    - get blocks when empty (or raises if timeout expires)
    - close() prevents further puts and unblocks waiters
    - after close, remaining items can still be consumed
    """

    def __init__(self, maxsize: int) -> None:
        if maxsize < 1:
            raise ValueError("maxsize must be at least 1")
        self._maxsize = maxsize
        self._items: deque[T] = deque()
        self._condition = threading.Condition()
        self._closed = False

    def put(self, item: T, timeout: float | None = None) -> None:
        with self._condition:
            if self._closed:
                raise RuntimeError("queue is closed")
            if timeout is not None and timeout < 0:
                raise ValueError("timeout must be non-negative")
            deadline = None if timeout is None else time.monotonic() + timeout
            while len(self._items) >= self._maxsize and not self._closed:
                remaining = None if deadline is None else deadline - time.monotonic()
                if remaining is not None and remaining <= 0:
                    raise TimeoutError("put timed out")
                self._condition.wait(remaining)
            if self._closed:
                raise RuntimeError("queue is closed")
            self._items.append(item)
            self._condition.notify()

    def get(self, timeout: float | None = None) -> T:
        with self._condition:
            if timeout is not None and timeout < 0:
                raise ValueError("timeout must be non-negative")
            deadline = None if timeout is None else time.monotonic() + timeout
            while not self._items and not self._closed:
                remaining = None if deadline is None else deadline - time.monotonic()
                if remaining is not None and remaining <= 0:
                    raise TimeoutError("get timed out")
                self._condition.wait(remaining)
            if not self._items:
                raise RuntimeError("queue is closed and empty")
            item = self._items.popleft()
            self._condition.notify()
            return item

    def close(self) -> None:
        with self._condition:
            self._closed = True
            self._condition.notify_all()

    def qsize(self) -> int:
        with self._condition:
            return len(self._items)

    @property
    def closed(self) -> bool:
        with self._condition:
            return self._closed
