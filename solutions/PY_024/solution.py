"""Per-instance cached property with explicit invalidation."""
from __future__ import annotations

from collections.abc import Callable
from typing import Any, Generic, TypeVar, cast

T = TypeVar("T")


class CachedProperty(Generic[T]):
    """Cache successful getter results independently in each instance."""

    def __init__(self, getter: Callable[[Any], T]) -> None:
        if not callable(getter):
            raise TypeError("getter must be callable")
        self.getter = getter
        self.name: str | None = None
        self.cache_name: str | None = None

    def __set_name__(self, owner: type[Any], name: str) -> None:
        if self.name is not None and self.name != name:
            raise TypeError("descriptor cannot be reused under another name")
        self.name = name
        self.cache_name = f"__cached_property_{name}"

    def __get__(self, instance: Any, owner: type[Any] | None = None) -> T | CachedProperty[T]:
        if instance is None:
            return self
        if self.cache_name is None:
            raise RuntimeError("descriptor has not been assigned to a class")
        namespace = getattr(instance, "__dict__", None)
        if namespace is None:
            raise TypeError("CachedProperty requires instances with __dict__")
        if self.cache_name not in namespace:
            namespace[self.cache_name] = self.getter(instance)
        return cast(T, namespace[self.cache_name])

    def invalidate(self, instance: Any) -> None:
        """Invalidate the cached value for exactly one instance."""
        if self.cache_name is None:
            raise RuntimeError("descriptor has not been assigned to a class")
        namespace = getattr(instance, "__dict__", None)
        if namespace is None:
            raise TypeError("CachedProperty requires instances with __dict__")
        namespace.pop(self.cache_name, None)

    def __delete__(self, instance: Any) -> None:
        self.invalidate(instance)
