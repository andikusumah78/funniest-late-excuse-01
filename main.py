#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence excuse for arriving late to a meeting to
/output/entry.txt. Pure Python 3.13 standard library, no network, no
randomness: every run writes byte-identical output.

The line (161 characters, inside the 1-199 gate):
    I got stuck in the lift with a mime who refused to open the doors
    until I correctly guessed the invisible box he was trapped in —
    and I guessed wrong four times.
"""

import os
from pathlib import Path

LINE = (
    "I got stuck in the lift with a mime who refused to open the doors "
    "until I correctly guessed the invisible box he was trapped in "
    "\u2014 and I guessed wrong four times."
)


def validate(text: str) -> str:
    """Enforce the gate: UTF-8 text of 1 to 199 characters, not only
    white space, on a single line. Returns the text unchanged."""
    assert 1 <= len(text) <= 199, f"line is {len(text)} chars, gate is 1-199"
    assert text.strip(), "line must not be only white space"
    assert "\n" not in text, "entry must be a single sentence on one line"
    return text


def main() -> None:
    text = validate(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(text.encode("utf-8"))


if __name__ == "__main__":
    main()
