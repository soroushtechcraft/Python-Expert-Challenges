import pytest

from solutions.PY_008.solution import FrameDecodeError, iter_frames


def encode(payload: bytes) -> bytes:
    return len(payload).to_bytes(4, "big") + payload


def test_multiple_frames_and_empty_payload() -> None:
    wire = encode(b"alpha") + encode(b"") + encode(b"omega")
    assert list(iter_frames([wire])) == [b"alpha", b"", b"omega"]


def test_header_and_payload_can_be_split_at_arbitrary_boundaries() -> None:
    wire = encode("café".encode()) + encode(b"second")
    chunks = [wire[:1], wire[1:3], wire[3:6], wire[6:9], wire[9:]]
    assert list(iter_frames(chunks)) == ["café".encode(), b"second"]


def test_many_frames_in_one_chunk_and_empty_chunks() -> None:
    wire = b"".join(encode(str(i).encode()) for i in range(100))
    assert list(iter_frames([b"", wire[:7], b"", wire[7:], b""])) == [
        str(i).encode() for i in range(100)
    ]


def test_oversized_frame_is_rejected_from_header_before_payload() -> None:
    header_only = (5).to_bytes(4, "big")
    with pytest.raises(FrameDecodeError, match="exceeds limit"):
        list(iter_frames([header_only], max_frame_bytes=4))


def test_truncated_header_and_payload_are_distinguished() -> None:
    with pytest.raises(FrameDecodeError, match="truncated 4-byte length header"):
        list(iter_frames([b"\x00\x00"]))
    with pytest.raises(FrameDecodeError, match="truncated payload"):
        list(iter_frames([encode(b"abc")[:-1]]))


def test_invalid_configuration_and_chunk_type() -> None:
    for invalid in (0, -1, True, 1.5, 2**32):
        with pytest.raises(ValueError):
            list(iter_frames([], max_frame_bytes=invalid))
    with pytest.raises(TypeError, match="bytes"):
        list(iter_frames([b"ok", "not bytes"]))  # type: ignore[list-item]


def test_frame_number_is_reported_after_valid_frames() -> None:
    with pytest.raises(FrameDecodeError, match="frame 2"):
        list(iter_frames([encode(b"ok") + b"\x00"]))
