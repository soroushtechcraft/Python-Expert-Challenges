"""Observable property with weak subscriber registry."""
from __future__ import annotations

import weakref
from typing import Any, Callable, Generic, TypeVar

T = TypeVar("T")
Observer = Callable[[Any, T, T], None]  # (instance, old, new)


class ObservableProperty(Generic[T]):
    """
    A data descriptor that notifies weak-referenced observers on change.

    Observers receive (instance, old_value, new_value).
    Dead observers are cleaned automatically.
    """

    def __init__(self, default: T | None = None) -> None:
        self._default = default
        self._name: str | None = None
        self._observers: weakref.WeakKeyDictionary[Any, list[weakref.ref[Observer]]] = (
            weakref.WeakKeyDictionary()
        )

    def __set_name__(self, owner: type, name: str) -> None:
        self._name = name

    def __get__(self, instance: Any, owner: type | None = None) -> T | ObservableProperty[T]:
        if instance is None:
            return self
        assert self._name is not None
        return instance.__dict__.get(self._name, self._default)  # type: ignore[return-value]

    def __set__(self, instance: Any, value: T) -> None:
        assert self._name is not None
        old = instance.__dict__.get(self._name, self._default)
        instance.__dict__[self._name] = value
        self._notify(instance, old, value)  # type: ignore[arg-type]

    def subscribe(self, instance: Any, observer: Observer) -> None:
        if instance not in self._observers:
            self._observers[instance] = []
        self._observers[instance].append(weakref.ref(observer))

    def _notify(self, instance: Any, old: T, new: T) -> None:
        refs = self._observers.get(instance)
        if not refs:
            return
        alive: list[weakref.ref[Observer]] = []
        for ref in refs:
            obs = ref()
            if obs is not None:
                alive.append(ref)
                obs(instance, old, new)
        self._observers[instance] = alive
