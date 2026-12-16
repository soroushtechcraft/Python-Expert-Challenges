import asyncio

import pytest

from solutions.PY_020.solution import bounded_map


@pytest.mark.asyncio
async def test_order_and_limit():
 active=peak=0
 async def f(x):
  nonlocal active,peak
  active+=1; peak=max(peak,active); await asyncio.sleep(.002*(4-x)); active-=1; return x*2
 assert await bounded_map(f,range(4),limit=2)==[0,2,4,6] and peak<=2
@pytest.mark.asyncio
async def test_empty():
 async def f(x): return x
 assert await bounded_map(f,[],limit=2)==[]
@pytest.mark.asyncio
async def test_invalid_limit():
 async def f(x): return x
 with pytest.raises(ValueError): await bounded_map(f,[1],limit=0)
@pytest.mark.asyncio
async def test_failure():
 async def f(x):
  if x==1: raise LookupError('bad')
  await asyncio.sleep(1); return x
 with pytest.raises(ExceptionGroup): await bounded_map(f,[0,1,2],limit=3)
