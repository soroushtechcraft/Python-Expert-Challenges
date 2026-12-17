import asyncio

import pytest

from solutions.PY_020.solution import bounded_map


@pytest.mark.asyncio
async def test_order_and_concurrency_limit() -> None:
    active = 0
    peak = 0

    async def transform(value: int) -> int:
        nonlocal active, peak
        active += 1
        peak = max(peak, active)
        await asyncio.sleep(0.002 * (4 - value))
        active -= 1
        return value * 2

    assert await bounded_map(transform, range(4), limit=2) == [0, 2, 4, 6]
    assert peak <= 2


@pytest.mark.asyncio
async def test_empty_input() -> None:
    async def identity(value: int) -> int:
        return value

    assert await bounded_map(identity, [], limit=2) == []


@pytest.mark.asyncio
async def test_invalid_limit() -> None:
    async def identity(value: int) -> int:
        return value

    with pytest.raises(ValueError):
        await bounded_map(identity, [1], limit=0)


@pytest.mark.asyncio
async def test_failure_cancels_remaining_work() -> None:
    async def transform(value: int) -> int:
        if value == 1:
            raise LookupError("bad input")
        await asyncio.sleep(1)
        return value

    with pytest.raises(ExceptionGroup):
        await bounded_map(transform, [0, 1, 2], limit=3)
