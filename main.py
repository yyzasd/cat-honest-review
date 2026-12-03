#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes the cat's honest review of its human to /output/entry.txt.
Pure standard library, Python 3.13. The line is a star-rated review:
praise for the warm laptop, a deduction for the closed doors, and the
twist that the cat pays its rent in shed hair yet is treated like a guest.
"""

import os

# One sentence, 119 characters: the review voice, two concrete feline
# details (warm laptop, closed doors), and the rent-in-hair twist.
ENTRY = (
    "Five stars for the warm laptop, one star for the closed doors "
    "\u2014 I pay rent in hair and he still treats me like a guest."
)

MIN_CHARS = 1
MAX_CHARS = 120


def validate(text: str) -> str:
    """Gate-check the entry the way the scorer does: 1-120 chars, non-blank."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def main() -> None:
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # Gate requires the artifact readable at 0644.
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
