#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late — make.fun entry.

Writes one original excuse line (86 characters, gate 1-120) to
/output/entry.txt. The joke: the cat hid the car keys in the litter
box, then sat on the couch and denied everything — the delay and the
denial are both the cat's fault, which is exactly how it would go.
"""

import os

EXCUSE = (
    "My cat hid my car keys in the litter box, then sat on the "
    "couch and denied everything."
)

# Scorer gate: UTF-8 text of 1 to 120 characters, one line, not only
# white space. Fail loudly here rather than score Valid=0.
assert 1 <= len(EXCUSE) <= 120, f"excuse is {len(EXCUSE)} characters"
assert "\n" not in EXCUSE, "entry must be a single line"
assert EXCUSE.strip(), "entry must not be only white space"
assert "http" not in EXCUSE.lower(), "no links allowed"
assert EXCUSE.endswith("."), "excuse should land as a complete sentence"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)
    print(EXCUSE)


if __name__ == "__main__":
    main()
