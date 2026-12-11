"""Deterministic topological ordering with explicit graph validation."""
from __future__ import annotations

import heapq
from collections import defaultdict
from collections.abc import Hashable, Iterable, Mapping
from typing import TypeVar

N = TypeVar("N", bound=Hashable)


def stable_topological_order(graph: Mapping[N, Iterable[N]]) -> list[N]:
    """Return a stable topological order; reject unknown dependencies and cycles.

    Mapping iteration order defines the stable tie-break order among ready nodes.
    Duplicate dependency edges are ignored.
    """
    nodes = list(graph)
    rank = {node: index for index, node in enumerate(nodes)}
    indegree = {node: 0 for node in nodes}
    outgoing: dict[N, list[N]] = defaultdict(list)

    for node, dependencies in graph.items():
        seen: set[N] = set()
        for dependency in dependencies:
            if dependency not in rank:
                raise ValueError(f"unknown dependency {dependency!r} required by {node!r}")
            if dependency == node:
                raise ValueError(f"self dependency at {node!r}")
            if dependency in seen:
                continue
            seen.add(dependency)
            outgoing[dependency].append(node)
            indegree[node] += 1

    ready = [(rank[node], node) for node in nodes if indegree[node] == 0]
    heapq.heapify(ready)
    result: list[N] = []

    while ready:
        _, node = heapq.heappop(ready)
        result.append(node)
        for dependent in outgoing[node]:
            indegree[dependent] -= 1
            if indegree[dependent] == 0:
                heapq.heappush(ready, (rank[dependent], dependent))

    if len(result) != len(nodes):
        cyclic = [node for node in nodes if indegree[node] > 0]
        raise ValueError(f"dependency cycle involves: {cyclic!r}")
    return result
