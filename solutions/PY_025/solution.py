"""Metaclass that detects ambiguous inherited public callables."""
from __future__ import annotations

from typing import Any


class NoPublicAPICollisions(type):
    """Require an explicit callable override for inherited name collisions."""

    def __new__(
        metaclass: type[NoPublicAPICollisions],
        name: str,
        bases: tuple[type[Any], ...],
        namespace: dict[str, Any],
        **kwargs: Any,
    ) -> NoPublicAPICollisions:
        origins: dict[str, set[type[Any]]] = {}
        for base in bases:
            for owner in base.__mro__:
                if owner is object:
                    continue
                for member_name, member in owner.__dict__.items():
                    if not member_name.startswith("_") and callable(member):
                        origins.setdefault(member_name, set()).add(owner)

        conflicts = sorted(
            member for member, owners in origins.items() if len(owners) > 1
        )
        unresolved = [
            member for member in conflicts
            if member not in namespace or not callable(namespace[member])
        ]
        if unresolved:
            joined = ", ".join(unresolved)
            raise TypeError(
                f"{name} must explicitly resolve inherited public API collisions: {joined}"
            )
        return super().__new__(metaclass, name, bases, namespace, **kwargs)
