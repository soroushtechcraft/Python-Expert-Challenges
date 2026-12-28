"""Singleton metaclass that is inheritance-safe and thread-safe."""
from __future__ import annotations

import threading
from typing import Any, Dict, Type


class SingletonMeta(type):
    """
    Thread-safe singleton metaclass.

    Each concrete class that uses this metaclass has its own single instance.
    Subclasses get their own independent singleton (not shared with the parent).
    """

    _instances: Dict[Type, Any] = {}
    _lock = threading.Lock()

    def __call__(cls, *args: Any, **kwargs: Any) -> Any:
        # double-checked locking
        if cls not in cls._instances:
            with cls._lock:
                if cls not in cls._instances:
                    instance = super().__call__(*args, **kwargs)
                    cls._instances[cls] = instance
        return cls._instances[cls]
