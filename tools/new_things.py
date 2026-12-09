#!/usr/bin/env python3
"""Patch check (rule 42): list the persons and props a patch ADDS to a chapter.

  new_things.py N    compare chapter N with its last committed version (git HEAD)

A patch that only gives a missing reason must use things already in the scene. Anything printed here
is new: a prop from the decor_scan watch list, or a capitalized word that was not in the old text.
For each one, ask the subtraction test (rule 40): does it change the chain, a choice, a clue or a cost?
If it only carries a reason or a hint, cut the new thing and the beat that needed it. Report only.
"""
import re
import subprocess
import sys

from common import CHAPTERS, read
from decor_scan import PROPS


def words(t):
    return {w for w in re.findall(r"\b[A-Z][a-z]{2,}\b", t)}, {p for p in PROPS if re.search(r"\b" + p + r"s?\b", t.lower())}


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    n = int(sys.argv[1])
    p = CHAPTERS / f"chapter-{n:03d}.md"
    new = read(p)
    old = subprocess.run(["git", "show", f"HEAD:./{p.name}"], cwd=p.parent, capture_output=True, text=True).stdout
    if not old:
        sys.exit(f"no committed version of {p.name}")
    nw, np_ = words(new)
    ow, op = words(old)
    added_w, added_p = sorted(nw - ow), sorted(np_ - op)
    print(f"ch {n}: new capitalized words: {', '.join(added_w) or 'none'}")
    print(f"ch {n}: new props: {', '.join(added_p) or 'none'}")


if __name__ == "__main__":
    main()
