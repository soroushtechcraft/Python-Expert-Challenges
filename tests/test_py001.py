import asyncio

import pytest

from solutions.PY_001.solution import AgingPriorityQueue, QueueClosed


@pytest.mark.asyncio
async def test_higher_priority_is_selected_first():
    queue = AgingPriorityQueue[str](maxsize=4)
    await queue.put("low", priority=1)
    await queue.put("high", priority=10)
    assert await queue.get() == "high"
    assert await queue.get() == "low"


@pytest.mark.asyncio
async def test_equal_priority_is_fifo():
    queue = AgingPriorityQueue[str](maxsize=3)
    await queue.put("first", priority=5)
    await queue.put("second", priority=5)
    assert await queue.get() == "first"
    assert await queue.get() == "second"


@pytest.mark.asyncio
async def test_aging_can_promote_an_older_item():
    queue = AgingPriorityQueue[str](maxsize=2, aging_interval=0.01)
    await queue.put("old-low", priority=0)
    await asyncio.sleep(0.04)
    await queue.put("new-high", priority=2)
    assert await queue.get() == "old-low"


@pytest.mark.asyncio
async def test_put_applies_backpressure_until_a_slot_opens():
    queue = AgingPriorityQueue[str](maxsize=1)
    await queue.put("one")
    producer = asyncio.create_task(queue.put("two"))
    await asyncio.sleep(0)
    assert not producer.done()
    assert await queue.get() == "one"
    await asyncio.wait_for(producer, timeout=1)
    assert await queue.get() == "two"


@pytest.mark.asyncio
async def test_shutdown_drains_then_raises():
    queue = AgingPriorityQueue[str](maxsize=2)
    await queue.put("pending")
    await queue.shutdown()
    assert await queue.get() == "pending"
    with pytest.raises(QueueClosed):
        await queue.get()
    with pytest.raises(QueueClosed):
        await queue.put("late")


@pytest.mark.asyncio
async def test_shutdown_wakes_blocked_consumer():
    queue = AgingPriorityQueue[str](maxsize=1)
    consumer = asyncio.create_task(queue.get())
    await asyncio.sleep(0)
    await queue.shutdown()
    with pytest.raises(QueueClosed):
        await asyncio.wait_for(consumer, timeout=1)


@pytest.mark.asyncio
async def test_shutdown_wakes_blocked_producer():
    queue = AgingPriorityQueue[str](maxsize=1)
    await queue.put("full")
    producer = asyncio.create_task(queue.put("blocked"))
    await asyncio.sleep(0)
    await queue.shutdown()
    with pytest.raises(QueueClosed):
        await asyncio.wait_for(producer, timeout=1)


@pytest.mark.asyncio
async def test_cancelled_waiter_does_not_corrupt_queue():
    queue = AgingPriorityQueue[str](maxsize=1)
    waiter = asyncio.create_task(queue.get())
    await asyncio.sleep(0)
    waiter.cancel()
    with pytest.raises(asyncio.CancelledError):
        await waiter
    await queue.put("still-usable")
    assert await queue.get() == "still-usable"


def test_constructor_and_priority_validation():
    with pytest.raises(ValueError):
        AgingPriorityQueue(maxsize=0)
    with pytest.raises(ValueError):
        AgingPriorityQueue(maxsize=1, aging_interval=0)
    with pytest.raises(ValueError):
        AgingPriorityQueue(maxsize=1, aging_interval=float("nan"))
    with pytest.raises(ValueError):
        AgingPriorityQueue(maxsize=1, aging_interval=True)
    with pytest.raises(ValueError):
        asyncio.run(AgingPriorityQueue(maxsize=1).put("x", priority=101))
    with pytest.raises(TypeError):
        asyncio.run(AgingPriorityQueue(maxsize=1).put("x", priority=1.5))
