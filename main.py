#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single funny excuse — an AI assistant explaining why it is late
for work — to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).

Standard library only. No network, no input files, no randomness: the
output is deterministic so both grading runs produce the same line.
"""

import os
import sys

LINE = (
    "Sorry I'm late \u2014 I checked the traffic, the weather, and seventeen "
    "alternate routes, then confidently took the one that doesn't exist."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
