from pathlib import Path


def contained_path(root, relative):
    base=Path(root).resolve(strict=True); candidate=Path(relative)
    if candidate.is_absolute(): raise ValueError("absolute paths are forbidden")
    resolved=(base/candidate).resolve(strict=False)
    try: resolved.relative_to(base)
    except ValueError as exc: raise ValueError("path escapes root") from exc
    return resolved
