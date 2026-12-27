#!/usr/bin/env python3
"""World slice (World Architect, owner order 2026-12-15). 0 tokens.

Prints only the ledger facts that matter for the next chapters, so the writer does not carry the whole bible.
Usage: world_slice.py A-B [--max-chars N]
It reads the outline rows `Ch N | ...` of chapters A-B in input/outline/arc-*.md, takes the names and terms in them,
and prints the facts of the ledger that share those terms (best match first), the RAHASIA facts that must stay hidden
at that point, and the open foreshadowing seeds. Standard library only."""
import re
import sys

from common import OUTLINE, RECORDS, STORY, read
import world_ledger as W


def rows(lo, hi):
    out = []
    _arc_files = sorted(OUTLINE.glob("arc-*.md")) + sorted((STORY / "_archive" / "2026-12-27" / "outline").glob("arc-*.md"))
    _seen=set(); _af=[]
    for _f in _arc_files:
        if _f.name in _seen: continue
        _seen.add(_f.name); _af.append(_f)
    for p in _af:
        for line in read(p).split("\n"):
            m = re.match(r"^Ch (\d+) \|", line)
            if m and lo <= int(m.group(1)) <= hi:
                out.append(line)
    return out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    cap = 12000
    if "--max-chars" in sys.argv:
        cap = int(sys.argv[sys.argv.index("--max-chars") + 1])
    if not args or not re.match(r"^\d+-\d+$", args[0]):
        print("usage: world_slice.py A-B [--max-chars N]")
        return 2
    lo, hi = (int(x) for x in args[0].split("-"))
    rs = rows(lo, hi)
    if not rs:
        print(f"WORLD SLICE: no outline row for chapters {lo}-{hi}")
        return 0
    want = set()
    for r in rs:
        want.update(W.terms_of(r))
    d = W.load()
    scored = []
    for f in d["facts"]:
        hit = [t for t in f.get("terms", []) if t in want]
        if hit:
            scored.append((len(hit), f))
    scored.sort(key=lambda x: (-x[0], x[1]["id"]))
    out = [f"WORLD SLICE chapters {lo}-{hi} ({len(rs)} outline row(s); terms: {', '.join(sorted(want)[:40])})"]
    out.append("== relevant facts ==")
    used = len("\n".join(out))
    n = 0
    for sc, f in scored:
        line = f"{f['id']} [{f['status']}{' arc>=' + str(f['earliest']) if f['status'] == 'RAHASIA' else ''}] {f['text']}"
        if used + len(line) > cap:
            out.append(f"... {len(scored) - n} more fact(s) cut by --max-chars")
            break
        out.append(line)
        used += len(line) + 1
        n += 1
    hidden = [f for f in d["facts"] if f["status"] == "RAHASIA" and any(t in want for t in f.get("terms", []))]
    if hidden:
        out.append("== keep hidden (RAHASIA) ==")
        out.extend(f"{f['id']} not before arc {f['earliest']}" for f in hidden[:30])
    seeds = [l for l in read(RECORDS / "foreshadowing.md", "").split("\n") if re.match(r"^\| F-\d+", l) and "OPEN" in l.upper()]
    if seeds:
        out.append("== open foreshadowing ==")
        out.extend(s for s in seeds[:20])
    print("\n".join(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
