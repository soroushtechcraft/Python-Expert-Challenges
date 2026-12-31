"""Reference implementations for PY-059 through PY-063."""
from __future__ import annotations
import asyncio
import inspect
import math
import threading
import time
from collections import deque
from collections.abc import Callable, Hashable, Iterator
from contextlib import asynccontextmanager, contextmanager
from typing import Any, Generic, TypeVar

T=TypeVar("T")
K=TypeVar("K",bound=Hashable)

async def _dispose(item:Any)->None:
    fn=getattr(item,"aclose",None) or getattr(item,"close",None)
    if fn:
        result=fn()
        if inspect.isawaitable(result): await result  # noqa: E701, E702

class AsyncResourcePool(Generic[T]):
    def __init__(self,factory:Callable[[],Any],max_size:int):
        if max_size<1: raise ValueError("max_size must be positive")  # noqa: E701, E702
        self.factory=factory; self.maximum=max_size; self.idle=deque()  # noqa: E701, E702
        self.created=0; self.closed=False; self.condition=asyncio.Condition()  # noqa: E701, E702
    async def acquire(self)->T:
        async with self.condition:
            while True:
                if self.closed: raise RuntimeError("pool closed")  # noqa: E701, E702
                if self.idle: return self.idle.popleft()  # noqa: E701, E702
                if self.created<self.maximum:
                    self.created+=1; break  # noqa: E701, E702
                await self.condition.wait()
        try:
            value=self.factory()
            item=await value if inspect.isawaitable(value) else value
        except BaseException:
            async with self.condition:
                self.created-=1; self.condition.notify_all()  # noqa: E701, E702
            raise
        async with self.condition:
            discard=self.closed
            if discard:
                self.created-=1; self.condition.notify_all()  # noqa: E701, E702
        if discard:
            await _dispose(item)
            raise RuntimeError("pool closed during factory")
        return item
    async def release(self,item:T)->None:
        async with self.condition:
            dispose=self.closed
            if dispose: self.created-=1  # noqa: E701, E702
            else: self.idle.append(item)  # noqa: E701, E702
            self.condition.notify_all()
        if dispose: await _dispose(item)  # noqa: E701, E702
    @asynccontextmanager
    async def lease(self)->Iterator[T]:
        item=await self.acquire()
        try: yield item  # noqa: E701, E702
        finally: await asyncio.shield(self.release(item))  # noqa: E701, E702
    async def close(self)->None:
        async with self.condition:
            if self.closed: return  # noqa: E701, E702
            self.closed=True; items=list(self.idle); self.idle.clear()  # noqa: E701, E702
            self.created-=len(items); self.condition.notify_all()  # noqa: E701, E702
        for item in items: await _dispose(item)  # noqa: E701, E702

class WaitForGraph:
    def __init__(self): self.edges={}  # noqa: E701, E702
    def add_wait(self,waiter,owner):
        self.edges.setdefault(waiter,set()).add(owner); self.edges.setdefault(owner,set())  # noqa: E701, E702
        return self.find_cycle()
    def remove_wait(self,waiter,owner):
        targets=self.edges.get(waiter)
        if targets is not None:
            targets.discard(owner)
            if not targets: self.edges.pop(waiter,None)  # noqa: E701, E702
    def find_cycle(self):
        state={}; stack=[]; pos={}  # noqa: E701, E702
        def visit(node):
            state[node]=1; pos[node]=len(stack); stack.append(node)  # noqa: E701, E702
            for nxt in sorted(self.edges.get(node,()),key=repr):
                if state.get(nxt,0)==0:
                    found=visit(nxt)
                    if found: return found  # noqa: E701, E702
                elif state.get(nxt)==1: return tuple(stack[pos[nxt]:]+[nxt])  # noqa: E701, E702
            stack.pop(); pos.pop(node); state[node]=2  # noqa: E701, E702
            return None
        for node in sorted(self.edges,key=repr):
            if state.get(node,0)==0:
                found=visit(node)
                if found: return found  # noqa: E701, E702
        return None

