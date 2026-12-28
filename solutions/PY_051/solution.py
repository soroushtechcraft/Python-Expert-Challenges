"""Sliding-window maximum using a monotonic deque."""
from __future__ import annotations

from collections import deque
from typing import Iterable, List


def sliding_window_maximum(nums: Iterable[int], k: int) -> List[int]:
    """
    Return the maximum of every contiguous window of size k.

    Uses a deque of indices kept in decreasing order of values.
    Time: O(n), Space: O(k).
    """
    if k <= 0:
        raise ValueError("k must be positive")
    arr = list(nums)
    n = len(arr)
    if k > n:
        raise ValueError("k cannot be larger than the length of nums")
    if n == 0:
        return []

    dq: deque[int] = deque()  # indices, values in decreasing order
    result: list[int] = []

    for i, value in enumerate(arr):
        # remove indices outside the window
        while dq and dq[0] <= i - k:
            dq.popleft()
        # maintain decreasing order
        while dq and arr[dq[-1]] <= value:
            dq.pop()
        dq.append(i)
        if i >= k - 1:
            result.append(arr[dq[0]])

    return result
