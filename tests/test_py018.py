import pytest

from solutions.PY_018.solution import Dependency, dependency_order


def test_topological_dependency_order():
    class Model:
        source = Dependency()
        normalized = Dependency("source")
        output = Dependency("normalized")

    assert dependency_order(vars(Model)) == ("source", "normalized", "output")


def test_cycle_is_rejected():
    class Model:
        left = Dependency("right")
        right = Dependency("left")

    with pytest.raises(ValueError, match="cycle"):
        dependency_order(vars(Model))


def test_unknown_reference_is_rejected():
    class Model:
        result = Dependency("missing")

    with pytest.raises(ValueError, match="unknown"):
        dependency_order(vars(Model))


def test_descriptor_runtime_contract():
    class Model:
        source = Dependency()
        combined = Dependency("source")

    model = Model()
    with pytest.raises(AttributeError):
        _ = model.combined
    model.__dict__["source"] = 42
    assert model.combined == (42,)
