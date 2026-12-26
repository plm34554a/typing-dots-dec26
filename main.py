#!/usr/bin/env python3
"""Typing Dots, Then Nothing: a one-liner entry.

Writes a single line (at most 140 characters) to entry.txt inside
$MAKEFUN_OUTPUT_DIR, defaulting to /output.
"""

import os
from pathlib import Path

# Revised after testing variants for length and rhythm: "danced, then
# vanished" gives the dots a beat of hope, the chipped plate makes the
# saved dumpling a specific, personal image, and the short final clause
# lands the punchline harder than the earlier 129-character draft.
LINE = (
    "Three dots danced, then vanished. I ate the last cold dumpling "
    "on the chipped plate I'd saved for their reply; only my stomach answered."
)

assert len(LINE) <= 140, f"one-liner is {len(LINE)} characters, over the 140 limit"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
