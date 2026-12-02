#!/usr/bin/env python3
"""AI-tell check (owner order 2026-12-02): runs the vendored avoid-ai-writing detector (engine/avoid-ai-writing/) on chapters.

Usage: ai_tells.py N-M | N | path.md ...   [--lang CODE] [--novel SLUG]     Exit 1 when there is an ERROR.
Only for English stories (the patterns are English); other languages get one NOTE and exit 0 (E5).
The detector skips text inside quotation marks, so dialogue and a character's own voice are exempt.
ERROR  : any finding of severity "high" (e.g. "tapestry", "testament to", "not just X, it was Y"), or a detector score of SCORE_FAIL or more.
WARNING: findings of lower severity (shown, never block): read them in the cold read and fix narration by hand.
Needs Node (`node`). If Node is missing: one NOTE, exit 0 (the check cannot run; the writer reads the P0 and P1 lists in
engine/avoid-ai-writing/references/patterns.md by hand and says so in the record). A clean scan proves nothing; read the chapter (E7).
Style pack wins on any conflict (E7). Rules for fiction: engine/ai-tells.md. Standard library only."""
import json
import shutil
import subprocess
import sys
from pathlib import Path

from common import CHAPTERS, REPO, LATIN_LANGS, chapter_files, story_language

DETECT = REPO / "engine" / "avoid-ai-writing" / "scripts" / "detect.js"
SCORE_FAIL = 25


def targets(args):
    out = []
    for a in args:
        if a.endswith(".md"):
            out.append((0, Path(a)))
        elif "-" in a:
            lo, hi = a.split("-", 1)
            out += [(n, p) for n, p in chapter_files() if int(lo) <= n <= int(hi)]
        else:
            out.append((int(a), CHAPTERS / f"chapter-{int(a):03d}.md"))
    return out


def scan(path):
    r = subprocess.run(["node", str(DETECT), "--file", str(path), "--context", "general", "--source-mode", "rendered-markdown"], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError((r.stderr or r.stdout).strip()[:200])
    return json.loads(r.stdout)


def main():
    args = sys.argv[1:]
    lang = story_language()
    if "--lang" in args:
        i = args.index("--lang")
        lang = args[i + 1].lower()
        del args[i:i + 2]
    if lang != "en":
        print(f"NOTE: the AI-tell check is English-only; story language is {LATIN_LANGS.get(lang, lang)} ({lang}), so it is skipped.")
        return 0
    if not shutil.which("node") or not DETECT.exists():
        print("NOTE: node or the vendored detector is missing; the AI-tell check did not run. Read the P0 and P1 lists in engine/avoid-ai-writing/references/patterns.md by hand and say so in the record.")
        return 0
    files = targets(args) if args else chapter_files()
    errors = warns = 0
    for n, p in files:
        if not p.exists():
            print(f"ERROR ch {n}: no file {p}")
            errors += 1
            continue
        try:
            d = scan(p)
        except (RuntimeError, ValueError) as e:
            print(f"NOTE ch {n}: detector failed ({e}); the AI-tell check did not run for this file.")
            continue
        where = f"ch {n}:" if n else f"{p}:"
        for it in d.get("issues", []):
            hi = it.get("severity") == "high"
            print(f"{'ERROR' if hi else 'WARNING'} {where} {it.get('type')}: \"{str(it.get('text'))[:70]}\"" + (f" (try: {it['suggestion']})" if it.get("suggestion") else ""))
            errors += hi
            warns += not hi
        if d.get("score", 0) >= SCORE_FAIL and not any(it.get("severity") == "high" for it in d.get("issues", [])):
            print(f"ERROR {where} detector score {d['score']} ({d.get('label')}) is at or above {SCORE_FAIL}")
            errors += 1
    print(f"AI TELLS: {errors} error(s), {warns} warning(s) in {len(files)} file(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
