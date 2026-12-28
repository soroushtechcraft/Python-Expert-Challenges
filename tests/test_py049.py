import threading
import time

import pytest

from solutions.PY_049.solution import BoundedWorkQueue


def test_basic_put_get() -> None:
    q: BoundedWorkQueue[int] = BoundedWorkQueue(2)
    q.put(1)
    q.put(2)
    assert q.get() == 1
    assert q.get() == 2


def test_put_blocks_when_full() -> None:
    q: BoundedWorkQueue[int] = BoundedWorkQueue(1)
    q.put(10)
    result: list[str] = []

    def producer() -> None:
        try:
            q.put(20, timeout=0.15)
            result.append("ok")
        except TimeoutError:
            result.append("timeout")

    t = threading.Thread(target=producer)
    t.start()
    time.sleep(0.05)
    assert q.get() == 10
    t.join(timeout=1)
    assert result == ["ok"]
    assert q.get() == 20


def test_get_blocks_when_empty() -> None:
    q: BoundedWorkQueue[str] = BoundedWorkQueue(2)
    result: list[str] = []

    def consumer() -> None:
        result.append(q.get(timeout=1))

    t = threading.Thread(target=consumer)
    t.start()
    time.sleep(0.05)
    q.put("hello")
    t.join(timeout=1)
    assert result == ["hello"]


def test_close_unblocks_and_rejects_put() -> None:
    q: BoundedWorkQueue[int] = BoundedWorkQueue(2)
    q.put(1)
    q.close()
    with pytest.raises(RuntimeError):
        q.put(2)
    assert q.get() == 1
    with pytest.raises(RuntimeError):
        q.get(timeout=0.1)


def test_invalid_maxsize_and_timeout() -> None:
    with pytest.raises(ValueError):
        BoundedWorkQueue(0)
    q: BoundedWorkQueue[int] = BoundedWorkQueue(1)
    with pytest.raises(ValueError):
        q.put(1, timeout=-1)
    with pytest.raises(ValueError):
        q.get(timeout=-0.5)
