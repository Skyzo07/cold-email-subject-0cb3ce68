#!/usr/bin/env python3
"""Write the cold-email subject-line formula entry to /output/entry.txt."""

import os

ENTRY = (
    "Formula: quick idea for [company asset] — [peer] saw [metric] in [timeframe]\n"
    "Example: quick idea for Bright Dental's booking page — "
    "SmileCo saw 31 extra bookings in 30 days"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
