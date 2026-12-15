#!/usr/bin/env python3
"""Missed the 9 AM Call? Best One-Line Excuse Wins — make.fun entry.

Writes one short line — the excuse sent after missing a 9 AM call —
to /output/entry.txt (1-120 characters, UTF-8).
"""

import os
import sys

ENTRY = "Sorry, at 8:56 next door's car died on the school run; I jump-started it — the car got its 9 o'clock, I missed mine."


def main():
    directory = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    sys.stdout.write(ENTRY + "\n")
    return path


if __name__ == "__main__":
    main()
