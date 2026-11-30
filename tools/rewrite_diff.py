#!/usr/bin/env python3
"""Guard for a chapter rewrite or revision (owner order 2026-11-30): compare the new text with the old chapter before promotion.

Usage: rewrite_diff.py N NEW_FILE [OLD_FILE]   (OLD defaults to chapters/chapter-NNN.md in the active novel)
Reports (each finding is a WARNING unless marked ERROR):
- ERROR: a bold [Name] label of the old text is gone from the new text.
- ERROR: a quoted spoken line of the old text is gone (a pure-dialogue line that carries a plant may be deliberately changed; check it).
- WARNING: a debt planted at N (ops or story debts.md) has none of its key words in the new text.
- WARNING: an outline payoff item for N has none of its key words in the new text.
- WARNING: a capitalised term in the new text is not in canon_names.txt and not in the old text (new name).
- WARNING: the new text has a 'PR' or 'Reckoning' line in present tense or first person plural (style rule).
Exit 1 on any ERROR.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NOVEL = ROOT / "novels" / (ROOT / "novels" / "ACTIVE").read_text().strip()
STORY = NOVEL / "story"
STOP = set("the and that with from this they them have been were what when which their there about into over under down only just very also then than said says".split())


def keys(text):
    return {w.lower() for w in re.findall(r"[A-Za-z]{5,}", text) if w.lower() not in STOP}


def main():
    n = sys.argv[1]
    new_path = Path(sys.argv[2])
    old_path = Path(sys.argv[3]) if len(sys.argv) > 3 else NOVEL / "chapters" / f"chapter-{int(n):03d}.md"
    old = old_path.read_text(encoding="utf-8")
    new = new_path.read_text(encoding="utf-8")
    out = []
    for lab in set(re.findall(r"\*\*\[[^\]]+\]\*\*", old)):
        if lab not in new:
            out.append(("ERROR", f"label {lab} lost"))
    for line in old.split("\n"):
        s = line.strip()
        if s.startswith('"') and len(s) > 12 and s not in new:
            out.append(("ERROR", f"spoken line lost: {s[:70]}"))
    debts = (STORY / "bible" / "debts.md").read_text(encoding="utf-8").split("\n")
    for d in debts:
        if d.startswith("- [open]") and re.search(rf"planted: ch {int(n)}\b", d):
            k = keys(d.split("|")[0])
            if k and not any(w in new.lower() for w in k):
                out.append(("WARNING", f"debt planted at {n} not in text: {d[:80]}"))
    for f in sorted((STORY / "outline").glob("arc-*.md")):
        for line in f.read_text(encoding="utf-8").split("\n"):
            if re.match(rf"^Ch {int(n)} \|", line):
                m = re.search(r"payoff: (.*?)(?= \| (?:hook|htype|pov|type|card|explain|romance|comedy|genre):|$)", line)
                if m:
                    k = keys(m.group(1))
                    if k and not any(w in new.lower() for w in list(k)[:6]):
                        out.append(("WARNING", f"outline payoff not found in text: {m.group(1)[:80]}"))
    canon = (STORY / "bible" / "canon_names.txt").read_text(encoding="utf-8").lower()
    for term in set(re.findall(r"\b[A-Z][a-z]{3,}\b", new)):
        if term.lower() not in canon and term not in old and term not in {"Chapter", "Nobody", "Eden", "Wren", "After", "Then", "That", "This", "There", "Yes", "Good", "Thank", "Here", "When", "Since", "Every", "Nothing"}:
            out.append(("WARNING", f"new capitalised term not in canon_names.txt: {term}"))
    if re.search(r"\bWe (count|learn|know)\b", new):
        out.append(("WARNING", "first person plural narration: rewrite in close third, past tense"))
    errs = [o for o in out if o[0] == "ERROR"]
    for lvl, msg in out:
        print(f"{lvl}: {msg}")
    print(f"REWRITE DIFF ch {n}: {len(errs)} error(s), {len(out) - len(errs)} warning(s)")
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
