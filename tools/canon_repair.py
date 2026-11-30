#!/usr/bin/env python3
"""Move weekend outline dates to Monday-Friday (owner decision 2026-11-30), keeping chapter order.

Rules: a weekend start moves to the next Monday; a weekend end moves to the previous Friday; a range never ends before it starts;
chapter start dates never go backwards. Holiday lines (19 Dec - 3 Jan) and the Lantern Ball / Founders' Day (12 Dec, 12 Jun) are left alone.
Usage: canon_repair.py [--apply]   (default: dry run, prints each change)
"""
import datetime
import re
import sys

import canon_dates as cd

HOLIDAY = re.compile(r"\b(19|2\d|3[01]) Dec|\b[1-3] Jan\b")
EXCEPT = re.compile(r"\b12 (Dec|Jun)\b")


def parse_span(seg, n):
    """Return (start, end, pr) dates from a date field, or None."""
    pr = re.search(r"PR (\d+)", seg)
    body = re.sub(r"PR \d+", "", seg)
    toks = cd.TOKEN.findall(body)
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
    dates = []
    for (wd, d, _), mo in zip(toks, months):
        y = cd.year_for(n, pr.group(1) if pr else None, mo)
        if y is None:
            return None
        dates.append(datetime.date(y, cd.MI[mo], int(d)))
    start = dates[0]
    end = dates[-1] if len(dates) == 2 else dates[0]
    return start, end, (pr.group(1) if pr else None)


def fmt(start, end, pr):
    def one(d):
        return f"{d.day} {cd.MON[d.month - 1]}"
    if start == end:
        s = one(start)
    elif start.month == end.month:
        s = f"{start.day} to {end.day} {cd.MON[end.month - 1]}"
    else:
        s = f"{one(start)} to {one(end)}"
    return s + (f" PR {pr}" if pr else "")


def repaired(seg, n, prev_start):
    if HOLIDAY.search(seg):
        return None
    if cd.weekend_exempt(n, seg):
        return None  # holiday, Lantern Ball, Founders' Day parade, Winter Rotation (see canon_dates.weekend_exempt)
    span = parse_span(seg, n)
    if span is None:
        return None
    start, end, pr = span
    if start.weekday() >= 5:
        start = start + datetime.timedelta(days=7 - start.weekday())
    if prev_start and start < prev_start:
        start = prev_start
        if start.weekday() >= 5:
            start = start + datetime.timedelta(days=7 - start.weekday())
    if end.weekday() >= 5:
        end = end - datetime.timedelta(days=end.weekday() - 4)
    if end < start:
        end = start
    return fmt(start, end, pr)


def run(apply=False):
    changes = []
    for f in cd.outline_files():
        lines = cd.read(f).split(chr(10))
        prev = None
        for i, line in enumerate(lines):
            m = cd.LINE.match(line)
            if not m:
                continue
            n = int(m.group(2))
            seg = m.group(3).strip()
            if n >= 101 and "PR " not in seg:
                continue
            new = repaired(seg, n, prev)
            def _nowd(x):
                return re.sub(r"\b(Mon|Tue|Wed|Thu|Fri|Sat|Sun) ", "", x)
            if new is not None and _nowd(new) != _nowd(seg):
                changes.append((n, seg, new))
                if apply:
                    lines[i] = m.group(1) + cd.label(new, n) + m.group(4)
                seg = new
            span = parse_span(seg, n)
            if span:
                prev = span[0]
        if apply:
            (cd.STORY / "outline" / f.name).write_text(chr(10).join(lines), encoding="utf-8")
    return changes


if __name__ == "__main__":
    ch = run("--apply" in sys.argv)
    for n, a, b in ch:
        print(f"ch {n}: '{a}' -> '{b}'")
    print(f"{len(ch)} change(s){' applied' if '--apply' in sys.argv else ' (dry run)'}")
