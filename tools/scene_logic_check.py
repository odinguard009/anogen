#!/usr/bin/env python3
"""Scene logic check: every detail has a reason (owner order 2026-12-09, engine/writing-standard.md section I).

  scene_logic_check.py N          check chapter N (or N-M); prints findings; exit 1 on any ERROR
  scene_logic_check.py N --enforce  same, and a missing card is an ERROR for chapters from `scene_logic_from`

The writer fills a logic card per chapter in process/drafts/cards/ch-NNN-logic.md (template:
process/records/scene-logic-checklist.md, section A) BEFORE drafting. This tool checks that:
  1. the card exists (required from the chapter number `scene_logic_from` in input/rules/text-guard.json;
     an older chapter is checked only when it has a card),
  2. every scene block has every required field filled (not empty, not "TBD"); since 2026-12-10 (owner, D1-D7) the card also has
     Want (what the hero wants in the scene), Map (the opening picture), Camera (whose eyes), Machine (the one device, max three parts, or 'none'),
  3. every "Present" and "Props" line says "because <reason>" AND "without: <what the scene loses if it is cut>"
     (rule 40, the subtraction test: a reason to be there is not a function; "without: nothing" is an ERROR),
  4. each present person and each prop named on the card appears in the chapter text, and a PROP appears at
     least twice (a prop that is named once did nothing); a deliberate one-mention plant says "plant: ch N".
It cannot judge whether a reason is good. Reading the chapter with the Beat Justification Test
(checklist section B) stays mandatory.
"""
import re
import sys
from pathlib import Path

from common import CHAPTERS, DRAFTS, RULES, load_json, read

FIELDS = ("purpose", "want", "why now", "location and time", "map", "camera", "present", "props", "machine", "chain", "dialogue", "close", "terms", "risk")
EMPTY = {"", "tbd", "todo", "?", "-", "n/a", "..."}


def card_path(n):
    return DRAFTS / "cards" / f"ch-{n:03d}-logic.md"


def parse(text):
    """Return a list of scene dicts: field -> list of bullet lines (the first line is the inline value)."""
    scenes, cur, field = [], None, None
    for raw in text.splitlines():
        line = raw.rstrip()
        if re.match(r"^\s*#{1,4}\s*scene\b", line, re.I) or re.match(r"^\s*scene\s*\d*\s*:?\s*$", line, re.I):
            cur = {"_name": line.strip("# ").strip()}
            scenes.append(cur)
            field = None
            continue
        if cur is None:
            continue
        m = re.match(r"^\s*[-*]\s*([A-Za-z ]+?)\s*:\s*(.*)$", line)
        if m and m.group(1).strip().lower() in FIELDS:
            field = m.group(1).strip().lower()
            cur[field] = [m.group(2).strip()] if m.group(2).strip() else []
        elif field and re.match(r"^\s{2,}[-*]\s+\S", line):
            cur[field].append(re.sub(r"^\s*[-*]\s+", "", line).strip())
    return scenes


def lead(item):
    return re.split(r"\s+because\s+", item, maxsplit=1, flags=re.I)[0].strip(" .")


def check(n, enforce):
    out = []
    chap = CHAPTERS / f"chapter-{n:03d}.md"
    draft = DRAFTS / f"ch-{n:03d}.md"
    text = (draft if draft.exists() else chap).read_text(encoding="utf-8").lower() if (draft.exists() or chap.exists()) else ""
    start = int((load_json(RULES / "text-guard.json", {}) or {}).get("scene_logic_from", 10 ** 6))
    card = card_path(n)
    if not card.exists():
        if enforce and n >= start:
            out.append(f"ERROR ch {n}: no scene logic card ({card.as_posix()}); fill it before drafting (checklist section A)")
        return out
    scenes = parse(read(card))
    if not scenes:
        return [f"ERROR ch {n}: card has no 'Scene' block"]
    for i, sc in enumerate(scenes, 1):
        for f in FIELDS:
            vals = [v for v in sc.get(f, []) if v.strip().lower() not in EMPTY]
            if not vals:
                out.append(f"ERROR ch {n} scene {i}: field '{f}' is empty")
        for f in ("present", "props"):
            for item in sc.get(f, []):
                if item.strip().lower() in EMPTY or item.strip().lower().startswith("none"):
                    continue
                if not re.search(r"\bbecause\b", item, re.I):
                    out.append(f"ERROR ch {n} scene {i}: '{item[:50]}' in {f} has no 'because <reason>'")
                    continue
                m = re.search(r"\bwithout\s*:\s*(.+)$", item, re.I)
                if not m or m.group(1).strip().lower().strip(" .") in EMPTY | {"nothing", "none", "no change", "nothing changes"}:
                    out.append(f"ERROR ch {n} scene {i}: '{lead(item)[:50]}' in {f} has no 'without: <what is lost>' (rule 40: a thing that changes nothing is cut)")
                elif len(re.findall(r"\w+", m.group(1))) <= 3:
                    out.append(f"ERROR ch {n} scene {i}: '{lead(item)[:50]}' in {f} has a 'without:' of three words or fewer (\"{m.group(1).strip()}\"): say what concretely breaks, not \"no hook\" or \"no scene\" (rule 40)")
                name = lead(item).lower()
                key = name.split()[0] if f == "present" else name
                if text and key and key not in text:
                    out.append(f"ERROR ch {n} scene {i}: '{lead(item)}' is on the card but never appears in the chapter text")
                elif f == "props" and text and key and len(re.findall(re.escape(key), text)) < 2 and not re.search(r"\bplant\s*:", item, re.I):
                    out.append(f"ERROR ch {n} scene {i}: prop '{lead(item)}' appears only once in the chapter: it does nothing; cut it, make it act, or mark 'plant: ch N'")
        chain = " ".join(sc.get("chain", []))
        if chain and "->" not in chain and "→" not in chain and "none" not in chain.lower():
            out.append(f"ERROR ch {n} scene {i}: chain must be written as A -> B -> C -> result (or 'none: <why no mechanism>')")
    return out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    a, _, b = args[0].partition("-")
    lo, hi = int(a), int(b or a)
    enforce = "--enforce" in sys.argv
    errs = []
    for n in range(lo, hi + 1):
        errs += check(n, enforce)
    for e in errs:
        print(e)
    print(f"scene logic: {len(errs)} error(s) in chapters {lo}-{hi}")
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
