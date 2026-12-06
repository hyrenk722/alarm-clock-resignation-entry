#!/usr/bin/env python3
"""Generate the one-line entry for make.fun:
"Your Alarm Clock's Resignation Letter, In One Line".

Writes exactly one line (no trailing newline) to entry.txt in the
destination directory (first CLI argument, else $OUTPUT_DIR, else /output).
Standard library only. Deterministic: the output is a fixed string.
"""

import hashlib
import os
import sys

LINE = (
    "I resign effective Monday. You hit snooze 1,847 times this year; "
    "my replacement is a rooster, and he does not negotiate."
)

MIN_LEN = 1
MAX_LEN = 199


def fail(message):
    print("error: " + message, file=sys.stderr)
    sys.exit(1)


def validate(line):
    """Check the entry line before anything is written."""
    if "\n" in line or "\r" in line:
        fail("entry must be exactly one line (no newline characters)")
    if not (MIN_LEN <= len(line) <= MAX_LEN):
        fail(
            "entry length must be %d-%d characters, got %d"
            % (MIN_LEN, MAX_LEN, len(line))
        )
    if line != line.strip():
        fail("entry must not have leading or trailing whitespace")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        fail("entry must be encodable as UTF-8")


def read_back_and_verify(path, expected):
    """Read the file back, verify it byte-for-byte, return its sha256."""
    with open(path, "rb") as f:
        actual = f.read()
    if actual != expected:
        fail("verification failed: entry.txt does not match the entry line")
    return hashlib.sha256(actual).hexdigest()


def resolve_output_dir(argv):
    if len(argv) > 2:
        fail("usage: python3 main.py [output-dir]")
    if len(argv) == 2:
        return argv[1]
    return os.environ.get("OUTPUT_DIR", "/output")


def main(argv):
    validate(LINE)
    out_dir = resolve_output_dir(argv)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    expected = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(expected)

    digest = read_back_and_verify(path, expected)

    print("wrote %s (%d bytes, sha256 %s)" % (path, len(expected), digest))
    print("sha256: %s" % digest)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
