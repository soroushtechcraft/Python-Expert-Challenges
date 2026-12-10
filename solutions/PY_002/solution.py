"""Thread-safe TTL/LRU cache with per-key single-flight loading."""

from __future__ import annotations

import math
import threading
import time
from collections import OrderedDict
from concurrent.futures import Future
from dataclasses import dataclass
from collections.abc import Callable, Hashable
from typing import Generic, TypeVar

K = TypeVar("K", bound=Hashable)
V = TypeVar("V")


class RecursiveLoadError(RuntimeError):
    """Raised when a loader recursively requests its own key."""


@dataclass(frozen=True, slots=True)
class _CachedValue(Generic[V]):
    value: V
    expires_at: float


@dataclass(slots=True)
class _InFlight(Generic[V]):
    future: Future[V]
    owner_thread: int


class SingleFlightTTLCache(Generic[K, V]):
    """Bounded, thread-safe TTL cache.

    TTL starts when a loader successfully completes. Cache state is protected
    by a lock, but user loader code and Future waits happen outside that lock.
    """

    def __init__(
        self,
        *,
        maxsize: int,
        ttl: float,
        clock: Callable[[], float] = time.monotonic,
    ) -> None:
        if isinstance(maxsize, bool) or not isinstance(maxsize, int) or maxsize <= 0:
            raise ValueError("maxsize must be a positive integer")
        if not math.isfinite(ttl) or ttl <= 0:
            raise ValueError("ttl must be finite and positive")
        self._maxsize = maxsize
        self._ttl = float(ttl)
        self._clock = clock
        self._lock = threading.RLock()
        self._values: OrderedDict[K, _CachedValue[V]] = OrderedDict()
        self._inflight: dict[K, _InFlight[V]] = {}

    def __len__(self) -> int:
        with self._lock:
            self._purge_expired_locked()
            return len(self._values)

    def get_or_load(self, key: K, loader: Callable[[], V]) -> V:
        """Return a live value or run loader once for concurrent callers."""
        owner = False
        current_thread = threading.get_ident()

        with self._lock:
            self._purge_key_if_expired_locked(key)
            cached = self._values.get(key)
            if cached is not None:
                self._values.move_to_end(key)
                return cached.value

            pending = self._inflight.get(key)
            if pending is not None:
                if pending.owner_thread == current_thread:
                    raise RecursiveLoadError(f"recursive load detected for key {key!r}")
                future = pending.future
            else:
                future = Future()
                self._inflight[key] = _InFlight(future, current_thread)
                owner = True

        if not owner:
            return future.result()

        try:
            value = loader()
        except BaseException as error:
            with self._lock:
                pending = self._inflight.get(key)
                if pending is not None and pending.future is future:
                    del self._inflight[key]
            future.set_exception(error)
            raise

        with self._lock:
            self._purge_expired_locked()
            self._values[key] = _CachedValue(
                value=value,
                expires_at=self._clock() + self._ttl,
            )
            self._values.move_to_end(key)
            while len(self._values) > self._maxsize:
                self._values.popitem(last=False)

            pending = self._inflight.get(key)
            if pending is not None and pending.future is future:
                del self._inflight[key]

        future.set_result(value)
        return value

    def invalidate(self, key: K) -> bool:
        """Remove a cached value. Returns whether a value was present."""
        with self._lock:
            self._purge_key_if_expired_locked(key)
            return self._values.pop(key, None) is not None

    def clear(self) -> None:
        """Remove cached values without cancelling in-flight loaders."""
        with self._lock:
            self._values.clear()

    def _purge_key_if_expired_locked(self, key: K) -> None:
        cached = self._values.get(key)
        if cached is not None and self._clock() >= cached.expires_at:
            del self._values[key]

    def _purge_expired_locked(self) -> None:
        now = self._clock()
        expired = [
            key for key, cached in self._values.items()
            if now >= cached.expires_at
        ]
        for key in expired:
            del self._values[key]
