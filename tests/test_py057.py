import threading

from solutions.PY_057.solution import SingletonMeta


class Service(metaclass=SingletonMeta):
    def __init__(self, name: str = "default") -> None:
        self.name = name


class OtherService(metaclass=SingletonMeta):
    def __init__(self) -> None:
        self.tag = "other"


def test_same_instance() -> None:
    a = Service("a")
    b = Service("b")
    assert a is b
    assert a.name == "a"  # first construction wins


def test_subclass_independent() -> None:
    s = Service()
    o = OtherService()
    assert s is not o
    assert type(s) is Service
    assert type(o) is OtherService


def test_thread_safe() -> None:
    results: list[Service] = []

    def create() -> None:
        results.append(Service())

    threads = [threading.Thread(target=create) for _ in range(8)]
    for t in threads:
        t.start()
    for t in threads:
        t.join(timeout=2)
    assert all(r is results[0] for r in results)
