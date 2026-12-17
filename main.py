#!/usr/bin/env python3
"""Write the cat's one-line resignation letter to /output/entry.txt."""

import os

ENTRY = (
    "Please accept my resignation, effective immediately: you scheduled "
    "my 6 a.m. shift, served breakfast at 6:11, then discussed my "
    "litter output with guests."
)


def validate_entry(text: str, label: str = "entry") -> None:
    """Enforce the contest limits on any candidate entry text.

    The same checks run on the in-memory entry and on the text read
    back from disk, so a corrupted or truncated write cannot pass
    silently just because the original constant was valid.
    """
    assert isinstance(text, str), f"{label} must be text"
    assert text == text.strip(), f"{label} must not have surrounding whitespace"
    assert "\n" not in text and "\r" not in text, f"{label} must be a single line"
    assert len(text.splitlines()) == 1, f"{label} must be a single line"
    assert 1 <= len(text) <= 200, (
        f"{label} must be 1-200 characters, got {len(text)}"
    )
    assert len(text.split()) <= 25, (
        f"{label} must be at most 25 words, got {len(text.split())}"
    )


def main() -> None:
    validate_entry(ENTRY)

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")

    with open("/output/entry.txt", "r", encoding="utf-8") as fh:
        read_back = fh.read()
    assert read_back == ENTRY + "\n", "UTF-8 read-back mismatch"
    # Re-validate what actually landed on disk, not just the constant.
    validate_entry(read_back.rstrip("\n"), label="read-back entry")

    print(ENTRY)
    print(f"characters: {len(ENTRY)}")
    print(f"words: {len(ENTRY.split())}")


if __name__ == "__main__":
    main()
