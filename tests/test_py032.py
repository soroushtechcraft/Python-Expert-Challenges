import gc

import pytest

from solutions.PY_032.solution import WeakIdentityMap


class Unhashable:
    __hash__ = None

    def __init__(self, value: int) -> None:
        self.value = value


def test_unhashable_keys_use_identity_not_equality() -> None:
    mapping = WeakIdentityMap()
    first = Unhashable(1)
    second = Unhashable(1)
    mapping.set(first, "first")
    mapping.set(second, "second")
    assert mapping.get(first) == "first"
    assert mapping.get(second) == "second"
    assert len(mapping) == 2


def test_dead_keys_are_removed_automatically() -> None:
    mapping = WeakIdentityMap()
    key = Unhashable(3)
    mapping.set(key, "value")
    assert len(mapping) == 1
    del key
    gc.collect()
    assert len(mapping) == 0


def test_pop_and_default_semantics() -> None:
    mapping = WeakIdentityMap()
    key = Unhashable(5)
    mapping.set(key, 9)
    assert mapping.pop(key) == 9
    assert mapping.pop(key, "missing") == "missing"
    assert mapping.pop(key, ...) is ...
    with pytest.raises(KeyError):
        mapping.pop(key)


def test_non_weak_referenceable_key_is_rejected() -> None:
    mapping = WeakIdentityMap()
    with pytest.raises(TypeError, match="weak references"):
        mapping.set(42, "no")
