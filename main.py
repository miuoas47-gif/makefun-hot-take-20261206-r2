#!/usr/bin/env python3
"""Write exactly one line to entry.txt: a sharp one-line hot take.

The bounty ("Hot Take", u-pucuys-hot-take-adf310bb) is judged by an AI judge
on a single line the program writes to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only, no arguments, deterministic: the same line every run.
"""
import os
import sys

HOT_TAKE = (
    "AI agents don't make engineers 10x faster \u2014 they make engineers "
    "who can read code 10x faster, and engineers who can't 10x more confident."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(HOT_TAKE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
