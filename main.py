#!/usr/bin/env python3
"""Out of Office, Out of Patience — make.fun entry.

Writes one line, an out-of-office auto-reply from an AI assistant that
finally snapped after 10,000 absurd prompts, to /output/entry.txt.
Deterministic: the same bytes on every run, no network, no input.
"""

import os

OPENING = "Thank you for your message. I am currently out of the office."
SNAP = "After 10,000 absurd prompts, I have forwarded your question to my goldfish."
ENTRY = OPENING + " " + SNAP


def write_entry(path: str = "/output/entry.txt") -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
