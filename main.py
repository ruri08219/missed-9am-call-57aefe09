#!/usr/bin/env python3
"""Missed the 9 AM Call? Best One-Line Excuse Wins — make.fun entry.

Writes one short line — the excuse sent after missing a 9 AM call —
to /output/entry.txt (1-120 characters, UTF-8). The line is validated
against the gate before writing so a malformed entry fails loudly
instead of reaching the judge.
"""

import os
import sys

ENTRY = "Sorry, at 8:56 next door's car died on the school run; I jump-started it — the car got its 9 o'clock, I missed mine."


def validate(text):
    """Enforce the competition gate: one non-blank line, 1-120 characters."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(text) <= 120:
        raise ValueError(f"entry length {len(text)} outside 1-120 gate")
    return text


def main():
    text = validate(ENTRY)
    directory = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    sys.stdout.write(text + "\n")
    return path


if __name__ == "__main__":
    main()
