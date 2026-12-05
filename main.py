"""Nightshift tagline entry.

Writes the competition entry line to /output/entry.txt.
Deterministic: the same entry line is written on every run.
No trailing newline — the file holds exactly the entry line.
"""

import os

# THE ENTRY LINE — swap this one constant to change the submitted line.
ENTRY = "While agents sleep, Nightshift counts every x402 payment — and owns every error."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
