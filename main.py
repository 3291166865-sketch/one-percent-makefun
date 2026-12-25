#!/usr/bin/env python3
"""One Percent, One Last Line.

Writes the phone's final line at 1% battery to /output/entry.txt.
Gratitude, apology, and one practical request, compressed into the
last text the battery allows.
"""
import os

LINE = '1% left, so: thank you, sorry, and please water my plants.'

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
