from __future__ import annotations

from collections.abc import Hashable
from dataclasses import dataclass
from math import isfinite
from threading import Lock
from time import monotonic


@dataclass(frozen=True)
class Claim:
    owner: bool
    value: object | None = None


class IdempotencyRegistry:
    """Process-local registry; callers must complete or abandon each owned claim."""

    def __init__(self, *, capacity: int, ttl: float, clock=monotonic):
        if isinstance(capacity, bool) or not isinstance(capacity, int) or capacity < 1:
            raise ValueError("capacity must be a positive integer")
        if not isfinite(ttl) or ttl <= 0:
            raise ValueError("ttl must be positive")
        self._capacity, self._ttl, self._clock = capacity, float(ttl), clock
        self._lock = Lock()
        self._items: dict[Hashable, tuple[float, object]] = {}

    def claim(self, key: Hashable) -> Claim:
        hash(key)
        now = self._clock()
        with self._lock:
            self._purge(now)
            item = self._items.get(key)
            if item is not None:
                return Claim(False, item[1])
            if len(self._items) >= self._capacity:
                raise OverflowError("registry capacity reached")
            self._items[key] = (now + self._ttl, _PENDING)
            return Claim(True)

    def complete(self, key: Hashable, value: object) -> None:
        with self._lock:
            self._purge(self._clock())
            item = self._items.get(key)
            if item is None or item[1] is not _PENDING:
                raise KeyError("no pending claim")
            self._items[key] = (item[0], value)

    def abandon(self, key: Hashable) -> None:
        with self._lock:
            item = self._items.get(key)
            if item is None or item[1] is not _PENDING:
                raise KeyError("no pending claim")
            del self._items[key]

    def _purge(self, now: float) -> None:
        expired = [key for key, (deadline, _) in self._items.items() if deadline <= now]
        for key in expired:
            del self._items[key]


_PENDING = object()
