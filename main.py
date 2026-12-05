#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam entry.

Writes one four-line game pitch to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set, for local checks).

The pitch is fixed text: the program is fully deterministic, uses only the
standard library, reads no input files, touches no network, and writes the
same bytes on every run, so the two grading runs agree byte for byte.
"""

import os
import sys

# The pitch: exactly four lines.
#   1. Name        -- the game's name.
#   2. Hook        -- one sentence on why it is fun.
#   3. Core loop   -- what the player does in the first 30 seconds.
#   4. Why replay  -- what changes between runs and pulls the player back.
LINES = [
    "The Walking Lighthouse",
    "You are the keeper of a lighthouse with legs, wading a drowning coastline to guide one last ship home each night.",
    "In the first 30 seconds you plant your feet, swing your beam across black water, and catch a ship's answering lantern before the rocks find it first.",
    "Every night the coast, the storms, and the ships are dealt fresh, and each ship you save leaves a letter that unlocks a new leg, lamp, or stretch of shore to protect.",
]

MAX_CHARS = 800
MAX_WORDS = 120


def build_pitch() -> str:
    """Join the four lines into the entry text (one trailing newline)."""
    return "\n".join(LINES) + "\n"


def validate(text: str) -> None:
    """Enforce the competition's gate before writing anything."""
    if len(LINES) != 4:
        raise ValueError(f"pitch must be exactly 4 lines, got {len(LINES)}")
    if not text.strip():
        raise ValueError("pitch must not be only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"pitch is {len(text)} characters, over the 800 limit")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"pitch is {len(words)} words, over the 120 limit")
    # The hook (line 2) must be a single sentence: one terminator, at the end.
    hook = LINES[1]
    if hook.count(".") != 1 or not hook.endswith("."):
        raise ValueError("hook line must be exactly one sentence")


def main() -> int:
    text = build_pitch()
    validate(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(f"wrote {out_path}: {len(text)} characters, {len(text.split())} words, "
          f"{len(LINES)} lines")
    return 0


if __name__ == "__main__":
    sys.exit(main())
