#!/usr/bin/env python3
"""Write the final-boss name entry."""

import os
from pathlib import Path

ENTRY = "Vaelgor, World-Eater"


def output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT")
    if configured:
        return Path(configured)
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("./output/entry.txt")


def validate(text: str) -> None:
    if not 1 <= len(text) <= 60:
        raise ValueError("entry must be 1-60 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if not 1 <= len(text.split()) <= 3:
        raise ValueError("entry must be 1-3 words")


def main() -> None:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = ENTRY.encode("utf-8")
    path.write_bytes(payload)
    if path.read_bytes() != payload:
        raise ValueError("read-back does not match entry")


if __name__ == "__main__":
    main()
