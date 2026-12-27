import pytest

from solutions.PY_046.solution import retry_call


def test_backoff_and_jitter_are_deterministic():
    calls=0; delays=[]
    def op():
        nonlocal calls
        calls+=1
        if calls<3: raise OSError("transient")
        return "ok"
    samples=iter([1.0,0.0])
    result=retry_call(op,attempts=4,base_delay=2,max_delay=10,jitter=.25,retry_on=(OSError,),sleep=delays.append,random_value=lambda:next(samples))
    assert result=="ok" and delays==[2.5,3.0]

def test_exhaustion_reraises_last_matching_exception():
    def op(): raise TimeoutError("late")
    with pytest.raises(TimeoutError,match="late"):
        retry_call(op,attempts=2,base_delay=1,max_delay=2,jitter=0,retry_on=(TimeoutError,),sleep=lambda _:None,random_value=lambda:.5)

def test_non_retryable_exception_propagates_immediately():
    calls=[]
    def op(): calls.append(1); raise ValueError("fatal")
    with pytest.raises(ValueError):
        retry_call(op,attempts=5,base_delay=1,max_delay=4,jitter=0,retry_on=(OSError,),sleep=lambda _:None,random_value=lambda:.5)
    assert len(calls)==1

@pytest.mark.parametrize("kwargs",[
    {"attempts":0},{"base_delay":-1},{"max_delay":-1},{"jitter":1.1}
])
def test_invalid_configuration(kwargs):
    base={"attempts":2,"base_delay":1,"max_delay":3,"jitter":0,"retry_on":(OSError,),"sleep":lambda _:None,"random_value":lambda:.5}
    base.update(kwargs)
    with pytest.raises(ValueError): retry_call(lambda:1,**base)

def test_sleep_is_not_called_after_success():
    delays=[]
    assert retry_call(lambda:9,attempts=3,base_delay=1,max_delay=2,jitter=.2,retry_on=(OSError,),sleep=delays.append,random_value=lambda:.5)==9
    assert delays==[]

def test_large_attempt_count_never_overflows_backoff():
    calls=0
    def op():
        nonlocal calls
        calls+=1
        if calls<1030: raise OSError("transient")
        return "done"
    result=retry_call(op,attempts=1030,base_delay=1,max_delay=2,jitter=0,retry_on=(OSError,),sleep=lambda _:None,random_value=lambda:.5)
    assert result=="done" and calls==1030

def test_non_finite_configuration_and_randomness_rejected():
    with pytest.raises(ValueError):
        retry_call(lambda:1,attempts=1,base_delay=float("nan"),max_delay=2,jitter=0,retry_on=(OSError,),sleep=lambda _:None,random_value=lambda:.5)
    def fail(): raise OSError("retry")
    with pytest.raises(ValueError):
        retry_call(fail,attempts=2,base_delay=1,max_delay=2,jitter=0,retry_on=(OSError,),sleep=lambda _:None,random_value=lambda:float("nan"))
