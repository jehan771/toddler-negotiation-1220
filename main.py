#!/usr/bin/env python3
"""Toddler's One-Line Negotiation entry.

Writes one funny line (<=120 characters) spoken by a toddler negotiating
bedtime stories with a parent, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Standard library only, deterministic.
"""

import os

# Final line after iterating 25 candidates (see scratch iterations log):
# the toddler's flawless law is that his age number sets the story count,
# and the number itself -- not him -- makes the rules. 75 characters.
LINE = "I'm three, so three stories before bed. I don't make the rules, three does."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
