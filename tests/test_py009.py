import pytest

from solutions.PY_009.solution import Field, Record


class User(Record):
    name = Field(validator=lambda value: isinstance(value, str) and bool(value))
    age = Field(
        validator=lambda value: isinstance(value, int)
        and not isinstance(value, bool)
        and value >= 0,
        default=0,
    )


class Admin(User):
    role = Field(validator=lambda value: value in {"reader", "owner"}, default="reader")


class Adult(Admin):
    age = Field(
        validator=lambda value: isinstance(value, int)
        and not isinstance(value, bool)
        and value >= 18,
        default=18,
    )


def test_defaults_and_isolation():
    first, second = User(), User()
    first.name = "Ada"
    assert first.age == second.age == 0
    assert "name" not in second.__dict__


def test_mro_override():
    user = Adult()
    user.name = "Lin"
    assert user.validate_complete() == {"name": "Lin", "age": 18, "role": "reader"}


def test_invalid_and_missing():
    with pytest.raises(ValueError):
        User().validate_complete()
    with pytest.raises(ValueError):
        User().age = True
    with pytest.raises(ValueError):
        Adult().age = 17
    with pytest.raises(ValueError):
        Adult().age = True
