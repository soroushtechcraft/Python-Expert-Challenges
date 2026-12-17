import math

import pytest

from solutions.PY_005.solution import retry_delay


def test_exponential_schedule_without_jitter() -> None:
    assert [retry_delay(i, jitter=0) for i in range(4)] == [0.5, 1.0, 2.0, 4.0]


def test_jitter_is_bounded_and_deterministic() -> None:
    assert retry_delay(2, random_value=0) == pytest.approx(1.6)
    assert retry_delay(2, random_value=1) == pytest.approx(2.4)
    assert retry_delay(2, random_value=0) == retry_delay(2, random_value=0)


def test_cap_is_never_exceeded() -> None:
    assert retry_delay(10000, cap=3, random_value=1) == 3


@pytest.mark.parametrize("kwargs", [
    {"retry_index": -1}, {"retry_index": True}, {"retry_index": 1.2},
    {"retry_index": 1, "factor": 0.5}, {"retry_index": 1, "jitter": 1.1},
    {"retry_index": 1, "random_value": -0.1}, {"retry_index": 1, "base": math.inf},
])
def test_invalid_inputs_fail(kwargs: dict[str, object]) -> None:
    with pytest.raises(ValueError):
        retry_delay(**kwargs)  # type: ignore[arg-type]


def test_zero_base_and_zero_cap() -> None:
    assert retry_delay(9, base=0) == 0
    assert retry_delay(9, cap=0) == 0
