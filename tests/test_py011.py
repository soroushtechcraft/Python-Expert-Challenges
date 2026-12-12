import sqlite3,pytest
from solutions.PY_011.solution import *
def db():
    c=sqlite3.connect(":memory:"); initialize(c); create(c,"d","v1"); return c
def test_versioned_update():
    c=db(); assert update(c,"d",0,"v2")==1; assert read(c,"d")==("v2",1)
def test_stale_writer():
    c=db(); update(c,"d",0,"winner")
    with pytest.raises(ConflictError): update(c,"d",0,"stale")
    assert read(c,"d")==("winner",1)
def test_invalid_and_missing():
    c=db()
    for value in (True,1.5,"1"):
        with pytest.raises(ValueError): update(c,"d",value,"x")
    with pytest.raises(ConflictError): update(c,"absent",0,"x")
    with pytest.raises(KeyError): read(c,"absent")
