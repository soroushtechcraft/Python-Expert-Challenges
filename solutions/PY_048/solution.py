"""Stable grouping for keys that may reappear later in a one-pass input."""
from collections import OrderedDict
from collections.abc import Callable, Iterable, Iterator
from typing import TypeVar

T=TypeVar("T"); K=TypeVar("K")
def group_noncontiguous(items:Iterable[T],key:Callable[[T],K])->Iterator[tuple[K,list[T]]]:
    groups:OrderedDict[K,list[T]]=OrderedDict()
    for item in items:
        group_key=key(item)
        try: groups.setdefault(group_key,[]).append(item)
        except TypeError as exc: raise TypeError("group keys must be hashable") from exc
    yield from groups.items()
