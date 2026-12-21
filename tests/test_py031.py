import pytest

from solutions.PY_031.solution import memoized_slot


def test_value_is_computed_once_per_instance() -> None:
    class Report:
        __slots__ = ("_cached_total", "calls")

        def __init__(self) -> None:
            self.calls = 0

        @memoized_slot("_cached_total")
        def total(self) -> int:
            self.calls += 1
            return 42

    first = Report()
    second = Report()
    assert first.total == first.total == 42
    assert second.total == 42
    assert first.calls == second.calls == 1


def test_none_is_cached_and_delete_invalidates() -> None:
    class Item:
        __slots__ = ("_cached_value", "calls")

        def __init__(self) -> None:
            self.calls = 0

        @memoized_slot("_cached_value")
        def value(self) -> None:
            self.calls += 1

    item = Item()
    assert item.value is None
    assert item.value is None
    assert item.calls == 1
    del item.value
    assert item.value is None
    assert item.calls == 2


def test_class_access_returns_descriptor_and_assignment_fails() -> None:
    class Item:
        __slots__ = ("_cache",)

        @memoized_slot("_cache")
        def value(self) -> int:
            return 7

    assert isinstance(Item.value, memoized_slot)
    with pytest.raises(AttributeError, match="read-only"):
        Item().value = 8


def test_missing_storage_slot_is_rejected() -> None:
    try:
        class Invalid:
            __slots__ = ()

            @memoized_slot("_cache")
            def value(self) -> int:
                return 1
    except (TypeError, RuntimeError) as error:
        cause = error.__cause__ if isinstance(error, RuntimeError) else error
        assert isinstance(cause, TypeError)
        assert "must declare storage slot" in str(cause)
    else:
        pytest.fail("class creation should reject a missing storage slot")
