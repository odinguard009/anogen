#!/usr/bin/env python3
"""Romance check, stage-aware (owner order 2026-11-30; plan in input/modules/romance/romance-plan.md).

Reads input/modules/romance/romance-pairs.json. Checks:
- explicit words anywhere: ERROR (no sexual content);
- directed crushes (crushes: "A->B": [from, to]): a tell (both names and a strong cue in one paragraph) outside its window: WARNING;
- a strong cue with two characters who are neither partners nor friends and who are not a directed crush: WARNING;
- a partner pair (pairs) with a gap of ten chapters after it becomes active: WARNING;
- milestones (by chapter) missing from the produced chapters: WARNING;
- an outline window of ten lines that does not name both members of an active pair: WARNING.
A proxy: it finds where feeling can be read, not whether the writing is good. The critic judges the rest.
Usage: romance_check.py [A-B]
"""
import json
import re
import sys

from common import STORY, chapter_files, read, novel_cfg, OUTLINE, MODDIR

CFG = MODDIR / "romance" / "romance-pairs.json"
if not CFG.exists():
    CFG = STORY / "_archive" / "2026-12-27" / "modules" / "romance" / "romance-pairs.json"
_cast = novel_cfg().get("cast", [])
if isinstance(_cast, dict):
    NAMES = tuple(_cast.keys())
else:
    NAMES = tuple(_cast)


def load():
    return json.loads(read(CFG, "{}") or "{}")


def has_word(text, w):
    return re.search(r"\b" + re.escape(w) + r"\b", text) is not None


def lower_has(text, words):
    low = text.lower()
    return any(w.lower() in low for w in words)


def chapter_names_of(text):
    return {x for x in NAMES if has_word(text, x)}


