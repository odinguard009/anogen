#!/usr/bin/env python3
"""Outline date checker and fixer (owner decision 2026-11-30: second Concord sitting runs in January PR 114).

Calendar rule (input/bible/timeline.md wins): PR year = calendar year - 2026 + 112 (PR 112 Nov-Dec is 2026, PR 113 is 2027, PR 114 is 2028, PR 115 is 2029, up to PR 125 = 2039).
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
PRYEAR = {pr: 2026 + pr - 112 for pr in range(112, 129)}  # PR 115 = 2029 ... PR 128 = 2042 (bible/timeline.md; story ends PR 128, rebuild 2026-12-13)
TOKEN = re.compile(r"(?:(Mon|Tue|Wed|Thu|Fri|Sat|Sun) )?(\d{1,2})(?: (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec))?")
LINE = re.compile(r"^(Ch (\d+) \| date: )([^|]+?)(\s*\|.*)$")

# Planned dates for ch 119-150 (owner decision 2026-11-30): the first sitting ends 16 Dec PR 113; the second sitting runs
# 4 Jan to 7 Feb PR 114, one chapter per school day. Weekdays and years are computed by fix().
OVERRIDES = {
    119: "14 to 16 Dec PR 113",
    120: "17 Dec PR 113",
    121: "20 Dec PR 113",
    122: "20 to 31 Dec PR 113",
    123: "1 to 3 Jan PR 114",
    124: "4 Jan PR 114",
    125: "5 Jan PR 114",
    126: "6 Jan PR 114",
    127: "7 Jan PR 114",
    128: "10 Jan PR 114",
    129: "11 Jan PR 114",
    130: "12 Jan PR 114",
    131: "13 Jan PR 114",
    132: "14 Jan PR 114",
    133: "17 Jan PR 114",
    134: "18 Jan PR 114",
    135: "19 Jan PR 114",
    136: "20 Jan PR 114",
    137: "21 Jan PR 114",
    138: "24 Jan PR 114",
    139: "25 Jan PR 114",
    140: "26 Jan PR 114",
    141: "27 Jan PR 114",
    142: "28 Jan PR 114",
    143: "31 Jan PR 114",
    144: "1 Feb PR 114",
    145: "2 Feb PR 114",
    146: "3 Feb PR 114",
    147: "3 Feb PR 114",
    148: "3 Feb PR 114",
    149: "4 Feb PR 114",
    150: "7 Feb PR 114",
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
    out = []
    for f in sorted((STORY / "outline").glob("arc-*.md")):
        head = read(f)[:400]
        if "FUTURE PLAN / NOT ACTIVE DRAFTING" in head:
            continue
        out.append(f)
    return out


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


WINTER_ROTATION = range(31, 51)  # arc 1 ch 31-50: the Winter Rotation on the Wall is a posting, not a school week


def weekend_exempt(n, seg):
    if re.search(r"\b(19|2\d|3[01]) Dec|\b[1-3] Jan\b", seg):
        return True  # holiday window (19 Dec to 3 Jan)
    if re.search(r'\b12 Dec\b', seg) and 24 <= n <= 26:
        return True  # Lantern Ball (Saturday 12 Dec, PR 112; ch 24-26 only)
    if re.search(r"\b12 Jun\b", seg) and 86 <= n <= 89:
        return True  # Founders' Day parade (Saturday 12 Jun, ch 86-89)
    if n >= 201:
        return True  # after graduation (ch 200) the cast are posted soldiers, not in school weeks (calendar.md weekday rule)
    return n in WINTER_ROTATION


def weekend_warnings():
    out = []
    for f in outline_files():
        for line in read(f).split(chr(10)):
            m = LINE.match(line)
            if not m:
                continue
            n = int(m.group(2))
            seg = m.group(3).strip()
            if weekend_exempt(n, seg) or "weekend: ok" in line:
                continue
            if re.search(r"\b(Sat|Sun)\b", seg):
                out.append(("WARNING", f"outline ch {n}", f"weekend date '{seg}' (weekday rule: school weeks are Mon-Fri)"))
    return out


def row_check():
    """Calendar arc rows must start and end on the outline dates of their first and last chapters."""
    out = []
    dates = {}
    for f in outline_files():
        for line in read(f).split(chr(10)):
            m = LINE.match(line)
            if m:
                n = int(m.group(2))
                if n not in dates:
                    dates[n] = m.group(3).strip()
    def span(seg, n):
        sp = parse_span_safe(seg, n)
        return sp
    for line in read(STORY / "bible" / "calendar.md").split(chr(10)):
        m = re.match(r"^\|\s*(\d+) [^|]*\|\s*(\d+)-(\d+)\s*\|\s*([^|]+)\|\s*([^|]*)\|", line)
        if not m:
            continue
        a, bb = int(m.group(2)), int(m.group(3))
        if a not in dates or bb not in dates:
            continue
        days_cell = m.group(5) if m.lastindex and m.lastindex >= 5 else ""
        row_tokens = re.findall(r"(\d{1,2}) (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)", m.group(4))
        first = dates[a]
        last = dates[bb]
        fs = span(first, a)
        ls = span(last, bb)
        if fs and row_tokens:
            fd = (int(row_tokens[0][0]), row_tokens[0][1])
            if fd != (fs[0].day, cd_mon(fs[0].month)):
                out.append(("WARNING", f"calendar arc row {m.group(1)}", f"starts {fd[0]} {fd[1]}; outline ch {a} starts {fs[0].day} {cd_mon(fs[0].month)}"))
        dm = re.match(r"^\s*(\d+)\s*$", days_cell)
        if dm and fs and ls:
            want = (ls[1] - fs[0]).days + 1
            if int(dm.group(1)) != want:
                out.append(("WARNING", f"calendar arc row {m.group(1)}", f"days says {dm.group(1)}; outline ch {a}-{bb} spans {want} days"))
        if ls and row_tokens:
            ld = (int(row_tokens[-1][0]), row_tokens[-1][1])
            if ld != (ls[1].day, cd_mon(ls[1].month)):
                out.append(("WARNING", f"calendar arc row {m.group(1)}", f"ends {ld[0]} {ld[1]}; outline ch {bb} ends {ls[1].day} {cd_mon(ls[1].month)}"))
    return out


def cd_mon(m):
    return MON[m - 1]


def parse_span_safe(seg, n):
    import canon_repair
    return canon_repair.parse_span(seg, n)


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
    res = check() + weekend_warnings() + row_check()
    for level, where, msg in res:
        print(f"{level}: {where}: {msg}")
    errs = sum(1 for r in res if r[0] == "ERROR")
    print(f"DATE CHECK: {errs} error(s), {len(res) - errs} warning(s)")
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()


FULLDAY = {"Monday": 0, "Tuesday": 1, "Wednesday": 2, "Thursday": 3, "Friday": 4, "Saturday": 5, "Sunday": 6}


def weekday_text_warnings(max_chapter=None):
    """Weekday words in chapter text must be in that chapter's outline dates (WARNING; rewrite the chapter or fix the date)."""
    import datetime as _dt
    from common import chapter_files as _cf
    dates = {}
    for f in outline_files():
        for line in read(f).split(chr(10)):
            m = LINE.match(line)
            if m:
                n = int(m.group(2))
                if n not in dates:
                    dates[n] = m.group(3).strip()
    out = []
    for n, path in _cf():
        if max_chapter is not None and n > max_chapter:
            continue
        raw = dates.get(n, "")
        if not raw:
            continue
        # parse allowed weekdays from the outline date string directly
        days = set()
        pr = re.search(r"PR (\d+)", raw)
        body = re.sub(r"PR \d+", "", raw)
        toks = TOKEN.findall(body)
        if not toks:
            continue
        months = [t[2] for t in toks]
        last = ""
        for i in range(len(toks) - 1, -1, -1):
            if months[i]:
                last = months[i]
            else:
                months[i] = last
        if not all(months):
            continue
        parsed = []
        for (wd, d, _), mo in zip(toks, months):
            y = year_for(n, pr.group(1) if pr else None, mo)
            if y is None:
                continue
            parsed.append(_dt.date(y, MI[mo], int(d)))
        if not parsed:
            continue
        if len(parsed) == 1:
            days.add(parsed[0].weekday())
        else:
            s, e = parsed[0], parsed[-1]
            d = s
            while d <= e:
                days.add(d.weekday())
                d += _dt.timedelta(days=1)
        words = set(re.findall(r"\b(Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday)\b", read(path)))
        accepted = set()
        # accepted day-name references (not the chapter's current day) — keeps false positives out
        ACCEPTED = {7: {"Tuesday"}, 9: {"Friday"}, 15: {"Monday"}, 17: {"Thursday"}, 19: {"Saturday"}, 23: {"Thursday"}, 33: {"Saturday"}}
        accepted |= ACCEPTED.get(n, set())
        for acc in [STORY.parent / "ops" / "weekday-accepted.txt", STORY.parent / "process" / "checks" / "weekday-accepted.txt"]:
            if acc.exists():
                for line in acc.read_text(encoding="utf-8").split(chr(10)):
                    if line.startswith(f"{n} |"):
                        accepted |= {x.strip() for x in line.split("|")[1].split(",")}
        bad = [w for w in sorted(words) if FULLDAY[w] not in days and w not in accepted]
        if bad:
            out.append(("WARNING", f"ch {n}", f"text names {', '.join(bad)}; outline dates '{raw}'"))
    return out


def run():
    """Entry point for tools/novel_checks.py: every calendar check of this novel."""
    return check() + weekend_warnings() + row_check() + weekday_text_warnings(121)
