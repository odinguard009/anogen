#!/usr/bin/env python3
"""Genre advisor: checks that every genre and sub-genre the owner named is really in the story plan and in each arc
(NOT per chapter). The list lives in the novel's `input/modules/genres/genres.json`; this tool knows no genre by itself.

Levels (read-only, standard library):
  1. STORY: every entry must have a hit in input/brief.md, input/bible/premise.md or input/outline/series.md.
  2. ARC PLAN: every entry with scope "every_arc" needs `min_hits` matching lines in each planned arc file
     (input/outline/arc-K.md); a "some_arcs" entry (default for sub-genres) needs to appear in `min_arcs` arcs.
  3. ARC WRITTEN: only when ALL chapters of an arc exist, an "every_arc" entry needs at least `min_chapters` chapters
     of that arc with a hit. Arcs still being written are only reported as INFO (no per-chapter nagging).
Entry fields: name, parent (genre name, for a sub-genre), terms (regex words that show it on the page or in the plan;
proxies, not judgement), scope (every_arc | some_arcs), min_hits (default 2), min_arcs (default 1), min_chapters (default 3).
Usage:
  genre_advisor.py                 matrix of genre x arc, plus warnings and advice
  genre_advisor.py --arc K         only arc K (used by engine_state.py arc-complete)
  genre_advisor.py --brief         one line (used by start.py)
  genre_advisor.py add NAME [--parent P] --terms "a,b,c" [--scope some_arcs] [--min-hits N]
Warnings never block a commit; they tell the planner which arc lacks which genre. Exit 0 always (use --strict for 1)."""
import argparse
import json
import re
import sys
from pathlib import Path

from common import ROOT, STORY, OPS, chapter_files, read, load_json, BIBLE, OUTLINE, MODDIR

CFG = MODDIR / "genres" / "genres.json"
OUTLINE = OUTLINE
_brief = STORY / "brief.md"
if not _brief.exists():
    _brief = STORY / "_archive" / "2026-12-27" / "brief.md"
_series = OUTLINE / "series.md"
if not _series.exists():
    _series = STORY / "_archive" / "2026-12-27" / "outline" / "series.md"
_premise = BIBLE / "premise.md"
if not _premise.exists():
    _premise = STORY / "_archive" / "2026-12-27" / "bible" / "premise.md"
STORY_FILES = [_brief, _premise, _series]


def entries():
    return load_json(CFG, {"entries": []}).get("entries", [])


def rx_for(e):
    terms = [t for t in e.get("terms", []) if t]
    return re.compile(r"(?<![A-Za-z])(" + "|".join(terms) + r")", re.I) if terms else None


def arc_files():
    out = {}
    _arc_files = sorted(OUTLINE.glob("arc-*.md")) + sorted((STORY / "_archive" / "2026-12-27" / "outline").glob("arc-*.md"))
    _seen=set(); _af=[]
    for _f in _arc_files:
        if _f.name in _seen: continue
        _seen.add(_f.name); _af.append(_f)
    for f in _af:
        m = re.match(r"arc-(\d+)\.md$", f.name)
        if m:
            out[int(m.group(1))] = f
    return dict(sorted(out.items()))


def arc_range(k, path):
    d = load_json(OPS / "engine.json", {}).get("arcs", {}).get(str(k))
    if d:
        return d["start"], d["end"]
    m = re.search(r"chapters (\d+)-(\d+)", read(path).split("\n", 1)[0])
    return (int(m.group(1)), int(m.group(2))) if m else (None, None)


def hits_in_lines(rx, text):
    return sum(1 for ln in text.split("\n") if rx.search(ln))


def is_block_outline(path):
    """An arc plan that has no chapter lines yet ('Ch N | goal: ...') is a block outline: the Planner expands it to chapter
    lines before its chapters are written (novel rule), so a genre minimum is judged only after that expansion."""
    return not re.search(r"(?m)^Ch\s*\d+\s*\|", read(path))


