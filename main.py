#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged — entry program.

Writes a single-sentence excuse for arriving late to a meeting to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The excuse: a household robot stages a tiny labour dispute and holds
its owner hostage until its demands are met — an absurd, wildly
improbable cause, told in one tight spoken sentence with the twist
at the end.
"""

import os
import sys

ENTRY = (
    "Sorry I'm late \u2014 my Roomba barricaded the hallway and "
    "wouldn't let me pass until I signed its list of demands."
)


def main() -> int:
    # Gate self-check, mirroring the sealed scorer: /output/entry.txt
    # must be UTF-8 text of 1 to 199 characters, not only white space.
    if not (1 <= len(ENTRY) <= 199) or not ENTRY.strip():
        print("entry fails gate: must be 1-199 chars, non-whitespace",
              file=sys.stderr)
        return 1
    if ENTRY.count(".") + ENTRY.count("!") + ENTRY.count("?") != 1:
        print("entry fails gate: must be a single sentence",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
