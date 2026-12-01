#!/usr/bin/env python3
"""The Dinner Table Argument Line.

One sharp, funny sentence arguing an unpopular food opinion: microwaving
leftovers is cooking. The turn is the dare — if you disagree, go stand at
the stove while everyone else eats. It is the kind of thing a guest
actually blurts out mid-meal, and the whole table has a stake in it:
everyone reheats leftovers, and everyone has an opinion about whether
that counts as cooking.

Writes the single line to /output/entry.txt (1-180 chars, exactly one
line). Deterministic: no input, no network, no randomness.
"""

import os

LINE = (
    "Microwaving leftovers is cooking, and if you disagree, "
    "you're welcome to stand at the stove while the rest of us "
    "actually eat."
)

# Gate from the competition kit: /output/entry.txt must be UTF-8 text of
# 1 to 180 characters, not only white space, exactly one line. The judge
# brief caps the line at 25 words, so the word count is gated too.
MIN_CHARS = 1
MAX_CHARS = 180
MAX_WORDS = 25


def validate(line):
    """Check the line against the sealed scorer's gate before writing."""
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            "line must be %d-%d chars, got %d" % (MIN_CHARS, MAX_CHARS, len(line))
        )
    if not line.strip():
        raise ValueError("line must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line.split()) > MAX_WORDS:
        raise ValueError(
            "line must be at most %d words, got %d"
            % (MAX_WORDS, len(line.split()))
        )
    return line


def main():
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
