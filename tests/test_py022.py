import pytest

from solutions.PY_022.solution import LeaseQueue


def test_claim_expiry(tmp_path):
 q=LeaseQueue(tmp_path/'q.db')
 try:
  i=q.enqueue('x'); assert q.claim('a',10,5)==(i,'x'); assert q.claim('b',12,5) is None; assert q.claim('b',15,5)==(i,'x')
 finally: q.close()
def test_empty(tmp_path):
 q=LeaseQueue(tmp_path/'q.db')
 try: assert q.claim('a',0,2) is None
 finally: q.close()
def test_validation(tmp_path):
 q=LeaseQueue(tmp_path/'q.db')
 try:
  with pytest.raises(ValueError): q.claim('',0,1)
  with pytest.raises(ValueError): q.claim('a',0,0)
 finally: q.close()
def test_two_connections(tmp_path):
 p=tmp_path/'q.db'; a=LeaseQueue(p); b=LeaseQueue(p)
 try:
  a.enqueue('x'); assert a.claim('a',0,10) is not None; assert b.claim('b',0,10) is None
 finally: a.close(); b.close()
