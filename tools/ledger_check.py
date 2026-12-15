#!/usr/bin/env python3
"""Ledger check (World Architect, owner order 2026-12-15). 0 tokens. (world_check.py is the older era-word guard.)

Checks process/records/world-ledger.json and the chapters:
 - ERROR: duplicate IDs, a bad category/status, an ID prefix that does not match its category, a broken link.
 - ERROR: a RAHASIA fact whose own `keys` (explicit keywords) appear in a chapter before its `earliest` arc.
 - WARNING: the same from a fact's unique terms; a foreshadowing seed past its payoff; a character shown dead who is
   named in a later chapter; two ledger entries for one character with different status.
Usage: ledger_check.py [A-B]. Exit 1 on ERROR. Standard library only."""
import re
import sys

from common import chapter_files, body_text, read, RECORDS
import world_ledger as W

PREFIX = {v: k for k, v in W.CATS.items()}


def arc_of(n, starts):
    arc = 1
    for i, s in enumerate(starts, 1):
        if n >= s:
            arc = i
    return arc


def foreshadow_rows():
    rows = []
    for line in read(RECORDS / "foreshadowing.md", "").split("\n"):
        if not line.startswith("|") or re.match(r"^\|[-| :]+\|?$", line):
            continue
        c = [x.strip() for x in line.strip("|").split("|")]
        if len(c) >= 5 and re.match(r"^F-\d+", c[0]):
            rows.append(c)
    return rows


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    lo, hi = 0, 10 ** 9
    if args and re.match(r"^\d+-\d+$", args[0]):
        lo, hi = (int(x) for x in args[0].split("-"))
    d = W.load()
    errs, warns = [], []
    ids = {}
    for f in d["facts"]:
        i = f.get("id", "")
        if i in ids:
            errs.append(f"duplicate ID {i}")
        ids[i] = f
        pre = i.split("-")[0]
        if f.get("cat") not in W.CATS:
            errs.append(f"{i}: unknown category '{f.get('cat')}'")
        elif W.CATS[f["cat"]] != pre:
            errs.append(f"{i}: ID prefix does not match category '{f['cat']}'")
        if f.get("status") not in W.STATUSES:
            errs.append(f"{i}: status must be one of {', '.join(W.STATUSES)}")
        if f.get("status") == "RAHASIA" and not int(f.get("earliest", 0) or 0):
            errs.append(f"{i}: RAHASIA needs an `earliest` arc")
        if not f.get("text"):
            errs.append(f"{i}: empty text")
    for f in d["facts"]:
        for l in f.get("links", []):
            if l not in ids:
                errs.append(f"{f.get('id')}: broken link to {l}")
    term_count = {}
    for f in d["facts"]:
        for t in set(f.get("terms", [])):
            term_count[t] = term_count.get(t, 0) + 1
    starts = d.get("arc_starts") or [1]
    chars = d.get("chars", [])
    last = 0
    texts = {}
    for n, p in chapter_files():
        last = max(last, n)
        if lo <= n <= hi:
            texts[n] = body_text(read(p))
    for n, txt in texts.items():
        arc = arc_of(n, starts)
        for f in d["facts"]:
            if f.get("status") != "RAHASIA" or arc >= int(f.get("earliest", 0) or 0):
                continue
            for k in f.get("keys", []):
                if k and re.search(rf"\b{re.escape(k)}\b", txt):
                    errs.append(f"ch {n}: reveals {f['id']} before arc {f['earliest']} (key '{k}')")
            if not f.get("keys"):
                uniq = [t for t in f.get("terms", []) if term_count.get(t, 0) == 1 and len(t) > 4]
                for t in uniq:
                    if re.search(rf"\b{re.escape(t)}\b", txt):
                        warns.append(f"ch {n}: '{t}' (secret {f['id']}, not before arc {f['earliest']}) appears")
    for r in foreshadow_rows():
        status = r[4].upper()
        m = re.search(r"ch\s*(\d+)", r[3], re.I)
        if status.startswith("OPEN") and m and last > int(m.group(1)):
            warns.append(f"foreshadowing {r[0]} is past its payoff (ch {m.group(1)}, written up to ch {last})")
    seen = {}
    for c in chars:
        nm = c.get("name", "")
        if nm in seen and seen[nm] != c.get("status"):
            errs.append(f"character {nm}: two entries with different status")
        seen[nm] = c.get("status")
        if c.get("status") == "dead" and c.get("until"):
            for n, txt in texts.items():
                if n > int(c["until"]) and re.search(rf"\b{re.escape(nm)}\b", txt):
                    warns.append(f"ch {n}: {nm} is dead since ch {c['until']} but is named (flashback? check)")
    for w in warns:
        print("WARNING: " + w)
    for e in errs:
        print("ERROR: " + e)
    print(f"LEDGER CHECK: {len(errs)} error(s), {len(warns)} warning(s), {len(d['facts'])} fact(s)")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
