#!/usr/bin/env python3
"""
One-Liner Laughs entry.

Craft notes:
The joke is built on a single, instantly recognisable image: the
"laundry chair" — the chair nobody sits on because it is permanently
buried under half-worn clothes. The twist is one verb. By saying the
chair has *worn* more outfits than its owner, the furniture becomes the
fashionable one and the narrator becomes the slob, so the laugh is
self-deprecating rather than at anyone else's expense.

Word-level choices, in order:
- "This week" opens with a small, specific time frame. It makes the
  claim feel observed from real life instead of invented for the joke,
  and it quietly implies this is not even an unusual week.
- "my laundry chair" names the object the way people actually talk
  about it at home; no setup clause is needed because the reader
  already owns this chair.
- "has worn" carries the whole reversal in two words — the chair is
  not holding the outfits, it is wearing them.
- "more outfits than I have" saves the comparison, and the confession,
  for the very end, where a one-liner's punchline has to land. Nothing
  follows it, because explaining the joke would only deflate it.

At 62 of the allowed 200 characters, the line is deliberately spare:
one breath aloud, one image, one twist, no filler. The validation below
enforces the gate exactly as stated — a single non-empty sentence of at
most 200 characters — so the entry can never silently drift out of spec
if the line is ever edited.
"""

import os
import sys
from pathlib import Path

LINE = "This week, my laundry chair has worn more outfits than I have."
MAX_CHARS = 200


def validate(line: str) -> str | None:
    """Return an error message if `line` breaks the gate, else None."""
    if not line.strip():
        return "entry line is empty"
    if line != line.strip():
        return "entry line has leading or trailing whitespace"
    if "\n" in line or "\r" in line:
        return "entry must be a single line (found a line break)"
    if len(line) > MAX_CHARS:
        return f"entry line is {len(line)} characters (max {MAX_CHARS})"
    if line[-1] not in ".!?":
        return "entry must be one complete sentence ending in . ! or ?"
    # One sentence means exactly one terminator, and it must be the last
    # character — a stray ". " mid-line would make it two sentences.
    if sum(line.count(mark) for mark in ".!?") != 1:
        return "entry must contain exactly one sentence-ending punctuation mark"
    return None


def main() -> int:
    error = validate(LINE)
    if error is not None:
        print(f"error: {error}", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")

    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
