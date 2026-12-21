#!/usr/bin/env python3
"""Write Grandpa's funniest one-line text to /output/entry.txt."""

import os

LINE = (
    "DO NOT TELL YOUR GRANDMA ABOUT THE MOTORCYCLE IN THE GARAGE. "
    "THIS IS EVERYBODY, ISN'T IT. OKAY. EVERYONE ACT SURPRISED. -GRANDPA"
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
