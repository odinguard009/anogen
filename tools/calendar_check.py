#!/usr/bin/env python3
"""Calendar and hook-ledger check (0 tokens, standard library only).

Usage: calendar_check.py [A-B] [--novel SLUG] [--summary] [--all]
Calendar: the outline lines carry `date: Sat 12 Jun` / `date: Thu 10 to Fri 11 Jun`. The check reads them and
  1. outline: dates never go backwards and weekday names agree with day numbers inside a month (a wrong weekday in the plan is a plan bug);
  2. chapter: the first weekday NAME in the opening scene (first 6 paragraphs) must be one of the weekdays of the chapter's outline date.
     A chapter whose outline line has no `date:` is skipped.
Hook ledger: the last two paragraphs of chapter N (its cliffhanger) share at least one distinctive word with the opening
  12 paragraphs of chapter N+1; otherwise the hook was dropped (WARNING: a human decides, the words are only a signal).
Chapters >= text-guard.json enforce_from: calendar findings are ERROR, hook findings WARNING; older chapters only WARNING.
Exit 1 only on ERROR. Never edits a chapter."""
import re
import sys
from collections import Counter

from common import STORY, OUTLINE, RULES, chapter_files, read, load_json

DAYS = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]
FULL = {"monday": 0, "tuesday": 1, "wednesday": 2, "thursday": 3, "friday": 4, "saturday": 5, "sunday": 6}
MONTHS = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]
STOP = set("""about above after again against almost already always another around because before behind below between could does
doing during either enough every first found given going great having himself herself itself maybe might never other quite rather
really right shall should since still taken their there these thing think those though three through today together under until
upon using wants were what when where which while whole whose would write wrote yours""".split())


def outline_dates():
    """{chapter: (set(weekday idx), first (month, day) or None, raw)} from every arc outline."""
    out = {}
    _arc_files = sorted(OUTLINE.glob("arc-*.md")) + sorted((STORY / "_archive" / "2026-12-27" / "outline").glob("arc-*.md"))
    _seen=set(); _af=[]
    for _f in _arc_files:
        if _f.name in _seen: continue
        _seen.add(_f.name); _af.append(_f)
    for f in _af:
        for ln in read(f).splitlines():
            m = re.match(r"^Ch (\d+) \|\s*date:\s*([^|]+)", ln)
            if not m:
                continue
            ch = int(m.group(1))
            raw = m.group(2).strip()
            wd = {DAYS.index(d.lower()) for d in re.findall(r"\b(Mon|Tue|Wed|Thu|Fri|Sat|Sun)\b", raw)}
            mo = re.search(r"\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\b", raw)
            dn = re.search(r"\b(\d{1,2})\b", raw)
            md = (MONTHS.index(mo.group(1).lower()), int(dn.group(1))) if mo and dn else None
            # Do not let later outline files overwrite an existing chapter mapping.
            # Active arcs (arc-0/arc-1) take precedence over future-plan arc files
            # that may still use legacy numbering.
            if ch not in out:
                out[ch] = (wd, md, raw)
    return out


def words_of(text):
    return {w[:6] for w in re.findall(r"[a-z]{5,}", text.lower()) if w not in STOP}


def check(lo=None, hi=None):
    c = load_json(RULES / "text-guard.json", {}) or {}
    enforce = int(c.get("enforce_from", 1))
    if "--enforce" in sys.argv:  # the gate checks the chapter it is promoting at full strength, old or new
        enforce = 0
    files = chapter_files()
    text = {n: read(p) for n, p in files}
    dates = outline_dates()
    res = []

    def add(n, level, msg):
        lv = level if n >= enforce else "WARNING"
        res.append((lv, n, f"[{n:03d}] {msg}"))

    # 1. outline sanity: every "Wkd D" pair of a line must agree with the previous pair of the same month; dates never go back (year wrap Dec->Jan allowed)
    prev = None  # (chapter, month, day, weekday)
    for n in sorted(dates):
        raw = dates[n][2]
        if re.search(r"\bPR\b", raw):  # a posting-year marker restarts the chain
            prev = None
            continue
        toks = re.findall(r"\b(Mon|Tue|Wed|Thu|Fri|Sat|Sun)\s+(\d{1,2})\b(?:\s+(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\b)?", raw)
        pairs, nxt = [], None
        for w, d, m_ in reversed(toks):  # a month written once after a range belongs to every day before it
            nxt = m_.lower() if m_ else nxt
            if nxt:
                pairs.append((DAYS.index(w.lower()), int(d), MONTHS.index(nxt)))
        pairs.reverse()
        for w, d, month in pairs:
            if prev:
                _, pm, pd, pw = prev
                wrap = pm >= 10 and month <= 1
                if pm == month and (d - pd) % 7 != (w - pw) % 7:
                    add(n, "WARNING", f"outline date '{raw}': weekday does not fit the day number (previous: ch {prev[0]})")
                    break
                if (month, d) < (pm, pd) and not wrap:
                    add(n, "WARNING", f"outline date '{raw}' goes back before ch {prev[0]}")
                    break
            prev = (n, month, d, w)
    # 2. chapter opening vs outline weekday
    for n, _ in files:
        if lo and n < lo or hi and n > hi or n not in dates or not dates[n][0]:
            continue
        lines = [l for l in text[n].splitlines() if l.strip()][1:7]
        m = re.search(r"\b(" + "|".join(k.capitalize() for k in FULL) + r")\b", " ".join(lines))
        if m and FULL[m.group(1).lower()] not in dates[n][0]:
            add(n, "ERROR", f"calendar: the opening scene says {m.group(1)} but the outline date is '{dates[n][2]}'")
    # 3. hook ledger
    df = Counter()
    for t in text.values():
        df.update(words_of(t))
    common = {w for w, k in df.items() if k > max(5, len(text) * 0.3)}
    for n, _ in files:
        if lo and n < lo or hi and n > hi or n + 1 not in text:
            continue
        ps = [l for l in text[n].splitlines() if l.strip() and not re.match(r"^\s*(\*\s*){3,}\s*$", l)]
        end = words_of(" ".join(ps[-2:])) - common
        nxt = words_of(" ".join([l for l in text[n + 1].splitlines() if l.strip()][1:13]))
        if len(end) >= 3 and not (end & nxt):
            add(n, "WARNING", f"hook: the ending of ch {n} ('{ps[-1][:50]}...') is not picked up in the first 12 paragraphs of ch {n + 1}")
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
        by = Counter(re.sub(r"^\[\d+\] ", "", r[2]).split(":", 1)[0].split(" ")[0] for r in res)
        for k, v in by.most_common():
            print(f"{v:4d}  {k}")
    else:
        for lv, n, msg in res if "--all" in sys.argv else errs + warns[:30]:
            print(f"{lv}: {msg}")
        if len(warns) > 30 and "--all" not in sys.argv:
            print(f"... {len(warns) - 30} more warnings (--all lists them)")
    print(f"CALENDAR CHECK: {len(errs)} error(s), {len(warns)} warning(s) (old-chapter debt)")
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