def analyse(only_arc=None):
    ents = entries()
    warns, info, matrix = [], [], {}
    arcs = arc_files()
    blocks = sorted(k for k, pth in arcs.items() if is_block_outline(pth))
    if blocks:
        info.append(f"arcs {', '.join(map(str, blocks))} are block outlines (no chapter lines yet): genre minimums are checked after the Planner expands them")
    story_text = "\n".join(read(p) for p in STORY_FILES)
    chapters = dict(chapter_files())
    for e in ents:
        rx = rx_for(e)
        name = (e.get("parent", "") + " > " if e.get("parent") else "") + e["name"]
        if rx is None:
            warns.append(f"{name}: no terms listed, the advisor cannot see it (add terms in input/modules/genres/genres.json)")
            continue
        scope = e.get("scope", "some_arcs" if e.get("parent") else "every_arc")
        min_hits = int(e.get("min_hits", 2))
        if only_arc is None and not rx.search(story_text):
            warns.append(f"{name}: not found in brief, premise or series outline (STORY level)")
        row = {}
        for k, path in arcs.items():
            row[k] = hits_in_lines(rx, read(path))
        matrix[name] = row
        for k, n in row.items():
            if (only_arc is not None and k != only_arc) or k in blocks:
                continue
            if scope == "every_arc" and n < min_hits:
                warns.append(f"{name}: arc {k} plan has {n} line(s) with it; minimum {min_hits}")
        if scope == "some_arcs" and only_arc is None and arcs:
            have = sum(1 for k2, n in row.items() if n >= min_hits and k2 not in blocks)
            if have < int(e.get("min_arcs", 1)):
                warns.append(f"{name}: planned in {have} arc(s); minimum {e.get('min_arcs', 1)}")
        if scope == "every_arc":
            need = int(e.get("min_chapters", 3))
            for k, path in arcs.items():
                if only_arc is not None and k != only_arc:
                    continue
                a, b = arc_range(k, path)
                if not a:
                    continue
                have = [n for n in range(a, b + 1) if n in chapters]
                if not have:
                    continue
                carrying = sum(1 for n in have if rx.search(read(chapters[n])))
                if len(have) == b - a + 1:
                    if carrying < need:
                        warns.append(f"{name}: arc {k} is fully written but only {carrying} chapter(s) carry it; minimum {need}")
                else:
                    info.append(f"{name}: arc {k} in progress ({len(have)}/{b - a + 1} written), {carrying} chapter(s) carry it so far")
    return ents, matrix, warns, info


def show(only_arc):
    ents, matrix, warns, info = analyse(only_arc)
    if not ents:
        print("GENRE ADVISOR: input/modules/genres/genres.json has no entries; add the owner's genres with `genre_advisor.py add`.")
        return warns
    arcs = sorted({k for r in matrix.values() for k in r})
    if only_arc is None and arcs:
        print("genre / sub-genre".ljust(34) + "".join(f"A{k}".rjust(5) for k in arcs))
        for name, row in matrix.items():
            print(name[:33].ljust(34) + "".join(str(row.get(k, 0)).rjust(5) for k in arcs))
        print("(number = plan lines in that arc that carry the genre)")
    for w in warns:
        print("WARNING:", w)
    for i in info:
        print("INFO:", i)
    if warns:
        print("ADVICE: for each WARNING add a scene, thread or beat of that genre to the named arc plan (outline/arc-K.md), or change `terms`/`scope` in input/modules/genres/genres.json if the proxy misses it.")
    print(f"GENRE ADVISOR: {len(ents)} genre/sub-genre entries, {len(warns)} warning(s)")
    return warns


def main():
    from common import module_on
    if not module_on("genres") and not (len(sys.argv) > 1 and sys.argv[1] == "add"):
        print("GENRE ADVISOR: this novel has not ordered the 'genres' tool (python3 tools/modules.py on genres). Nothing checked.")
        return
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", nargs="?", default="show")
    ap.add_argument("name", nargs="?")
    ap.add_argument("--arc", type=int)
    ap.add_argument("--brief", action="store_true")
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--parent", default="")
    ap.add_argument("--terms", default="")
    ap.add_argument("--scope", default="")
    ap.add_argument("--min-hits", type=int)
    a = ap.parse_args()
    if a.cmd == "add":
        if not a.name or not a.terms:
            sys.exit("usage: genre_advisor.py add NAME --terms 'a,b,c' [--parent P] [--scope every_arc|some_arcs]")
        d = load_json(CFG, {"_kind": "CONFIG", "entries": []})
        d.setdefault("entries", [])
        CFG.parent.mkdir(parents=True, exist_ok=True)
        d["entries"] = [e for e in d["entries"] if not (e["name"] == a.name and e.get("parent", "") == a.parent)]
        e = {"name": a.name, "terms": [t.strip() for t in a.terms.split(",") if t.strip()]}
        if a.parent:
            e["parent"] = a.parent
        if a.scope:
            e["scope"] = a.scope
        if a.min_hits:
            e["min_hits"] = a.min_hits
        d["entries"].append(e)
        CFG.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        print("added:", a.name)
        if not module_on("genres"):
            import subprocess
            subprocess.run([sys.executable, str(Path(__file__).resolve().parent / "modules.py"), "on", "genres"], env=dict(__import__("os").environ, ANOGEN_NOVEL=ROOT.name))
        return
    if a.brief:
        ents, _, warns, _ = analyse()
        print(f"genre advisor: {len(ents)} entries, {len(warns)} warning(s)" + (" (run tools/genre_advisor.py)" if warns else ""))
        return
    warns = show(a.arc)
    sys.exit(1 if (a.strict and warns) else 0)


if __name__ == "__main__":
    main()
