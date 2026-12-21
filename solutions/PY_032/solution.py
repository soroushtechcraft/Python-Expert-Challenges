"""Thread-safe weak identity mapping that accepts unhashable keys."""
from __future__ import annotations

import threading
import weakref
from typing import Any, TypeVar, cast

K = TypeVar("K")
V = TypeVar("V")


class WeakIdentityMap:
    """Map weak-referenceable objects to values using identity semantics."""

    def __init__(self) -> None:
        self._lock = threading.RLock()
        self._entries: dict[int, tuple[weakref.ReferenceType[Any], Any]] = {}

    def set(self, key: K, value: V) -> None:
        object_id = id(key)
        try:
            reference = weakref.ref(key)
        except TypeError as exc:
            raise TypeError("key must support weak references") from exc

        def cleanup(dead_ref: weakref.ReferenceType[Any], *, oid: int = object_id) -> None:
            with self._lock:
                current = self._entries.get(oid)
                if current is not None and current[0] is dead_ref:
                    del self._entries[oid]

        try:
            reference = weakref.ref(key, cleanup)
        except TypeError as exc:
            raise TypeError("key must support weak references") from exc

        with self._lock:
            self._entries[object_id] = (reference, value)

    def get(self, key: K, default: Any = None) -> V | Any:
        with self._lock:
            entry = self._entries.get(id(key))
            if entry is None or entry[0]() is not key:
                return default
            return cast(V, entry[1])

    def pop(self, key: K, default: Any = ...) -> V | Any:
        with self._lock:
            object_id = id(key)
            entry = self._entries.get(object_id)
            if entry is None or entry[0]() is not key:
                if default is ...:
                    raise KeyError(key)
                return default
            del self._entries[object_id]
            return cast(V, entry[1])

    def __len__(self) -> int:
        with self._lock:
            return len(self._entries)
