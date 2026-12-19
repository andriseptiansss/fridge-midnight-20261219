#!/usr/bin/env python3
"""Write the one-line fridge-at-midnight joke to /output/entry.txt."""

import os

LINE = (
    "12:43 a.m. and i'm eating shredded cheese out of the bag "
    "in the fridge light like somebody's paying me by the handful."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
