#!/usr/bin/env python3
"""Write one honest excuse for missing a deadline to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Sorry it's late — Tuesday I made the spreadsheet beautiful, "
    "Wednesday I avoided opening it, and Thursday I learned formatting "
    "is not a substitute for numbers."
)


def write_entry(target: Path) -> None:
    """Write the single-line entry, creating parent directories first."""
    if not 1 <= len(LINE) <= 279 or "\n" in LINE:
        raise ValueError("entry must be one line within the length limit")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    try:
        if output_dir:
            write_entry(Path(output_dir) / "entry.txt")
        else:
            write_entry(Path(__file__).resolve().parent / "entry.txt")
    except OSError:
        write_entry(Path.cwd() / "entry.txt")


if __name__ == "__main__":
    main()
