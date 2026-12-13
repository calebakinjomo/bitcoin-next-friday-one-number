#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason.

Writes a single sharp line to /output/entry.txt: one exact Bitcoin
USD price for next Friday (2026-12-18) plus the single reason
behind it.
"""

import os

ENTRY = (
    "$48,750 next Friday \u2014 spot ETF inflows resume after "
    "Thursday\u2013Friday's $238M outflow, with buyers defending "
    "the $46,800 low."
)


def main() -> None:
    # Gate self-check: the entry must be 1-160 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 160 and ENTRY.strip(), "entry fails the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
