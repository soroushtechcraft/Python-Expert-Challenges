"""Reference implementations for PY-027 through PY-030."""
from __future__ import annotations

import inspect
import threading
import weakref
from collections.abc import Callable, Iterator, Mapping
from functools import wraps
from typing import Any, TypeVar, cast

T = TypeVar("T")
F = TypeVar("F", bound=Callable[..., Any])


class WeakObserverRegistry:
    """Weakly retain callbacks; dispatch from a stable snapshot."""

    def __init__(self) -> None:
        self._callbacks: list[weakref.ReferenceType[Any]] = []

    def subscribe(self, callback: Callable[..., Any]) -> Callable[[], None]:
        if inspect.ismethod(callback) and callback.__self__ is not None:
            ref: weakref.ReferenceType[Any] = weakref.WeakMethod(callback)
        else:
            try:
                ref = weakref.ref(callback)
            except TypeError as exc:
                raise TypeError("callback must support weak references") from exc
        self._callbacks.append(ref)

        def unsubscribe() -> None:
            self._callbacks[:] = [item for item in self._callbacks if item is not ref]

        return unsubscribe

    def notify(self, *args: Any, **kwargs: Any) -> None:
        live: list[Callable[..., Any]] = []
        refs: list[weakref.ReferenceType[Any]] = []
        for ref in tuple(self._callbacks):
            callback = ref()
            if callback is not None:
                refs.append(ref)
                live.append(callback)
        self._callbacks[:] = refs
        for callback in live:
            callback(*args, **kwargs)

    def __len__(self) -> int:
        self._callbacks[:] = [ref for ref in self._callbacks if ref() is not None]
        return len(self._callbacks)


class ConfigView(Mapping[str, Any]):
    """Read-only nested mapping with independent copy-on-write overrides."""

    def __init__(self, base: Mapping[str, Any], overrides: Mapping[str, Any] | None = None):
        self._base = base
        self._overrides = dict(overrides or {})

    def __getitem__(self, key: str) -> Any:
        value = self._overrides[key] if key in self._overrides else self._base[key]
        return ConfigView(value) if isinstance(value, Mapping) else value

    def __iter__(self) -> Iterator[str]:
        return iter(dict.fromkeys((*self._base.keys(), *self._overrides.keys())))

    def __len__(self) -> int:
        return len(set(self._base) | set(self._overrides))

    def with_overrides(self, changes: Mapping[str, Any]) -> ConfigView:
        merged = dict(self._overrides)
        for key, value in changes.items():
            current = merged.get(key, self._base.get(key))
            if isinstance(current, Mapping) and isinstance(value, Mapping):
                merged[key] = ConfigView(current).with_overrides(value)
            else:
                merged[key] = value
        return ConfigView(self._base, merged)

    def to_dict(self) -> dict[str, Any]:
        result: dict[str, Any] = {}
        for key in self:
            value = self[key]
            result[key] = value.to_dict() if isinstance(value, ConfigView) else value
        return result


class LazyValue:
    """Thread-safe one-time initializer; failed initialization remains retryable."""

    def __init__(self, loader: Callable[[], T]) -> None:
        if not callable(loader):
            raise TypeError("loader must be callable")
        self._loader = loader
        self._lock = threading.Lock()
        self._ready = False
        self._value: T | None = None

    def get(self) -> T:
        if self._ready:
            return cast(T, self._value)
        with self._lock:
            if not self._ready:
                value = self._loader()
                self._value = value
                self._ready = True
        return cast(T, self._value)

    @property
    def initialized(self) -> bool:
        return self._ready


def validate_signature(function: F) -> F:
    """Validate argument binding before calling a function."""
    signature = inspect.signature(function)

    @wraps(function)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        bound = signature.bind(*args, **kwargs)
        bound.apply_defaults()
        return function(*bound.args, **bound.kwargs)

    wrapper.__validated_signature__ = signature
    return cast(F, wrapper)