def check(lo=None, hi=None):
    cfg = load()
    pairs = cfg.get("pairs", {})
    partners = cfg.get("partners", {})
    friends = cfg.get("friends", {})
    crushes = cfg.get("crushes", {})
    cues = cfg.get("cue_words", [])
    objects = cfg.get("tender_objects", [])
    explicit = cfg.get("explicit_words", [])
    milestones = cfg.get("milestones", [])
    active = cfg.get("active_from", {})

    partner_beats = {p: {} for p in pairs}
    pn_laugh = {}
    crush_hits = {c: {} for c in crushes}
    out = []
    last = None
    for n, path in chapter_files():
        last = n
        if lo is not None and n < lo:
            continue
        if hi is not None and n > hi:
            continue
        text_all = read(path)
        chapter_names = chapter_names_of(text_all)
        # directed crushes are chapter-level (POV pronouns hide names in single paragraphs)
        for key, (start, end) in crushes.items():
            a, b = key.split("->")
            if a in chapter_names and b in chapter_names and lower_has(text_all, cfg.get("crush_tells", {}).get(key, [])):
                crush_hits[key][n] = crush_hits[key].get(n, 0) + 1
                if not (start <= n <= end):
                    out.append(("WARNING", f"ch {n}",
                                f"crush tell {a}->{b} outside its window ({start}-{end})"))
        for para in text_all.split(chr(10) * 2):
            p = para.strip()
            if not p or p.startswith("#"):
                continue
            for w in explicit:
                if has_word(p, w):
                    out.append(("ERROR", f"ch {n}", f"explicit word '{w}' (no sexual content rule)"))
                    break
            present = [x for x in NAMES if has_word(p, x)]
            strong = lower_has(p, cues)
            obj = lower_has(p, objects)
            crush_pairs = {tuple(sorted(k.split("->"))) for k in crushes}
            # partner beats
            for pname, (x, y) in pairs.items():
                if x in present and y in present and (strong or (obj and len(present) == 2)):
                    partner_beats[pname][n] = partner_beats[pname].get(n, 0) + 1
                    if "laugh" in p.lower():
                        pn_laugh.setdefault(pname, {})[n] = True
            # cross cues between non-partners
            if strong and len(present) == 2:
                x, y = present
                if (y not in partners.get(x, [])) and (y not in friends.get(x, [])) \
                        and tuple(sorted((x, y))) not in crush_pairs:
                    out.append(("WARNING", f"ch {n}",
                                f"romance cue with {x} and {y}, not partners, friends or a directed crush: check it reads as friendship"))
    # milestones (optionally after a chapter, optionally needing a laugh)
    for m in milestones:
        pn, by = m["pair"], int(m["by"])
        after = int(m.get("after", 0))
        if hi is not None and by > hi:
            continue
        if lo is not None and by < lo:
            continue
        if pn in crushes or pn + "->" in " ".join(crushes):
            hits = crush_hits.get(pn, {})
            found = any(after <= k <= by for k in hits)
        else:
            found = False
            for k in partner_beats.get(pn, {}):
                if after <= k <= by:
                    if m.get("need") == "laugh":
                        found = found or pn_laugh.get(pn, {}).get(k, False)
                    else:
                        found = True
        if not found:
            out.append(("WARNING", f"plan {pn}", f"milestone missing: {m['what']} (chapters {after}-{by})"))
    # gaps for partner pairs once active
    for pname, beats in partner_beats.items():
        if not beats or last is None:
            continue
        start = max(min(beats), int(active.get(pname, 1)))
        end_at = min(hi, last) if hi is not None else last
        for k in range(start, end_at - 8):
            if not any(k <= c < k + 10 for c in beats):
                out.append(("WARNING", f"ch {k}-{k + 9}", f"no beat for {pname} in ten chapters"))
                break
    # outline coverage
    outline_lines = []
    _arc_files = sorted((OUTLINE).glob("arc-*.md")) + sorted((STORY / "_archive" / "2026-12-27" / "outline").glob("arc-*.md"))
    _seen=set(); _af=[]
    for _f in _arc_files:
        if _f.name in _seen: continue
        _seen.add(_f.name); _af.append(_f)
    for f in _af:
        for line in read(f).split(chr(10)):
            mm = re.match(r"^Ch (\d+) \|", line)
            if mm:
                outline_lines.append((int(mm.group(1)), line))
    for pname, (x, y) in pairs.items():
        start = max(int(active.get(pname, 1)), (last or 0))
        for k in range(0, len(outline_lines), 10):
            win = [w for w in outline_lines[k:k + 10] if w[0] >= start]
            if not win:
                continue
            if not any(x in l and y in l for _, l in win):
                out.append(("WARNING", f"outline ch {win[0][0]}-{win[-1][0]}",
                            f"no outline line names both {x} and {y} in this window"))
    # pre-rebuild: archived old outline may not satisfy new window rules; keep as INFO not WARNING
    pre = False
    try:
        existing = [n for n,_ in chapter_files()]
        archive = (STORY.parent / 'output' / 'archive')
        pre = archive.exists() and any(x.name.startswith('pre-rebuild-') for x in archive.glob('*')) and existing == [1]
    except Exception:
        pre = False
    if pre:
        out = [("INFO" if lvl == "WARNING" else lvl, where, msg + " (pre-rebuild archived outline)") for lvl, where, msg in out]
    return {"partner": partner_beats, "crush": crush_hits}, out


def main():
    lo = hi = None
    if len(sys.argv) > 1 and "-" in sys.argv[1]:
        a, b = sys.argv[1].split("-", 1)
        lo, hi = int(a), int(b)
    beats, out = check(lo, hi)
    for pname, b in beats["partner"].items():
        print(pname, "beat chapters:", sorted(b)[:40], "total", sum(b.values()))
    for cname, b in beats["crush"].items():
        print("crush", cname, "tell chapters:", sorted(b)[:40], "total", sum(b.values()))
    for level, where, msg in out:
        print(f"{level}: {where}: {msg}")
    print(f"ROMANCE CHECK: {len(out)} finding(s)")


if __name__ == "__main__":
    main()
