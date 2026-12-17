"""Thread-safe circuit breaker with an injectable monotonic clock."""

from __future__ import annotations

import math
from collections.abc import Callable
from enum import Enum, auto
from threading import Lock
from typing import TypeVar

T = TypeVar("T")


class State(Enum):
    """The three states of a circuit breaker."""

    CLOSED = auto()
    OPEN = auto()
    HALF_OPEN = auto()


class CircuitOpen(RuntimeError):
    """Raised when an operation is rejected by an open circuit."""


class CircuitBreaker:
    """Reject calls while open and allow one probe after the reset timeout."""

    def __init__(
        self,
        threshold: int,
        reset_after: float,
        *,
        clock: Callable[[], float],
    ) -> None:
        if isinstance(threshold, bool) or not isinstance(threshold, int) or threshold < 1:
            raise ValueError("threshold must be a positive integer")
        if (
            isinstance(reset_after, bool)
            or not isinstance(reset_after, (int, float))
            or not math.isfinite(reset_after)
            or reset_after <= 0
        ):
            raise ValueError("reset_after must be a positive finite number")
        if not callable(clock):
            raise TypeError("clock must be callable")

        self.threshold = threshold
        self.reset_after = float(reset_after)
        self.clock = clock
        self.state = State.CLOSED
        self.failures = 0
        self.opened_at = 0.0
        self._probe_in_progress = False
        self._lock = Lock()

    def call(self, operation: Callable[..., T], *args: object, **kwargs: object) -> T:
        """Run an operation if permitted by the current breaker state."""
        if not callable(operation):
            raise TypeError("operation must be callable")

        with self._lock:
            now = self.clock()
            if self.state is State.OPEN:
                if now - self.opened_at < self.reset_after:
                    raise CircuitOpen("circuit is open")
                self.state = State.HALF_OPEN
                self._probe_in_progress = False

            is_probe = self.state is State.HALF_OPEN
            if is_probe:
                if self._probe_in_progress:
                    raise CircuitOpen("half-open probe is already in progress")
                self._probe_in_progress = True

        try:
            result = operation(*args, **kwargs)
        except Exception:
            with self._lock:
                if is_probe:
                    self.state = State.OPEN
                    self.opened_at = self.clock()
                    self._probe_in_progress = False
                else:
                    self.failures += 1
                    if self.failures >= self.threshold:
                        self.state = State.OPEN
                        self.opened_at = self.clock()
            raise

        with self._lock:
            self.failures = 0
            self.state = State.CLOSED
            self._probe_in_progress = False
        return result
