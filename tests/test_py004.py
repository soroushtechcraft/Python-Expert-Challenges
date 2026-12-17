import pytest

from solutions.PY_004.solution import stable_topological_order


def test_order_respects_dependencies_and_is_stable() -> None:
    graph = {"compile": [], "lint": [], "test": ["compile"], "package": ["test", "lint"]}
    assert stable_topological_order(graph) == ["compile", "lint", "test", "package"]


def test_duplicate_edges_do_not_inflate_indegree() -> None:
    assert stable_topological_order({"a": [], "b": ["a", "a"]}) == ["a", "b"]


def test_unknown_dependency_and_self_loop_fail() -> None:
    with pytest.raises(ValueError, match="unknown dependency"):
        stable_topological_order({"a": ["missing"]})
    with pytest.raises(ValueError, match="self dependency"):
        stable_topological_order({"a": ["a"]})


def test_multi_node_cycle_fails() -> None:
    with pytest.raises(ValueError, match="cycle"):
        stable_topological_order({"a": ["c"], "b": ["a"], "c": ["b"]})


def test_empty_graph_and_isolated_nodes() -> None:
    assert stable_topological_order({}) == []
    assert stable_topological_order({"x": [], "y": []}) == ["x", "y"]
