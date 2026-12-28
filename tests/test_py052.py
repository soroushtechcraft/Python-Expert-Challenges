from solutions.PY_052.solution import ObservableProperty


class Model:
    value = ObservableProperty(0)


def test_get_set() -> None:
    m = Model()
    assert m.value == 0
    m.value = 10
    assert m.value == 10


def test_observer_notified() -> None:
    m = Model()
    events: list[tuple] = []

    def observer(inst, old, new):
        events.append((inst, old, new))

    Model.value.subscribe(m, observer)
    m.value = 5
    m.value = 7
    assert events == [(m, 0, 5), (m, 5, 7)]


def test_weak_cleanup() -> None:
    m = Model()
    events: list = []

    def make_observer():
        def observer(inst, old, new):
            events.append(new)
        return observer

    obs = make_observer()
    Model.value.subscribe(m, obs)
    m.value = 1
    assert events == [1]
    del obs
    m.value = 2
    # observer is gone; no new event should be recorded
    assert events == [1]
