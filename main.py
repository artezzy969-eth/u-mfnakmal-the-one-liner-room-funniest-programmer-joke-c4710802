#!/usr/bin/env python3
"""Write the one-line programmer joke entry to entry.txt.

Reads no input and makes no network calls. The joke is embedded below
and written verbatim as a single line.
"""

import os
from pathlib import Path

JOKE = "I merged my branch at 4:59 on a Friday and spent the weekend refreshing the dashboard like it owed me money."

DEFAULT_OUTPUT_DIR = "/output"


def resolve_output_dir() -> Path:
    """Output directory from the environment, falling back to /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR))


def validate_joke(joke: str) -> str:
    """Check the joke is one non-blank line of 1-140 chars; return it unchanged."""
    if "\n" in joke or "\r" in joke:
        raise ValueError("joke must be a single line")
    if not joke.strip():
        raise ValueError("joke must not be blank")
    if not 1 <= len(joke) <= 140:
        raise ValueError(f"joke is {len(joke)} chars, must be 1-140")
    return joke


def main() -> None:
    joke = validate_joke(JOKE)

    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(joke + "\n", encoding="utf-8")
    print(f"Wrote {len(joke)}-char joke to {out_path}")


if __name__ == "__main__":
    main()
