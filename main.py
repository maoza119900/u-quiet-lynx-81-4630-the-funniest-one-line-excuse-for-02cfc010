"""The Funniest One-Line Excuse for Being Late.

Writes exactly one line -- the funniest one-line excuse for being late --
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The excuse is a fixed string: no time, no randomness, no network, no file
reads, so every run produces byte-identical output.
"""

import os

EXCUSE = "My cat walked across the keyboard and rescheduled this meeting to 'whenever', so here I am."
# 91 characters: safely inside the 120-character gate, with room to spare.

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    assert 1 <= len(EXCUSE) <= 120, "excuse must be 1-120 characters"
    assert "\n" not in EXCUSE and "\r" not in EXCUSE, "excuse must be exactly one line"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
