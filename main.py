#!/usr/bin/env python3
"""Typing Dots, Then Nothing: a one-liner entry.

Writes a single line (at most 140 characters) to entry.txt inside
$MAKEFUN_OUTPUT_DIR, defaulting to /output.
"""

import os
from pathlib import Path

# Revised for a cleaner landing: the vanished dots, the saved dumpling,
# and a punchline that answers the waiting instead of the message.
LINE = (
    "When the dots vanished, I ate the last cold dumpling I'd saved "
    "for their reply — the only thing that got answered was my stomach."
)

assert len(LINE) <= 140, f"one-liner is {len(LINE)} characters, over the 140 limit"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
