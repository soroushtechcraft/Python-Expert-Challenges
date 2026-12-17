import threading

import pytest

from solutions.PY_006.solution import ResultCell


def test_reader_unblocks_after_publish() -> None:
    cell: ResultCell[int] = ResultCell()
    result: list[int] = []
    reader = threading.Thread(target=lambda: result.append(cell.get(timeout=1)))
    reader.start()
    assert cell.publish(42)
    reader.join(timeout=1)
    assert not reader.is_alive()
    assert result == [42]


def test_only_first_publisher_wins_even_for_none() -> None:
    cell: ResultCell[object | None] = ResultCell()
    assert cell.publish(None)
    assert not cell.publish(object())
    assert cell.get() is None


def test_timeout_and_invalid_timeout() -> None:
    cell: ResultCell[str] = ResultCell()
    with pytest.raises(TimeoutError):
        cell.get(timeout=0)
    with pytest.raises(ValueError):
        cell.get(timeout=-1)


def test_multiple_readers_observe_same_value() -> None:
    cell: ResultCell[str] = ResultCell()
    barrier = threading.Barrier(5)
    results: list[str] = []
    lock = threading.Lock()

    def reader() -> None:
        barrier.wait()
        value = cell.get(timeout=2)
        with lock:
            results.append(value)

    threads = [threading.Thread(target=reader) for _ in range(4)]
    for thread in threads:
        thread.start()
    barrier.wait()
    assert cell.publish("ready")
    for thread in threads:
        thread.join(timeout=2)
        assert not thread.is_alive()
    assert results == ["ready"] * 4


def test_publish_race_has_exactly_one_winner() -> None:
    cell: ResultCell[int] = ResultCell()
    barrier = threading.Barrier(9)
    outcomes: list[bool] = []
    lock = threading.Lock()

    def writer(value: int) -> None:
        barrier.wait()
        won = cell.publish(value)
        with lock:
            outcomes.append(won)

    threads = [threading.Thread(target=writer, args=(i,)) for i in range(8)]
    for thread in threads:
        thread.start()
    barrier.wait()
    for thread in threads:
        thread.join(timeout=2)
        assert not thread.is_alive()
    assert sum(outcomes) == 1
    assert cell.get() in range(8)
