#!/usr/bin/env python3
"""Battle clarity check (owner order 2026-12-15). Usage: battle_check.py A-B [--enforce] [--novel SLUG]
Rules (input/bible/equipment.md, "Armor look, aura and wing wording"):
 W1 a wing sentence names its owner: "lance", "Exa", "shaft" or "ring" in the same or the previous sentence;
 W2 wings that open must be said to fold ("fold", "shut", "closed", "close") within 4 sentences, and never stay open across a paragraph break;
 W3 a thrust or stab with the lance may not come while the wings are open;
 A1 armor called ("plates ran over", "plate ran over", "plates came") must show an aura sign (frost, cold, lamp, shadow, light) within 3 sentences;
 B1 no decoding figures for body parts or fighters ("hand of the dark", "teeth of the wind", "heart of the night" ...).
Without --enforce it only warns. Exit 1 on ERROR (enforce) so gate.py can block."""
import re
import sys

from common import CHAPTERS

OPEN = re.compile(r"\bwings?\b[^.]*\b(open|opened|opens|sprang|spread|unfolded|swung up|rose|snapped open)\b|\b(open|opened|opens|sprang|unfolded)\b[^.]*\bwings?\b", re.I)
FOLD = re.compile(r"\b(fold|folded|folds|shut|closed|close|closes)\b", re.I)
THRUST = re.compile(r"\b(thrust|drove|stabbed|pushed)\b[^.]*\b(lance|point)\b|\b(lance|point)\b[^.]*\b(went in|went into|pierced|took (him|her|it|the))\b", re.I)
OWNER = re.compile(r"\b(lance|Exa|shaft|ring)\b", re.I)
ARMOR = re.compile(r"\bplates? (ran|came|closed|slid) over\b|\bplates? ran over him\b|\bplates came up\b", re.I)
AURA = re.compile(r"\b(frost|cold|lamp|shadow|light|hum|dim)", re.I)
FIGURE = re.compile(r"\b(hands?|teeth|heart|eyes|breath|fingers|mouth|arms?) of (the )?(dark|night|wind|cold|shadow|storm|void|death)\b", re.I)
# Power-clarity (WARN only): when a fight/action paragraph clearly uses power, ask for call/conduit/cost-limit cues.
POWER_CUE = re.compile(r"\b(Aevaseed|Aevum|Void Chain|relic core|dragon armor|manifested|Unbind|Overbloom|mana surged|mana core|Chill)\b", re.I)
COST_CUE = re.compile(r"\b(cost|drain|drained|strain|strained|toll|limit|cooldown|breath|stamina|mana|focus|Chill|blur|pain|fatigue|backlash|shudder)\b", re.I)
CALL_CUE = re.compile(r"\b(called|call|summon|summoned|manifest|manifested|invoked|invoke|pulled|drew)\b", re.I)


def sentences(par):
    return [s for s in re.split(r"(?<=[.!?\"])\s+", par) if s.strip()]


def check(n):
    f = CHAPTERS / f"chapter-{n:03d}.md"
    if not f.exists():
        return []
    out = []
    for par in f.read_text(encoding="utf-8").split("\n\n"):
        ss = sentences(par)
        open_at = None
        for i, s in enumerate(ss):
            if re.search(r"\bwings?\b", s, re.I) and not OWNER.search(s) and not (i and OWNER.search(ss[i - 1])):
                if not re.search(r"\b(bat|bird|moth|Committee|Discipline|administration|east|west|north|south|kitchen|old|wrong|left|right)\b.{0,12}\bwing|\bwing\b.{0,12}\b(of the (house|building|school))", s, re.I) and not re.search(r"\b(spirit|falcon|Vesper)\b", s, re.I):
                    out.append(f"W1 ch {n}: wing without its owner (lance/Exa): {s[:70]}")
            if OPEN.search(s) and OWNER.search(" ".join(ss[max(0, i - 1):i + 1])) and not re.search(r"\b(closed|shut|folded)\b", s, re.I):
                open_at = i
            elif open_at is not None and FOLD.search(s):
                open_at = None
            if open_at is not None and i > open_at and THRUST.search(s):
                out.append(f"W3 ch {n}: thrust while the wings are open: {s[:70]}")
            if open_at is not None and i - open_at >= 4:
                out.append(f"W2 ch {n}: wings open and never folded: {ss[open_at][:70]}")
                open_at = None
            if ARMOR.search(s):
                if not AURA.search(" ".join(ss[max(0, i - 3):i + 4])):
                    out.append(f"A1 ch {n}: armor called with no aura sign: {s[:70]}")
            if FIGURE.search(s):
                out.append(f"B1 ch {n}: figure for a body part or fighter: {s[:70]}")
        if open_at is not None:
            out.append(f"W2 ch {n}: wings open at the end of a paragraph, no fold: {ss[open_at][:70]}")
        # WARN-only power clarity: strong power cue but no call/cost-limit cue in same paragraph.
        par_text = " ".join(ss)
        if POWER_CUE.search(par_text) and not (COST_CUE.search(par_text) and CALL_CUE.search(par_text)):
            # avoid very short mentions
            if len(par_text) > 120:
                out.append(f"PWR1 ch {n}: power used but call/cost-limit clarity weak: {par_text[:90]}")
    return out


def main():
    a, _, b = sys.argv[1].partition("-")
    lo, hi = int(a), int(b or a)
    enforce = "--enforce" in sys.argv
    bad = 0
    for n in range(lo, hi + 1):
        for line in check(n):
            # PWR1 is advisory WARN until calibrated (plan Fase 3.6)
            is_warn_only = line.startswith("PWR1 ")
            if is_warn_only or not enforce:
                print("WARN: " + line)
            else:
                print("ERROR: " + line)
                bad += 1
    if not bad:
        print(f"battle: ok chapters {lo}-{hi}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
