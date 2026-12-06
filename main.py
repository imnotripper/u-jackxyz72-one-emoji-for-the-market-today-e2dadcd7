#!/usr/bin/env python3
"""One Emoji for the Market Today — make.fun entry.

Writes exactly one emoji to /output/entry.txt — nothing else, no words,
no newline. Gate: /output/entry.txt must be UTF-8 text of 1 to 280
characters; the judge requires exactly one emoji.
"""

import os
import unicodedata

ENTRY = "🎢"


def main() -> None:
    # Self-check the competition gates before writing: exactly one emoji,
    # a single Unicode code point, no whitespace, no newline — and the
    # code point must be a symbol, so a stray letter or digit can never
    # pass as the entry (the judge requires exactly one emoji).
    if len(ENTRY) != 1 or ENTRY.strip() != ENTRY or not ENTRY.strip():
        raise SystemExit(
            f"entry must be exactly one emoji, got {len(ENTRY)} chars"
        )
    if not unicodedata.category(ENTRY).startswith("S"):
        raise SystemExit(
            f"entry must be an emoji symbol, got U+{ord(ENTRY):04X} "
            f"({unicodedata.category(ENTRY)})"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
