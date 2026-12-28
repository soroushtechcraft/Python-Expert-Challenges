"""Async barrier that releases a fixed number of waiters together."""
from __future__ import annotations

import asyncio
from typing import Optional


class AsyncBarrier:
    """
    Asyncio barrier.

    Exactly `parties` tasks must call `wait()` before any of them is released.
    After a successful generation the barrier resets automatically.
    """

    def __init__(self, parties: int) -> None:
        if parties < 1:
            raise ValueError("parties must be at least 1")
        self._parties = parties
        self._count = 0
        self._generation = 0
        self._lock = asyncio.Lock()
        self._event = asyncio.Event()

    async def wait(self) -> int:
        """
        Wait until `parties` tasks have called wait.
        Returns the generation index (0-based) that was released.
        """
        async with self._lock:
            gen = self._generation
            self._count += 1
            if self._count == self._parties:
                self._count = 0
                self._generation += 1
                self._event.set()
                # give other waiters a chance, then clear for next generation
                await asyncio.sleep(0)
                self._event = asyncio.Event()
                return gen
        await self._event.wait()
        return gen

    @property
    def parties(self) -> int:
        return self._parties

    @property
    def n_waiting(self) -> int:
        return self._count
