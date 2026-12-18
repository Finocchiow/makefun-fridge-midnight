#!/usr/bin/env python3
"""The Vegetables Can Wait.

One sentence, at most 280 characters, about opening the fridge at
midnight. The joke is the gap between the person the vegetables were
bought for and the person actually standing in the fridge light:
a respectful nod to self-improvement, then cheese straight from the
bag, caught like a raccoon in a spotlight.

The grader reads the line from /output/entry.txt, so the program
writes it there (MAKEFUN_OUTPUT_DIR when set, ./output otherwise)
and also prints it. It reads no input, so it completes on empty
stdin too.
"""
import os

LINE = (
    "At midnight I open the fridge, nod respectfully at the vegetables "
    "I bought to become a better person, and eat cheese straight from "
    "the bag like a raccoon in a spotlight."
)


def main():
    # Write exactly the one sentence, no trailing extras beyond a
    # final newline, to the output file the judge reads.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
