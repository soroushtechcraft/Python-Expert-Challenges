import pytest

from solutions.PY_058.solution import generate_hex_token, generate_token, secure_compare


def test_secure_compare_equal() -> None:
    assert secure_compare("secret", "secret")
    assert secure_compare(b"abc", b"abc")


def test_secure_compare_not_equal() -> None:
    assert not secure_compare("secret", "Secret")
    assert not secure_compare(b"abc", b"abd")


def test_type_mismatch() -> None:
    with pytest.raises(TypeError):
        secure_compare("a", b"a")


def test_generate_token() -> None:
    t1 = generate_token(16)
    t2 = generate_token(16)
    assert isinstance(t1, str)
    assert t1 != t2
    assert len(t1) > 10


def test_generate_hex() -> None:
    h = generate_hex_token(8)
    assert len(h) == 16
    int(h, 16)  # valid hex


def test_invalid_nbytes() -> None:
    with pytest.raises(ValueError):
        generate_token(0)
    with pytest.raises(ValueError):
        generate_hex_token(-1)
