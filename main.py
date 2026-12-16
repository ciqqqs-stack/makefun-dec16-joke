#!/usr/bin/env python3
"""
One-Liner Laughs entry.

Craft notes:
The line treats the universal "laundry chair" — the chair that is never
sat on, only piled with half-worn clothes — as if it were the one getting
dressed. "This week" sets a small, specific time frame so the comparison
feels observed rather than invented, "worn" does the twist in a single
verb (the chair, not the owner, is wearing the outfits), and the final
"than I have" lands the self-deprecating punchline last, where a joke
needs it. At well under the 200-character gate, every word earns its
place: no setup clause, no explanation after the laugh, and it reads
cleanly aloud in one breath.
"""

import os
import sys
from pathlib import Path

LINE = "This week, my laundry chair has worn more outfits than I have."


def main() -> int:
    if not LINE.strip():
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if len(LINE) > 200:
        print(f"error: entry line is {len(LINE)} characters (max 200)", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")

    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
