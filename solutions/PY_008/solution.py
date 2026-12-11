"""Incremental decoder for length-prefixed binary frames.

Wire format: a 4-byte unsigned big-endian payload length followed by that many bytes.
"""
from __future__ import annotations

from collections.abc import Iterable, Iterator


class FrameDecodeError(ValueError):
    """Raised when a frame is malformed, oversized, or truncated."""

    def __init__(self, frame_number: int, message: str) -> None:
        self.frame_number = frame_number
        super().__init__(f"frame {frame_number}: {message}")


def iter_frames(
    chunks: Iterable[bytes],
    *,
    max_frame_bytes: int = 1_048_576,
) -> Iterator[bytes]:
    """Yield complete frames while retaining at most one incomplete frame.

    The four-byte header is unsigned big-endian. Empty payloads are valid.
    The decoder accepts arbitrary chunk boundaries and rejects truncated EOF.
    """
    if (
        isinstance(max_frame_bytes, bool)
        or not isinstance(max_frame_bytes, int)
        or not 1 <= max_frame_bytes <= 0xFFFF_FFFF
    ):
        raise ValueError("max_frame_bytes must be an integer in [1, 2**32 - 1]")

    header = bytearray()
    payload = bytearray()
    expected_length: int | None = None
    frame_number = 1

    for chunk in chunks:
        if not isinstance(chunk, bytes):
            raise TypeError("all chunks must be bytes")
        offset = 0

        while offset < len(chunk):
            if expected_length is None:
                needed = 4 - len(header)
                take = min(needed, len(chunk) - offset)
                header.extend(chunk[offset : offset + take])
                offset += take

                if len(header) < 4:
                    continue

                expected_length = int.from_bytes(header, "big", signed=False)
                header.clear()
                if expected_length > max_frame_bytes:
                    raise FrameDecodeError(
                        frame_number,
                        f"declared length {expected_length} exceeds limit {max_frame_bytes}",
                    )
                if expected_length == 0:
                    yield b""
                    frame_number += 1
                    expected_length = None
                continue

            needed = expected_length - len(payload)
            take = min(needed, len(chunk) - offset)
            payload.extend(chunk[offset : offset + take])
            offset += take

            if len(payload) == expected_length:
                yield bytes(payload)
                payload.clear()
                expected_length = None
                frame_number += 1

    if header:
        raise FrameDecodeError(frame_number, "truncated 4-byte length header")
    if expected_length is not None:
        raise FrameDecodeError(
            frame_number,
            f"truncated payload: expected {expected_length} bytes, received {len(payload)}",
        )
