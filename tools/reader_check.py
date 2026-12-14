#!/usr/bin/env python3
"""Reader check: is the chapter easy to FOLLOW, not only easy to read? (owner order 2026-12-10, writing standard section J)

  reader_check.py N        check chapter N (or N-M); prints the measures and a WARN for each band missed; exit 0
  reader_check.py N --strict   exit 1 when any band is missed (for a batch stop; never used to fix text by script)

Measures (bands from the owner's two reference novels, input/research of the novel):
  sentence mean (9-16 words; owner order 2026-12-15), tiny paragraphs of 6 words or fewer (at most 35%), runs of 4+ tiny paragraphs (at most 1),
  glue words but/so/because/then (at least 5 per 1000 words), thought words in narration (at least 1 per 180 narration
  words; the references: about 1 per 130; ours before 2026-12-10: 1 per 256), silence lines ("He said nothing.", "Nothing.", "Not a ripple.") (at most 1),
  paperwork words (at most 3 per 1000), machine-part kinds per scene (at most 3), one device named with two words in one
  scene (wire/line/rope), direction words (at most 8 per 1000).
HONEST LIMITS: these are proxies. A thought line is found by words such as wanted, planned, guessed, maybe, good, bad,
a question in narration; a chapter can pass every band and still be hard to follow. Reading the chapter with the
5-second test (can a first-time reader say who, where, what matters, what the hero wants?) stays mandatory.
Standard library only. Never use the numbers to cut or join sentences by script."""
import re
import sys

from common import CHAPTERS, DRAFTS, read

GLUE = re.compile(r"\b(but|so|because|then)\b", re.I)
THOUGHT = re.compile(r"\b(wanted|wants|needed|plan|planned|guess|guessed|probably|maybe|perhaps|thought|wondered|decided|"
                     r"meant|hoped|realized|understood|liked|disliked|did not like|stupid|annoying|useful|clever|odd|"
                     r"good\.|bad sign|filed|noticed)\b", re.I)
SILENCE = re.compile(r"^(?:(?:He|She|[A-Z][a-z]+|They|No one|Nobody|Neither of them)\s+(?:said nothing|did not (?:answer|speak|move|reply|look))[^.]*\.|"
                     r"Nothing\.|No one spoke\.|Nobody spoke\.|Not [^.]{1,30}\.)$")
PAPER = re.compile(r"\b(stamps?|forms?|registers?|signatures?|signed|seals?|sealed|files?|filed|cop(?:y|ies)|ledgers?|"
                   r"requisitions?|reports?|clerks?|permits?|warrants?)\b", re.I)
PARTS = ("wire", "line", "rope", "cable", "crank", "pulley", "post", "lock", "lever", "hatch", "chain", "hook", "shaft",
         "drain", "valve", "bracket", "latch", "wheel", "pole", "rail", "grate", "pipe", "frame", "lattice")
SYN = (("wire", "line", "rope", "cable"),)
DIRS = re.compile(r"\b(left|right|behind|above|below|beneath|under|across|far side|near side|between|beside|in front of|"
                  r"north|south|east|west|corner|edge)\b", re.I)


def text_of(n):
    c, d = CHAPTERS / f"chapter-{n:03d}.md", DRAFTS / f"ch-{n:03d}.md"
    return read(d) if d.exists() else (read(c) if c.exists() else "")


def measure(text):
    lines = [p.strip() for p in text.split("\n\n") if p.strip()]
    paras = [p for p in lines if not p.startswith("#") and p != "* * *"]
    scenes = [s for s in re.split(r"\n\s*\* \* \*\s*\n", text) if s.strip()]
    words = sum(len(p.split()) for p in paras) or 1
    sents = [s for p in paras for s in re.split(r"(?<=[.!?])\s+", p) if s.split()]
    tiny = [len(p.split()) <= 6 for p in paras]
    runs, run = 0, 0
    for x in tiny + [False]:
        if x:
            run += 1
        else:
            runs += run >= 4
            run = 0
    narr = [re.sub(r'["“][^"”]*["”]', "", p) for p in paras]
    narr_words = sum(len(x.split()) for x in narr) or 1
    thoughts = sum(len(THOUGHT.findall(x)) + x.count("?") for x in narr)
    silence = sum(1 for p in paras if SILENCE.match(p))
    kinds = []
    swaps = 0
    for s in scenes:
        low = s.lower()
        kinds.append(sum(1 for w in PARTS if re.search(r"\b" + w + r"s?\b", low)))
        for group in SYN:
            if sum(1 for w in group if re.search(r"\b" + w + r"s?\b", low)) >= 2:
                swaps += 1
    return {
        "words": words,
        "sentence mean": round(sum(len(s.split()) for s in sents) / max(len(sents), 1), 1),
        "tiny paragraphs %": round(100 * sum(tiny) / max(len(paras), 1)),
        "runs of 4+ tiny paragraphs": runs,
        "glue per 1000": round(1000 * len(GLUE.findall(" ".join(narr))) / words, 1),
        "narration words per thought": round(narr_words / max(thoughts, 1)),
        "silence lines": silence,
        "paperwork per 1000": round(1000 * len(PAPER.findall(text)) / words, 1),
        "max machine-part kinds in a scene": max(kinds) if kinds else 0,
        "scenes naming one device two ways": swaps,
        "direction words per 1000": round(1000 * len(DIRS.findall(text)) / words, 1),
    }


BANDS = {   # calibrated 2026-12-10 on the two references' ch 101+ (most of their chapters pass; ours mostly do not)
    "sentence mean": (9, 16),
    "tiny paragraphs %": (None, 35),
    "runs of 4+ tiny paragraphs": (None, 1),
    "glue per 1000": (5, None),
    "narration words per thought": (None, 180),
    "silence lines": (None, 1),
    "paperwork per 1000": (None, 3),
    "max machine-part kinds in a scene": (None, 3),
    "scenes naming one device two ways": (None, 0),
    "direction words per 1000": (None, 8),
}


def warnings(m):
    out = []
    for k, (lo, hi) in BANDS.items():
        v = m[k]
        if lo is not None and v < lo:
            out.append(f"WARN {k} {v} (band: at least {lo})")
        if hi is not None and v > hi:
            out.append(f"WARN {k} {v} (band: at most {hi})")
    return out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    a, _, b = args[0].partition("-")
    lo, hi = int(a), int(b or a)
    missed = 0
    for n in range(lo, hi + 1):
        t = text_of(n)
        if not t:
            continue
        m = measure(t)
        w = warnings(m)
        missed += bool(w)
        print(f"ch {n}: " + "; ".join(f"{k} {v}" for k, v in m.items()))
        for x in w:
            print("  " + x)
    print(f"reader check: {missed} chapter(s) outside a band in {lo}-{hi} (guide only; read the chapter)")
    sys.exit(1 if missed and "--strict" in sys.argv else 0)


if __name__ == "__main__":
    main()
