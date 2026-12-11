"""Incremental JSON Lines decoder with a strict record byte limit."""
from __future__ import annotations

import json
from collections.abc import Iterable, Iterator
from typing import Any


class JSONLDecodeError(ValueError):
    def __init__(self, line_number: int, message: str) -> None:
        self.line_number = line_number
        super().__init__(f"line {line_number}: {message}")


def iter_jsonl(chunks: Iterable[bytes], *, max_line_bytes: int = 1_048_576,
               skip_blank: bool = True) -> Iterator[tuple[int, Any]]:
    if isinstance(max_line_bytes, bool) or not isinstance(max_line_bytes, int) or max_line_bytes < 1:
        raise ValueError("max_line_bytes must be a positive integer")
    buffer = bytearray()
    line_number = 0

    def decode_record(raw: bytes, number: int) -> tuple[int, Any] | None:
        if raw.endswith(b"\\r"):
            raw = raw[:-1]
        if not raw.strip():
            if skip_blank:
                return None
            raise JSONLDecodeError(number, "blank record is not allowed")
        try:
            return number, json.loads(raw.decode("utf-8", errors="strict"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise JSONLDecodeError(number, str(exc)) from exc

    for chunk in chunks:
        if not isinstance(chunk, bytes):
            raise TypeError("all chunks must be bytes")
        start = 0
        while True:
            newline = chunk.find(b"\\n", start)
            piece = chunk[start:] if newline < 0 else chunk[start:newline]
            buffer.extend(piece)
            if len(buffer) > max_line_bytes:
                raise JSONLDecodeError(line_number + 1, "record exceeds max_line_bytes")
            if newline < 0:
                break
            line_number += 1
            decoded = decode_record(bytes(buffer), line_number)
            buffer.clear()
            if decoded is not None:
                yield decoded
            start = newline + 1
    if buffer:
        line_number += 1
        decoded = decode_record(bytes(buffer), line_number)
        if decoded is not None:
            yield decoded
