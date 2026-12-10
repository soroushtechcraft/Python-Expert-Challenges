"""Bounded asynchronous priority queue with selection-time priority aging."""

from __future__ import annotations

import asyncio
import itertools
import math
from dataclasses import dataclass
from typing import Generic, TypeVar

T = TypeVar("T")


class QueueClosed(RuntimeError):
    """Raised when a closed queue can no longer provide an item."""


@dataclass(frozen=True, slots=True)
class _Entry(Generic[T]):
    item: T
    priority: int
    inserted_at: float
    sequence: int


class AgingPriorityQueue(Generic[T]):
    """A bounded priority queue intended for tasks on a single asyncio loop.

    Larger integer priorities are selected first. Waiting entries gain
    wait_seconds / aging_interval effective priority.
    """

    def __init__(self, *, maxsize: int, aging_interval: float = 1.0) -> None:
        if isinstance(maxsize, bool) or not isinstance(maxsize, int) or maxsize <= 0:
            raise ValueError("maxsize must be a positive integer")
        if (
            isinstance(aging_interval, bool)
            or not isinstance(aging_interval, (int, float))
            or not math.isfinite(aging_interval)
            or aging_interval <= 0
        ):
            raise ValueError("aging_interval must be a finite positive number")

        self._maxsize = maxsize
        self._aging_interval = float(aging_interval)
        self._condition = asyncio.Condition()
        self._entries: list[_Entry[T]] = []
        self._sequence = itertools.count()
        self._closed = False

    def qsize(self) -> int:
        """Return the number of queued entries (a non-blocking snapshot)."""
        return len(self._entries)

    @property
    def closed(self) -> bool:
        return self._closed

    async def put(self, item: T, *, priority: int = 0) -> None:
        if isinstance(priority, bool) or not isinstance(priority, int):
            raise TypeError("priority must be an integer")
        if not 0 <= priority <= 100:
            raise ValueError("priority must be between 0 and 100")

        async with self._condition:
            await self._condition.wait_for(
                lambda: self._closed or len(self._entries) < self._maxsize
            )
            if self._closed:
                raise QueueClosed("cannot put into a closed queue")

            self._entries.append(
                _Entry(
                    item=item,
                    priority=priority,
                    inserted_at=asyncio.get_running_loop().time(),
                    sequence=next(self._sequence),
                )
            )
            self._condition.notify_all()

    async def get(self) -> T:
        async with self._condition:
            await self._condition.wait_for(lambda: bool(self._entries) or self._closed)
            if not self._entries:
                raise QueueClosed("queue is closed and drained")

            now = asyncio.get_running_loop().time()
            best_index = max(
                range(len(self._entries)),
                key=lambda index: (
                    self._entries[index].priority
                    + (now - self._entries[index].inserted_at) / self._aging_interval,
                    -self._entries[index].sequence,
                ),
            )
            entry = self._entries.pop(best_index)
            self._condition.notify_all()
            return entry.item

    async def shutdown(self) -> None:
        """Stop accepting work and wake all blocked producers and consumers.

        Existing entries remain available to consumers until drained.
        """
        async with self._condition:
            self._closed = True
            self._condition.notify_all()
