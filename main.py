#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun bounty entry.

Writes one original horoscope line (at most 20 words) for a crypto
wallet's week ahead to /output/entry.txt.

Deterministic: no network, no clock, no randomness. The output is
byte-identical on every run.
"""

import os

HOROSCOPE = (
    "Next week, Mercury enters your gas fees: you'll pay $40 to move $3, "
    "then check the chart at 3am anyway."
)


def main() -> None:
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 140
    # characters, not only white space, and one line of at most 20 words.
    if not 1 <= len(HOROSCOPE) <= 140:
        raise SystemExit(f"horoscope fails the gate: {len(HOROSCOPE)} characters")
    if HOROSCOPE.strip() == "":
        raise SystemExit("horoscope fails the gate: only white space")
    if "\n" in HOROSCOPE:
        raise SystemExit("horoscope fails the gate: more than one line")
    if len(HOROSCOPE.split()) > 20:
        raise SystemExit(
            f"horoscope fails the gate: {len(HOROSCOPE.split())} words"
        )

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(HOROSCOPE)
    # The grader reads outputs as another user: leave the file readable.
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
