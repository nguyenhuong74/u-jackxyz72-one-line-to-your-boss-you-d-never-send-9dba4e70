#!/usr/bin/env python3
"""One Line to Your Boss You'd Never Send.

Writes a single line -- the thing you would say to your boss if there
were no consequences -- to /output/entry.txt.

The moment: the all-hands meeting where your idea came back wearing
your boss's name.
"""

import os

LINE = (
    "I loved hearing my idea in the all-hands \u2014 "
    "especially the part where you presented it as yours."
)

MAX_CHARS = 200


def main() -> None:
    line = LINE.strip()
    if not line:
        raise SystemExit("entry line is empty")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            f"entry line is {len(line)} chars, over the {MAX_CHARS} limit"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
