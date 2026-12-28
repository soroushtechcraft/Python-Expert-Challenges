"""Thread-safe reader-writer lock (readers-prefer)."""
from __future__ import annotations

import threading
from types import TracebackType
from typing import Optional, Type


class RWLock:
    """
    Readers-writer lock.

    - Multiple concurrent readers are allowed.
    - Writers are exclusive.
    - Readers are preferred (new readers may enter while a writer is waiting).
    """

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._readers = 0
        self._readers_ok = threading.Condition(self._lock)
        self._writer_ok = threading.Condition(self._lock)
        self._writer_active = False

    def acquire_read(self) -> None:
        with self._lock:
            while self._writer_active:
                self._readers_ok.wait()
            self._readers += 1

    def release_read(self) -> None:
        with self._lock:
            self._readers -= 1
            if self._readers == 0:
                self._writer_ok.notify()

    def acquire_write(self) -> None:
        with self._lock:
            while self._writer_active or self._readers > 0:
                self._writer_ok.wait()
            self._writer_active = True

    def release_write(self) -> None:
        with self._lock:
            self._writer_active = False
            self._readers_ok.notify_all()
            self._writer_ok.notify()

    def read_lock(self) -> "_ReadContext":
        return _ReadContext(self)

    def write_lock(self) -> "_WriteContext":
        return _WriteContext(self)


class _ReadContext:
    def __init__(self, rw: RWLock) -> None:
        self._rw = rw

    def __enter__(self) -> None:
        self._rw.acquire_read()

    def __exit__(
        self,
        exc_type: Optional[Type[BaseException]],
        exc: Optional[BaseException],
        tb: Optional[TracebackType],
    ) -> None:
        self._rw.release_read()


class _WriteContext:
    def __init__(self, rw: RWLock) -> None:
        self._rw = rw

    def __enter__(self) -> None:
        self._rw.acquire_write()

    def __exit__(
        self,
        exc_type: Optional[Type[BaseException]],
        exc: Optional[BaseException],
        tb: Optional[TracebackType],
    ) -> None:
        self._rw.release_write()
