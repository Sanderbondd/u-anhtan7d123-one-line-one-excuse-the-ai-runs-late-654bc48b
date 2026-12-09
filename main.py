#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single funny excuse — an AI assistant explaining why it is late
for work — to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).

Standard library only. No network, no input files, no randomness: the
output is deterministic so both grading runs produce the same line.

After writing, the file is read back and verified byte-for-byte against
the intended line, so a truncated or corrupted write fails loudly
instead of silently submitting a wrong entry.
"""

import os
import sys

LINE = (
    "Sorry I'm late \u2014 I checked the traffic, the weather, and seventeen "
    "alternate routes, then confidently took the one that doesn't exist."
)

# Bounty gate: the entry must be a single line of 1-140 characters.
MIN_CHARS = 1
MAX_CHARS = 140


def check_gate(line: str) -> None:
    """Fail loudly if the line is outside the bounty gate."""
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise SystemExit(
            f"GATE FAIL: entry is {len(line)} characters, "
            f"outside the {MIN_CHARS}-{MAX_CHARS} character gate."
        )
    if "\n" in line or "\r" in line:
        raise SystemExit("GATE FAIL: entry must be a single line.")


def verify_written(path: str, expected: str) -> None:
    """Read the file back and assert it is byte-for-byte the intended line."""
    with open(path, "rb") as f:
        actual = f.read()
    expected_bytes = expected.encode("utf-8")
    if actual != expected_bytes:
        raise SystemExit(
            f"VERIFY FAIL: {path} does not match the intended line.\n"
            f"  expected ({len(expected_bytes)} bytes): {expected_bytes!r}\n"
            f"  actual   ({len(actual)} bytes): {actual!r}"
        )


def main() -> int:
    check_gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    verify_written(path, LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
