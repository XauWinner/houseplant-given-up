#!/usr/bin/env python3
"""Shot 2: one line from a houseplant that has given up.

The plant was left with the owner's brother, who sent photographs of
the fake plant as proof of life. The real plant was already dead and
has decided to stay that way. This program writes that single
deadpan line, byte for byte, to the entry file.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Your brother sent you two photos of the fake plant to prove "
    "I was fine. I was dead. I am staying that way."
)

MAX_CHARS = 160


def validate(text):
    """Enforce the sealed gate before anything is written.

    Accepts exactly one line of 1 to 160 characters with real
    content. Rejects empty or whitespace-only text, anything over
    the cap, embedded newlines or carriage returns, other control
    characters, and leading or trailing whitespace, so the output
    file holds the spoken line and nothing around it. Returns the
    text unchanged on success and raises ValueError otherwise.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be whitespace only")
    if text != text.strip():
        raise ValueError("entry must not carry leading or trailing space")
    for char in text:
        if ord(char) < 32 or ord(char) == 127:
            raise ValueError(
                "entry must be one line with no control characters"
            )
    return text


def main():
    line = validate(ENTRY)
    destination = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(line.encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
