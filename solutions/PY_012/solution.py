from pathlib import PurePosixPath, PureWindowsPath


class UnsafeArchivePath(ValueError):
    """Raised when an archive member can escape its extraction root."""


def safe_member_path(name: str) -> tuple[str, ...]:
    if not isinstance(name, str) or not name or "\\x00" in name:
        raise UnsafeArchivePath("invalid member name")

    normalized = name.replace("\\", "/")
    raw_parts = normalized.split("/")
    windows_path = PureWindowsPath(name)
    posix_path = PurePosixPath(normalized)

    if windows_path.is_absolute() or windows_path.drive or posix_path.is_absolute():
        raise UnsafeArchivePath("absolute or drive-qualified path")
    if any(part in ("", ".", "..") for part in raw_parts):
        raise UnsafeArchivePath("unsafe path component")
    if any(":" in part for part in raw_parts):
        raise UnsafeArchivePath("unsafe path component")

    return posix_path.parts


def validate_archive_members(
    names, *, max_members: int = 10_000
) -> tuple[tuple[str, ...], ...]:
    if isinstance(max_members, bool) or not isinstance(max_members, int) or max_members < 1:
        raise ValueError("max_members must be positive")

    result = []
    for index, name in enumerate(names, 1):
        if index > max_members:
            raise UnsafeArchivePath("member limit exceeded")
        result.append(safe_member_path(name))
    return tuple(result)
