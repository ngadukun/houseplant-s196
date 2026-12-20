#!/usr/bin/env python3
"""Write one line spoken by a houseplant that has given up.

The line is written as UTF-8 to ``entry.txt`` inside the directory named
by the ``MAKEFUN_OUTPUT_DIR`` environment variable. When that variable is
not set, the file is written next to this script instead.
"""

import os
from pathlib import Path

LINE = (
    "You named me Greg, so when you finally throw me out, at least "
    "you'll have to say goodbye to someone, not something."
)


def output_dir() -> Path:
    """Return the directory the entry file belongs in."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    return Path(__file__).resolve().parent


def main() -> int:
    """Write the single line, followed by one newline, to entry.txt."""
    if not 1 <= len(LINE) <= 160:
        raise ValueError("the line must be between 1 and 160 characters")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("the line must be a single line")

    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
