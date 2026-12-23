#!/usr/bin/env python3
"""Tell My Charger I Loved Her.

Writes one plain-text line (140 characters or fewer) to
/output/entry.txt.
"""

import os

LINE = "I'm at 3%: tell my charger I loved her — and tell your ex I never sent that draft."


def main():
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
