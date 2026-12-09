#!/usr/bin/env python3
"""Decoration scan: find people, names and objects that appear once and do nothing (owner order 2026-12-09).

  decor_scan.py N        scan chapter N (or N-M); prints candidates, exit 0 (a report, not a verdict)

Rule 40 (engine/writing-standard.md section I): a person, creature or object belongs in a scene only if
removing it changes the chain, a choice, a clue, a cost or a relationship beat. This tool lists the
CANDIDATES for the subtraction test: props from the watch list that appear exactly once in the chapter. Something that appears once usually
neither acted nor mattered. The writer reads each candidate and either cuts it or makes it matter.
It cannot prove a detail is needed; it only points where to look.
"""
import re
import sys

from common import CHAPTERS, DRAFTS, read

PROPS = ("orb", "lamp", "lantern", "bell", "key", "lock", "seal", "wire", "ring", "mirror", "clock", "badge", "ribbon",
         "locket", "scarf", "umbrella", "watch", "compass", "map", "letter", "note", "card", "coin", "button", "bucket",
         "barrel", "crate", "rope", "chain", "hook", "statue", "painting", "portrait", "flag", "banner", "candle",
         "stove", "kettle", "radio", "telephone", "bellwire", "gauge", "charm", "hat", "glove", "cloak", "coat")


def text_of(n):
    d = DRAFTS / f"ch-{n:03d}.md"
    c = CHAPTERS / f"chapter-{n:03d}.md"
    p = c if c.exists() else d
    return read(p) if p.exists() else ""


def scan(n):
    t = text_of(n)
    body = "\n".join(l for l in t.splitlines() if not l.startswith("#"))
    out = []
    low = body.lower()
    for p in PROPS:
        c = len(re.findall(r"\b" + p + r"s?\b", low))
        if c == 1:
            m = re.search(r"[^.!?\n]*\b" + p + r"s?\b[^.!?\n]*", body, re.I)
            out.append(f"  prop once: {p}: {m.group(0).strip()[:110] if m else ''}")
    return out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    a, _, b = args[0].partition("-")
    lo, hi = int(a), int(b or a)
    total = 0
    for n in range(lo, hi + 1):
        r = scan(n)
        total += len(r)
        if r:
            print(f"ch {n}:")
            print("\n".join(r))
    print(f"decor scan: {total} candidate(s) in chapters {lo}-{hi}")


if __name__ == "__main__":
    main()
