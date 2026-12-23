#!/usr/bin/env python3
"""One-line comedy about a phone clinging to its last 3%.

Writes the entry text to /output/entry.txt. Set ENTRY_OUTPUT_DIR
to redirect the output directory for local verification.
"""

import os
from pathlib import Path

# A single sentence under the 140-character cap. The humour comes
# from treating a dying battery like a dramatic farewell scene,
# then undercutting it with one last useless notification.
LINE = (
    "At 3% my phone becomes a Victorian widow: dimming the lights, "
    "whispering goodbye, then dying mid-text to show me a coupon."
)

CHARACTER_LIMIT = 140


def output_directory() -> Path:
    """Return where entry.txt belongs, honouring a local override."""
    override = os.environ.get("ENTRY_OUTPUT_DIR", "").strip()
    return Path(override) if override else Path("/output")


def validate(text: str) -> str:
    """Guard the one-line, length-capped contract of the entry."""
    cleaned = " ".join(text.split())
    assert cleaned, "entry text must not be empty"
    assert len(cleaned) <= CHARACTER_LIMIT, len(cleaned)
    return cleaned


def main() -> None:
    line = validate(LINE)
    folder = output_directory()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    print(f"wrote {len(line)} characters to {target}")


if __name__ == "__main__":
    main()
