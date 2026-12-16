from enum import Enum, auto

from threading import Lock


class State(Enum): CLOSED=auto(); OPEN=auto(); HALF_OPEN=auto()
class CircuitOpen(RuntimeError): pass
class CircuitBreaker:
 def __init__(self,threshold,reset_after,*,clock):
  if isinstance(threshold,bool) or not isinstance(threshold,int) or threshold<1 or reset_after<=0: raise ValueError('invalid configuration')
  self.threshold=threshold; self.reset_after=reset_after; self.clock=clock; self.state=State.CLOSED; self.failures=0; self.opened_at=0.0; self.probe=False; self.lock=Lock()
 def call(self,operation,*args,**kwargs):
  with self.lock:
   now=self.clock()
   if self.state is State.OPEN:
    if now-self.opened_at<self.reset_after: raise CircuitOpen('open')
    self.state=State.HALF_OPEN; self.probe=False
   if self.state is State.HALF_OPEN:
    if self.probe: raise CircuitOpen('probe in progress')
    self.probe=True
  try: result=operation(*args,**kwargs)
  except BaseException:
   with self.lock:
    if self.state is State.HALF_OPEN: self.state=State.OPEN; self.opened_at=self.clock(); self.probe=False
    else:
     self.failures+=1
     if self.failures>=self.threshold: self.state=State.OPEN; self.opened_at=self.clock()
   raise
  with self.lock: self.failures=0; self.state=State.CLOSED; self.probe=False
  return result
