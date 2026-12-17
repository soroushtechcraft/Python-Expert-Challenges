import threading
import time
from concurrent.futures import ThreadPoolExecutor

import pytest

from solutions.PY_002.solution import RecursiveLoadError, SingleFlightTTLCache


def test_cache_hit_runs_loader_once():
    cache = SingleFlightTTLCache[str, int](maxsize=4, ttl=10)
    calls = 0

    def loader():
        nonlocal calls
        calls += 1
        return 42

    assert cache.get_or_load("answer", loader) == 42
    assert cache.get_or_load("answer", loader) == 42
    assert calls == 1


def test_ttl_expiration_uses_injected_monotonic_clock():
    now = [100.0]
    cache = SingleFlightTTLCache[str, str](
        maxsize=2, ttl=5, clock=lambda: now[0]
    )
    assert cache.get_or_load("k", lambda: "first") == "first"
    now[0] = 106.0
    assert cache.get_or_load("k", lambda: "second") == "second"


def test_lru_eviction_removes_least_recently_used_key():
    cache = SingleFlightTTLCache[str, int](maxsize=2, ttl=30)
    cache.get_or_load("a", lambda: 1)
    cache.get_or_load("b", lambda: 2)
    assert cache.get_or_load("a", lambda: 10) == 1
    cache.get_or_load("c", lambda: 3)
    assert cache.get_or_load("a", lambda: 10) == 1
    assert cache.get_or_load("b", lambda: 20) == 20


def test_concurrent_requests_share_one_loader_call():
    cache = SingleFlightTTLCache[str, int](maxsize=4, ttl=10)
    barrier = threading.Barrier(8)
    calls = 0
    calls_lock = threading.Lock()

    def loader():
        nonlocal calls
        with calls_lock:
            calls += 1
        time.sleep(0.05)
        return 99

    def request():
        barrier.wait(timeout=2)
        return cache.get_or_load("shared", loader)

    with ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(lambda _: request(), range(8)))

    assert results == [99] * 8
    assert calls == 1


def test_loader_exception_is_shared_and_later_call_can_retry():
    cache = SingleFlightTTLCache[str, int](maxsize=2, ttl=10)

    def fail():
        raise ValueError("load failed")

    with pytest.raises(ValueError, match="load failed"):
        cache.get_or_load("x", fail)
    assert cache.get_or_load("x", lambda: 7) == 7


def test_direct_recursive_load_is_rejected():
    cache = SingleFlightTTLCache[str, int](maxsize=2, ttl=10)

    def recursive():
        return cache.get_or_load("x", lambda: 1)

    with pytest.raises(RecursiveLoadError):
        cache.get_or_load("x", recursive)


def test_invalidate_and_clear():
    cache = SingleFlightTTLCache[str, int](maxsize=3, ttl=10)
    cache.get_or_load("a", lambda: 1)
    assert cache.invalidate("a") is True
    assert cache.invalidate("a") is False
    cache.get_or_load("b", lambda: 2)
    cache.clear()
    assert len(cache) == 0


def test_invalid_configuration():
    with pytest.raises(ValueError):
        SingleFlightTTLCache(maxsize=0, ttl=1)
    with pytest.raises(ValueError):
        SingleFlightTTLCache(maxsize=1, ttl=float("inf"))


def test_expired_entries_are_removed_before_lru_eviction():
    now = [0.0]
    cache = SingleFlightTTLCache[str, str](
        maxsize=2, ttl=10, clock=lambda: now[0]
    )
    cache.get_or_load("older-expiring", lambda: "expire")
    now[0] = 4.0
    cache.get_or_load("newer-live", lambda: "keep")
    now[0] = 5.0
    assert cache.get_or_load("older-expiring", lambda: "wrong") == "expire"
    now[0] = 10.5
    cache.get_or_load("new", lambda: "new-value")
    assert cache.get_or_load("newer-live", lambda: "lost") == "keep"
