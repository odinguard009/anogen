#!/usr/bin/env python3
"""Cast and canon check: chapter text against the novel's own machine rules (0 tokens, standard library only).

Usage: cast_check.py [A-B] [--novel SLUG] [--summary]
Reads input/rules/text-guard.json of the chosen novel (see templates/novel/input/rules/text-guard.json):
  forbidden   regex list {id, pattern, why}: a wrong name, title, weapon, eye colour or faction word (canon says otherwise).
  characters  {id, names, look}: N13 "describe once". The look terms (hair, eyes, build, signature items) of a character may appear
              only in the chapter where the character is first mentioned (and at most `first_max` times there). Later chapters may repeat
              the look only when the outline line carries `look-change: <id>` (look really changes) or the chapter is listed in `allow`.
  unknown_names  capitalised words that are not in the glossary Names list, not in known_extra and appear `min_hits` times or more in
              one chapter (not at sentence start).
Levels: chapters >= enforce_from are ERROR; older chapters are only WARNING (a known debt, listed by --summary), so the guard
blocks new damage without failing the already published text. Exit 1 only on ERROR. It never edits a chapter.
"""
import json
import re
import sys
from collections import Counter

from common import RULES, OUTLINE, STORY, canon_tokens, chapter_files, body_text, read, load_json

COMMON = set("""Monday Tuesday Wednesday Thursday Friday Saturday Sunday January February March April May June July August September
October November December I Mr Mrs Sir Lady Lord Duke Count Archduke Captain Master Mother Father Chapter Miss Dame Princess Prince King
Queen Commander Sergeant Lieutenant Doctor Professor Instructor Headmistress Year Silver Lists Founders Day Door Gate Vigil Hush Veil""".split())


def cfg():
    return load_json(RULES / "text-guard.json", {}) or {}


def paragraphs(text):
    """Non-empty body lines, scene breaks removed, numbered from the heading (heading = 1) like the audit appendix."""
    out = []
    for i, ln in enumerate([l for l in text.splitlines() if l.strip()], 1):
        if i == 1 or re.match(r"^\s*(\*\s*){3,}\s*$", ln):
            continue
        out.append((i, ln))
    return out


def narration(line):
    return re.sub(r"[\"“][^\"”]*[\"”]", " ", line)


def outline_marks():
    """{chapter: set(character ids)} from `look-change:` fields of the outline lines."""
    marks = {}
    _arc_files = sorted(OUTLINE.glob("arc-*.md")) + sorted((STORY / "_archive" / "2026-12-27" / "outline").glob("arc-*.md"))
    _seen=set(); _af=[]
    for _f in _arc_files:
        if _f.name in _seen: continue
        _seen.add(_f.name); _af.append(_f)
    for f in _af:
        for ln in read(f).splitlines():
            m = re.match(r"^Ch (\d+) ", ln)
            lc = re.search(r"look-change:\s*([^|]+)", ln)
            if m and lc:
                marks[int(m.group(1))] = {x.strip().lower() for x in re.split(r"[,;]", lc.group(1)) if x.strip()}
    return marks


def check(lo=None, hi=None):
    c = cfg()
    if not c:
        return [("INFO", 0, "no input/rules/text-guard.json: nothing to check")]
    enforce = int(c.get("enforce_from", 1))
    if "--enforce" in sys.argv:  # the gate checks the chapter it is promoting at full strength, old or new
        enforce = 0
    files = chapter_files()
    hi = hi or (files[-1][0] if files else 0)
    lo = lo or 1
    res = []
    text = {n: read(p) for n, p in files}

    def add(n, para, msg):
        res.append(("ERROR" if n >= enforce else "WARNING", n, f"[{n:03d}.{para}] {msg}"))

    forb = [(f["id"], re.compile(f["pattern"], re.I if f.get("ignore_case", True) else 0), f.get("why", ""), set(f.get("allow", [])))
            for f in c.get("forbidden", [])]
    chars = c.get("characters", [])
    first = {}
    for ch in chars:
        rx = re.compile(r"\b(?:" + ch["names"] + r")\b")
        first[ch["id"]] = next((n for n, _ in files if rx.search(body_text(text[n]))), None)
    marks = outline_marks()
    tok = canon_tokens()
    extra = {w.lower() for w in c.get("known_extra", [])}
    min_hits = int(c.get("unknown_min_hits", 2))

    for n, _ in files:
        if not lo <= n <= hi:
            continue
        paras = paragraphs(text[n])
        for para, line in paras:
            for fid, rx, why, allow in forb:
                if n in allow:
                    continue
                m = rx.search(line)
                if m:
                    add(n, para, f"{fid}: '{m.group(0)}' ({why})")
        for ch in chars:
            cid = ch["id"]
            if first[cid] is None or n < first[cid] or n in ch.get("allow", []) or cid in marks.get(n, set()):
                continue
            nrx = re.compile(r"\b(?:" + ch["names"] + r")\b")
            lrx = re.compile(ch["look"], re.I)
            hits = [(para, lrx.search(narration(line)).group(0)) for para, line in paras if nrx.search(line) and lrx.search(narration(line))]
            if n == first[cid]:
                if len(hits) > int(ch.get("first_max", 3)):
                    add(n, hits[3][0] if len(hits) > 3 else hits[-1][0], f"N13: {cid} is described {len(hits)} times in the chapter where it first appears (max {ch.get('first_max', 3)})")
            else:
                for para, term in hits:
                    add(n, para, f"N13: look of {cid} repeated ('{term}'); described once in ch {first[cid]}. Use action, not the look tag")
        # unknown names (capitalised, mid-sentence, repeated)
        cnt = Counter()
        for _, line in paras:
            for m in re.finditer(r"(?<=[a-z,;:] )([A-Z][a-z]{2,})\b", narration(line)):
                w = m.group(1)
                if w not in COMMON and w.lower() not in tok and w.lower() not in extra:
                    cnt[w] += 1
        for w, k in cnt.items():
            if k >= min_hits:
                add(n, 0, f"unknown name '{w}' x{k}: not in glossary Names, text-guard known_extra or canon; register it or fix the spelling")
    return res


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    lo = hi = None
    if args and re.match(r"^\d+(-\d+)?$", args[0]):
        a, _, b = args[0].partition("-")
        lo, hi = int(a), int(b or a)
    res = check(lo, hi)
    errs = [r for r in res if r[0] == "ERROR"]
    warns = [r for r in res if r[0] == "WARNING"]
    if "--summary" in sys.argv:
        by = Counter(r[2].split("] ", 1)[1].split(":", 1)[0] for r in res if "] " in r[2])
        for k, v in by.most_common():
            print(f"{v:4d}  {k}")
    else:
        for lv, n, msg in res if "--all" in sys.argv else errs + warns[:40]:
            print(f"{lv}: {msg}")
        if len(warns) > 40 and "--all" not in sys.argv:
            print(f"... {len(warns) - 40} more warnings (chapters before enforce_from; --all lists them, --summary counts them)")
    print(f"CAST CHECK: {len(errs)} error(s), {len(warns)} warning(s) (old-chapter debt)")
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
