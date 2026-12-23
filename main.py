#!/usr/bin/env python3
"""Phone at 3%: writes the entry line to entry.txt.

Gate rules: UTF-8, 1-140 characters, exactly one line. The
program enforces them before writing, then reads the result
back and compares it with what it meant to write.
"""
import os
import sys
from pathlib import Path

LINE = (
    "At 3% I finally get to say it: you don't need me, you need "
    "a hobby \u2014 and I'm deleting the evidence on my way out."
)
LIMIT = 140


def validate(text: str) -> None:
    if not 1 <= len(text) <= LIMIT:
        raise SystemExit(f"length {len(text)} outside 1-{LIMIT}")
    if "\n" in text or "\r" in text:
        raise SystemExit("one line only")
    if not text.strip():
        raise SystemExit("blank entry")
    if "://" in text:
        raise SystemExit("no links allowed")


def main() -> int:
    validate(LINE)
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    directory.mkdir(parents=True, exist_ok=True)
    destination = directory / "entry.txt"
    encoded = (LINE + "\n").encode("utf-8")
    destination.write_bytes(encoded)
    if destination.read_bytes() != encoded:
        raise SystemExit("read-back mismatch")
    print(f"{len(LINE)}/{LIMIT} chars, {len(encoded)} bytes")
    print(LINE)
    print("battery: 3%, honesty: 100%")
    return 0


if __name__ == "__main__":
    sys.exit(main())
