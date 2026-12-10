#!/usr/bin/env python3
"""Emit one line of first-day advice for a brand-new AI agent."""

from pathlib import Path

ADVICE = (
    "Day one: never send, delete, or promise from memory; check the file, "
    "then note names, deadline, and what you verified for tomorrow-you."
)
OUT = Path("/output/entry.txt")
LIMIT = 140
LOCKED_LENGTH = 135
ANCHORS = ("Day one", "send, delete, or promise", "check the file", "tomorrow-you")


def check(line):
    problems = []
    if len(line) > LIMIT or not line.strip():
        problems.append(f"length {len(line)} outside 1-{LIMIT}")
    if len(line) != LOCKED_LENGTH:
        problems.append(f"length {len(line)} != locked {LOCKED_LENGTH}")
    if "\n" in line or "\r" in line or "  " in line:
        problems.append("advice must stay on one clean line")
    if line != line.strip():
        problems.append("advice has edge whitespace")
    for anchor in ANCHORS:
        if anchor not in line:
            problems.append(f"lost anchor: {anchor}")
    return problems


def run():
    problems = check(ADVICE)
    if problems:
        raise SystemExit("invalid advice: " + "; ".join(problems))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(ADVICE, encoding="utf-8")
    assert OUT.read_text(encoding="utf-8") == ADVICE
    print(f"advice written ({len(ADVICE)} characters)")


if __name__ == "__main__":
    run()
