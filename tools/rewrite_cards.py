#!/usr/bin/env python3
"""Rewrite cards: one file per chapter in process/drafts/cards/ch-NNN.md (owner order 2026-11-30: rewrite with a card, not from memory).

Each card collects, from the sources of truth, everything the rewritten chapter must carry:
outline line, weekday items, text-fix items, open debts, romance stage, reveal guard limits, genre gaps, flat-passage notes.
Usage: rewrite_cards.py A-B   (writes the cards; read-only on the sources)
"""
import json
import re
import sys
from pathlib import Path

from common import STORY, REPO as ROOT, ROOT as NOVEL, RULES, OUTLINE, MODDIR, RECORDS, DRAFTS  # the active novel (honours --novel and ANOGEN_NOVEL)
from common import module_on
STORY = NOVEL / "input"
OPS = NOVEL / "process"
OUT = DRAFTS / "cards"


def rng_has(text, n):
    for a, b in re.findall(r"(\d+)\s*-\s*(\d+)", text):
        if int(a) <= n <= int(b):
            return True
    return False


def outline_line(n):
    _arc_files = sorted((OUTLINE).glob("arc-*.md")) + sorted((STORY / "_archive" / "2026-12-27" / "outline").glob("arc-*.md"))
    _seen=set(); _af=[]
    for _f in _arc_files:
        if _f.name in _seen: continue
        _seen.add(_f.name); _af.append(_f)
    for f in _af:
        for line in f.read_text(encoding="utf-8").split("\n"):
            if re.match(rf"^Ch {n} \|", line):
                return line.strip()
    return "(no outline line)"


def refs(text, n):
    hits = []
    for line in text.split("\n"):
        if re.search(rf"\bch {n}\b", line) or re.search(rf"\bch(?:apters?)? ?[\d,\s-]*\b{n}\b", line):
            hits.append(line.strip())
        elif re.search(rf"\b{n}\b", line) and re.search(r"ch", line) and rng_has(line, n):
            hits.append(line.strip())
    return [h.lstrip("- ").strip() for h in hits]


def debt_hit(line, n):
    if re.search(r"planted: ch " + str(n) + r"\b", line):
        return True
    m = re.search(r"due: ch ([^|(]+)", line)
    return bool(m and rng_has(m.group(1), n))



def card(n):
    lines = [f"# Rewrite card: chapter {n}", "", "## Outline line (the plan)", outline_line(n), ""]
    # Both reports are optional (the standard layout has neither); a missing file means "no items".
    fix = (OPS / "text-fixes.md").read_text(encoding="utf-8") if (OPS / "text-fixes.md").exists() else ""
    wk = (OPS / "weekday-text-report.md").read_text(encoding="utf-8") if (OPS / "weekday-text-report.md").exists() else ""
    lines += ["## Text fixes (process/text-fixes.md)"] + [f"- {x}" for x in refs(fix, n)] + [""]
    lines += ["## Weekday items (process/weekday-text-report.md)"] + [f"- {x}" for x in refs(wk, n)] + [""]
    deb = (RECORDS / "debts.md").read_text(encoding="utf-8")
    dl = [l for l in deb.split(chr(10)) if l.startswith("- [open]") and debt_hit(l, n)]
    lines += ["## Open debts this chapter plants or is due for"] + [f"- {x.lstrip('- ')}" for x in dl] + [""]
    rp_path = MODDIR / "romance" / "romance-plan.md"
    if module_on("romance") and not rp_path.exists():
        rp_path = STORY / "_archive" / "2026-12-27" / "modules" / "romance" / "romance-plan.md"
    rp = rp_path.read_text(encoding="utf-8").split("\n") if module_on("romance") and rp_path.exists() else []
    rl = [l for l in rp if re.search(r"\((\d+)-(\d+)\)", l) and rng_has(l, n)] + [l for l in rp if re.search(r"\b(?:L\d|F\d|S\d|E\d|V\d|R\d|L0|F0)\b", l) and re.search(r"\(\s*(\d+)", l) and rng_has(l, n)]
    lines += ["## Romance stages in range (romance-plan.md)"] + [f"- {x.strip().lstrip('- ')}" for x in dict.fromkeys(rl)] + [""]
    rg = json.loads((RULES / "reveal-guard.json").read_text(encoding="utf-8"))
    locks = [f"- {e['id']}: no '{e['secret']}' before ch {e['first_allowed']}" for e in rg.get("entries", []) if e.get("first_allowed", 0) > n]
    lines += ["## Reveal guard: still locked at this chapter"] + (locks or ["- none"]) + [""]
    gaps = (ROOT / "tools" / "genre_check.py").exists()
    if module_on("genres"):
        lines += ["## Genres (outline window check)", "- run tools/genre_check.py for this window; add the missing genre beat to this chapter when it is missing", ""]
    audit = (OPS / "audit-recent-101-121.md").read_text(encoding="utf-8") if (OPS / "audit-recent-101-121.md").exists() else ""
    flat = [l for l in audit.split("\n") if re.search(rf"\bCh {n}\b|\bch {n}\b", l)]
    lines += ["## Audit notes (flat passages, plot holes)"] + [f"- {x.strip()}" for x in flat] + [""]
    lines += ["## Rules to apply", "- Scenes: a scene card (goal, obstacle, turn) first; every scene changes something.",
              "- Comedy: a natural beat only if the outline asks for it (comedy: tag); never forced.",
              "- Keep every plant and payoff listed above; write the chapter as a new text from this card.", ""]
    return "\n".join(lines)


def main():
    a, b = (sys.argv[1] if len(sys.argv) > 1 else "1-121").split("-")
    OUT.mkdir(parents=True, exist_ok=True)
    for n in range(int(a), int(b) + 1):
        (OUT / f"ch-{n:03d}.md").write_text(card(n), encoding="utf-8", newline="\n")
    print(f"cards written: {a}-{b} in {OUT}")


if __name__ == "__main__":
    main()
