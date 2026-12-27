"""Deterministic synchronous retry with injected time, sleep and randomness."""
from __future__ import annotations
from collections.abc import Callable
from typing import TypeVar

T=TypeVar("T")
def retry_call(operation: Callable[[], T], *, attempts: int,
               base_delay: float, max_delay: float, jitter: float,
               retry_on: tuple[type[BaseException], ...],
               sleep: Callable[[float], None],
               random_value: Callable[[], float]) -> T:
    if attempts < 1: raise ValueError("attempts must be at least one")
    if base_delay < 0 or max_delay < 0: raise ValueError("delays must be non-negative")
    if jitter < 0 or jitter > 1: raise ValueError("jitter must be in [0, 1]")
    if not retry_on or not all(isinstance(t, type) and issubclass(t, BaseException) for t in retry_on):
        raise ValueError("retry_on must contain exception classes")
    for attempt in range(1, attempts + 1):
        try:
            return operation()
        except retry_on:
            if attempt == attempts:
                raise
            sample=random_value()
            if not 0.0 <= sample <= 1.0:
                raise ValueError("random_value must return a value in [0, 1]")
            nominal=min(max_delay, base_delay * (2 ** (attempt - 1)))
            factor=1.0 + jitter * (2.0 * sample - 1.0)
            sleep(nominal * factor)
    raise AssertionError("unreachable")
