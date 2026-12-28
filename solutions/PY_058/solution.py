"""Constant-time secrets comparison and safe token generation helpers."""
from __future__ import annotations

import hmac
import secrets
from typing import Union


def secure_compare(a: Union[str, bytes], b: Union[str, bytes]) -> bool:
    """
    Constant-time comparison of two secrets.

    Accepts str or bytes; both sides must be the same type.
    Uses hmac.compare_digest under the hood.
    """
    if type(a) is not type(b):
        raise TypeError("both arguments must be of the same type (str or bytes)")
    if isinstance(a, str):
        a = a.encode("utf-8")
        b = b.encode("utf-8")  # type: ignore[assignment]
    return hmac.compare_digest(a, b)  # type: ignore[arg-type]


def generate_token(nbytes: int = 32) -> str:
    """Return a URL-safe random token of the given number of bytes of entropy."""
    if nbytes < 1:
        raise ValueError("nbytes must be positive")
    return secrets.token_urlsafe(nbytes)


def generate_hex_token(nbytes: int = 32) -> str:
    """Return a hex-encoded random token."""
    if nbytes < 1:
        raise ValueError("nbytes must be positive")
    return secrets.token_hex(nbytes)
