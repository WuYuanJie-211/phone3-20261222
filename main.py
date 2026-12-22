#!/usr/bin/env python3
"""Your Phone at 3% — one-line comedy entry."""

import os

LINE = (
    "3% left: I will survive until you pull into the parking lot, "
    "then die the exact second you need your ticket."
)


def main() -> int:
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"line length {len(LINE)} outside 1-140 gate")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    # "w" truncates any stale longer entry from a previous run.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
