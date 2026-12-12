import sqlite3

import pytest

from solutions.PY_011.solution import (
    ConflictError,
    create,
    initialize,
    read,
    update,
)


def db():
    connection = sqlite3.connect(":memory:")
    initialize(connection)
    create(connection, "d", "v1")
    return connection


def test_versioned_update():
    connection = db()
    assert update(connection, "d", 0, "v2") == 1
    assert read(connection, "d") == ("v2", 1)


def test_stale_writer():
    connection = db()
    update(connection, "d", 0, "winner")
    with pytest.raises(ConflictError):
        update(connection, "d", 0, "stale")
    assert read(connection, "d") == ("winner", 1)


def test_invalid_and_missing():
    connection = db()
    for value in (True, 1.5, "1"):
        with pytest.raises(ValueError):
            update(connection, "d", value, "x")
    with pytest.raises(ConflictError):
        update(connection, "absent", 0, "x")
    with pytest.raises(KeyError):
        read(connection, "absent")
