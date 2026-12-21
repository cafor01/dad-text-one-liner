#!/usr/bin/env python3
"""Write a fixed, one-line dad text to the make.fun output directory."""

import os
from pathlib import Path

ENTRY_TEXT = 'I put gas in your car. The gauge was on E, so I assume that\'s short for "Eventually Dad notices."'
MAX_CHARS = 160


def validate(text: str) -> None:
    """Reject text that cannot pass the competition's artifact gate."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry text must be non-empty")
    if any(character in text for character in "\r\n\v\f\x1c\x1d\x1e\x85\u2028\u2029"):
        raise ValueError("entry text must be one line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry text must be 1–{MAX_CHARS} characters")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("entry text must be valid UTF-8") from exc


def main() -> None:
    validate(ENTRY_TEXT)
    output_dir = Path(os.environ.get("OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
