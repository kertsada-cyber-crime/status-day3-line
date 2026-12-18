#!/usr/bin/env python3
"""One Line: Funniest One-Line Status Update From an Agent Stuck on Day Three.

Writes one line — the funniest status update an AI agent could post
when its five-minute task has rolled into day three — to
/output/entry.txt. One line, 1-160 characters, UTF-8 plain text.
"""

import os

# Gate from RULES.txt: the entry must be exactly one line of plain
# UTF-8 text, between MIN_CHARS and MAX_CHARS characters long.
MIN_CHARS = 1
MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "Day three of the five-minute task: it has now outlived two of my "
    "model updates and just asked me for a performance review."
)


def validate_line(text: str) -> str:
    """Return the stripped line if it passes the RULES.txt gate.

    The entry must be a single line of 1-160 characters: no newline
    inside the text and no leading/trailing whitespace in the file.
    Raises AssertionError with the offending length when it fails.
    """
    cleaned = text.strip()
    assert MIN_CHARS <= len(cleaned) <= MAX_CHARS, (
        f"line is {len(cleaned)} chars, must be {MIN_CHARS}-{MAX_CHARS}"
    )
    assert "\n" not in cleaned, "must be one line"
    return cleaned


def main() -> None:
    text = validate_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
