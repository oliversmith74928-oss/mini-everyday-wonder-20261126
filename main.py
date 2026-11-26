#!/usr/bin/env python3
"""Everyday Wonder, Two Days to Find the Line.

Writes a single sentence about an everyday wonder to /output/entry.txt.
One sentence, one small wonder: a shadow with somewhere of its own to go.
"""

import os

LINE = "My shadow crossed the street a step ahead of me, hurrying home to a house it had never seen."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
