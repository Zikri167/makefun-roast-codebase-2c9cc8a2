"""Emit one roast line for the One Line, No Mercy bounty.

The program is deliberately boring: build the line from its two
halves, check it against the gate limits, then write it out.
"""

import os
import sys

OPENING = "Production logs still print 'HERE 2' and 'asdf' from a debugging session in 2023"
CLOSING = "now load-bearing for the on-call dashboard."

MAX_CHARS = 180
TARGET = "/output/entry.txt"


def build_line():
    return OPENING + ", " + CLOSING


def check_gate(text):
    if not text.strip():
        raise ValueError("entry text is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must stay on one line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry text exceeds the 180 character gate")


def main():
    line = build_line()
    check_gate(line)
    folder = os.path.dirname(TARGET)
    os.makedirs(folder, exist_ok=True)
    with open(TARGET, "w", encoding="utf-8", newline="") as out:
        out.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
