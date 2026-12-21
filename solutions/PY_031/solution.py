"""A memoized descriptor that stores values in a declared instance slot."""
from __future__ import annotations

from collections.abc import Callable
from typing import Any, Generic, TypeVar, cast

T = TypeVar("T")
_MISSING = object()


class memoized_slot(Generic[T]):
    """Memoize a method result in a named slot on each instance."""

    def __init__(self, storage_slot: str) -> None:
        if not isinstance(storage_slot, str) or not storage_slot:
            raise ValueError("storage_slot must be a non-empty string")
        self.storage_slot = storage_slot
        self.function: Callable[[Any], T] | None = None
        self.name: str | None = None

    def __call__(self, function: Callable[[Any], T]) -> "memoized_slot[T]":
        if self.function is not None:
            raise TypeError("descriptor is already bound to a function")
        self.function = function
        return self

    def __set_name__(self, owner: type[Any], name: str) -> None:
        self.name = name
        for base in owner.__mro__:
            slots = getattr(base, "__slots__", ())
            if isinstance(slots, str):
                slots = (slots,)
            if self.storage_slot in slots:
                return
        raise TypeError(
            f"{owner.__name__} must declare storage slot {self.storage_slot!r}"
        )

    def __get__(self, instance: Any, owner: type[Any] | None = None) -> Any:
        if instance is None:
            return self
        if self.function is None:
            raise AttributeError("memoized_slot has no wrapped function")
        try:
            value = getattr(instance, self.storage_slot)
        except AttributeError:
            value = _MISSING
        if value is _MISSING:
            value = self.function(instance)
            setattr(instance, self.storage_slot, value)
        return cast(T, value)

    def __set__(self, instance: Any, value: T) -> None:
        raise AttributeError(f"{self.name or 'attribute'} is read-only")

    def __delete__(self, instance: Any) -> None:
        try:
            delattr(instance, self.storage_slot)
        except AttributeError:
            pass
