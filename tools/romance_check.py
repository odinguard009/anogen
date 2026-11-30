#!/usr/bin/env python3
"""Romance check, stage-aware (owner order 2026-11-30; plan in story/bible/romance-plan.md).

Reads story/bible/romance-pairs.json. Checks:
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

from common import STORY, chapter_files, read

CFG = STORY / "bible" / "romance-pairs.json"
NAMES = ("Eden", "Lysette", "Rowan", "Clara", "Felix", "Seraphine", "Valerius", "Ishani")


def load():
    return json.loads(read(CFG, "{}") or "{}")


def has_word(text, w):
    return re.search(r"\b" + re.escape(w) + r"\b", text) is not None


def lower_has(text, words):
    low = text.lower()
    return any(w.lower() in low for w in words)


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
    crush_hits = {c: {} for c in crushes}
    out = []
    last = None
    for n, path in chapter_files():
        last = n
        if lo is not None and n < lo:
            continue
        if hi is not None and n > hi:
            continue
        for para in read(path).split("\n\n"):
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
            # directed crushes
            for key, (start, end) in crushes.items():
                a, b = key.split("->")
                tells = lower_has(p, cfg.get("crush_tells", {}).get(key, []))
                if a in present and b in present and (strong or tells):
                    crush_hits[key][n] = crush_hits[key].get(n, 0) + 1
                    if not (start <= n <= end):
                        out.append(("WARNING", f"ch {n}",
                                    f"crush tell {a}->{b} outside its window ({start}-{end})"))
            crush_pairs = {tuple(sorted(k.split("->"))) for k in crushes}
            # partner beats
            for pname, (x, y) in pairs.items():
                if x in present and y in present and (strong or (obj and len(present) == 2)):
                    partner_beats[pname][n] = partner_beats[pname].get(n, 0) + 1
            # cross cues between non-partners
            if strong and len(present) == 2:
                x, y = present
                if (y not in partners.get(x, [])) and (y not in friends.get(x, [])) \
                        and tuple(sorted((x, y))) not in crush_pairs:
                    out.append(("WARNING", f"ch {n}",
                                f"romance cue with {x} and {y}, not partners, friends or a directed crush: check it reads as friendship"))
    # milestones
    for m in milestones:
        pn, by = m["pair"], int(m["by"])
        if hi is not None and by > hi:
            continue
        if lo is not None and by < lo:
            continue
        found = False
        for k in partner_beats.get(pn, {}):
            if k <= by:
                found = True
                break
        if not found:
            out.append(("WARNING", f"plan {pn}", f"milestone missing: {m['what']} (due by ch {by})"))
    # gaps for partner pairs once active
    for pname, beats in partner_beats.items():
        if not beats or last is None:
            continue
        start = min(beats)
        for k in range(start, last - 8):
            if not any(k <= c < k + 10 for c in beats):
                out.append(("WARNING", f"ch {k}-{k + 9}", f"no beat for {pname} in ten chapters"))
                break
    # outline coverage
    outline_lines = []
    for f in sorted((STORY / "outline").glob("arc-*.md")):
        for line in read(f).split(chr(10)):
            mm = re.match(r"^Ch (\d+) \|", line)
            if mm:
                outline_lines.append((int(mm.group(1)), line))
    for pname, (x, y) in pairs.items():
        start = int(active.get(pname, 1))
        for k in range(0, len(outline_lines), 10):
            win = [w for w in outline_lines[k:k + 10] if w[0] >= start]
            if not win:
                continue
            if not any(x in l and y in l for _, l in win):
                out.append(("WARNING", f"outline ch {win[0][0]}-{win[-1][0]}",
                            f"no outline line names both {x} and {y} in this window"))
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
