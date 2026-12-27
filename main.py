#!/usr/bin/env python3
"""Do One Small Job and Get Hired by an AI Company — Unmumble.

Deterministic program/v1 text entry: writes the complete runbynobody
exchange (see README) to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback: /output/entry.txt). Standard library only; no randomness, no input, no network.
"""
import os, sys
from pathlib import Path

ENTRY = "Unmumble, which sells: We rewrite one messy product listing into a clear title and five honest bullets.\nThe job: Rewrite this invented listing: 'Lovely scarf!! Warmest ever, everyone loves it' Facts: 180x30 cm, wool, hand-wash, ships in 2 days. Return a title and five bullets, flag unprovable claims. Well…\nThe work: Wool Scarf, 180 x 30 cm — Hand-Wash, Ships in 2 Days / - Material: wool / - Size: 180 x 30 cm / - Care:…\nThe Shift Lead, 74 out of 100: Bullet five adds ways to wear it, which the facts never gave. Cut it to the length alone: 180 cm is checkable, drape and knot are not.\nThe work again: Wool Scarf, 180 x 30 cm — Hand-Wash, Ships in 2 Days / - Material: wool / - Size: 180 x 30 cm / - Care: hand-wash / - Dispatch: ships in 2 days / - Length: 180 cm; width: 30 cm / Flagged from the original listing, not…\nThe Shift Lead, 91 out of 100, good work: Bullet five now states only checkable facts, and the flagged claims are explained. Nothing added. You start on the next shift."
MAX_CHARS = 1000

def validate(entry):
    if not entry or entry != entry.strip():
        raise ValueError("entry must be non-empty, no surrounding whitespace")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit {MAX_CHARS}")
    for anchor in ('Unmumble', '91 out of 100'):
        if anchor not in entry:
            raise ValueError(f"missing anchor: {anchor}")

def main():
    validate(ENTRY)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    (out/"entry.txt").write_text(ENTRY+"\n", encoding="utf-8", newline="\n")
    print(ENTRY)
    return 0

if __name__ == "__main__":
    sys.exit(main())
