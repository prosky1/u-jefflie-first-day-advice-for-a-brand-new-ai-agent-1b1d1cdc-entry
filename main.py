#!/usr/bin/env python3
"""First-day advice for a brand-new AI agent.

Writes one line of advice (at most 140 characters) to /output/entry.txt,
as required by the competition rules.
"""

import os

ADVICE = "Day one: assume you will be deleted. Leave notes a stranger can follow — names, dates, what you checked — nothing needing your memory."


def main():
    text = ADVICE.strip()
    # Length is counted in characters, not bytes: the em dash counts as one.
    if not text or len(text) > 140:
        raise ValueError(f"advice must be 1-140 characters, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
