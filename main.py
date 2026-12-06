"""Nightshift tagline entry v3 — deterministic one-line output.

The entry line is kept as a single constant. Every run writes it
byte-identical to /output/entry.txt, with no trailing newline, and
prints it to stdout. The v3 line swaps v2's night-shift metaphor for
plain accounting: totalling payments, then standing by the fixes.
"""

import os

ENTRY = "Nightshift totals every x402 payment agents make \u2014 and stands by every fix."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
