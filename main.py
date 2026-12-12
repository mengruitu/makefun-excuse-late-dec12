import os
from pathlib import Path


ENTRY = "I honked at the goose blocking my driveway and the entire hedge honked back."


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "Entry must be 1–200 characters."
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
