import threading

import pytest

from solutions.PY_014.solution import IdempotencyRegistry


def test_claim_complete_and_replay():
    registry = IdempotencyRegistry(capacity=2, ttl=10)
    assert registry.claim("k").owner
    registry.complete("k", {"status": 201})
    replay = registry.claim("k")
    assert not replay.owner
    assert replay.value == {"status": 201}


def test_capacity_and_abandon():
    registry = IdempotencyRegistry(capacity=1, ttl=10)
    registry.claim("a")
    with pytest.raises(OverflowError):
        registry.claim("b")
    registry.abandon("a")
    assert registry.claim("b").owner


def test_expiry_with_fake_clock():
    now = [0.0]
    registry = IdempotencyRegistry(capacity=1, ttl=5, clock=lambda: now[0])
    registry.claim("a")
    now[0] = 5.0
    assert registry.claim("b").owner


def test_invalid_capacity_and_missing_completion():
    with pytest.raises(ValueError):
        IdempotencyRegistry(capacity=True, ttl=1)
    registry = IdempotencyRegistry(capacity=1, ttl=1)
    with pytest.raises(KeyError):
        registry.complete("missing", 1)


def test_concurrent_claim_has_single_owner():
    registry = IdempotencyRegistry(capacity=1, ttl=10)
    barrier = threading.Barrier(8)
    results = []
    lock = threading.Lock()

    def worker():
        barrier.wait()
        result = registry.claim("same")
        with lock:
            results.append(result.owner)

    threads = [threading.Thread(target=worker) for _ in range(8)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    assert sum(results) == 1


def test_non_finite_ttl_is_rejected():
    import math

    for ttl in (math.nan, math.inf, -math.inf):
        with pytest.raises(ValueError):
            IdempotencyRegistry(capacity=1, ttl=ttl)
