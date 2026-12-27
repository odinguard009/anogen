#!/usr/bin/env python3
"""Chapter card check: the five planning fields of an outline row (owner order 2026-12-15, Planner).
Contract: reads input/outline/arc-*.md rows `Ch N | ... | htype: X | ...` (full cards only, rows with htype) and checks the fields that
link a chapter to the rest of the book: turn, thread, reveal, new, stakes. Single-scene detail stays in the logic card
(process/records/scene-logic-checklist.md); this tool never duplicates it.

  card_check.py            check every arc file of the active novel (or --novel SLUG); exit 1 on any ERROR

Fields (all required on a full card; values never contain ' | '):
  turn:    `X -> Y`, two different states (what is true before and after the chapter). No turn = padding.
  thread:  `main` or A/B/C plus a step (`open`, `hold`, `turn`, `pay`), comma separated, for example `A open, C hold`.
           Order per letter: open first, then hold/turn any number of times, then pay; at most three letters per arc.
           An opened letter not paid by the arc's last row is a WARNING (E13 rule 29: pay in this arc or the next).
  reveal:  `none` or reveal-guard ids touched by this chapter; every id must exist and the chapter number must be at least
           its first_allowed (input/rules/reveal-guard.json).
  new:     `none` or `names: a, b; terms: x`. A [bracket, group] counts as one name (a roll read aloud).
           More than card_new_names_max names (default 3) or card_new_terms_max terms (default 2) is a WARNING (info dump).
  stakes:  what is lost if the goal fails, at least four words.
A row with none of the five fields is a WARNING unless the novel sets "card": {"card_required": true} in input/rules/text-guard.json
(then it is an ERROR); a row with only some of them is always an ERROR.
Also: a name listed as new must not appear in any earlier card (ERROR); the first card that touches a reveal id ending in _first_use needs `new` not none (ERROR);
load rule: two or more new terms plus more than two plants plus a romance beat is a WARNING (too much for one chapter).
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import RULES, STORY, load_json  # noqa: E402

REQUIRED = ("turn", "thread", "reveal", "new", "stakes")
STEPS = {"open", "hold", "turn", "pay"}
LETTERS = {"A", "B", "C"}


def parse_row(line):
    m = re.match(r"Ch (\d+) \|(.*)$", line)
    if not m:
        return None
    fields = {}
    for part in m.group(2).split(" | "):
        k, sep, v = part.strip().partition(": ")
        if sep:
            fields[k.strip().lower()] = v.strip()
    return int(m.group(1)), fields


def _count_new(value):
    """names and terms counts of a `new:` value; a [bracket group] counts as one name."""
    names = terms = 0
    for seg in value.split(";"):
        seg = seg.strip()
        if seg.lower().startswith("names:"):
            body = re.sub(r"\[[^\]]*\]", "X", seg[6:])
            names += len([x for x in body.split(",") if x.strip()])
        elif seg.lower().startswith("terms:"):
            terms += len([x for x in seg[6:].split(",") if x.strip()])
    return names, terms


def card_problems(text, name="outline", pins=None, limits=None):
    """Return [(level, message)] for every full card in `text`."""
    pins = pins or {}
    limits = limits or {}
    names_max_default = int(limits.get("card_new_names_max", 3))
    names_max_by = limits.get("card_new_names_max_by_chapter", {}) or {}
    terms_max = int(limits.get("card_new_terms_max", 2))
    required = bool(limits.get("card_required", False))
    out, state, rows, seen, touched, terms_seen = [], {}, 0, "", set(), set()
    for line in text.splitlines():
        row = parse_row(line)
        if not row or "htype" not in row[1]:
            continue
        n, f = row
        rows += 1
        before = seen
        seen += "\n" + " ".join(v for v in f.values())
        missing = [k for k in REQUIRED if not f.get(k)]
        if missing:
            out.append(("ERROR" if (required or len(missing) < len(REQUIRED)) else "WARNING", f"{name}: ch {n} card lacks {', '.join(missing)}"))
            continue
        a, _, b = f["turn"].partition("->")
        if not b or len(a.strip()) < 3 or len(b.strip()) < 3 or a.strip().lower() == b.strip().lower():
            out.append(("ERROR", f"{name}: ch {n} turn must be `X -> Y` with two different states (a chapter that turns nothing is padding)"))
        if len(f["stakes"].split()) < 4:
            out.append(("ERROR", f"{name}: ch {n} stakes must say what is lost if the goal fails (at least four words)"))
        for item in [x.strip() for x in f["thread"].split(",") if x.strip()]:
            parts = item.split()
            key, step = (parts + [""])[0], (parts + [""])[1] if len(parts) > 1 else ""
            if key == "main" and step in STEPS:
                continue
            if key not in LETTERS or step not in STEPS or len(parts) != 2:
                out.append(("ERROR", f"{name}: ch {n} thread item {item!r} must be `main STEP` or `A|B|C STEP` (STEP: open, hold, turn, pay)"))
                continue
            cur = state.get(key)
            if step == "open":
                if cur is not None:
                    out.append(("ERROR", f"{name}: ch {n} thread {key} is opened twice"))
                state[key] = "open"
            elif cur is None:
                out.append(("ERROR", f"{name}: ch {n} thread {key} {step}s before it is opened"))
            elif cur == "paid":
                out.append(("ERROR", f"{name}: ch {n} thread {key} {step}s after it was paid"))
            elif step == "pay":
                state[key] = "paid"
        if len(state) > 3:
            out.append(("ERROR", f"{name}: ch {n} opens a fourth side thread (max three per arc, E13)"))
        rv = f["reveal"].strip()
        if rv.lower() != "none":
            for rid in [x.strip() for x in rv.split(",") if x.strip()]:
                if rid not in pins:
                    out.append(("ERROR", f"{name}: ch {n} reveal id {rid!r} is not in reveal-guard.json"))
                elif n < pins[rid]:
                    out.append(("ERROR", f"{name}: ch {n} touches reveal {rid!r} before its first_allowed chapter {pins[rid]}"))
        nw = f["new"].strip()
        if nw.lower() != "none":
            nn, nt = _count_new(nw)
            for seg in nw.split(";"):
                if seg.strip().lower().startswith("names:"):
                    for nm in [x.strip() for x in re.sub(r"[\[\]]", "", seg.strip()[6:]).split(",") if x.strip()]:
                        if re.search(r"\b" + re.escape(nm) + r"\b", before, re.I):
                            out.append(("ERROR", f"{name}: ch {n} lists {nm!r} as new but an earlier card already names it"))
            for seg in nw.split(";"):
                if seg.strip().lower().startswith("terms:"):
                    for tm in [x.strip().lower() for x in seg.strip()[6:].split(",") if x.strip()]:
                        if tm in terms_seen:
                            out.append(("ERROR", f"{name}: ch {n} lists term {tm!r} as new but an earlier card already declared it"))
                        terms_seen.add(tm)
            names_max = int(names_max_by.get(str(n), names_max_default))
            if nn > names_max:
                out.append(("WARNING", f"{name}: ch {n} introduces {nn} names (limit {names_max}): spread them over more chapters"))
            if nt > terms_max:
                out.append(("WARNING", f"{name}: ch {n} introduces {nt} terms (limit {terms_max}): teach fewer things per chapter"))
        firsts = [x.strip() for x in rv.split(",") if x.strip().endswith("_first_use") and x.strip() not in touched]
        touched.update(x.strip() for x in rv.split(","))
        if firsts and nw.lower() == "none":
            out.append(("ERROR", f"{name}: ch {n} touches a first-use reveal, so `new` must name what the reader meets first (not none)"))
        nterms = _count_new(nw)[1] if nw.lower() != "none" else 0
        plants = [x for x in f.get("plants", "").split(";") if x.strip() and x.strip().lower() != "none"]
        romance = f.get("romance", "none").strip().lower()
        if nterms >= 2 and len(plants) > 2 and not romance.startswith("none"):
            out.append(("WARNING", f"{name}: ch {n} carries {nterms} new terms, {len(plants)} plants and a romance beat: too much for one chapter"))
    if rows:
        for key, st in sorted(state.items()):
            if st != "paid":
                out.append(("WARNING", f"{name}: thread {key} is opened but not paid by the last card (E13 rule 29: pay in this arc or the next)"))
    return out


def load_pins():
    data = load_json(RULES / "reveal-guard.json", {})
    return {e["id"]: int(e.get("first_allowed", 0)) for e in data.get("entries", [])}


def main(argv):
    pins = load_pins()
    limits = (load_json(RULES / "text-guard.json", {}) or {}).get("card", {})
    errs = warns = 0
    _arc_files = sorted((STORY / "outline").glob("arc-*.md")) + sorted((STORY / "_archive" / "2026-12-27" / "outline").glob("arc-*.md"))
    _seen=set(); _af=[]
    for _f in _arc_files:
        if _f.name in _seen: continue
        _seen.add(_f.name); _af.append(_f)
    for f in _af:
        for level, msg in card_problems(f.read_text(encoding="utf-8"), f.name, pins, limits):
            print(f"{level}: {msg}")
            errs += level == "ERROR"
            warns += level == "WARNING"
    print(f"CARD CHECK: {errs} error(s), {warns} warning(s)")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
