#!/usr/bin/env python3
"""One line from a houseplant that has given up.

Writes exactly one deadpan line, spoken by the plant, to /output/entry.txt.
The line is final rather than hopeful: the plant died in October, and the
only thing the owner's watering has kept alive since is a counted colony
of fungus gnats in the damp soil.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Stop watering me. I died in October; since then you've only been "
    "keeping 40 fungus gnats alive."
)

MAX_CHARS = 160


def validate(text):
    """Enforce the sealed gate: one line, 1-160 chars, real content.

    The gate accepts UTF-8 text of 1 to 160 characters that is not only
    white space. This guard is stricter where the entry format demands
    it: it also rejects embedded newlines or carriage returns, other
    control characters, and leading or trailing whitespace, so the file
    holds exactly the spoken line and nothing around it. Returns the
    text unchanged when it passes; raises ValueError otherwise.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be whitespace only")
    if text != text.strip():
        raise ValueError("entry must not carry leading or trailing whitespace")
    for char in text:
        code = ord(char)
        if code < 32 or code == 127:
            raise ValueError("entry must be one line with no control characters")
    return text


def main():
    line = validate(ENTRY)
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(line.encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
