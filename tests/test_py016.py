import math

import pytest

from solutions.PY_016.solution import P2Quantile


def test_median_monotonic_stream():
    estimator = P2Quantile(0.5)
    for value in range(1, 1001):
        estimator.add(value)
    assert abs(estimator.estimate() - 500.5) < 8


def test_small_sample_and_empty():
    estimator = P2Quantile(0.5)
    with pytest.raises(ValueError):
        estimator.estimate()
    for value in [9, 1, 5]:
        estimator.add(value)
    assert estimator.estimate() == 5


def test_invalid_probability_and_nonfinite():
    with pytest.raises(ValueError):
        P2Quantile(1.0)
    estimator = P2Quantile(0.9)
    with pytest.raises(ValueError):
        estimator.add(math.inf)


def test_constant_stream_stays_constant():
    estimator = P2Quantile(0.75)
    for _ in range(100):
        estimator.add(4)
    assert estimator.estimate() == 4


def test_descending_stream_tracks_lower_median():
    estimator = P2Quantile(0.5)
    for value in range(1000, 0, -1):
        estimator.add(value)
    assert abs(estimator.estimate() - 500.5) < 8
