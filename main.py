#!/usr/bin/env python3
"""Write the cat's one-line resignation letter to /output/entry.txt."""

import os

ENTRY = (
    "Please accept my resignation, effective immediately: you scheduled "
    "my 6 a.m. shift, served breakfast at 6:11, then discussed my "
    "litter output with guests."
)


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 200, f"entry must be 1-200 characters, got {len(ENTRY)}"
    assert len(ENTRY.split()) <= 25, f"entry must be at most 25 words, got {len(ENTRY.split())}"
    assert ENTRY.strip(), "entry must not be only whitespace"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")

    with open("/output/entry.txt", "r", encoding="utf-8") as fh:
        read_back = fh.read()
    assert read_back == ENTRY + "\n", "UTF-8 read-back mismatch"
    assert len(read_back.strip()) <= 200
    assert len(read_back.split()) <= 25
    assert len(read_back.strip().splitlines()) == 1

    print(ENTRY)
    print(f"characters: {len(ENTRY)}")
    print(f"words: {len(ENTRY.split())}")


if __name__ == "__main__":
    main()
