import asyncio
import time

import pytest

from solutions.PY_050.solution import AsyncTokenBucket


@pytest.mark.asyncio
async def test_acquire_within_capacity() -> None:
    bucket = AsyncTokenBucket(rate=10, capacity=5)
    await bucket.acquire(3)
    await bucket.acquire(2)


@pytest.mark.asyncio
async def test_rate_limiting() -> None:
    bucket = AsyncTokenBucket(rate=20, capacity=1)
    start = time.monotonic()
    await bucket.acquire(1)
    await bucket.acquire(1)
    elapsed = time.monotonic() - start
    assert elapsed >= 0.04  # roughly 1/20 s


@pytest.mark.asyncio
async def test_invalid_args() -> None:
    with pytest.raises(ValueError):
        AsyncTokenBucket(rate=0, capacity=1)
    with pytest.raises(ValueError):
        AsyncTokenBucket(rate=1, capacity=-1)
    bucket = AsyncTokenBucket(rate=1, capacity=1)
    with pytest.raises(ValueError):
        await bucket.acquire(0)


@pytest.mark.asyncio
async def test_concurrent_acquires() -> None:
    bucket = AsyncTokenBucket(rate=50, capacity=3)
    results = await asyncio.gather(
        bucket.acquire(1),
        bucket.acquire(1),
        bucket.acquire(1),
        return_exceptions=True,
    )
    assert all(r is None for r in results)
