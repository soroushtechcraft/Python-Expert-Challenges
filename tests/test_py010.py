from concurrent.futures import ThreadPoolExecutor
import pytest
from solutions.PY_010.solution import Event,Outbox
def test_idempotent_lifecycle():
    b=Outbox(); e=Event("e1",b"data"); assert b.enqueue(e); assert not b.enqueue(e); assert b.claim(1)==(e,); assert b.mark_sent("e1"); assert not b.mark_sent("e1"); assert not b.pending_ids()
def test_invalid():
    b=Outbox()
    with pytest.raises(ValueError): b.enqueue(Event("",b"x"))
    with pytest.raises(ValueError): b.claim(True)
def test_concurrent_duplicate_enqueue():
    b=Outbox(); e=Event("same",b"x")
    with ThreadPoolExecutor(max_workers=12) as pool: results=list(pool.map(lambda _:b.enqueue(e),range(80)))
    assert sum(results)==1
