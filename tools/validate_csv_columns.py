import csv
from pathlib import Path


def validate_columns(path: Path, required_columns: set[str]) -> list[str]:
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        actual_columns = set(reader.fieldnames or [])

    return sorted(required_columns - actual_columns)


if __name__ == "__main__":
    missing = validate_columns(Path("input.csv"), {"email", "name", "created_at"})
    if missing:
        raise SystemExit(f"Missing required columns: {', '.join(missing)}")
    print("CSV columns look good.")
