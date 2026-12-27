#!/usr/bin/env python3
"""Outline and bible consistency check (owner order 2026-11-30: no contradictions before the chapter rewrite).

Checks, all read-only:
- outline date fields: the same date string repeated on more than five consecutive chapter lines (a dead date);
- outline date order: a chapter whose month precedes the previous chapter's month within the same arc (a backward jump);
- the novel's own plugin checks (novels/<slug>/checks/*.py, e.g. its calendar), run through novel_checks.py;
- pinned facts in input/rules/canon-facts.json: each fact's regex must appear in its file (for example a named character's refusal at a fixed chapter).
Usage: canon_check.py  (prints findings; exit 1 on any ERROR)
"""
import json
import re
import sys

from common import ROOT, STORY, read, RULES, BIBLE, OUTLINE
import novel_checks

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def month_of(s):
    for i, m in enumerate(MONTHS):
        if re.search(r"\b" + m, s):
            return i
    return None


def _arc_files():
    files = list(sorted((OUTLINE).glob("arc-*.md")))
    arch = STORY / "_archive" / "2026-12-27" / "outline"
    if arch.exists():
        files += list(sorted(arch.glob("arc-*.md")))
    # dedupe by name, prefer active
    seen=set(); out=[]
    for f in files:
        if f.name in seen: continue
        seen.add(f.name); out.append(f)
    return out

def outline_lines():
    rows = []
    for f in _arc_files():
        for line in read(f).split(chr(10)):
            m = re.match(r"^Ch (\d+) \| date: ([^|]+)", line)
            if m:
                rows.append((int(m.group(1)), m.group(2).strip(), f.name))
    return rows


def retired_check():
    """Text that was retired by an owner decision must not appear in the story bible, outline, or engine files."""
    cfg = json.loads(read(RULES / "canon-facts.json", "{}") or "{}")
    out = []
    _brief = STORY / "brief.md"
    if not _brief.exists():
        _brief = STORY / "_archive" / "2026-12-27" / "brief.md"
    _outline_arch = STORY / "_archive" / "2026-12-27" / "outline"
    _bible_arch = STORY / "_archive" / "2026-12-27" / "bible"
    roots = [BIBLE, OUTLINE, _brief] + ([ _outline_arch] if _outline_arch.exists() else []) + ([_bible_arch] if _bible_arch.exists() else [])
    files = []
    for r in roots:
        files += list(r.glob("*.md")) if r.is_dir() else ([r] if r.exists() else [])
    engine = STORY.parents[2] / "engine"
    if engine.is_dir():
        files += list(engine.glob("*.md"))
    for pat in cfg.get("retired", []):
        rx = re.compile(pat, re.I)
        for f in files:
            for i, line in enumerate(read(f).split(chr(10)), 1):
                if rx.search(line):
                    out.append(("ERROR", f"{f.name}:{i}", f"retired text '{pat}' (decision): {line.strip()[:90]}"))
    return out


def milestone_check():
    """Milestone registry: every bible or outline line that gives a chapter for a named milestone must agree with the registry."""
    cfg = json.loads(read(RULES / "canon-facts.json", "{}") or "{}")
    out = []
    _series = OUTLINE / "series.md"
    if not _series.exists():
        _series = STORY / "_archive" / "2026-12-27" / "outline" / "series.md"
    _bible_arch = STORY / "_archive" / "2026-12-27" / "bible"
    _bfiles = list((BIBLE).glob("*.md")) + (list(_bible_arch.glob("*.md")) if _bible_arch.exists() else [])
    files = _bfiles + _arc_files() + [p for p in [_series] if p.exists()]
    for ms in cfg.get("milestones", []):
        rx = re.compile(ms["pattern"], re.I)
        for f in files:
            for i, line in enumerate(read(f).split(chr(10)), 1):
                for m in rx.finditer(line):
                    nums = [int(g) for g in m.groups() if g and g.isdigit()]
                    for n in nums:
                        if n != ms["chapter"] and n < 900:
                            out.append(("ERROR", f"{f.name}:{i}", f"milestone '{ms['name']}' is ch {ms['chapter']} in the registry, text says {n}"))
    return out


def check():
    out = []
    rows = outline_lines()
    run_start = 0
    for i in range(1, len(rows) + 1):
        if i == len(rows) or rows[i][1] != rows[run_start][1]:
            length = i - run_start
            if length > 5:
                out.append(("ERROR", f"outline ch {rows[run_start][0]}-{rows[i-1][0]}",
                            f"the same date '{rows[run_start][1]}' on {length} chapter lines"))
            run_start = i
    prev = None
    for n, d, f in rows:
        mo = month_of(d)
        if prev is not None and mo is not None and prev[1] is not None and mo < prev[1] and f == prev[2] and not (prev[1] == 11 and mo == 0):
            out.append(("ERROR", f"outline ch {n}", f"date '{d}' goes back in the year after ch {prev[0]} ('{prev[3]}')"))
        if mo is not None:
            prev = (n, mo, f, d)
    facts_path = RULES / "canon-facts.json"
    facts = json.loads(read(facts_path, "{}") or "{}").get("facts", [])
    for fct in facts:
        text = read(ROOT / fct["file"])
        if not re.search(fct["pattern"], text):
            out.append(("ERROR", fct["file"], f"pinned fact missing: {fct['what']}"))
    out += retired_check()
    out += milestone_check()
    out += novel_checks.run()
    return out


def main():
    res = check()
    for level, where, msg in res:
        print(f"{level}: {where}: {msg}")
    errs = sum(1 for r in res if r[0] == "ERROR")
    print(f"CANON CHECK: {errs} error(s), {len(res) - errs} other")
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
