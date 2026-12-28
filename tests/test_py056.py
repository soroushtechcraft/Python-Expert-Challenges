import pytest

from solutions.PY_056.solution import UnionFind


def test_basic() -> None:
    uf = UnionFind(5)
    assert uf.components == 5
    assert uf.union(0, 1)
    assert uf.connected(0, 1)
    assert not uf.connected(0, 2)
    assert uf.components == 4


def test_transitive() -> None:
    uf = UnionFind(4)
    uf.union(0, 1)
    uf.union(1, 2)
    assert uf.connected(0, 2)
    assert uf.components == 2


def test_idempotent_union() -> None:
    uf = UnionFind(3)
    assert uf.union(0, 1)
    assert not uf.union(0, 1)
    assert uf.components == 2


def test_invalid() -> None:
    with pytest.raises(ValueError):
        UnionFind(-1)
    uf = UnionFind(2)
    with pytest.raises(IndexError):
        uf.find(5)
