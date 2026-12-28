"""Secure temporary file helper with atomic write and restricted permissions."""
from __future__ import annotations

import os
import stat
import tempfile
from pathlib import Path
from typing import Union


def secure_write(path: Union[str, Path], data: bytes, mode: int = 0o600) -> Path:
    """
    Write `data` to `path` atomically with the given permission bits.

    Strategy:
    1. Create a temporary file in the same directory (same filesystem).
    2. Write all data and fsync.
    3. Set the desired mode (default 0o600 – owner read/write only).
    4. Atomically rename over the target.
    """
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)

    fd, tmp_name = tempfile.mkstemp(dir=str(target.parent), prefix=".tmp-")
    tmp_path = Path(tmp_name)
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.chmod(tmp_path, mode)
        # atomic on POSIX
        os.replace(tmp_path, target)
    except Exception:
        try:
            tmp_path.unlink(missing_ok=True)
        except OSError:
            pass
        raise
    return target


def is_owner_only(path: Union[str, Path]) -> bool:
    """Return True if the file is readable/writable only by the owner."""
    st = os.stat(path)
    mode = stat.S_IMODE(st.st_mode)
    return mode & 0o077 == 0
