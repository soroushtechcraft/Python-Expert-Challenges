import pytest

from solutions.PY_026.solution import ImmutableMetadata


def test_child_merges_and_overrides_parent_metadata() -> None:
    class Base(metaclass=ImmutableMetadata):
        __metadata__ = {"format": "json", "version": 1}  # noqa: RUF012

    class Child(Base):
        __metadata__ = {"version": 2, "owner": "team"}  # noqa: RUF012

    assert dict(Child.__metadata__) == {
        "format": "json",
        "version": 2,
        "owner": "team",
    }
    assert Base.__metadata__["version"] == 1


def test_multiple_inheritance_uses_rightmost_base_precedence() -> None:
    class Left(metaclass=ImmutableMetadata):
        __metadata__ = {"mode": "left", "left": True}  # noqa: RUF012

    class Right(metaclass=ImmutableMetadata):
        __metadata__ = {"mode": "right", "right": True}  # noqa: RUF012

    class Combined(Left, Right):
        pass

    assert Combined.__metadata__["mode"] == "right"
    assert Combined.__metadata__["left"] is True
    assert Combined.__metadata__["right"] is True


def test_metadata_is_immutable() -> None:
    class Model(metaclass=ImmutableMetadata):
        __metadata__ = {"kind": "model"}  # noqa: RUF012

    with pytest.raises(TypeError):
        Model.__metadata__["kind"] = "changed"


def test_invalid_metadata_is_rejected() -> None:
    with pytest.raises(TypeError, match="mapping"):
        class Invalid(metaclass=ImmutableMetadata):
            __metadata__ = ["not", "a", "mapping"]  # noqa: RUF012

    with pytest.raises(TypeError, match="strings"):
        class InvalidKey(metaclass=ImmutableMetadata):
            __metadata__ = {1: "not-string"}  # noqa: RUF012
