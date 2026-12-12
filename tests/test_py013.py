import pytest

from solutions.PY_013.solution import FaultPlan, InjectedFault, run_with_recovery


def test_deterministic_recovery():
    plan = FaultPlan(frozenset({1, 2}))
    assert run_with_recovery(lambda: "ok", plan, retries=2) == "ok"
    assert plan.calls == 3


def test_retry_exhaustion():
    plan = FaultPlan(frozenset({1, 2, 3}))
    with pytest.raises(InjectedFault):
        run_with_recovery(lambda: None, plan, retries=1)
    assert plan.calls == 2


def test_no_fault_and_invalid_retry():
    with pytest.raises(ValueError):
        run_with_recovery(lambda: 1, FaultPlan(frozenset()), retries=-1)
    plan = FaultPlan(frozenset())
    assert run_with_recovery(lambda: 42, plan, retries=0) == 42
