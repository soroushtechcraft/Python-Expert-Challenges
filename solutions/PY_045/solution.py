"""Thread-safe bounded LRU memoization that distinguishes argument types."""
from __future__ import annotations

from collections import OrderedDict, namedtuple
from collections.abc import Callable
from functools import wraps
from threading import RLock
from typing import Any, TypeVar

F=TypeVar("F", bound=Callable[..., Any])
CacheInfo=namedtuple("CacheInfo", "hits misses maxsize currsize")

def _typed_key(args: tuple, kwargs: dict) -> tuple:
    parts=[]
    for value in args:
        hash(value)
        parts.append((type(value), value))
    for name, value in sorted(kwargs.items()):
        hash(value)
        parts.append((name, type(value), value))
    return tuple(parts)

def bounded_memoize(maxsize: int):
    if maxsize < 0:
        raise ValueError("maxsize must be non-negative")
    def decorate(func: F) -> F:
        cache: OrderedDict[tuple, Any] = OrderedDict()
        lock=RLock()
        hits=misses=0
        @wraps(func)
        def wrapper(*args, **kwargs):
            nonlocal hits, misses
            key=_typed_key(args, kwargs)
            with lock:
                if key in cache:
                    hits += 1
                    cache.move_to_end(key)
                    return cache[key]
                misses += 1
                # Compute under the re-entrant lock: concurrent misses for one key
                # are coalesced. This intentionally serializes cache misses.
                value=func(*args, **kwargs)
                if maxsize:
                    cache[key]=value
                    cache.move_to_end(key)
                    if len(cache)>maxsize:
                        cache.popitem(last=False)
                return value
        def cache_clear():
            nonlocal hits, misses
            with lock:
                cache.clear(); hits=misses=0
        def cache_info():
            with lock:
                return CacheInfo(hits, misses, maxsize, len(cache))
        wrapper.cache_clear=cache_clear
        wrapper.cache_info=cache_info
        return wrapper
    return decorate
