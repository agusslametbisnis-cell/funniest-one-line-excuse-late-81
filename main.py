#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late — make.fun entry.

Writes a single line (max 120 characters) — the funniest excuse for
being late — to /output/entry.txt, as the competition requires.

The line is a fixed, hand-written joke (no randomness, no network):
a cat that hides the car keys in the litter box, then brazenly
denies everything from the couch.
"""

import os

EXCUSE = (
    "My cat hid my car keys in the litter box, "
    "then sat on the couch and denied everything."
)


def main() -> None:
    text = EXCUSE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 120, f"entry must be 1-120 chars, got {len(text)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
