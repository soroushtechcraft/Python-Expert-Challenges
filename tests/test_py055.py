import asyncio

import pytest

from solutions.PY_055.solution import AsyncBarrier


@pytest.mark.asyncio
async def test_basic_release() -> None:
    barrier = AsyncBarrier(3)
    results: list[int] = []

    async def worker() -> None:
        gen = await barrier.wait()
        results.append(gen)

    await asyncio.gather(worker(), worker(), worker())
    assert results == [0, 0, 0]


@pytest.mark.asyncio
async def test_two_generations() -> None:
    barrier = AsyncBarrier(2)
    gens: list[int] = []

    async def worker() -> None:
        g1 = await barrier.wait()
        gens.append(g1)
        g2 = await barrier.wait()
        gens.append(g2)

    await asyncio.gather(worker(), worker())
    assert sorted(gens) == [0, 0, 1, 1]


@pytest.mark.asyncio
async def test_invalid_parties() -> None:
    with pytest.raises(ValueError):
        AsyncBarrier(0)
