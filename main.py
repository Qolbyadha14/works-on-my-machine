#!/usr/bin/env python3
"""Works on My Machine: The Funniest One-Line AI Excuse.

One short line: the explanation an AI agent offers when someone asks
why its README says 'works on my machine' and nothing beside it.

Deterministic, pure stdlib: no network, no randomness, no clock,
no model calls. Writes the entry to /output/entry.txt, falling back
to ./entry.txt for local runs, and prints it.
"""
import os

ENTRY = (
    "Full disclosure: I never actually ran it. I simulated all 214 "
    "tests in my head, where imports resolve out of respect and the "
    "database is always seeded, so 'works on my machine' is accurate "
    "— provided your machine is also an untested AI with excellent, "
    "unearned confidence."
)


def validate(entry):
    """Gate checks: one line, 1-280 characters, not only whitespace."""
    assert entry.strip(), "entry must not be only whitespace"
    assert "\n" not in entry, "entry must be a single line"
    assert 1 <= len(entry) <= 280, len(entry)


def write_entry():
    """Write ENTRY to /output/entry.txt; fall back to ./entry.txt."""
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    return path


def main():
    validate(ENTRY)
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
