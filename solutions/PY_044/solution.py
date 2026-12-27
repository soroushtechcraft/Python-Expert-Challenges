"""Composable map/filter/take transducers with explicit early termination."""
from __future__ import annotations

from collections.abc import Callable, Iterable
from dataclasses import dataclass
from typing import Any, Generic, TypeVar

A=TypeVar("A"); B=TypeVar("B"); R=TypeVar("R")
@dataclass(frozen=True)
class Reduced(Generic[R]):
    value: R

Reducer = Callable[[R, Any], R | Reduced[R]]
Transducer = Callable[[Reducer[R]], Reducer[R]]

def mapping(fn: Callable[[A], B]) -> Transducer:
    def transform(step):
        def reduced(acc, item):
            return step(acc, fn(item))
        return reduced
    return transform

def filtering(predicate: Callable[[A], bool]) -> Transducer:
    def transform(step):
        def reduced(acc, item):
            return step(acc, item) if predicate(item) else acc
        return reduced
    return transform

def taking(count: int) -> Transducer:
    if count < 0:
        raise ValueError("count must be non-negative")
    def transform(step):
        seen = 0
        def reduced(acc, item):
            nonlocal seen
            if seen >= count:
                return Reduced(acc)
            result = step(acc, item)
            if isinstance(result, Reduced):
                return result
            seen += 1
            return Reduced(result) if seen >= count else result
        return reduced
    transform.stop_before_source = count == 0
    return transform

def transduce(source: Iterable[A], reducer: Reducer[R], initial: R,
              *transducers: Transducer) -> R:
    """Apply transducers left-to-right; stop when a reducer returns Reduced."""
    if any(getattr(transform, "stop_before_source", False) for transform in transducers):
        return initial
    step = reducer
    for transform in reversed(transducers):
        step = transform(step)
    acc = initial
    for item in source:
        result = step(acc, item)
        if isinstance(result, Reduced):
            return result.value
        acc = result
    return acc
