#!/usr/bin/env python3
"""Canon check for chapter text, with automatic repair of known name errors (owner order 2026-12-08).

Runs after every chapter is written (gate.py calls it on the promoted text) and on demand:
  chapter_canon.py N        check chapter N (or N-M) in place; prints findings; exit 1 on any ERROR
  chapter_canon.py N --fix  apply the automatic repairs first, then check; every repair is printed and logged

Rules come from the novel's input/rules/text-guard.json:
  canon_fix     list of {wrong, right, why}: whole-phrase replacements that are always wrong (a canon name
                written with the wrong surname or title). These are repaired automatically.
  meta_words    regexes that must never appear in chapter prose (author words, knowledge-stage labels).
                Reported as ERROR; the writer rewrites the sentence by hand.
  pov_words     words that break the close third-person narration when used outside quoted speech
                (we, us, our). Reported as ERROR; the writer rewrites the sentence by hand.

The automatic repair replaces only the exact phrases in canon_fix. It never cuts a sentence and never
changes a word the list does not name. Quoted speech is repaired too (a character may say a wrong name
in the story, but the name is still the wrong one, so it is fixed everywhere in the text).
"""
import json
import re
import sys
from pathlib import Path

from common import CHAPTERS, RULES, load_json  # the active novel (ANOGEN_NOVEL / --novel via common)

LOG_NAME = "canon-repairs"  # repairs are appended to the novel's process/decisions.md by the caller


def cfg():
    return load_json(RULES / "text-guard.json", {}) or {}


def narration(line):
    """The line with quoted speech removed (quotes may be straight or curly)."""
    return re.sub(r"[\"“][^\"”]*[\"”]", " ", line)


def apply_fixes(text, fixes):
    """Return (new_text, [(wrong, right, count)]). Whole-phrase, case-sensitive, only the listed phrases."""
    report = []
    for fx in fixes:
        wrong, right = fx["wrong"], fx["right"]
        pat = r"(?<![A-Za-z])" + re.escape(wrong) + r"(?![A-Za-z])"
        text, k = re.subn(pat, right, text)
        if k:
            report.append((wrong, right, k))
    return text, report


def find_flags(text, c):
    """List of (line_no, message) that must be fixed by hand."""
    out = []
    meta = [re.compile(p) for p in c.get("meta_words", [])]
    pov = c.get("pov_words", [])
    pov_rx = re.compile(r"(?<![A-Za-z])(" + "|".join(re.escape(w) for w in pov) + r")(?![A-Za-z])", re.I) if pov else None
    for i, line in enumerate(text.splitlines(), 1):
        if i == 1 and line.startswith("#"):
            continue  # the heading is not prose
        for rx in meta:
            m = rx.search(line)
            if m:
                out.append((i, f"meta word '{m.group(0)}' in prose: rewrite the sentence in the story's own words"))
        if pov_rx:
            m = pov_rx.search(narration(line))
            if m:
                out.append((i, f"narration uses '{m.group(0)}' (close third person): rewrite with the character's name or 'he/she'"))
    return out


def chapter_numbers(spec):
    if "-" in spec:
        a, b = spec.split("-", 1)
        return range(int(a), int(b) + 1)
    return [int(spec)]


def run(spec, fix=False, log=None):
    c = cfg()
    errors = 0
    for n in chapter_numbers(spec):
        path = CHAPTERS / f"chapter-{n:03d}.md"
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        new, report = apply_fixes(text, c.get("canon_fix", []))
        if fix and report:
            path.write_text(new, encoding="utf-8", newline="\n")
            text = new
            for wrong, right, k in report:
                line = f"ch {n}: repaired '{wrong}' -> '{right}' x{k}"
                print("FIXED " + line)
                if log is not None:
                    log.append(line)
        elif report:
            for wrong, right, k in report:
                errors += 1
                print(f"ERROR ch {n}: wrong name '{wrong}' x{k} (canon: '{right}'); run with --fix")
        for ln, msg in find_flags(text, c):
            errors += 1
            print(f"ERROR ch {n} line {ln}: {msg}")
    print(f"CANON CHAPTER CHECK {spec}: {errors} error(s)")
    return errors


def main(argv):
    if not argv:
        sys.exit(__doc__)
    spec = argv[0]
    fix = "--fix" in argv
    errors = run(spec, fix=fix)
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main(sys.argv[1:])
