#!/usr/bin/env python3
"""Run the same checks as the two GitHub workflows (Quality Check + tests) on this machine, before anything is pushed.

Usage: ci.py [--full] [--novel SLUG]
  default   validate + reveal guard for every novel (or --novel), policy check, layout of the template and every novel,
            setting audit, docs check: about 20 seconds.
  --full    also tools/test_tools.py (about 90 seconds). save.py adds it by itself when tools/, engine/ or templates/ changed.
Exit 0 = CI would be green. Exit 1 = it would be red; the failing step and its first ERROR lines are printed.
Lines that only say a chapter is not yet recorded or committed (the record step of bk.py) are not failures here, as in gate.py."""
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
PY = sys.executable
RECORD_STEP = ("no summary in summaries.md", "not committed")


def run(args):
    r = subprocess.run([PY, *args], capture_output=True, text=True, cwd=REPO)
    return r.returncode, (r.stdout + r.stderr)


def steps(full, only):
    novels = [only] if only else sorted(p.name for p in (REPO / "novels").glob("*") if p.is_dir() and (p / "input").is_dir())
    out = []
    for s in novels:
        out.append((f"validate {s}", ["tools/validate.py", "--novel", s]))
        out.append((f"reveal guard {s}", ["tools/reveal_guard.py", "--novel", s]))
        out.append((f"layout {s}", ["tools/layout_check.py", "--dir", f"novels/{s}"]))
    out += [("policy check", ["tools/policy_check.py"]), ("layout template", ["tools/layout_check.py", "--dir", "templates/novel"]),
            ("setting audit", ["tools/setting_audit.py"] + (["--novel", only] if only else [])), ("docs check", ["tools/docs_check.py"]),
            ("sync master canon", ["tools/sync_master_canon.py", "--check"]),
            ("writer context pack not truncated", ["tools/context_pack.py", "--part", "full", "--peek"] + (["--novel", only] if only else []))]
    if full:
        out.append(("tool tests", ["tools/test_tools.py"]))
    return out


def run_all(full=False, only=None, quiet=False):
    """Return the names of the failing steps (empty list = CI would be green)."""
    failed = []
    for name, args in steps(full, only):
        code, text = run(args)
        if name.startswith("writer context"):  # the pack text itself contains the word ERROR; only the exit code and PACK WARNING count
            errs = [l[:200] for l in text.splitlines() if "PACK WARNING" in l or l.startswith("ERROR:")] or ["context pack failed"]
        else:
            errs = [l for l in text.splitlines() if ("ERROR" in l or "FAIL" in l) and not any(x in l for x in RECORD_STEP)]
        bad = code != 0 and (errs or not name.startswith("validate"))
        print(f"{'FAIL' if bad else 'ok  '} {name}")
        if bad:
            failed.append(name)
            for l in (errs or text.strip().splitlines()[-3:])[:6]:
                print("     " + l[:220])
    return failed


def main():
    full = "--full" in sys.argv
    only = sys.argv[sys.argv.index("--novel") + 1] if "--novel" in sys.argv else None
    failed = run_all(full, only)
    print("CI: " + ("GREEN, safe to push" if not failed else f"RED ({len(failed)} failing: {', '.join(failed)})"))
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
