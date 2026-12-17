"""Immutable, inheritance-aware class metadata."""
from __future__ import annotations

from collections.abc import Mapping
from types import MappingProxyType
from typing import Any


class ImmutableMetadata(type):
    """Merge metadata from bases and freeze a fresh mapping per class."""

    def __new__(
        metaclass: type[ImmutableMetadata],
        name: str,
        bases: tuple[type[Any], ...],
        namespace: dict[str, Any],
        **kwargs: Any,
    ) -> ImmutableMetadata:
        merged: dict[str, Any] = {}
        for base in bases:
            inherited = getattr(base, "__metadata__", {})
            if not isinstance(inherited, Mapping):
                raise TypeError(f"{base.__name__}.__metadata__ must be a mapping")
            merged.update(inherited)

        declared = namespace.get("__metadata__", {})
        if not isinstance(declared, Mapping):
            raise TypeError("__metadata__ must be a mapping")
        if any(not isinstance(key, str) for key in declared):
            raise TypeError("metadata keys must be strings")
        merged.update(declared)
        namespace["__metadata__"] = MappingProxyType(merged)
        return super().__new__(metaclass, name, bases, namespace, **kwargs)
