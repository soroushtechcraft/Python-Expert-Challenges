import pytest

from solutions.PY_051.solution import sliding_window_maximum


def test_basic() -> None:
    assert sliding_window_maximum([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]


def test_k_equals_one() -> None:
    assert sliding_window_maximum([4, 2, 9], 1) == [4, 2, 9]


def test_k_equals_length() -> None:
    assert sliding_window_maximum([2, 1, 5], 3) == [5]


def test_decreasing() -> None:
    assert sliding_window_maximum([9, 8, 7, 6], 2) == [9, 8, 7]


def test_increasing() -> None:
    assert sliding_window_maximum([1, 2, 3, 4], 2) == [2, 3, 4]


def test_invalid_k() -> None:
    with pytest.raises(ValueError):
        sliding_window_maximum([1, 2], 0)
    with pytest.raises(ValueError):
        sliding_window_maximum([1, 2], 3)
