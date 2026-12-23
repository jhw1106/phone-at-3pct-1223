#!/usr/bin/env python3
"""Tell My Charger I Loved Her.

Writes one plain-text line (140 characters or fewer) to
/output/entry.txt.
"""

import os

# Two deathbed confessions in one breath: love for the charger,
# and the unsent draft the owner thought was safely buried.
LINE = "I'm at 3%: tell my charger I loved her — and tell your ex I never sent that draft."
MAX_CHARS = 140


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert "\n" not in LINE, "entry must stay a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
