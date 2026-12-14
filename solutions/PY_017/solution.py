import weakref
from threading import RLock


class WeakIdentityMap:
    """Maps live weak-referenceable objects by identity, not equality."""

    def __init__(self):
        self._lock = RLock()
        self._entries: dict[int, tuple[weakref.ref, object]] = {}

    def set(self, obj, value):
        key = id(obj)
        owner = weakref.ref(self)

        def remove(ref, *, key=key, owner=owner):
            instance = owner()
            if instance is not None:
                with instance._lock:
                    current = instance._entries.get(key)
                    if current is not None and current[0] is ref:
                        del instance._entries[key]

        reference = weakref.ref(obj, remove)
        with self._lock:
            self._entries[key] = (reference, value)

    def get(self, obj, default=None):
        with self._lock:
            entry = self._entries.get(id(obj))
            if entry is None or entry[0]() is not obj:
                return default
            return entry[1]

    def __len__(self):
        with self._lock:
            dead = [key for key, (ref, _) in self._entries.items() if ref() is None]
            for key in dead:
                del self._entries[key]
            return len(self._entries)
