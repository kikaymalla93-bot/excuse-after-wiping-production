#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production.

Writes one line — the excuse a developer blurts out the instant the
production database is gone — to entry.txt in $MAKEFUN_OUTPUT_DIR
(default /output).

The line is validated before anything is written: it must be UTF-8
text of 1 to 140 characters, a single line, and not only whitespace,
matching the competition gate.
"""

import os
import sys

ENTRY = (
    "Wait, the flag said staging, the database said production, "
    "and the backup is a screenshot of the schema from 2021."
)


def validate(text: str) -> str:
    """Check the entry against the gate and return it unchanged."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    # The gate counts characters, so encode first to be sure the text
    # is representable as UTF-8 exactly as it will be written.
    text.encode("utf-8")
    if not 1 <= len(text) <= 140:
        raise ValueError(
            f"entry must be 1-140 characters, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 and ch not in ("\t",) for ch in text):
        raise ValueError("entry must not contain control characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def main() -> int:
    entry = validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    # Confirm the file on disk round-trips byte-for-byte to the entry.
    with open(path, encoding="utf-8", newline="") as handle:
        if handle.read() != entry:
            raise ValueError("written entry.txt does not match the entry")
    print(f"wrote {len(entry)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
