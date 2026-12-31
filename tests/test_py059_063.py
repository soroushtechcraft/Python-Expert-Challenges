"""Tests for PY-059 through PY-063."""
import asyncio
import threading
import pytest
from solutions.py059_063 import AsyncResourcePool, WaitForGraph, TokenBucket, PerKeyLockMap, WorkStealingSimulator

@pytest.mark.asyncio
async def test_pool_lease_reuse_close_and_cleanup():
    class R:
        closed=False
        async def aclose(self): self.closed=True
    made=[]
    async def factory():
        r=R(); made.append(r); return r  # noqa: E701, E702
    pool=AsyncResourcePool(factory,1)
    async with pool.lease() as a: assert a is made[0]
    async with pool.lease() as b: assert a is b
    await pool.close()
    assert a.closed and pool.created==0
    with pytest.raises(RuntimeError): await pool.acquire()  # noqa: E701, E702

@pytest.mark.asyncio
async def test_pool_cancelled_waiter_and_factory_rollback():
    pool=AsyncResourcePool(lambda:object(),1); item=await pool.acquire()  # noqa: E701, E702
    task=asyncio.create_task(pool.acquire()); await asyncio.sleep(0); task.cancel()  # noqa: E701, E702
    with pytest.raises(asyncio.CancelledError): await task  # noqa: E701, E702
    await pool.release(item)
    calls=0
    async def factory():
        nonlocal calls
        calls+=1
        if calls==1: raise OSError("factory")  # noqa: E701, E702
        return "ok"
    other=AsyncResourcePool(factory,1)
    with pytest.raises(OSError): await other.acquire()  # noqa: E701, E702
    assert await other.acquire()=="ok"

def test_wait_graph_cycle_and_removal():
    g=WaitForGraph()
    assert g.add_wait("a","b") is None
    assert g.add_wait("b","c") is None
    cycle=g.add_wait("c","a")
    assert cycle and cycle[0]==cycle[-1]
    g.remove_wait("c","a")
    assert g.find_cycle() is None

def test_wait_graph_self_cycle():
    assert WaitForGraph().add_wait(1,1)==(1,1)

def test_token_bucket_fake_clock_and_validation():
    now=[10.0]; b=TokenBucket(2,3,clock=lambda:now[0])  # noqa: E701, E702
    assert b.try_acquire(3) and not b.try_acquire()
    assert b.wait_time()==pytest.approx(.5)
    now[0]+=.5
    assert b.try_acquire()
    with pytest.raises(ValueError): b.try_acquire(4)  # noqa: E701, E702

def test_token_bucket_concurrent_consumption():
    b=TokenBucket(1,1); barrier=threading.Barrier(6); results=[]; guard=threading.Lock()  # noqa: E701, E702
    def run():
        barrier.wait(); value=b.try_acquire()  # noqa: E701, E702
        with guard: results.append(value)  # noqa: E701, E702
    threads=[threading.Thread(target=run) for _ in range(6)]
    for t in threads: t.start()  # noqa: E701, E702
    for t in threads: t.join()  # noqa: E701, E702
    assert sum(results)==1

def test_token_bucket_backward_clock():
    now=[5.0]; b=TokenBucket(1,2,clock=lambda:now[0]); now[0]=4.0  # noqa: E701, E702
    with pytest.raises(RuntimeError): b.try_acquire()  # noqa: E701, E702

def test_per_key_lock_serialization_and_reclamation():
    locks=PerKeyLockMap[str](); barrier=threading.Barrier(5); guard=threading.Lock()  # noqa: E701, E702
    active=0; maximum=0  # noqa: E701, E702
    def run():
        nonlocal active,maximum
        barrier.wait()
        with locks.hold("same"):
            with guard: active+=1; maximum=max(maximum,active)  # noqa: E701, E702
            threading.Event().wait(.005)
            with guard: active-=1  # noqa: E701, E702
    threads=[threading.Thread(target=run) for _ in range(5)]
    for t in threads: t.start()  # noqa: E701, E702
    for t in threads: t.join()  # noqa: E701, E702
    assert maximum==1 and locks.active_keys()==0

def test_per_key_exception_and_independent_keys():
    locks=PerKeyLockMap[str]()
    with pytest.raises(ValueError):
        with locks.hold("x"): raise ValueError("body")  # noqa: E701, E702
    with locks.hold("a"):
        with locks.hold("b"): assert locks.active_keys()==2  # noqa: E701, E702
    assert locks.active_keys()==0

def test_work_stealing_lifo_fifo_and_determinism():
    s=WorkStealingSimulator[str](2); s.schedule(0,"old"); s.schedule(0,"new")  # noqa: E701, E702
    assert s.step(0)==(0,"new") and s.step(1)==(0,"old")
    s.schedule(1,"a"); s.schedule(1,"b")  # noqa: E701, E702
    assert s.run_round()==[(1,"a"),(1,"b")]
    assert s.pending()==0 and s.run_round()==[]

def test_work_stealing_invalid_worker():
    s=WorkStealingSimulator(1)
    with pytest.raises(IndexError): s.step(1)  # noqa: E701, E702
    with pytest.raises(ValueError): WorkStealingSimulator(0)  # noqa: E701, E702
