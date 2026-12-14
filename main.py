#!/usr/bin/env python3
"""One-line excuse for oversleeping, for the make.fun bounty."""

import os

LINE = "I hit snooze once for nine minutes; my subconscious forged my signature on the next forty."


def main() -> None:
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
