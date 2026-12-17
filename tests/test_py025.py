import pytest

from solutions.PY_025.solution import NoPublicAPICollisions


def test_conflicting_methods_require_override() -> None:
    class Left:
        def execute(self) -> str:
            return "left"

    class Right:
        def execute(self) -> str:
            return "right"

    with pytest.raises(TypeError, match="execute"):
        class Invalid(Left, Right, metaclass=NoPublicAPICollisions):
            pass


def test_override_resolves_conflict() -> None:
    class Left:
        def execute(self) -> str:
            return "left"

    class Right:
        def execute(self) -> str:
            return "right"

    class Combined(Left, Right, metaclass=NoPublicAPICollisions):
        def execute(self) -> str:
            return "combined"

    assert Combined().execute() == "combined"


def test_shared_ancestor_is_not_a_conflict() -> None:
    class Root:
        def execute(self) -> str:
            return "root"

    class Left(Root):
        pass

    class Right(Root):
        pass

    class Combined(Left, Right, metaclass=NoPublicAPICollisions):
        pass

    assert Combined().execute() == "root"


def test_non_callable_shadow_does_not_resolve_conflict() -> None:
    class Left:
        def execute(self) -> str:
            return "left"

    class Right:
        def execute(self) -> str:
            return "right"

    with pytest.raises(TypeError, match="execute"):
        class Invalid(Left, Right, metaclass=NoPublicAPICollisions):
            execute = "disabled"
