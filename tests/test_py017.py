import gc

from solutions.PY_017.solution import WeakIdentityMap


class Equal:
    def __eq__(self, other):
        return isinstance(other, Equal)

    __hash__ = object.__hash__


def test_identity_not_equality():
    mapping = WeakIdentityMap()
    first, second = Equal(), Equal()
    mapping.set(first, "first")
    assert mapping.get(second) is None
    assert mapping.get(first) == "first"


def test_entry_removed_after_collection():
    mapping = WeakIdentityMap()
    obj = Equal()
    mapping.set(obj, 7)
    assert len(mapping) == 1
    del obj
    gc.collect()
    assert len(mapping) == 0


def test_non_weak_referenceable_object_rejected():
    mapping = WeakIdentityMap()
    try:
        mapping.set([], 1)
    except TypeError:
        pass
    else:
        raise AssertionError("list should not support weak references")
