#!/usr/bin/env python3
"""Feel check (owner order 2026-11-30): counts the light, smile-carrying lines in each chapter.

A smile line is either:
- dialogue by a comic voice (story/bible/comedy-voices.json) that carries a marker (a dry reversal, a deadpan answer,
  an exclamation) or a lexicon object (hat, almond, ladle...); or
- a narration paragraph that carries a lexicon object.
Eden is never a comic voice: he stays flat. This is a PROXY: it finds lines that can carry a smile, not whether a
line is funny. The critic still judges the wit.

Rules (WARNING, a human decides):
- a chapter with no smile line;
- six consecutive chapters with fewer than three smile lines in total.
Read-only. Usage: feel_check.py [A-B]
"""
import json
import re
import sys

from common import STORY, chapter_files, read

CFG = STORY / "bible" / "comedy-voices.json"


def load():
    return json.loads(read(CFG, "{}") or "{}")


def count_chapter(text, voices, lexicon, markers=()):
    n = 0
    for para in text.split("\n\n"):
        p = para.strip()
        if not p or p.startswith("#") or p.startswith("*"):
            continue
        is_dialogue = p.startswith('"') or p.startswith("“")
        has_lex = any(re.search(r"\b" + re.escape(w) + r"s?\b", p, re.I) for w in lexicon)
        has_mark = any(m in p for m in markers)
        voiced = is_dialogue and any(re.search(r"\b" + re.escape(v) + r"\b", p) for v in voices)
        if (voiced and (has_mark or has_lex)) or (not is_dialogue and has_lex):
            n += 1
    return n


def check(lo=None, hi=None):
    cfg = load()
    voices = cfg.get("voices", [])
    lexicon = cfg.get("lexicon", [])
    markers = cfg.get("markers", [])
    rows = []
    for n, path in chapter_files():
        if lo is not None and n < lo:
            continue
        if hi is not None and n > hi:
            continue
        rows.append((n, count_chapter(read(path), voices, lexicon, markers)))
    out = []
    for n, c in rows:
        if c == 0:
            out.append(("WARNING", f"ch {n}", "no smile line (feel check)"))
    for i in range(len(rows) - 5):
        window = rows[i:i + 6]
        total = sum(c for _, c in window)
        if total < 3:
            out.append(("WARNING", f"ch {window[0][0]}-{window[-1][0]}",
                        f"six chapters with {total} smile line(s) in total"))
    return rows, out


def main():
    lo = hi = None
    if len(sys.argv) > 1 and "-" in sys.argv[1]:
        a, b = sys.argv[1].split("-", 1)
        lo, hi = int(a), int(b)
    rows, out = check(lo, hi)
    print("chapter smile-line counts:")
    print(" ".join(f"{n}:{c}" for n, c in rows))
    for level, where, msg in out:
        print(f"{level}: {where}: {msg}")
    print(f"FEEL CHECK: {len(out)} warning(s)")


if __name__ == "__main__":
    main()
