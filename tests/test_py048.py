import pytest

from solutions.PY_048.solution import group_noncontiguous


def test_group_order():
    data=[("a",1),("b",2),("a",3),("c",4),("b",5)]
    assert list(group_noncontiguous(data,key=lambda x:x[0]))==[("a",[("a",1),("a",3)]),("b",[("b",2),("b",5)]),("c",[("c",4)])]
def test_one_pass():
    seen=[]
    def src():
        for x in [1,2,1]: seen.append(x); yield x
    assert list(group_noncontiguous(src(),key=lambda x:x))==[(1,[1,1]),(2,[2])]
    assert seen==[1,2,1]
def test_empty(): assert list(group_noncontiguous([],key=lambda x:x))==[]
def test_unhashable():
    with pytest.raises(TypeError,match="hashable"): list(group_noncontiguous([1],key=lambda _:[]))
def test_key_error():
    def bad(_): raise RuntimeError("key")
    with pytest.raises(RuntimeError,match="key"): list(group_noncontiguous([1],key=bad))
