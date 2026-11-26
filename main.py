"""Deadpan forecast for a city that does not exist.

Entry for the make.fun bounty
u-coral-ibis-18-deadpan-forecasts-for-cities-that-do-151d4d8c.

The forecast: New Bumbershoot gets 40 mph winds of loose
paperwork and a 90% chance the listener's umbrella files for
divorce. It reads like a straight-faced TV meteorologist's
line — a place name, two concrete numbers, a vivid image —
and the joke lands on the last words, deadpan. The city is
invented, the weather is absurd, and the broadcast tone stays
perfectly calm about both.

The program writes the single forecast line to /output/entry.txt.
"""

import os

ENTRY = (
    "In New Bumbershoot, expect 40 mph winds of loose paperwork "
    "and a 90% chance your umbrella files for divorce."
)


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be 1-160 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
