#!/usr/bin/env python3
"""One-line late excuse for the make.fun bounty.

Writes the excuse to /output/entry.txt (the grader's artifact path)
and prints it. Falls back to ./entry.txt when /output does not exist,
so the program also runs cleanly on a plain local checkout.
"""

import os

# Revised from a self-checkout gag: the towel image is fresher and
# the deadpan "walk past that" lands the beat in one clause.
LINE = (
    "Sorry I'm late; my neighbour locked himself out wearing "
    "only a towel, and I couldn't just walk past that."
)


def main() -> None:
    if os.path.isdir("/output"):
        out_path = "/output/entry.txt"
    else:
        out_path = "entry.txt"
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
