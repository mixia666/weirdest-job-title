#!/usr/bin/env python3
"""Write this entry's one weird job title to the output file.

The grader runs this program (Python 3.13, program/v1) and reads the
single line it writes to /output/entry.txt (or to argv[1] when given).
"""

import os
import sys

TITLE = "Chief Apology Officer for Printers That Jam on Purpose"


def main() -> None:
    # Self-check: the gate takes one line of 1-60 characters, nothing else.
    assert "\n" not in TITLE and "\r" not in TITLE, "title must be one line"
    assert 1 <= len(TITLE) <= 60, "title must be 1-60 characters"
    assert TITLE.strip() == TITLE and TITLE.strip(), "no padding or blanks"

    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(TITLE)
    # The grader collects the file as another user: make it readable.
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
