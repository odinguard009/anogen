#!/usr/bin/env python3
"""THE gate for one chapter: promote a draft into chapters/ only if every check passes (quality over speed).

Usage: gate.py N [--novel SLUG]   (reads process/drafts/ch-NNN.md of the active novel)
       gate.py N --check          (checks chapters/chapter-NNN.md in place; changes nothing)
Method: the old chapter is kept in memory, the draft is written in its place, the checks run on the chapter file.
Checks: canon check with automatic repair of known wrong names (chapter_canon.py --fix; meta words and POV flags block), strict chapter checker (no ISSUE), cast/canon/N13 (cast_check.py), rhythm and duplicates (rhythm_check.py), calendar (calendar_check.py), scene logic card (scene_logic_check.py; required from `scene_logic_from`; all three at full strength for the chapter being promoted), rewrite guard, romance check, world check (ERROR), language-rule check (lang_check.py: ERROR; id and en only), AI-tell check (ai_tells.py: ERROR; en only, needs node), epigraph check (epigraph_check.py), format check (format_check.py: merged scene breaks, cut sentences), battle clarity (battle_check.py: lance wings, armor aura, body-part figures), reveal guard 1-N,
validate N-N (ERROR; includes debts, genre, canon and the setting audit).
If any check fails the old chapter is written back and nothing changes. Prints one RESULT line.
"""
import subprocess
import sys
from pathlib import Path

from common import REPO as ROOT, ROOT as NOVEL, CHAPTERS, DRAFTS  # the active novel (honours --novel and ANOGEN_NOVEL)
from common import module_on


def run(args):
    return subprocess.run([sys.executable] + args, capture_output=True, text=True, cwd=ROOT)


# Record-step checks: validate flags a missing summary and an uncommitted chapter until bk.py has run; they are not gate failures.
RECORD_STEP = ("no summary in summaries.md", "not committed")


def extra_gates(n):
    out = []
    for name, args in (("world", ["tools/world_check.py", f"{n}-{n}"]), ("language rules", ["tools/lang_check.py", f"{n}-{n}"]), ("AI tells", ["tools/ai_tells.py", f"{n}-{n}"]), ("introductions", ["tools/intro_check.py", f"{n}"]), ("epigraph", ["tools/epigraph_check.py", f"{n}"]), ("format", ["tools/format_check.py", f"{n}-{n}", "--enforce"]), ("battle clarity", ["tools/battle_check.py", f"{n}-{n}", "--enforce"]), ("cast and N13", ["tools/cast_check.py", f"{n}-{n}", "--enforce"]), ("appearance canon", ["tools/appearance_check.py", f"{n}-{n}"]), ("rhythm and duplicates", ["tools/rhythm_check.py", f"{n}-{n}", "--enforce"]), ("calendar", ["tools/calendar_check.py", f"{n}-{n}", "--enforce"]), ("scene logic", ["tools/scene_logic_check.py", f"{n}-{n}", "--enforce"]), ("reveal", ["tools/reveal_guard.py", f"1-{n}"]),
                       ("validate", ["tools/validate.py", f"{n}-{n}"])):
        r = run(args)
        if r.returncode != 0:
            lines = [l for l in (r.stdout + r.stderr).splitlines() if "ERROR" in l and not any(x in l for x in RECORD_STEP)]
            if name == "validate" and not lines:
                continue  # only record-step messages
            if not lines:
                lines = (r.stdout + r.stderr).strip().splitlines()[-1:]
            out.append(f"{name}: " + "; ".join(lines[:3]))
    return out


def check_only(n):
    target = CHAPTERS / f"chapter-{n:03d}.md"
    if not target.exists():
        sys.exit(f"no chapter: {target}")
    strict = run(["tools/check_chapter.py", str(target), "--strict"]).stdout
    problems = [l for l in strict.splitlines() if "ISSUE" in l] + extra_gates(n)
    if problems:
        sys.exit("RESULT: FAIL chapter %d\n%s" % (n, "\n".join(problems)))
    print(f"RESULT: PASS chapter {n}")


def main():
    n = int(sys.argv[1])
    if "--check" in sys.argv:
        return check_only(n)
    draft = DRAFTS / f"ch-{n:03d}.md"
    target = CHAPTERS / f"chapter-{n:03d}.md"
    if not draft.exists():
        sys.exit(f"no draft: {draft}")
    old = target.read_bytes() if target.exists() else None
    new = draft.read_text(encoding="utf-8").replace("\r\n", "\n")
    target.write_text(new, encoding="utf-8", newline="\n")
    problems = []
    # canon check with automatic repair of known wrong names (owner order 2026-12-08): repairs are printed, flags block promotion
    canon = run(["tools/chapter_canon.py", f"{n}", "--fix"])
    for line in canon.stdout.splitlines():
        if line.startswith("ERROR") or line.startswith("FIXED"):
            print(line)
    if canon.returncode != 0:
        problems.append("canon check: " + (canon.stdout.strip().splitlines() or ["failed"])[-2])
    strict = run(["tools/check_chapter.py", str(target), "--strict"]).stdout
    problems += [l for l in strict.splitlines() if "ISSUE" in l]
    import tempfile
    with tempfile.NamedTemporaryFile("wb", suffix=".md", delete=False) as tmp:
        tmp.write(old if old is not None else b"")
        old_copy = tmp.name
    guard = run(["tools/rewrite_diff.py", str(n), str(target), old_copy, "--rewrite"])
    Path(old_copy).unlink(missing_ok=True)
    if guard.returncode != 0:
        tail = (guard.stdout + guard.stderr).strip().splitlines()
        problems.append("rewrite guard: " + (tail[-1] if tail else "failed"))
    rom = run(["tools/romance_check.py", f"1-{n}"]).stdout if module_on("romance") else ""
    hits = [l for l in rom.splitlines() if l.startswith("ERROR") or f"ch {n}:" in l]
    if hits:
        problems.append("romance: " + hits[0])
    problems += extra_gates(n)
    if problems:
        if old is None:
            target.unlink()
        else:
            target.write_bytes(old)
        sys.exit("not promoted:\n" + "\n".join(problems))
    draft.unlink()
    print(f"RESULT: PASS chapter {n} promoted ({len(new.split())} words)")


if __name__ == "__main__":
    main()
