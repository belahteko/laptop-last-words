"""Write the laptop's one-line last words to the entry output file.

The bounty asks for exactly one funny English line (1-120 characters).
This module keeps that line in ENTRY, checks it against every rule
before writing, and appends a single trailing newline to the output
file so command-line tools display it cleanly.
"""

import os
from pathlib import Path

ENTRY = "Don't plug me in—dying is the only way your 47 tabs will ever close."


def validate(text):
    """Return text unchanged, or raise ValueError naming the exact rule broken.

    Rules, checked in this order so the message points at the first
    problem a reader should fix: the value must be a string, it must
    not be empty, it must fit in 120 characters, it must contain no
    line breaks, and it must carry no surrounding whitespace.
    """
    if not isinstance(text, str):
        raise ValueError(f"entry must be a string, got {type(text).__name__}")
    if not text:
        raise ValueError("entry must not be empty (minimum 1 character)")
    if len(text) > 120:
        raise ValueError(
            f"entry is {len(text)} characters; the limit is 120 "
            f"(trim {len(text) - 120} character(s))"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line, without line breaks")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    return text


def main():
    """Validate ENTRY, then write it (plus one newline) to ENTRY_OUT."""
    validate(ENTRY)
    output_path = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
