"""Pure, bounded retry-delay calculation with injected randomness."""
from __future__ import annotations

import math


def retry_delay(
    retry_index: int,
    *,
    base: float = 0.5,
    factor: float = 2.0,
    cap: float = 30.0,
    jitter: float = 0.2,
    random_value: float = 0.5,
) -> float:
    """Return a deterministic delay; random_value is supplied by the caller.

    retry_index is zero-based. Jitter scales the capped exponential delay by
    [1-jitter, 1+jitter]. The final result is never negative or above cap.
    """
    if isinstance(retry_index, bool) or not isinstance(retry_index, int) or retry_index < 0:
        raise ValueError("retry_index must be a non-negative integer")
    values = (base, factor, cap, jitter, random_value)
    if any(not math.isfinite(value) for value in values):
        raise ValueError("all numeric parameters must be finite")
    if base < 0 or factor < 1 or cap < 0:
        raise ValueError("base/cap must be non-negative and factor must be >= 1")
    if not 0 <= jitter <= 1 or not 0 <= random_value <= 1:
        raise ValueError("jitter and random_value must be within [0, 1]")
    if base == 0 or cap == 0:
        return 0.0

    # Avoid constructing enormous powers after the cap is already reached.
    exponent = retry_index
    if base >= cap:
        nominal = cap
    else:
        threshold = math.log(cap / base, factor) if factor > 1 else math.inf
        nominal = cap if exponent >= threshold else min(cap, base * factor**exponent)
    varied = nominal * (1 + jitter * (2 * random_value - 1))
    return min(cap, max(0.0, varied))
