import pytest

from solutions.PY_007.solution import JSONLDecodeError, iter_jsonl


def test_arbitrary_utf8_chunk_boundaries():
    chunks = [b'{"name":"caf', b'\\xc3', b'\\xa9"}\\n[1,', b'2]\\n']
    assert list(iter_jsonl(chunks)) == [(1, {"name": "café"}), (2, [1, 2])]


def test_crlf_blank_and_unterminated_final_record():
    assert list(iter_jsonl([b'{"a":1}\\r\\n\\n', b'{"b":2}'])) == [(1, {"a": 1}), (3, {"b": 2})]


def test_blank_can_be_rejected():
    with pytest.raises(JSONLDecodeError, match="line 1"):
        list(iter_jsonl([b'\\n'], skip_blank=False))


@pytest.mark.parametrize("chunks", [[b'{bad}\\n'], [b'\\xff\\n']])
def test_bad_json_and_utf8_report_line(chunks):
    with pytest.raises(JSONLDecodeError, match="line 1"):
        list(iter_jsonl(chunks))


def test_oversized_record_and_invalid_arguments():
    with pytest.raises(JSONLDecodeError, match="max_line_bytes"):
        list(iter_jsonl([b'12345'], max_line_bytes=4))
    with pytest.raises(ValueError):
        list(iter_jsonl([], max_line_bytes=0))


def test_non_bytes_chunk_fails():
    with pytest.raises(TypeError):
        list(iter_jsonl([b'{}', "bad"]))
