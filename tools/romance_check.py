#!/usr/bin/env python3
"""Romance check (owner order 2026-11-30): pair beats, cross cues, explicit words, planned milestones.

Reads story/bible/romance-pairs.json. A pair beat is a paragraph where both names of a planned pair appear with a cue word.
Checks:
- explicit words anywhere: ERROR (no sexual content rule);
- a romance cue in a paragraph with two characters who are not partners: WARNING (keeps teasing from reading as romance);
- a planned milestone missing from the produced chapters: WARNING;
- a ten-chapter window with no beat for a pair that is already on the page: WARNING.
A proxy: it finds where feeling can be read, not whether the writing is good. Usage: romance_check.py [A-B]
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


def check(lo=None, hi=None):
    cfg = load()
    pairs = cfg.get("pairs", {})
    partners = cfg.get("partners", {})
    cues = [c.lower() for c in cfg.get("cue_words", [])]
    objects = [o.lower() for o in cfg.get("tender_objects", [])]
    explicit = cfg.get("explicit_words", [])
    milestones = cfg.get("milestones", [])
    friends = cfg.get("friends", {})
    flirts = [f.lower() for f in cfg.get("non_partner_flirt", [])]
    beats = {p: {} for p in pairs}
    first_seen = {}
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
            strong = any(c in p.lower() for c in cues)
            obj = any(o in p.lower() for o in objects)
            present = [x for x in NAMES if has_word(p, x)]
            for fl in flirts:
                if fl in p.lower() and any(x in present for x in NAMES):
                    out.append(("WARNING", f"ch {n}", f"romance-coded line '{fl}' from a character who is not a partner: check the speaker and the target"))
                    break
            if strong or obj:
                for pname, (x, y) in pairs.items():
                    if x in present and y in present and (len(present) == 2 or strong):
                        beats[pname][n] = beats[pname].get(n, 0) + 1
                        first_seen.setdefault(pname, n)
            if strong and len(present) == 2 and present[1] not in partners.get(present[0], []) and present[1] not in friends.get(present[0], []):
                out.append(("WARNING", f"ch {n}",
                            f"romance cue with {present[0]} and {present[1]}, not partners: check it reads as friendship"))
    outline_lines = []
    for f in sorted((STORY / "outline").glob("arc-*.md")):
        for line in read(f).split(chr(10)):
            mm = re.match(r"^Ch (\d+) \|", line)
            if mm:
                outline_lines.append((int(mm.group(1)), line))
    active = cfg.get("active_from", {})
    for pname, (x, y) in pairs.items():
        start = int(active.get(pname, 1))
        for k in range(0, len(outline_lines), 10):
            win = [w for w in outline_lines[k:k + 10] if w[0] >= start]
            if not win:
                continue
            if win and not any(x in l and y in l for _, l in win):
                out.append(("WARNING", f"outline ch {win[0][0]}-{win[-1][0]}", f"no outline line names both {x} and {y} in this window"))
    for m in milestones:
        pn, by = m["pair"], int(m["by"])
        if (hi is None or by <= hi) and (lo is None or by >= lo) and not beats.get(pn):
            out.append(("WARNING", f"plan {pn}", f"milestone missing: {m['what']} (due by ch {by}); no beat in produced chapters"))
    for pname, b in beats.items():
        if pname not in first_seen or last is None:
            continue
        for k in range(first_seen[pname], last - 8):
            if not any(k <= c < k + 10 for c in b):
                out.append(("WARNING", f"ch {k}-{k + 9}", f"no beat for {pname} in ten chapters"))
                break
    return beats, out


def main():
    lo = hi = None
    if len(sys.argv) > 1 and "-" in sys.argv[1]:
        a, b = sys.argv[1].split("-", 1)
        lo, hi = int(a), int(b)
    beats, out = check(lo, hi)
    for pname, b in beats.items():
        print(pname, "beat chapters:", sorted(b)[:40], "total", sum(b.values()))
    for level, where, msg in out:
        print(f"{level}: {where}: {msg}")
    print(f"ROMANCE CHECK: {len(out)} finding(s)")


if __name__ == "__main__":
    main()
