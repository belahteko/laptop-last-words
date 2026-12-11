"""Write the laptop's one-line last words to the entry output file."""

import os
from pathlib import Path

ENTRY = "Don't plug me in—dying is the only way your 47 tabs will ever close."


def validate(text):
    """Ensure text is a non-empty single line of at most 120 characters."""
    if not isinstance(text, str) or not text:
        raise ValueError("entry must be a non-empty string")
    if len(text) > 120:
        raise ValueError("entry must be at most 120 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    return text


def main():
    validate(ENTRY)
    output_path = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
