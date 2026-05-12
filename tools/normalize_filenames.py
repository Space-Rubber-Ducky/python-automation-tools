from pathlib import Path
import re


def normalize_name(name: str) -> str:
    stem = re.sub(r"[^a-zA-Z0-9]+", "-", name).strip("-").lower()
    return stem or "untitled"


def planned_renames(directory: Path) -> list[tuple[Path, Path]]:
    renames: list[tuple[Path, Path]] = []
    for path in directory.iterdir():
        if not path.is_file():
            continue
        target = path.with_name(f"{normalize_name(path.stem)}{path.suffix.lower()}")
        if target != path:
            renames.append((path, target))
    return renames
