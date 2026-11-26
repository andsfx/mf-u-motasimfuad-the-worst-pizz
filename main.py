#!/usr/bin/env python3
"""Entry program for make.fun's "The Worst Pizza Topping" bounty.

The whole entry is one funny line about a terrible topping. This program
writes that line to /output/entry.txt as UTF-8 text, nothing else: no
arguments, no network, no randomness, so two runs produce identical bytes.
"""

from __future__ import annotations

import os
import sys

ENTRY_MAX_CHARS = 200

ENTRY_LINE = (
    "Charcoal-dusted marshmallow pepperoni pizza: it's vegan, it's flammable, "
    "and it screams quietly when you cut it."
)


def output_path() -> str:
    """Return the entry path, honouring an override used for local dry runs."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if base:
        return os.path.join(base, "entry.txt")
    return "/output/entry.txt"


def main() -> int:
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # The gate takes 1..200 characters of UTF-8 that are not only white space;
    # fail loudly here rather than shipping a line the scorer would reject.
    if not ENTRY_LINE.strip() or len(ENTRY_LINE) > ENTRY_MAX_CHARS:
        raise SystemExit("entry line fails the gate's 1..%d character rule" % ENTRY_MAX_CHARS)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_LINE)
        handle.flush()
    return 0


if __name__ == "__main__":
    sys.exit(main())
