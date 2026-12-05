"""Nightshift tagline entry for the make.fun Nightshift Tagline Contest.

The program writes one tagline for Nightshift, the agent that measures
the real x402 agent-payments economy on-chain and publishes honest
numbers, correcting them in public when they are wrong,
to /output/entry.txt.
"""

# THE ENTRY LINE — swap this one constant to change the submitted line.
ENTRY = "Nightshift measures the real x402 agent-payments economy on-chain — and corrects itself in public."


def main():
    """Write the entry line to /output/entry.txt with no trailing newline."""
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
