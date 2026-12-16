import pytest

from solutions.PY_019.solution import merge_sorted


def test_merge_stable():
 assert list(merge_sorted([[(1,'a'),(2,'b')],[(1,'c'),(3,'d')]],key=lambda x:x[0]))==[(1,'a'),(1,'c'),(2,'b'),(3,'d')]
def test_empty(): assert list(merge_sorted([[],[]]))==[]
def test_lazy():
 seen=[]
 def src():
  for x in range(3): seen.append(x); yield x
 it=merge_sorted([src()]); assert next(it)==0 and seen==[0]
def test_error_propagates():
 def src(): yield 1; raise RuntimeError('source')
 it=merge_sorted([src()]); assert next(it)==1
 with pytest.raises(RuntimeError): next(it)
