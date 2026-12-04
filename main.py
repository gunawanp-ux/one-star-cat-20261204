#!/usr/bin/env python3
"""One-Star Review, Written by the Cat — make.fun entry.

Writes a one-star review, in the voice of a house cat, of its owner's
work-from-home setup to /output/entry.txt, enforcing the competition
gate (1-130 characters, roughly 20 words, not only whitespace).

The grievance is pure cat: the human's attention goes to the laptop
instead of the food bowl, and the laptop even gets petted. The cat has
filed its complaint in the only language it knows — one star.
"""

import os

LINE = "One star: the human types all day, the food bowl stays empty, and the laptop gets petted more than me."

MAX_CHARS = 130
MAX_WORDS = 20


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"line is {len(LINE)} chars, gate is 1-{MAX_CHARS}"
    )
    assert LINE.strip(), "line must not be only whitespace"
    assert len(LINE.split()) <= MAX_WORDS, (
        f"line is {len(LINE.split())} words, gate is about {MAX_WORDS}"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Verify the round-trip: what the judge reads must be exactly the line.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt content differs from LINE"
    print(f"Wrote {len(LINE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
