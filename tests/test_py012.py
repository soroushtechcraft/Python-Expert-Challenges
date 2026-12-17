import pytest

from solutions.PY_012.solution import (
    UnsafeArchivePath,
    safe_member_path,
    validate_archive_members,
)


@pytest.mark.parametrize(
    "name",
    [
        "../escape",
        "/etc/passwd",
        "C:\\Windows\\x",
        "\\\\server\\share",
        "a/../../b",
        "a/./b",
        "a\\..\\b",
        "",
    ],
)
def test_reject_unsafe(name):
    with pytest.raises(UnsafeArchivePath):
        safe_member_path(name)


def test_normal_paths():
    assert safe_member_path("pkg/data/file.txt") == ("pkg", "data", "file.txt")
    assert validate_archive_members(["a.txt", "b/c.txt"]) == (
        ("a.txt",),
        ("b", "c.txt"),
    )


def test_nul_colon_and_limit():
    for name in ("a\x00b", "folder/C:stream"):
        with pytest.raises(UnsafeArchivePath):
            safe_member_path(name)
    with pytest.raises(UnsafeArchivePath):
        validate_archive_members(["a", "b"], max_members=1)
    with pytest.raises(ValueError):
        validate_archive_members([], max_members=True)


def test_non_string_member_is_rejected():
    with pytest.raises(UnsafeArchivePath):
        safe_member_path(123)
