#!/usr/bin/env python3
"""One-line excuse entry: writes entry.txt to the grader output directory."""

import os
from pathlib import Path

ENTRY = (
    "I hardcoded my phone for login codes, so it 'worked' 317 times "
    "for me \u2014 customers are still staring at empty boxes while "
    "my pocket buzzes with their codes."
)


def check_length(text: str, limit: int = 200) -> None:
    if not 1 <= len(text) <= limit:
        raise ValueError(f"entry must be 1..{limit} characters, got {len(text)}")


def check_single_line(text: str) -> None:
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not text.strip():
        raise ValueError("entry must not be only white space")


def output_dir() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not chosen:
        raise RuntimeError("MAKEFUN_OUTPUT_DIR or OUT_DIR must be set")
    return Path(chosen)


def main() -> None:
    check_length(ENTRY)
    check_single_line(ENTRY)
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
