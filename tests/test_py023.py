import pytest

from solutions.PY_023.solution import CircuitBreaker, CircuitOpen, State


class Clock:
 now=0.0
 def __call__(self): return self.now
def test_threshold_and_recovery():
 c=Clock(); b=CircuitBreaker(2,5,clock=c)
 def fail(): raise OSError('down')
 with pytest.raises(OSError): b.call(fail)
 assert b.state is State.CLOSED and b.failures==1
 with pytest.raises(OSError): b.call(fail)
 assert b.state is State.OPEN
 with pytest.raises(CircuitOpen): b.call(lambda:1)
 c.now=5; assert b.call(lambda:7)==7 and b.state is State.CLOSED
def test_success_resets():
 b=CircuitBreaker(3,2,clock=Clock())
 with pytest.raises(ValueError): b.call(lambda: (_ for _ in ()).throw(ValueError()))
 assert b.call(lambda:'ok')=='ok' and b.failures==0
def test_invalid_config():
 with pytest.raises(ValueError): CircuitBreaker(0,2,clock=Clock())
def test_probe_failure_reopens():
 c=Clock(); b=CircuitBreaker(1,1,clock=c)
 with pytest.raises(OSError): b.call(lambda: (_ for _ in ()).throw(OSError()))
 c.now=1
 with pytest.raises(OSError): b.call(lambda: (_ for _ in ()).throw(OSError()))
 assert b.state is State.OPEN
