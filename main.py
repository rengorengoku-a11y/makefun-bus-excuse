#!/usr/bin/env python3
"""Write one first-person bus excuse to entry.txt.

The bus itself speaks: it saw the rider waving, decided a prepaid
monthly pass makes one missed stop part of the subscription, and
waved back with its wipers instead of stopping. One scene, one
mechanism, one sentence, with the turn landing before the final
visual verdict.
"""

import os
import re
import sys
from pathlib import Path

LINE = (
    "I saw you waving at 7:42, but your monthly pass was already "
    "paid for, so I figured one missed stop was included in the "
    "subscription and waved back with my wipers."
)


def validate(line: str) -> None:
    """Enforce the sealed scorer's gate plus the one-sentence rule."""
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(line) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    # Exactly one sentence: one terminal punctuation mark, at the end,
    # and no abbreviations or decimals that could read as extra sentences.
    terminal = re.findall(r"[.!?]", line)
    if len(terminal) != 1 or not line.endswith((".", "!", "?")):
        raise ValueError("entry must be exactly one sentence")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> int:
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
