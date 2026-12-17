import pytest

from solutions.PY_022.solution import LeaseQueue


def test_claim_expiry(tmp_path) -> None:
    queue = LeaseQueue(tmp_path / "queue.db")
    try:
        item_id = queue.enqueue("payload")
        assert queue.claim("worker-a", 10, 5) == (item_id, "payload")
        assert queue.claim("worker-b", 12, 5) is None
        assert queue.claim("worker-b", 15, 5) == (item_id, "payload")
    finally:
        queue.close()


def test_empty_queue(tmp_path) -> None:
    queue = LeaseQueue(tmp_path / "queue.db")
    try:
        assert queue.claim("worker-a", 0, 2) is None
    finally:
        queue.close()


def test_claim_validation(tmp_path) -> None:
    queue = LeaseQueue(tmp_path / "queue.db")
    try:
        with pytest.raises(ValueError):
            queue.claim("", 0, 1)
        with pytest.raises(ValueError):
            queue.claim("worker-a", 0, 0)
    finally:
        queue.close()


def test_two_connections_do_not_claim_same_active_lease(tmp_path) -> None:
    database = tmp_path / "queue.db"
    first = LeaseQueue(database)
    second = LeaseQueue(database)
    try:
        first.enqueue("payload")
        assert first.claim("worker-a", 0, 10) is not None
        assert second.claim("worker-b", 0, 10) is None
    finally:
        first.close()
        second.close()
