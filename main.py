#!/usr/bin/env python3
"""Entry for make.fun: Your Dog's One-Line Yelp Review of Living With You.

Writes the final one-line entry to /output/entry.txt (UTF-8, no trailing
newline) after validating it is non-empty, single-line, and at most
199 characters.
"""

import os
import sys

ENTRY = "★★★★☆ — service is slow and my chewed slipper was never replaced, but she cries into my fur at 2 a.m., so I'd book again."
MAX_CHARS = 199
OUTPUT_PATH = "/output/entry.txt"


def validate(entry: str) -> None:
    """Raise ValueError if the entry violates the contest format."""
    if not entry:
        raise ValueError("entry must be non-empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line without line breaks")
    if "\t" in entry or any(ord(ch) < 32 for ch in entry):
        raise ValueError(
            "entry must not contain tab or control characters"
        )
    if len(entry) > MAX_CHARS:
        raise ValueError(
            f"entry must be at most {MAX_CHARS} characters, got {len(entry)}"
        )


def main() -> int:
    validate(ENTRY)
    output_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
