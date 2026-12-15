#!/usr/bin/env python3
"""World ledger library and small CLI (World Architect, owner order 2026-12-15). Standard library only, 0 tokens.

The ledger is process/records/world-ledger.json: one fact per entry with an ID, a category, a short text, a status
(KANON = already on the page; RENCANA = planned, not yet on the page; RAHASIA = must not be revealed before `earliest`),
a source (a chapter number once it is on the page, else a bible file), and links to other fact IDs.

CLI:
  world_ledger.py stats                  counts by category and status
  world_ledger.py add CAT "text" [--status S] [--earliest N] [--source SRC] [--link ID,ID]   add one fact, prints its ID
  world_ledger.py show ID                print one fact
"""
import argparse
import json
import re
import sys

from common import RECORDS, read

LEDGER = RECORDS / "world-ledger.json"

CATS = {
    "geografi": "GEO", "politik": "POL", "faksi": "FAC", "mana": "MAG", "sejarah": "HIS", "dewa": "GOD",
    "monster": "MON", "ekonomi": "ECO", "budaya": "CUL", "akademi": "ACA", "tokoh": "CHR",
}
STATUSES = ("KANON", "RENCANA", "RAHASIA")
_STOP = set("""The A An And Or But If In On At To Of For With From By As It Its This That These Those He She They We You I His Her Their
Our Your Not No Yes One Two Three Four Five Six Seven Eight Nine Ten Each Every All Any Some None When Where While Then Than After
Before During Until Since Only Never Always Also Even Still Both Either Neither Same Other Another New Old First Last Next Public
True Owner Planner Reveal Reveals Secret Status Rule Rules See Note Plain Chapter Arc Year Day Night Morning Evening Monday Tuesday
Wednesday Thursday Friday Saturday Sunday January February March April May June July August September October November December""".split())


def load(path=None):
    try:
        d = json.loads(read(path or LEDGER, "{}") or "{}")
    except ValueError:
        d = {}
    d.setdefault("facts", [])
    return d


def save(d, path=None):
    p = path or LEDGER
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


def terms_of(text):
    """Proper names and bracket labels in a text, in order, without duplicates."""
    out = []
    for m in re.finditer(r"\[[A-Z][A-Za-z' ]{1,24}\]|\b[A-Z][a-z]{2,}(?:[ '][A-Z][a-z]{2,})*", text):
        t = m.group(0).strip()
        if t in _STOP or t.split(" ")[0] in _STOP and " " not in t:
            continue
        if t not in out:
            out.append(t)
    return out


def next_id(d, cat):
    pre = CATS[cat]
    n = 0
    for f in d["facts"]:
        m = re.match(rf"{pre}-(\d+)$", f.get("id", ""))
        if m:
            n = max(n, int(m.group(1)))
    return f"{pre}-{n + 1:03d}"


def by_id(d):
    return {f["id"]: f for f in d["facts"] if "id" in f}


def due_notes():
    """Lines for start.py: a World Architect pass is due every 10 chapters; each arc needs its world pack before it starts."""
    from common import chapter_files, OUTLINE
    d = load()
    notes = []
    chs = [n for n, _ in chapter_files()]
    last = max(chs) if chs else 0
    if last and last >= int(d.get("last_pass", 0) or 0) + 10:
        notes.append(f"WORLD ARCHITECT PASS DUE (latest chapter {last}, last pass at {d.get('last_pass', 0)}): run roles/world-architect.md, then `python3 tools/world_ledger.py pass-done {last}`.")
    starts = d.get("arc_starts") or [1]
    nxt = last + 1
    cur = 1
    for i, s in enumerate(starts, 1):
        if nxt >= s:
            cur = i
    for k in (cur, cur + 1):
        if k > len(starts):
            continue
        near = k == cur or starts[k - 1] - nxt <= 6
        if near and not (OUTLINE / f"world-pack-arc-{k}.md").exists():
            notes.append(f"WORLD PACK MISSING for arc {k}: build input/outline/world-pack-arc-{k}.md first (roles/world-architect.md).")
    return notes


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("stats")
    a = sub.add_parser("add")
    a.add_argument("cat")
    a.add_argument("text")
    a.add_argument("--status", default="RENCANA")
    a.add_argument("--earliest", type=int, default=0)
    a.add_argument("--source", default="architect")
    a.add_argument("--link", default="")
    sub.add_parser("due")
    pd = sub.add_parser("pass-done")
    pd.add_argument("chapter", type=int)
    s = sub.add_parser("show")
    s.add_argument("id")
    args = ap.parse_args()
    d = load()
    if args.cmd == "stats":
        cnt = {}
        for f in d["facts"]:
            k = (f.get("cat"), f.get("status"))
            cnt[k] = cnt.get(k, 0) + 1
        for k in sorted(cnt, key=str):
            print(f"{k[0]:10} {k[1]:8} {cnt[k]}")
        print(f"TOTAL {len(d['facts'])}")
    elif args.cmd == "add":
        if args.cat not in CATS or args.status not in STATUSES:
            print("ERROR: unknown category or status")
            return 2
        fid = next_id(d, args.cat)
        d["facts"].append({"id": fid, "cat": args.cat, "text": args.text, "status": args.status,
                           "earliest": args.earliest, "source": args.source, "terms": terms_of(args.text),
                           "links": [x for x in args.link.split(",") if x]})
        save(d)
        print(fid)
    elif args.cmd == "due":
        notes = due_notes()
        print("\n".join(notes) if notes else "world: nothing due")
    elif args.cmd == "pass-done":
        d["last_pass"] = args.chapter
        save(d)
        print(f"world pass recorded at chapter {args.chapter}")
    elif args.cmd == "show":
        f = by_id(d).get(args.id)
        print(json.dumps(f, indent=1, ensure_ascii=False) if f else "not found")
    return 0


if __name__ == "__main__":
    sys.exit(main())
