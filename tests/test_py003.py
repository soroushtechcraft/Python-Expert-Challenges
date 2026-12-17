from __future__ import annotations

import pytest

from solutions.PY_003.solution import ValidatedField


class Account:
    name = ValidatedField[str](
        validator=lambda value: isinstance(value, str) and bool(value),
        normalizer=lambda value: str(value).strip(),
        default=" guest ",
    )
    tags = ValidatedField[list[str]](
        validator=lambda value: isinstance(value, list) and all(isinstance(x, str) for x in value),
        default_factory=list,
    )


def test_default_is_normalized_and_instance_state_isolated() -> None:
    first, second = Account(), Account()
    assert first.name == "guest"
    first.tags.append("admin")
    assert second.tags == []


def test_assignment_normalizes_and_rejects_invalid() -> None:
    account = Account()
    account.name = "  Ada  "
    assert account.name == "Ada"
    with pytest.raises(ValueError):
        account.name = ""


def test_delete_reinitializes_default() -> None:
    account = Account()
    account.name = "Lin"
    del account.name
    assert account.name == "guest"


def test_invalid_default_factory_value_fails_lazily() -> None:
    class Broken:
        value = ValidatedField[int](validator=lambda x: isinstance(x, int), default_factory=lambda: "bad")  # type: ignore[arg-type]
    with pytest.raises(ValueError):
        _ = Broken().value


def test_descriptor_class_access_returns_descriptor() -> None:
    assert isinstance(Account.name, ValidatedField)
