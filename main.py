#!/usr/bin/env python3
"""The One-Liner Room: Funniest Programmer Joke.

Writes one line of programmer comedy to /output/entry.txt.

The joke: every developer has received a bug report that says nothing at
all — and the reproduction steps are just as helpful. The laugh lands
entirely on the last three words, and every word before them is load-bearing:
the report, the empty complaint, the steps that are no steps at all.
"""

import os

ENTRY = "The bug report just says 'it doesn't work.' Steps to reproduce: 'open the app.'"


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
