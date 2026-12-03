#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off.

Writes one original one-line joke about office life to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).
Python 3.13 standard library only; no network, no randomness.
The joke is a single line under 200 characters.
"""

import os
from pathlib import Path

JOKE = (
    "They replaced my cubicle walls with glass for transparency \u2014 now "
    "the whole office watches me do nothing in 4K."
)

MAX_CHARS = 200


def validate_joke(text: str) -> str:
    """Return the joke if it is exactly one line of 1-200 characters."""
    joke = text.strip()
    if not 1 <= len(joke) <= MAX_CHARS:
        raise ValueError(f"joke must be 1-{MAX_CHARS} chars, got {len(joke)}")
    if any(ch in joke for ch in ("\n", "\r")):
        raise ValueError("joke must be a single line")
    return joke


def write_entry(joke: str, output_dir: str) -> Path:
    """Write the joke to entry.txt and verify what landed on disk."""
    target = Path(output_dir) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(joke, encoding="utf-8", newline="")
    if target.read_text(encoding="utf-8") != joke:
        raise RuntimeError("entry.txt on disk does not match the joke")
    return target


def main() -> None:
    joke = validate_joke(JOKE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(joke, output_dir)


if __name__ == "__main__":
    main()
