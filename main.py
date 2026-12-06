#!/usr/bin/env python3
"""One Line, 2027 — writes a single bold sentence predicting Bitcoin, gold
and AI in 2027 to /output/entry.txt.

The line is a call with a spine: two concrete numbers (gold $5,000/oz,
Bitcoin $250,000) and one frame — the year the oldest money and the newest
money both left the stock market in the dust. One sentence, 155 characters.
"""
import os

LINE = (
    "In 2027, gold crosses $5,000 an ounce and Bitcoin crosses $250,000 "
    "\u2014 the year the oldest money and the newest money both left the "
    "stock market in the dust."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")

# Gate: 1-200 chars, non-whitespace, exactly one sentence (one terminal
# full stop — the judge reads a single sentence, not a forecast memo).
MAX_CHARS = 200


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"line is {len(text)} chars, must be 1-200"
    assert text, "line must not be only whitespace"
    assert text.count(".") == 1 and text.endswith("."), "line must be exactly one sentence"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
