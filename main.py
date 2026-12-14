"""Taste of Home entry: one dish, one trick, written to /output/entry.txt."""

import os
from pathlib import Path

# Mum's noodles, and the last-second fold that keeps the eggs silky.
LINE = (
    "Mum's steaming tomato-egg noodles taste like home: fry the eggs in smoking "
    "scallion oil till lacy, simmer tomatoes to jam, fold the eggs back "
    "last, then ask if you've eaten while your mouth is full."
)
LIMIT = 200


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT and "\n" not in LINE
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
