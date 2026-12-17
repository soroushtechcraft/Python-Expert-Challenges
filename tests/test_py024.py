import pytest

from solutions.PY_024.solution import CachedProperty


class Report:
    def __init__(self) -> None:
        self.source = 10
        self.calls = 0

    @CachedProperty
    def total(self) -> int:
        self.calls += 1
        return self.source * 2


def test_cache_is_per_instance() -> None:
    first, second = Report(), Report()
    assert first.total == first.total == 20
    assert first.calls == 1
    assert second.total == 20
    assert second.calls == 1


def test_invalidation_recomputes_only_selected_instance() -> None:
    first, second = Report(), Report()
    assert first.total == second.total == 20
    first.source = 15
    Report.total.invalidate(first)
    assert first.total == 30
    assert second.total == 20


def test_delete_invalidates() -> None:
    item = Report()
    assert item.total == 20
    del item.total
    assert item.total == 20
    assert item.calls == 2


def test_getter_exception_is_not_cached() -> None:
    class Flaky:
        def __init__(self) -> None:
            self.calls = 0

        @CachedProperty
        def value(self) -> int:
            self.calls += 1
            if self.calls == 1:
                raise ValueError("temporary")
            return 7

    item = Flaky()
    with pytest.raises(ValueError):
        _ = item.value
    assert item.value == 7


def test_slots_without_dict_are_rejected() -> None:
    class Slotted:
        __slots__ = ()

        @CachedProperty
        def value(self) -> int:
            return 1

    with pytest.raises(TypeError, match="__dict__"):
        _ = Slotted().value
