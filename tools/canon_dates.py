#!/usr/bin/env python3
"""Outline date checker and fixer (owner decision 2026-11-30: second Concord sitting runs in January PR 114).

Calendar rule (story/bible/calendar.md wins): PR 112 Nov-Dec is calendar year 2026, PR 113 is 2027, PR 114 is 2028.
Arc 1 Nov-Dec is PR 112; arc 1 Jan-Feb and arcs 2-3 Sep-Dec are PR 113 (2027); arc 3 January after the first sitting is PR 114 (2028).
- check(): every weekday word in an outline date field must match the calendar weekday for that date (WARNING-free: ERROR).
- fix(): applies OVERRIDES (planned dates for chapters 119-150) and rewrites every weekday label from the calendar.
Usage: canon_dates.py [--fix]
"""
import datetime
import re
import sys

from common import STORY, read

WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
MI = {m: i + 1 for i, m in enumerate(MON)}
PRYEAR = {112: 2026, 113: 2027, 114: 2028}
TOKEN = re.compile(r"(?:(Mon|Tue|Wed|Thu|Fri|Sat|Sun) )?(\d{1,2})(?: (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec))?")
LINE = re.compile(r"^(Ch (\d+) \| date: )([^|]+?)(\s*\|.*)$")

# Planned dates for the first Concord sitting's end and the second sitting (owner decision 2026-11-30).
# Plain day and month; weekdays and years are computed by fix().
OVERRIDES = {
    119: "14 to 16 Dec PR 113",
    120: "17 Dec PR 113",
    121: "18 Dec PR 113",
    122: "20 to 31 Dec PR 113",
    123: "1 to 3 Jan PR 114",
    124: "4 Jan PR 114",
    125: "5 Jan PR 114",
    126: "6 Jan PR 114",
    127: "7 Jan PR 114",
    128: "8 Jan PR 114",
    129: "9 Jan PR 114",
    130: "10 Jan PR 114",
    131: "11 Jan PR 114",
    132: "12 Jan PR 114",
    133: "13 Jan PR 114",
    134: "14 Jan PR 114",
    135: "15 Jan PR 114",
    136: "16 Jan PR 114",
    137: "17 Jan PR 114",
    138: "18 Jan PR 114",
    139: "19 Jan PR 114",
    140: "20 Jan PR 114",
    141: "21 Jan PR 114",
    142: "22 Jan PR 114",
    143: "23 Jan PR 114",
    144: "24 Jan PR 114",
    145: "25 Jan PR 114",
    146: "26 Jan PR 114",
    147: "26 Jan PR 114",
    148: "26 Jan PR 114",
    149: "27 to 28 Jan PR 114",
    150: "28 to 30 Jan PR 114",
}


def year_for(n, pr, mo):
    if pr:
        return PRYEAR.get(int(pr))
    if n >= 101:
        return None  # PR is required from ch 101 on (no guessing)
    if n <= 50:
        return 2026 if mo in ("Nov", "Dec") else 2027
    if n >= 123 and mo == "Jan":
        return 2028
    return 2027


def label(seg, n):
    """Return the date field rebuilt with calendar weekdays, or None if it has no parsable date."""
    pr = re.search(r"PR (\d+)", seg)
    body = re.sub(r"PR \d+", "", seg)
    toks = TOKEN.findall(body)
    if not toks or len(toks) > 2:
        return None
    months = [t[2] for t in toks]
    last = ""
    for i in range(len(toks) - 1, -1, -1):
        if months[i]:
            last = months[i]
        else:
            months[i] = last
    if not all(months):
        return None
    parts = []
    for (wd, d, _), mo in zip(toks, months):
        y = year_for(n, pr.group(1) if pr else None, mo)
        if y is None:
            return None
        parts.append((WD[datetime.date(y, MI[mo], int(d)).weekday()], d, mo))
    if len(parts) == 1:
        s = f"{parts[0][0]} {parts[0][1]} {parts[0][2]}"
    elif parts[0][2] == parts[1][2]:
        s = f"{parts[0][0]} {parts[0][1]} to {parts[1][0]} {parts[1][1]} {parts[1][2]}"
    else:
        s = f"{parts[0][0]} {parts[0][1]} {parts[0][2]} to {parts[1][0]} {parts[1][1]} {parts[1][2]}"
    if pr:
        s += f" PR {pr.group(1)}"
    return s


def outline_files():
    return sorted((STORY / "outline").glob("arc-*.md"))


def check():
    out = []
    for f in outline_files():
        for line in read(f).split(chr(10)):
            m = LINE.match(line)
            if not m:
                continue
            n = int(m.group(2))
            seg = m.group(3).strip()
            if n >= 101 and "PR " not in seg:
                out.append(("ERROR", f"outline ch {n}", f"date has no PR tag: '{seg}'"))
                continue
            new = label(seg, n)
            if new is None:
                out.append(("ERROR", f"outline ch {n}", f"date not parsable: '{seg}'"))
                continue
            want = re.findall(r"\b(Mon|Tue|Wed|Thu|Fri|Sat|Sun)\b", new)
            have = re.findall(r"\b(Mon|Tue|Wed|Thu|Fri|Sat|Sun)\b", seg)
            if want != have:
                out.append(("ERROR", f"outline ch {n}", f"weekday in '{seg}' does not match the calendar; should read '{new}'"))
    return out


def weekend_warnings():
    holiday = re.compile(r"\b(19|2\d|3[01]) Dec|\b[1-3] Jan\b")
    exception = re.compile(r"\b12 (Dec|Jun)\b")
    weekend = re.compile(r"\b(Sat|Sun)\b")
    out = []
    for f in outline_files():
        for line in read(f).split(chr(10)):
            m = LINE.match(line)
            if not m:
                continue
            n = int(m.group(2))
            seg = m.group(3).strip()
            if holiday.search(seg) or exception.search(seg):
                continue  # holiday window; Lantern Ball and Founders' Day are the weekend exceptions
            if weekend.search(seg):
                out.append(("WARNING", f"outline ch {n}", f"weekend date '{seg}' (weekday rule: school weeks are Mon-Fri)"))
    return out


def fix():
    changed = 0
    for f in outline_files():
        lines = read(f).split(chr(10))
        for i, line in enumerate(lines):
            m = LINE.match(line)
            if not m:
                continue
            n = int(m.group(2))
            seg = OVERRIDES.get(n, m.group(3).strip())
            if n >= 101 and "PR " not in seg:
                seg = seg + (" PR 114" if re.search(r"\bJan\b", seg) else " PR 113")
            new = label(seg, n)
            if new is None:
                continue
            if new != m.group(3).strip() or n in OVERRIDES:
                lines[i] = m.group(1) + new + m.group(4)
                changed += 1
        (STORY / "outline" / f.name).write_text(chr(10).join(lines), encoding="utf-8")
    return changed


def main():
    if "--fix" in sys.argv:
        print(f"date fields rewritten: {fix()}")
    res = check() + weekend_warnings()
    for level, where, msg in res:
        print(f"{level}: {where}: {msg}")
    errs = sum(1 for r in res if r[0] == "ERROR")
    print(f"DATE CHECK: {errs} error(s), {len(res) - errs} warning(s)")
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
