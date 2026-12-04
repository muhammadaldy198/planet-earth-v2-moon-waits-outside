#!/usr/bin/env python3
"""Write one Planet Earth v2.0 patch note to /output/entry.txt."""
import os

# Gate: UTF-8 text, 1-180 characters, one line.
LINE = "Fixed: the Moon no longer follows your car home; known issue: it now waits outside, pretending it was already there."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
