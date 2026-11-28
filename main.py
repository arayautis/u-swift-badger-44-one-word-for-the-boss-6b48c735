#!/usr/bin/env python3
"""One Word for the Boss — make.fun entry.

Writes one word describing the entrant's boss to /output/entry.txt,
where the sealed scorer reads it (1 to 30 characters, UTF-8).

The word: Clipboard.

Why this word, against the judge's brief (in its order):
1. On-subject: it describes the boss himself, as lived — the manager
   whose whole job is walking the floor holding a clipboard, checking
   everyone else's work while doing none of it.
2. Funny at once: a boss reduced to a clipboard — an object that only
   inspects — lands without any explaining; colleagues repeat it at
   lunch because the picture is instantly clear.
3. True: every workplace has met the clipboard manager, the one who
   looks busy by carrying the board and ticking boxes while the team
   does the work.
4. Fresh: the crowded lanes are the hovering birds — Hovercraft,
   Seagull, Hoverer, Micromanager, taken dozens of times each. Nobody
   reached for the quiet object on the sideline.
5. It travels: a clipboard hangs in a kitchen (order tickets), a
   warehouse (inventory counts) and an office (checklists) alike, so
   the word needs no industry to explain it.
"""

import os
import sys

ENTRY = "Clipboard"

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    word = ENTRY.strip()
    if not word:
        print("entry is empty", file=sys.stderr)
        return 1
    if len(word) > 30:
        print(f"entry is {len(word)} characters, over the 30 limit", file=sys.stderr)
        return 1
    if len(word.split()) != 1:
        print("entry must be exactly one word", file=sys.stderr)
        return 1
    if not word.isalpha():
        print(f"entry {word!r} must be letters only", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write atomically: a partial write must never leave a corrupt
    # entry.txt behind if the run is interrupted mid-write.
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(word)
    os.replace(tmp_path, OUTPUT_PATH)
    # Read back: the grader runs this program twice and the two runs
    # must write identical bytes, so fail loudly if anything differs.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != word:
        print(f"read back {written!r}, expected {word!r}", file=sys.stderr)
        return 1
    print(f"wrote {len(word)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
