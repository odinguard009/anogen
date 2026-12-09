#!/usr/bin/env python3
"""Decoration scan: find people, names and objects that appear once and do nothing (owner order 2026-12-09).

  decor_scan.py N        scan chapter N (or N-M); prints candidates, exit 0 (a report, not a verdict)

Rule 40 (engine/writing-standard.md section I): a person, creature or object belongs in a scene only if
removing it changes the chain, a choice, a clue, a cost or a relationship beat. This tool lists the
CANDIDATES for the subtraction test: named people and capitalized terms that appear exactly once in the
chapter, and props from the watch list that appear exactly once. Something that appears once usually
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
SKIP = {"Chapter", "I", "The"}


_G = []


def glossary_names():
    """Person and place names from the novel glossary (lines like '- Name' or '- Name — note')."""
    if not _G:
        from common import BIBLE
        for line in read(BIBLE / "glossary.md").splitlines()[:900]:
            m = re.match(r"^- ([A-Z][a-z]+(?: [A-Z][a-z]+)?)(?: —.*)?$", line)
            if m and m.group(1) not in SKIP:
                _G.append(m.group(1))
    return _G


def text_of(n):
    d = DRAFTS / f"ch-{n:03d}.md"
    c = CHAPTERS / f"chapter-{n:03d}.md"
    p = d if d.exists() else c
    return read(p) if p.exists() else ""


def scan(n):
    t = text_of(n)
    body = "\n".join(l for l in t.splitlines() if not l.startswith("#"))
    out = []
    seen = set()
    for w in glossary_names():
        first = w.split()[0]
        c = len(re.findall(r"\b" + re.escape(first) + r"\b", body))
        if c == 1 and first not in seen:
            seen.add(first)
            out.append(f"  name once: {w}")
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
