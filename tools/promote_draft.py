#!/usr/bin/env python3
"""Promote a rewritten chapter draft into chapters/ only if every gate passes (owner setting: quality over speed).

Usage: promote_draft.py N   (reads ops/rewrite-drafts/ch-NNN.md of the active novel)
Method: the old chapter is kept in memory, the draft is written in its place, the gates run on the chapter file.
Gates: strict chapter checker (no ISSUE), rewrite guard in rewrite mode (no ERROR), romance check (no finding).
If any gate fails the old chapter is written back and nothing changes.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NOVEL = ROOT / "novels" / (ROOT / "novels" / "ACTIVE").read_text().strip()


def run(args):
    return subprocess.run([sys.executable] + args, capture_output=True, text=True, cwd=ROOT)


def main():
    n = int(sys.argv[1])
    draft = NOVEL / "ops" / "rewrite-drafts" / f"ch-{n:03d}.md"
    target = NOVEL / "chapters" / f"chapter-{n:03d}.md"
    if not draft.exists():
        sys.exit(f"no draft: {draft}")
    old = target.read_bytes() if target.exists() else None
    new = draft.read_text(encoding="utf-8").replace("\r\n", "\n")
    target.write_text(new, encoding="utf-8", newline="\n")
    problems = []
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
    rom = run(["tools/romance_check.py", f"1-{n}"]).stdout
    hits = [l for l in rom.splitlines() if l.startswith("ERROR") or f"ch {n}:" in l]
    if hits:
        problems.append("romance: " + hits[0])
    if problems:
        if old is None:
            target.unlink()
        else:
            target.write_bytes(old)
        sys.exit("not promoted:\n" + "\n".join(problems))
    draft.unlink()
    run(["tools/engine_state.py", "rereview", str(n)])
    print(f"promoted chapter {n}: {len(new.split())} words")


if __name__ == "__main__":
    main()
