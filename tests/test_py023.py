import threading

import pytest

from solutions.PY_023.solution import CircuitBreaker, CircuitOpen, State


class Clock:
    def __init__(self) -> None:
        self.now = 0.0

    def __call__(self) -> float:
        return self.now


def test_threshold_and_recovery() -> None:
    clock = Clock()
    breaker = CircuitBreaker(2, 5, clock=clock)

    def fail() -> None:
        raise OSError("service unavailable")

    with pytest.raises(OSError):
        breaker.call(fail)
    assert breaker.state is State.CLOSED
    assert breaker.failures == 1

    with pytest.raises(OSError):
        breaker.call(fail)
    assert breaker.state is State.OPEN

    with pytest.raises(CircuitOpen):
        breaker.call(lambda: 1)

    clock.now = 5
    assert breaker.call(lambda: 7) == 7
    assert breaker.state is State.CLOSED


def test_success_resets_failure_count() -> None:
    breaker = CircuitBreaker(3, 2, clock=Clock())

    with pytest.raises(ValueError):
        breaker.call(lambda: (_ for _ in ()).throw(ValueError("failure")))

    assert breaker.call(lambda: "ok") == "ok"
    assert breaker.failures == 0


def test_invalid_configuration() -> None:
    clock = Clock()
    for threshold, reset_after in ((0, 2), (True, 2), (1, 0), (1, float("inf"))):
        with pytest.raises(ValueError):
            CircuitBreaker(threshold, reset_after, clock=clock)  # type: ignore[arg-type]


def test_probe_failure_reopens_circuit() -> None:
    clock = Clock()
    breaker = CircuitBreaker(1, 1, clock=clock)

    with pytest.raises(OSError):
        breaker.call(lambda: (_ for _ in ()).throw(OSError("down")))

    clock.now = 1
    with pytest.raises(OSError):
        breaker.call(lambda: (_ for _ in ()).throw(OSError("still down")))

    assert breaker.state is State.OPEN


def test_only_one_half_open_probe_runs_at_a_time() -> None:
    clock = Clock()
    breaker = CircuitBreaker(1, 1, clock=clock)
    with pytest.raises(OSError):
        breaker.call(lambda: (_ for _ in ()).throw(OSError("down")))
    clock.now = 1

    entered = threading.Event()
    release = threading.Event()
    result: list[int] = []

    def slow_probe() -> int:
        entered.set()
        assert release.wait(timeout=2)
        return 42

    worker = threading.Thread(target=lambda: result.append(breaker.call(slow_probe)))
    worker.start()
    assert entered.wait(timeout=2)

    with pytest.raises(CircuitOpen, match="probe"):
        breaker.call(lambda: 99)

    release.set()
    worker.join(timeout=2)
    assert not worker.is_alive()
    assert result == [42]
    assert breaker.state is State.CLOSED


def test_keyboard_interrupt_is_not_counted_as_service_failure() -> None:
    breaker = CircuitBreaker(1, 1, clock=Clock())

    with pytest.raises(KeyboardInterrupt):
        breaker.call(lambda: (_ for _ in ()).throw(KeyboardInterrupt()))

    assert breaker.state is State.CLOSED
    assert breaker.failures == 0
