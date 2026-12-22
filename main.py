#!/usr/bin/env python3
"""Left on read, one sentence: your funniest excuse.

One sentence explaining the blue ticks. This program writes it
to entry.txt inside MAKEFUN_OUTPUT_DIR (default /output) and
prints the same sentence, so file and log always agree.

Only the LINE constant changes between entered versions; the
validation and delivery code below is shared by all of them.
"""

import os
import sys
from pathlib import Path

# The excuse itself: one sentence, plain UTF-8, no padding.
LINE = "Your text landed while my hands were covered in raw chicken, so I tapped it with my elbow, read it, and seasoned the silence for two days."

# Gate limits here are generous: one line, 1..240 characters.
MIN_CHARS = 1
MAX_CHARS = 240


def validate(line: str) -> str:
    """Strip the line and enforce the single-line gate."""
    cleaned = line.strip()
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("one sentence, one line")
    if not MIN_CHARS <= len(cleaned) <= MAX_CHARS:
        raise ValueError(
            f"line length {len(cleaned)} outside "
            f"{MIN_CHARS}..{MAX_CHARS} characters"
        )
    return cleaned


def destination() -> Path:
    """Return the entry.txt path, making its folder if absent."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> int:
    """Write the validated excuse and echo it to stdout."""
    line = validate(LINE)
    destination().write_text(line + "\n", encoding="utf-8")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
