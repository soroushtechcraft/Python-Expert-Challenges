"""Context-local settings with correctly nested overrides."""
from __future__ import annotations

from collections.abc import Iterator, Mapping
from contextlib import contextmanager
from contextvars import ContextVar
from types import MappingProxyType
from typing import Any


class ContextSettings:
    """Provide immutable views of settings scoped to the current context."""

    def __init__(self, base: Mapping[str, Any]) -> None:
        snapshot = dict(base)
        self._base = MappingProxyType(snapshot)
        self._active: ContextVar[Mapping[str, Any]] = ContextVar(
            f"context_settings_{id(self)}", default=self._base
        )

    def current(self) -> Mapping[str, Any]:
        return self._active.get()

    @contextmanager
    def override(self, **changes: Any) -> Iterator[Mapping[str, Any]]:
        updated = dict(self._active.get())
        updated.update(changes)
        view = MappingProxyType(updated)
        token = self._active.set(view)
        try:
            yield view
        finally:
            self._active.reset(token)
