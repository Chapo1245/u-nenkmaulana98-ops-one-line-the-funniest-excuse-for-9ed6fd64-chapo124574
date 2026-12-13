#!/usr/bin/env python3
"""Entry for 'One Line: The Funniest Excuse for Being Late'.

Writes exactly one line of text to /output/entry.txt and exits 0.
Stdlib only. Never writes to the current working directory, so a
read-only sandbox cwd cannot make the program fail.
"""

import os

ENTRY = (
    "Sorry I'm late, I followed a man who looked exactly like me "
    "for three blocks to make sure he wasn't going to my job."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
    except FileExistsError:
        pass  # /output already there (e.g. pre-mounted by the grader)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
        f.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
