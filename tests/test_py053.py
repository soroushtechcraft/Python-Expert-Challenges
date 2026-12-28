import os
import stat
import tempfile
from pathlib import Path

import pytest

from solutions.PY_053.solution import is_owner_only, secure_write


def test_atomic_write_and_permissions() -> None:
    with tempfile.TemporaryDirectory() as d:
        target = Path(d) / "secret.bin"
        data = b"top-secret-payload"
        secure_write(target, data)
        assert target.read_bytes() == data
        assert is_owner_only(target)
        mode = stat.S_IMODE(os.stat(target).st_mode)
        assert mode == 0o600


def test_overwrite_existing() -> None:
    with tempfile.TemporaryDirectory() as d:
        target = Path(d) / "file.txt"
        secure_write(target, b"first")
        secure_write(target, b"second")
        assert target.read_bytes() == b"second"


def test_custom_mode() -> None:
    with tempfile.TemporaryDirectory() as d:
        target = Path(d) / "data"
        secure_write(target, b"x", mode=0o640)
        mode = stat.S_IMODE(os.stat(target).st_mode)
        assert mode == 0o640
