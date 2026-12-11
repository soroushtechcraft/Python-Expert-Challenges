"""Validated data descriptor with isolated per-instance defaults."""
from __future__ import annotations

from collections.abc import Callable
from typing import Any, Generic, TypeVar, cast

T = TypeVar("T")
_MISSING = object()


class ValidatedField(Generic[T]):
    """A data descriptor that normalizes and validates each assigned value."""

    def __init__(
        self,
        *,
        validator: Callable[[T], bool],
        default: T | object = _MISSING,
        default_factory: Callable[[], T] | None = None,
        normalizer: Callable[[Any], T] | None = None,
    ) -> None:
        if (default is not _MISSING) and (default_factory is not None):
            raise ValueError("choose default or default_factory, not both")
        if default is _MISSING and default_factory is None:
            raise ValueError("a default or default_factory is required")
        self.validator = validator
        self.default = default
        self.default_factory = default_factory
        self.normalizer = normalizer
        self.storage_name: str | None = None

    def __set_name__(self, owner: type, name: str) -> None:
        if self.storage_name is not None:
            raise TypeError("one descriptor instance cannot serve multiple fields")
        self.storage_name = f"__validated_{owner.__name__}_{name}"

    def _key(self) -> str:
        if self.storage_name is None:
            raise RuntimeError("descriptor has not been assigned to a class")
        return self.storage_name

    def _coerce_validate(self, value: Any) -> T:
        candidate = self.normalizer(value) if self.normalizer else value
        if not self.validator(candidate):
            raise ValueError(f"invalid value for {self._key()}: {candidate!r}")
        return cast(T, candidate)

    def __get__(self, instance: object | None, owner: type | None = None) -> T | ValidatedField[T]:
        if instance is None:
            return self
        state = vars(instance)
        key = self._key()
        if key not in state:
            initial = self.default_factory() if self.default_factory else self.default
            state[key] = self._coerce_validate(initial)
        return cast(T, state[key])

    def __set__(self, instance: object, value: Any) -> None:
        vars(instance)[self._key()] = self._coerce_validate(value)

    def __delete__(self, instance: object) -> None:
        vars(instance).pop(self._key(), None)
