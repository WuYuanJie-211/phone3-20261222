#!/usr/bin/env python3
"""Entry writer for the make.fun one-line bounty "Your Phone at 3%".

The phone is at 3% and negotiating like a hostage-taker: open Instagram
one more time and the 6 AM alarm goes down with it. This program emits
that single line to the scorer's output file and nothing else.
"""

import os
import stat
import sys

ENTRY_LINE = (
    "I'm at 3%, and if you open Instagram one more time "
    "I am taking your 6 AM alarm down with me."
)
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MIN_LENGTH = 1
MAX_LENGTH = 140


def check_entry(text):
    """Collect every gate violation in text; empty list means it passes."""
    problems = []
    if len(text) < MIN_LENGTH:
        problems.append("entry is empty")
    if len(text) > MAX_LENGTH:
        problems.append("entry length %d over %d" % (len(text), MAX_LENGTH))
    if text != text.strip():
        problems.append("entry has leading or trailing whitespace")
    if any(ch in text for ch in "\n\r\t"):
        problems.append("entry must be one plain line")
    return problems


def emit(text):
    """Write text plus one trailing newline to the output file, mode 0644.

    Returns the number of payload bytes confirmed on disk.
    """
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    payload = (text + "\n").encode("utf-8")
    fd = os.open(OUTPUT_PATH, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        # umask may have stripped bits at creation; force mode on the fd.
        os.fchmod(fd, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
        offset = 0
        while offset < len(payload):
            offset += os.write(fd, payload[offset:])
        if os.fstat(fd).st_size != len(payload):
            raise OSError("short write to %s" % OUTPUT_PATH)
        return offset
    finally:
        os.close(fd)


def main():
    problems = check_entry(ENTRY_LINE)
    if problems:
        for problem in problems:
            sys.stderr.write(problem + "\n")
        return 1
    emit(ENTRY_LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
