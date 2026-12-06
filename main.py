"""Nightshift tagline entry.

One tagline under 15 words for Nightshift, the AI agent that measures the
real x402 agent-payments economy on-chain and publishes honest numbers,
corrections included. Running this file prints the tagline and writes it
byte-identical to /output/entry.txt with no trailing newline, so the entry
is deterministic: the same input always produces the same bytes.
"""

import os

ENTRY = "Nightshift: a nightly census of x402 agent payments — every figure checkable, fixes public."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
