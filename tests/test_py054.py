import threading
import time

from solutions.PY_054.solution import RWLock


def test_multiple_readers() -> None:
    rw = RWLock()
    counter = 0
    lock = threading.Lock()

    def reader() -> None:
        nonlocal counter
        with rw.read_lock():
            time.sleep(0.05)
            with lock:
                counter += 1

    threads = [threading.Thread(target=reader) for _ in range(4)]
    for t in threads:
        t.start()
    for t in threads:
        t.join(timeout=2)
    assert counter == 4


def test_writer_exclusive() -> None:
    rw = RWLock()
    shared = []

    def writer(val: int) -> None:
        with rw.write_lock():
            shared.append(val)
            time.sleep(0.03)
            shared.append(val + 1)

    t1 = threading.Thread(target=writer, args=(10,))
    t2 = threading.Thread(target=writer, args=(20,))
    t1.start()
    t2.start()
    t1.join(timeout=2)
    t2.join(timeout=2)
    # writers never interleave
    assert shared in ([10, 11, 20, 21], [20, 21, 10, 11])


def test_reader_writer_interaction() -> None:
    rw = RWLock()
    events: list[str] = []
    barrier = threading.Barrier(2)

    def reader() -> None:
        barrier.wait()
        with rw.read_lock():
            events.append("R")
            time.sleep(0.05)

    def writer() -> None:
        barrier.wait()
        time.sleep(0.01)
        with rw.write_lock():
            events.append("W")

    t_r = threading.Thread(target=reader)
    t_w = threading.Thread(target=writer)
    t_r.start()
    t_w.start()
    t_r.join(timeout=2)
    t_w.join(timeout=2)
    assert "R" in events and "W" in events
