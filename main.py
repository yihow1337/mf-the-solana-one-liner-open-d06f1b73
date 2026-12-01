#!/usr/bin/env python3
"""Write the competition artifact: one line of copy pitching Solana.

The copy lives in entry.txt beside this file, so the text can be edited
without touching the program. We read it, trim the trailing newline, and
write exactly those bytes to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt). Nothing here reads a clock, the network or a random
source, so every run writes identical bytes.
"""

import os
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
MAX_CHARS = 200


def main() -> int:
    with open(SOURCE, encoding="utf-8") as handle:
        line = handle.read().strip()

    # The gate: UTF-8 text, 1 to 200 characters, not only white space.
    # One line of copy also means exactly one line, so reject stray breaks.
    if not line or len(line) > MAX_CHARS or "\n" in line:
        print("entry.txt fails the gate: %r" % (line,), file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)

    print("wrote %s (%d characters)" % (path, len(line)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
