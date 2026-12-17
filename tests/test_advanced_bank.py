import gc
import inspect
import threading
import time

import pytest

from solutions.advanced_bank import (
    ConfigView,
    LazyValue,
    WeakObserverRegistry,
    validate_signature,
)


def test_py027_weak_bound_method_lifetime() -> None:
    registry = WeakObserverRegistry()
    calls: list[int] = []

    class Listener:
        def receive(self, value: int) -> None:
            calls.append(value)

    listener = Listener()
    registry.subscribe(listener.receive)
    registry.notify(4)
    assert calls == [4]
    del listener
    gc.collect()
    registry.notify(5)
    assert calls == [4]
    assert len(registry) == 0


def test_py027_mutation_during_notification() -> None:
    registry = WeakObserverRegistry()
    calls: list[str] = []
    removers = []

    def first() -> None:
        calls.append("first")
        removers[0]()

    def second() -> None:
        calls.append("second")

    removers.append(registry.subscribe(first))
    registry.subscribe(second)
    registry.notify()
    assert calls == ["first", "second"]
    registry.notify()
    assert calls == ["first", "second", "second"]


def test_py027_rejects_non_weakrefable_callback() -> None:
    class NonWeakCallable:
        __slots__ = ()

        def __call__(self) -> None:
            pass

    with pytest.raises(TypeError, match="weak references"):
        WeakObserverRegistry().subscribe(NonWeakCallable())


def test_py028_nested_overrides_preserve_source() -> None:
    source = {"db": {"host": "localhost", "port": 5432}, "debug": False}
    base = ConfigView(source)
    changed = base.with_overrides({"db": {"host": "db.internal"}, "debug": True})
    assert changed.to_dict() == {"db": {"host": "db.internal", "port": 5432}, "debug": True}
    assert base.to_dict() == source
    assert source["db"]["host"] == "localhost"


def test_py028_views_are_independent() -> None:
    base = ConfigView({"feature": {"a": 1, "b": 2}})
    left = base.with_overrides({"feature": {"a": 10}})
    right = base.with_overrides({"feature": {"b": 20}})
    assert left.to_dict()["feature"] == {"a": 10, "b": 2}
    assert right.to_dict()["feature"] == {"a": 1, "b": 20}


def test_py028_missing_key_raises() -> None:
    with pytest.raises(KeyError):
        _ = ConfigView({})["missing"]


def test_py029_concurrent_initialization_runs_once() -> None:
    calls = 0
    count_lock = threading.Lock()

    def load() -> object:
        nonlocal calls
        with count_lock:
            calls += 1
        time.sleep(0.01)
        return object()

    lazy = LazyValue(load)
    results: list[object] = []
    threads = [threading.Thread(target=lambda: results.append(lazy.get())) for _ in range(20)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    assert calls == 1
    assert len(results) == 20
    assert all(value is results[0] for value in results)


def test_py029_failure_is_retryable() -> None:
    calls = 0

    def load() -> int:
        nonlocal calls
        calls += 1
        if calls == 1:
            raise RuntimeError("temporary")
        return 42

    lazy = LazyValue(load)
    with pytest.raises(RuntimeError):
        lazy.get()
    assert not lazy.initialized
    assert lazy.get() == 42
    assert lazy.initialized


def test_py029_none_is_cached() -> None:
    calls = 0

    def load() -> None:
        nonlocal calls
        calls += 1

    lazy = LazyValue(load)
    assert lazy.get() is None
    assert lazy.get() is None
    assert calls == 1


def test_py030_signature_and_defaults() -> None:
    @validate_signature
    def greet(name: str, punctuation: str = "!") -> str:
        return name + punctuation

    assert greet("Ada") == "Ada!"
    assert greet("Lin", punctuation="?") == "Lin?"
    assert inspect.signature(greet) == inspect.signature(greet.__wrapped__)


def test_py030_invalid_call_fails_before_body() -> None:
    entered = False

    @validate_signature
    def target(value: int) -> int:
        nonlocal entered
        entered = True
        return value

    with pytest.raises(TypeError):
        target()
    assert not entered
    with pytest.raises(TypeError):
        target(1, unexpected=True)


def test_py030_positional_and_keyword_only() -> None:
    @validate_signature
    def combine(value: int, /, *, suffix: str) -> str:
        return f"{value}{suffix}"

    assert combine(3, suffix="x") == "3x"
    with pytest.raises(TypeError):
        combine(value=3, suffix="x")
