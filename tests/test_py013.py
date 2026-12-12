import pytest
from solutions.PY_013.solution import *
def test_deterministic_recovery():
    p=FaultPlan(frozenset({1,2})); assert run_with_recovery(lambda:"ok",p,retries=2)=="ok"; assert p.calls==3
def test_retry_exhaustion():
    p=FaultPlan(frozenset({1,2,3}))
    with pytest.raises(InjectedFault): run_with_recovery(lambda:None,p,retries=1)
    assert p.calls==2
def test_no_fault_and_invalid_retry():
    with pytest.raises(ValueError): run_with_recovery(lambda:1,FaultPlan(frozenset()),retries=-1)
    p=FaultPlan(frozenset()); assert run_with_recovery(lambda:42,p,retries=0)==42
