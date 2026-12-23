#!/usr/bin/env python3
"""Write the fridge's dating profile line to /output/entry.txt."""

import os

ENTRY = (
    "I'm his fridge, clearing a shelf for you: he labels leftovers, "
    "keeps oat milk for guests, and the last pickle is still untouched "
    "— he's saving it for company. Swipe right."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
