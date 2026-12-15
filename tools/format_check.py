#!/usr/bin/env python3
"""Format check (owner order 2026-12-15, after merged scene breaks and cut sentences were found in arc 1).
Usage: format_check.py A-B [--enforce] [--novel SLUG]
ERROR for: a scene break `* * *` that shares its line with text; a word in lower case right after a full stop
(a cut or merged sentence); a heading with no blank line after it. Exit 1 on ERROR when --enforce."""
import re
import sys

from common import CHAPTERS

CUT = re.compile(r"[a-z][.!?] [a-z]{2,}")


def check(n):
    f = CHAPTERS / f"chapter-{n:03d}.md"
    if not f.exists():
        return []
    out = []
    lines = f.read_text(encoding="utf-8").split("\n")
    for i, l in enumerate(lines, 1):
        if l.startswith("* * *") and l.strip() != "* * *":
            out.append(f"ch {n} line {i}: scene break shares a line with text: {l[:50]}")
        m = CUT.search(l)
        if m and not l.startswith(">") and not re.search(r"\b(e\.g|i\.e|etc|a\.m|p\.m)\.", l):
            out.append(f"ch {n} line {i}: lower-case word after a full stop (cut or merged sentence): ...{l[max(0, m.start() - 20):m.end() + 15]}")
    if len(lines) > 1 and lines[1].strip():
        out.append(f"ch {n}: no blank line after the heading")
    return out


def main():
    a, _, b = sys.argv[1].partition("-")
    lo, hi = int(a), int(b or a)
    enforce = "--enforce" in sys.argv
    bad = 0
    for n in range(lo, hi + 1):
        for line in check(n):
            print(("ERROR: " if enforce else "WARN: ") + line)
            bad += enforce
    if not bad:
        print(f"format: ok chapters {lo}-{hi}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
