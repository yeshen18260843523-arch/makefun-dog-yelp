"""Entry for Your Dog's One-Line Yelp Review of Living With You.

Writes a single-line English Yelp-style review, from the dog's point of
view, to /output/entry.txt when that directory exists, otherwise to
entry.txt in the current working directory. No trailing newline.
"""

import os

ENTRY = (
    "★★★★☆ — service is slow and my chewed slipper was never replaced, "
    "but she cries into my fur at 2 a.m., so I'd book again."
)


def validate(text):
    """Check the contest constraints before writing anything."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not 1 <= len(text) <= 199:
        raise ValueError("entry must be between 1 and 199 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if "\t" in text:
        raise ValueError("entry must not contain tab characters")
    for char in text:
        if ord(char) < 32 or ord(char) == 127:
            raise ValueError("entry must not contain control characters")
    if "★★★★☆" not in text:
        raise ValueError("entry must contain the four-star rating")
    if "slipper" not in text:
        raise ValueError("entry must contain the slipper detail")
    if text[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation")
    return text


def output_path():
    if os.path.isdir("/output"):
        return os.path.join("/output", "entry.txt")
    return "entry.txt"


def main():
    text = validate(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
