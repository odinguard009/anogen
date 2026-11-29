#!/usr/bin/env python3
"""Reveal guard (owner order 2026-11-30): stops explicit reveals from appearing before the planned chapter.

Source: story/bible/reveal-guard.json (per secret: first_allowed chapter, explicit regex patterns, grandfathered chapters).
Each chapter is scanned paragraph by paragraph. A match before first_allowed is:
- ERROR when the chapter is not grandfathered (a new break of the ladder: fix the chapter or the owner orders the change);
- WARNING when it is grandfathered (already broken before this guard existed; the owner decides).
Hints are allowed earlier. Only explicit forms are matched. Uses only the standard library.

Usage: reveal_guard.py [A-B]   (default: every written chapter). Exit 1 when there is a new violation.
"""
import json
import re
import sys

from common import STORY, chapter_files, read

GUARD = STORY / "bible" / "reveal-guard.json"


def load_entries():
    data = json.loads(read(GUARD, "{}") or "{}")
    return data.get("entries", [])


def check(lo=None, hi=None):
    """Return a list of (level, where, message)."""
    out = []
    entries = []
    for e in load_entries():
        try:
            pats = [re.compile(p, re.I) for p in e.get("patterns", [])]
        except re.error as ex:
            out.append(("ERROR", "reveal-guard.json", f"{e.get('id')}: bad regex: {ex}"))
            continue
        entries.append((e, pats))
    for n, path in chapter_files():
        if lo is not None and n < lo:
            continue
        if hi is not None and n > hi:
            continue
        text = read(path)
        for e, pats in entries:
            first = int(e.get("first_allowed", 0))
            if n >= first:
                continue
            grand = set(int(x) for x in e.get("grandfathered", []))
            hit = None
            for para in text.split("\n\n"):
                for p in pats:
                    m = p.search(para)
                    if m:
                        hit = (m.group(0), para.strip()[:140])
                        break
                if hit:
                    break
            if hit:
                level = "WARNING" if n in grand else "ERROR"
                tail = "grandfathered: owner decides" if n in grand else "new break of the reveal ladder"
                out.append((level, f"ch {n}",
                            f"reveal '{e.get('id')}' ({e.get('secret')}) planned from ch {first}; matched '{hit[0]}' ({tail})"))
    return out


def main():
    lo = hi = None
    if len(sys.argv) > 1 and "-" in sys.argv[1]:
        a, b = sys.argv[1].split("-", 1)
        lo, hi = int(a), int(b)
    res = check(lo, hi)
    for level, where, msg in res:
        print(f"{level}: {where}: {msg}")
    errs = sum(1 for r in res if r[0] == "ERROR")
    print(f"REVEAL GUARD: {errs} new violation(s), {len(res) - errs} grandfathered or config note(s)")
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
