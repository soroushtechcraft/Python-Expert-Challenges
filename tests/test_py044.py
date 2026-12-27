import pytest

from solutions.PY_044.solution import Reduced, filtering, mapping, taking, transduce


def test_composition_order_and_take():
    result=transduce(range(10), lambda a,x:a+[x], [], mapping(lambda x:x*2), filtering(lambda x:x%4==0), taking(3))
    assert result == [0,4,8]

def test_take_zero_does_not_consume_source():
    touched=[]
    def source():
        for x in range(5):
            touched.append(x); yield x
    assert transduce(source(), lambda a,x:a+[x], [], taking(0)) == []
    assert touched == []

def test_reducer_can_terminate_early():
    result=transduce(range(10), lambda a,x: Reduced(a+[x]) if x==2 else a+[x], [], mapping(lambda x:x))
    assert result == [0,1,2]

def test_negative_take_rejected():
    with pytest.raises(ValueError): taking(-1)

def test_empty_source():
    assert transduce([], lambda a,x:a+[x], [], taking(3)) == []
