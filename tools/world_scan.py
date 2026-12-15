#!/usr/bin/env python3
"""World scan (World Architect, owner order 2026-12-15). 0 tokens.

Scans chapters for proper names and bracket labels that are NOT in the world ledger and lists them ("not recorded").
Usage: world_scan.py [A-B] [--apply]
  --apply   marks ledger facts KANON (source = first chapter) when at least two of the fact's terms (and at least half)
            appear in one chapter. It is a heuristic: the 10-chapter World Architect pass confirms it.
Exit 0 always (a list is a work order, not an error). Standard library only."""
import re
import sys

from common import chapter_files, body_text, read
import world_ledger as W


def chapter_terms(text):
    """Terms that occur NOT only at the start of a sentence (so ordinary capitalised words do not count)."""
    found = {}
    for m in re.finditer(r"\[[A-Z][A-Za-z' ]{1,24}\]|\b[A-Z][a-z]{2,}(?:[ '][A-Z][a-z]{2,})*", text):
        t = m.group(0).strip()
        if t.split(" ")[0] in W._STOP:
            continue
        pre = text[max(0, m.start() - 2):m.start()]
        initial = (m.start() == 0 or pre.endswith((". ", "! ", "? ", "\n", "\" ", "* ")) or pre[-1:] in ("\n", "“", "\""))
        rec = found.setdefault(t, [0, 0])
        rec[0 if initial else 1] += 1
    return {t for t, (a, b) in found.items() if b >= 1 or t.startswith("[")}


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    apply = "--apply" in sys.argv
    lo, hi = 0, 10 ** 9
    if args and re.match(r"^\d+-\d+$", args[0]):
        lo, hi = (int(x) for x in args[0].split("-"))
    d = W.load()
    known = set()
    for f in d["facts"]:
        known.update(f.get("terms", []))
        known.update(re.findall(r"[A-Z][a-z]{2,}", f.get("text", "")))
    for c in d.get("chars", []):
        known.add(c.get("name", ""))
        known.update(c.get("name", "").split())
    unrec = {}
    changed = 0
    for n, p in chapter_files():
        if not lo <= n <= hi:
            continue
        txt = body_text(read(p))
        terms = chapter_terms(txt)
        for t in sorted(terms):
            if t not in known and not any(t in k or k in t for k in known if len(k) > 3):
                unrec.setdefault(t, n)
        if apply:
            for f in d["facts"]:
                if f.get("status") == "KANON":
                    continue
                ft = [x for x in f.get("terms", []) if len(x) > 3]
                hit = [x for x in ft if x in terms or x in txt]
                if len(hit) >= 2 and len(hit) * 2 >= len(ft):
                    f["status"] = "KANON"
                    f["source"] = f"ch {n}"
                    changed += 1
    if apply and changed:
        W.save(d)
    print(f"WORLD SCAN: {len(unrec)} name(s) not in the world ledger" + (f"; {changed} fact(s) marked KANON" if apply else ""))
    for t, n in sorted(unrec.items(), key=lambda kv: (kv[1], kv[0])):
        print(f"  not recorded: {t}  (first seen ch {n})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
