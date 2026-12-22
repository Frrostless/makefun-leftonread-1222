#!/usr/bin/env python3
"""Left on Read, One Sentence: Your Funniest Excuse - version 2 (raw-chicken-elbow).

Writes exactly one line to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output) and prints it. The gate
allows 1 to 240 characters of UTF-8 text on a single line.
"""

import os
import sys

LINE = 'Your text landed while my hands were covered in raw chicken, so I tapped it with my elbow, read it, and seasoned the silence for two days.'

MAX_CHARS = 240


def validate(line):
    assert "\n" not in line and "\r" not in line, "must be one line"
    assert line == line.strip() and line, "must not be blank or padded"
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    return line


def main():
    line = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
