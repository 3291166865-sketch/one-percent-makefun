#!/usr/bin/env python3
"""One Percent, One Last Line.

Writes the phone's final line at 1% battery to /output/entry.txt.

One percent buys exactly one short message, so the line has to do
three jobs at once: thank the people who mattered, apologise for
whatever is still owed, and leave one small, practical instruction
behind. The plants, specifically. Nobody else will water them.
"""
import os

# Gratitude first, apology second, housekeeping last: the order a
# dying battery forces on a person who meant to say all of it sooner.
LINE = "1% left, so: thank you, sorry, and please water my plants."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"entry.txt: {len(LINE)} characters")


if __name__ == "__main__":
    main()
