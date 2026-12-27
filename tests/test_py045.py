from concurrent.futures import ThreadPoolExecutor
from threading import Lock

import pytest

from solutions.PY_045.solution import bounded_memoize


def test_typed_keys_and_lru_eviction():
    calls=[]
    @bounded_memoize(2)
    def f(x): calls.append(x); return str(x)
    assert f(1)=="1" and f(True)=="True" and f(1)=="1"
    f("x")
    assert f.cache_info().currsize == 2
    assert len(calls)==3

def test_unhashable_arguments_fail_before_call():
    @bounded_memoize(2)
    def f(x): return x
    with pytest.raises(TypeError): f([])
    assert f.cache_info().misses == 0

def test_exceptions_are_not_cached():
    count=0
    @bounded_memoize(2)
    def f(x):
        nonlocal count
        count+=1
        raise RuntimeError("no")
    for _ in range(2):
        with pytest.raises(RuntimeError): f(1)
    assert count==2

def test_concurrent_same_key_is_coalesced():
    count=0; guard=Lock()
    @bounded_memoize(4)
    def f(x):
        nonlocal count
        with guard: count+=1
        return x*x
    with ThreadPoolExecutor(max_workers=12) as pool:
        assert list(pool.map(f,[7]*30)) == [49]*30
    assert count==1

def test_zero_capacity_and_clear():
    @bounded_memoize(0)
    def f(x): return x
    f(1); f(1)
    assert f.cache_info().currsize==0 and f.cache_info().misses==2
    f.cache_clear()
    assert f.cache_info().hits==f.cache_info().misses==0
