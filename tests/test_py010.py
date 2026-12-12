from concurrent.futures import ThreadPoolExecutor

import pytest

from solutions.PY_010.solution import Event, Outbox


def test_idempotent_lifecycle():
    box = Outbox()
    event = Event("e1", b"data")
    assert box.enqueue(event)
    assert not box.enqueue(event)
    assert box.claim(1) == (event,)
    assert box.mark_sent("e1")
    assert not box.mark_sent("e1")
    assert not box.pending_ids()


def test_invalid():
    box = Outbox()
    with pytest.raises(ValueError):
        box.enqueue(Event("", b"x"))
    with pytest.raises(ValueError):
        box.claim(True)


def test_concurrent_duplicate_enqueue():
    box = Outbox()
    event = Event("same", b"x")
    with ThreadPoolExecutor(max_workers=12) as pool:
        results = list(pool.map(lambda _: box.enqueue(event), range(80)))
    assert sum(results) == 1