class TokenBucket:
    def __init__(self,rate,capacity,clock=time.monotonic):
        if not math.isfinite(rate) or not math.isfinite(capacity) or rate<=0 or capacity<=0:
            raise ValueError("rate and capacity must be finite and positive")
        self.rate=rate; self.capacity=capacity; self.tokens=capacity  # noqa: E701, E702
        self.clock=clock; self.updated=clock(); self.condition=threading.Condition()  # noqa: E701, E702
    def _refill(self):
        now=self.clock()
        if now<self.updated: raise RuntimeError("clock moved backwards")  # noqa: E701, E702
        self.tokens=min(self.capacity,self.tokens+(now-self.updated)*self.rate)
        self.updated=now
    def _valid(self,amount):
        if not math.isfinite(amount) or amount<=0 or amount>self.capacity:
            raise ValueError("invalid amount")
    def try_acquire(self,amount=1.0):
        self._valid(amount)
        with self.condition:
            self._refill()
            if self.tokens<amount: return False  # noqa: E701, E702
            self.tokens-=amount; return True  # noqa: E701, E702
    def wait_time(self,amount=1.0):
        self._valid(amount)
        with self.condition:
            self._refill()
            return max(0.0,(amount-self.tokens)/self.rate)
    def acquire(self,amount=1.0,timeout=None):
        self._valid(amount)
        if timeout is not None and (not math.isfinite(timeout) or timeout<0):
            raise ValueError("invalid timeout")
        deadline=None if timeout is None else self.clock()+timeout
        with self.condition:
            while True:
                self._refill()
                if self.tokens>=amount:
                    self.tokens-=amount; return  # noqa: E701, E702
                remaining=None if deadline is None else deadline-self.clock()
                if remaining is not None and remaining<=0: raise TimeoutError("timed out")  # noqa: E701, E702
                delay=(amount-self.tokens)/self.rate
                self.condition.wait(delay if remaining is None else min(delay,remaining))
    def notify_clock_advanced(self):
        with self.condition: self.condition.notify_all()  # noqa: E701, E702

class PerKeyLockMap(Generic[K]):
    def __init__(self): self.guard=threading.Lock(); self.entries={}  # noqa: E701, E702
    @contextmanager
    def hold(self,key:K)->Iterator[None]:
        with self.guard:
            entry=self.entries.get(key)
            lock,count=entry if entry is not None else (threading.Lock(),0)
            self.entries[key]=(lock,count+1)
        acquired=False
        try:
            lock.acquire(); acquired=True; yield  # noqa: E701, E702
        finally:
            if acquired: lock.release()  # noqa: E701, E702
            with self.guard:
                current,count=self.entries[key]
                if count==1: del self.entries[key]  # noqa: E701, E702
                else: self.entries[key]=(current,count-1)  # noqa: E701, E702
    def active_keys(self):
        with self.guard: return len(self.entries)  # noqa: E701, E702

class WorkStealingSimulator(Generic[T]):
    def __init__(self,workers:int):
        if workers<1: raise ValueError("workers must be positive")  # noqa: E701, E702
        self.queues=[deque() for _ in range(workers)]; self.cursor=[0]*workers  # noqa: E701, E702
    def _check(self,w):
        if not 0<=w<len(self.queues): raise IndexError("invalid worker")  # noqa: E701, E702
    def schedule(self,w,task):
        self._check(w); self.queues[w].append(task)  # noqa: E701, E702
    def step(self,w):
        self._check(w)
        if self.queues[w]: return w,self.queues[w].pop()  # noqa: E701, E702
        n=len(self.queues)
        for offset in range(n):
            victim=(self.cursor[w]+offset+1)%n
            if victim!=w and self.queues[victim]:
                self.cursor[w]=victim
                return victim,self.queues[victim].popleft()
        return None
    def run_round(self):
        out=[]
        for w in range(len(self.queues)):
            item=self.step(w)
            if item is not None: out.append(item)  # noqa: E701, E702
        return out
    def pending(self): return sum(map(len,self.queues))  # noqa: E701, E702
