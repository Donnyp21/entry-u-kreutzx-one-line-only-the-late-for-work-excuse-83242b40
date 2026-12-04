#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single excuse line to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR when the harness sets it).

The line: a smart lock that evicts its owner overnight -- a fresh
angle (no traffic, no alarm clock, no flat tyre), one concrete detail
(the changed code), and straight-faced enough to say to a manager
holding the office door open.
"""

import os
import sys

LINE = "Sorry I'm late \u2014 my smart lock evicted me overnight and wouldn't let me back in until I apologised to it."


def main() -> int:
    if not LINE or not LINE.strip():
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if "\n" in LINE:
        print("error: entry line must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 120:
        print(f"error: entry line is {len(LINE)} chars, cap is 120", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
