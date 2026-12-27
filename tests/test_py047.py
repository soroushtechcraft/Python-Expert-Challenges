import pytest

from solutions.PY_047.solution import Err, Ok, bind, pipeline


def test_success(): assert pipeline(" 42 ",lambda s:Ok(s.strip()),lambda s:Ok(int(s)),lambda n:Ok(n*2))==Ok(84)
def test_short_circuit_identity():
    error=Err("parse"); called=[]
    assert pipeline("x",lambda _:error,lambda x:called.append(x) or Ok(x)) is error
    assert called==[]
def test_empty_pipeline(): assert pipeline(3)==Ok(3)
def test_exception_propagates():
    with pytest.raises(ZeroDivisionError): pipeline(0,lambda x:Ok(1/x))
def test_invalid_result():
    with pytest.raises(TypeError): bind(Ok(1),lambda _:None)
