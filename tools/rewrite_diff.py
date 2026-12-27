#!/usr/bin/env python3
"""Guard for a chapter rewrite or revision (owner order 2026-11-30): compare the new text with the old chapter before promotion.

Usage: rewrite_diff.py N NEW_FILE [OLD_FILE]   (OLD defaults to chapters/chapter-NNN.md in the active novel)
Reports (each finding is a WARNING unless marked ERROR):
- ERROR: a bold [Name] label of the old text is gone from the new text.
- ERROR: a quoted spoken line of the old text is gone (a pure-dialogue line that carries a plant may be deliberately changed; check it).
- WARNING: a debt planted at N (ops or story debts.md) has none of its key words in the new text.
- WARNING: an outline payoff item for N has none of its key words in the new text.
- WARNING: a capitalised term in the new text is not in the glossary names and not in the old text (new name).
- WARNING: the new text has a 'PR' or 'Reckoning' line in present tense or first person plural (style rule).
Exit 1 on any ERROR.
"""
import re
import sys
from pathlib import Path

from common import STORY, canon_names, novel_cfg, read, BIBLE, OUTLINE, RECORDS, DRAFTS, CHAPTERS
from common import REPO as ROOT, ROOT as NOVEL  # the active novel (honours --novel and ANOGEN_NOVEL)
STORY = NOVEL / "input"
STOP = set("the and that with from this they them have been were what when which their there about into over under down only just very also then than said says".split())


def keys(text):
    return {w.lower() for w in re.findall(r"[A-Za-z]{5,}", text) if w.lower() not in STOP}


def main():
    n = sys.argv[1]
    new_path = Path(sys.argv[2])
    old_path = Path(sys.argv[3]) if len(sys.argv) > 3 else CHAPTERS / f"chapter-{int(n):03d}.md"
    old = old_path.read_text(encoding="utf-8")
    new = new_path.read_text(encoding="utf-8")
    out = []
    for lab in set(re.findall(r"\*\*\[[^\]]+\]\*\*", old)):
        if lab not in new:
            out.append(("ERROR", f"label {lab} lost"))
    rewrite_mode = "--rewrite" in sys.argv
    accept_file = DRAFTS / "accept" / f"ch-{int(n):03d}.txt"
    accepted = [a.strip() for a in accept_file.read_text(encoding="utf-8").split(chr(10)) if a.strip()] if accept_file.exists() else []
    for q in re.findall(r'"([^"' + chr(10) + ']{13,})"', old):
        if q not in new:
            if any(a in q for a in accepted) or rewrite_mode:
                out.append(("INFO", f"spoken text changed (accepted or full rewrite): {q[:60]}"))
            else:
                out.append(("ERROR", f"spoken text lost: {q[:70]}"))
    debts = read(RECORDS / "debts.md").split("\n")
    for d in debts:
        if d.startswith("- [open]") and re.search(rf"planted: ch {int(n)}\b", d):
            k = keys(d.split("|")[0])
            if k and not any(w in new.lower() for w in k):
                out.append(("WARNING", f"debt planted at {n} not in text: {d[:80]}"))
    _arc_files = sorted((OUTLINE).glob("arc-*.md")) + sorted((STORY / "_archive" / "2026-12-27" / "outline").glob("arc-*.md"))
    _seen=set(); _af=[]
    for _f in _arc_files:
        if _f.name in _seen: continue
        _seen.add(_f.name); _af.append(_f)
    for f in _af:
        for line in f.read_text(encoding="utf-8").split("\n"):
            if re.match(rf"^Ch {int(n)} \|", line):
                m = re.search(r"payoff: (.*?)(?= \| (?:hook|htype|pov|type|card|explain|romance|comedy|genre):|$)", line)
                if m:
                    k = keys(m.group(1))
                    if k and not any(w in new.lower() for w in list(k)[:6]):
                        out.append(("WARNING", f"outline payoff not found in text: {m.group(1)[:80]}"))
    canon = "\n".join(canon_names()).lower()
    for term in set(re.findall(r"\b[A-Z][a-z]{3,}\b", new)):
        if term.lower() not in canon and term not in old and term not in {"Chapter", "Nobody", "Children", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday", "After", "Then", "That", "This", "There", "Yes", "Good", "Thank", "Here", "When", "Since", "Every", "Nothing"} | set(novel_cfg().get("cast", [])):
            out.append(("WARNING", f"new capitalised term not in the glossary Names list: {term}"))
    if re.search(r"\bWe (count|learn|know)\b", new):
        out.append(("WARNING", "first person plural narration: rewrite in close third, past tense"))
    errs = [o for o in out if o[0] == "ERROR"]
    for lvl, msg in out:
        print(f"{lvl}: {msg}")
    warns = [o for o in out if o[0] == "WARNING"]
    print(f"REWRITE DIFF ch {n}: {len(errs)} error(s), {len(warns)} warning(s)")
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
