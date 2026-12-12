from dataclasses import dataclass
from threading import RLock


@dataclass(frozen=True)
class Event:
    event_id: str
    payload: bytes


class Outbox:
    def __init__(self):
        self._lock = RLock()
        self._pending = {}
        self._sent = set()

    def enqueue(self, event):
        if not event.event_id or not isinstance(event.payload, bytes):
            raise ValueError("invalid event")
        with self._lock:
            if event.event_id in self._pending or event.event_id in self._sent:
                return False
            self._pending[event.event_id] = event
            return True

    def claim(self, limit):
        if isinstance(limit, bool) or not isinstance(limit, int) or limit < 1:
            raise ValueError("limit must be positive")
        with self._lock:
            return tuple(list(self._pending.values())[:limit])

    def mark_sent(self, event_id):
        with self._lock:
            if event_id not in self._pending:
                return False
            del self._pending[event_id]
            self._sent.add(event_id)
            return True

    def pending_ids(self):
        with self._lock:
            return tuple(self._pending)
