#!/usr/bin/env python3
"""Entry writer for the make.fun cat-name one-liner competition.

Writes a single line of plain text - a cat's name and why it is
called that - to /output/entry.txt.
"""

import os

ENTRY = "Boomerang, because we gave him away twice and he came back both times."


def write_entry(path, text):
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters.
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1-280 characters, got %d" % len(text))
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    write_entry(path, ENTRY)


if __name__ == "__main__":
    main()
