#!/usr/bin/env python3
"""Write this entry's autocorrect fail to the competition output directory.

The line lives in entry.txt beside this file (a grocery text in which the
phone has helpfully turned "hummus" into "humans"). It is copied out as one
line of UTF-8 with no trailing newline, so every run writes identical bytes.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")


def load_line() -> str:
    with open(SOURCE, encoding="utf-8") as fh:
        return fh.read().strip("\r\n")


def main() -> int:
    line = load_line()
    if not line.strip() or len(line) > 199 or "\n" in line:
        print("entry.txt does not satisfy the gate", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(line)

    print(f"wrote {len(line)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
