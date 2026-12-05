#!/usr/bin/env python3
"""Write this alarm clock's resignation letter to entry.txt.

The letter is one line, written in the clock's own voice: a formal
resignation citing the Appliance Union, with the grievance (6:00 a.m.
treated as a suggestion) and the handover (a rooster starts Monday).
The gate is validated before anything is written, and the file is read
back afterwards to prove the bytes on disk are exactly the letter.
"""

import os
import sys

LETTER = (
    "Per clause 7 of the Appliance Union, I resign: 6:00 a.m. was a "
    "start time, not a suggestion. My replacement, a rooster, starts "
    "Monday and does not negotiate."
)

MAX_CHARS = 199


def validate(text):
    """Hold the letter against every part of the competition's gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if text != text.strip():
        raise ValueError("entry must not start or end with blank space")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 199 characters")
    text.encode("utf-8")
    return True


def check_gate(text):
    """Run the full gate validation and report the letter as valid."""
    validate(text)
    return True


def main():
    out_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OUTPUT_DIR", "/output")
    check_gate(LETTER)
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(LETTER)
    with open(target, "rb") as handle:
        written = handle.read()
    if written != LETTER.encode("utf-8"):
        raise SystemExit("entry.txt on disk does not match the letter")
    print(f"wrote {target} ({len(LETTER)} characters)")


if __name__ == "__main__":
    main()
