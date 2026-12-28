"""Union-Find (Disjoint-Set) with path compression and union by rank."""
from __future__ import annotations

from typing import List


class UnionFind:
    """
    Disjoint-set data structure.

    - find(x) with path compression
    - union(a, b) with union by rank
    - connected(a, b)
    - count of distinct components
    """

    def __init__(self, n: int) -> None:
        if n < 0:
            raise ValueError("n must be non-negative")
        self._parent: List[int] = list(range(n))
        self._rank: List[int] = [0] * n
        self._components = n

    def find(self, x: int) -> int:
        if not 0 <= x < len(self._parent):
            raise IndexError(x)
        while self._parent[x] != x:
            self._parent[x] = self._parent[self._parent[x]]  # path compression
            x = self._parent[x]
        return x

    def union(self, a: int, b: int) -> bool:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self._rank[ra] < self._rank[rb]:
            ra, rb = rb, ra
        self._parent[rb] = ra
        if self._rank[ra] == self._rank[rb]:
            self._rank[ra] += 1
        self._components -= 1
        return True

    def connected(self, a: int, b: int) -> bool:
        return self.find(a) == self.find(b)

    @property
    def components(self) -> int:
        return self._components

    def __len__(self) -> int:
        return len(self._parent)
