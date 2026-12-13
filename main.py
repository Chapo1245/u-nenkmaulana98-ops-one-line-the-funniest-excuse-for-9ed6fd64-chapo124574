"""One line: the funniest excuse for being late."""

import os

LINE = (
    "Sorry I'm late, I followed a man who looked exactly like me "
    "for three blocks to make sure he wasn't going to my job."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200
    assert "\n" not in text
    targets = ["entry.txt"]
    try:
        os.makedirs("/output", exist_ok=True)
        targets.insert(0, "/output/entry.txt")
    except OSError:
        pass
    for path in targets:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")


if __name__ == "__main__":
    main()
