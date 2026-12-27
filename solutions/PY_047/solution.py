"""Typed Result values and a short-circuiting functional pipeline."""
from dataclasses import dataclass
from typing import TypeVar, Generic, Union, Callable, Any
T=TypeVar("T"); U=TypeVar("U"); E=TypeVar("E")
@dataclass(frozen=True)
class Ok(Generic[T]): value:T
@dataclass(frozen=True)
class Err(Generic[E]): error:E
Result=Union[Ok[T],Err[E]]
def bind(result:Result[T,E],step:Callable[[T],Result[U,E]])->Result[U,E]:
    if isinstance(result,Err): return result
    if isinstance(result,Ok):
        out=step(result.value)
        if not isinstance(out,(Ok,Err)): raise TypeError("step must return Ok or Err")
        return out
    raise TypeError("result must be Ok or Err")
def pipeline(value:Any,*steps:Callable[[Any],Result[Any,Any]])->Result[Any,Any]:
    current:Result[Any,Any]=Ok(value)
    for step in steps:
        current=bind(current,step)
        if isinstance(current,Err): break
    return current
