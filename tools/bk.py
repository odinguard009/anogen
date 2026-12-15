#!/usr/bin/env python3
"""Bookkeeping for one chapter (owner order 2026-11-30: replace, never append).

Usage: bk.py N SUMMARY_FILE STATE_FILE [--trailer TEXT]   (summary block must start with "## Ch N" and carry a `hook:` tag)
       bk.py N SUMMARY_FILE --keep-state [--trailer TEXT]   (a REWRITE of an old chapter: state.md, the snapshot of the
       newest chapter, is left as it is)
- summaries.md: the '## Ch N' block is REPLACED if it exists, otherwise appended in chapter order.
- state.md: overwritten with STATE_FILE.
- commit and push through save.py; validate 1-N runs and prints errors.
"""
import os
import re
import subprocess
import sys
from pathlib import Path

from common import REPO as ROOT, ROOT as NOVEL, RECORDS  # the active novel (honours --novel and ANOGEN_NOVEL)
TRAILER = os.environ.get("ANOGEN_TRAILER", "")  # the commit trailer lines the running session supplies; empty = none


def replace_summary(text, n, block):
    pat = re.compile(rf"^## Ch {n}\b.*?(?=^## Ch \d+\b|\Z)", re.M | re.S)
    if pat.search(text):
        return pat.sub(lambda m: block.rstrip() + "\n\n", text, count=1)
    return text.rstrip() + "\n\n" + block.rstrip() + "\n"


def main():
    args = sys.argv[1:]
    trailer = TRAILER
    if "--trailer" in args:
        i = args.index("--trailer")
        trailer = args[i + 1]
        del args[i:i + 2]
    keep_state = "--keep-state" in args
    args = [a for a in args if a != "--keep-state"]
    n, sumf = args[:2]
    statef = None if keep_state else args[2]
    block = Path(sumf).read_text(encoding="utf-8").strip()
    if not block.startswith(f"## Ch {n}"):
        sys.exit(f"summary file must start with '## Ch {n}'")
    if "hook:" not in block:
        sys.exit("summary block needs the tag line (hook: ... | open: ... | debts: ... | knows: ... | first-use: ...)")
    sp = RECORDS / "summaries.md"
    sp.parent.mkdir(parents=True, exist_ok=True)
    old = sp.read_text(encoding="utf-8") if sp.exists() else ""
    sp.write_text(replace_summary(old, int(n), block), encoding="utf-8", newline="\n")
    import layout_check
    if statef:
        (RECORDS / "state.md").write_text(layout_check.with_header(Path(statef).read_text(encoding="utf-8"), "process/records/state.md"), encoding="utf-8", newline="\n")
    # E6: validate BEFORE committing; an ERROR stops the save (the files stay written, nothing is committed)
    v = subprocess.run([sys.executable, str(ROOT / "tools" / "validate.py"), f"{n}-{n}"], capture_output=True, text=True, cwd=ROOT)
    errs = [l for l in (v.stdout + v.stderr).splitlines() if "ERROR" in l and "not committed" not in l]
    if errs:
        print("NOT SAVED: validate found errors:", *errs[:5], sep="\n  ")
        sys.exit(1)
    title = block.split("\n")[0].replace(f"## Ch {n}", "").strip(" :-")
    cmd = [sys.executable, str(ROOT / "tools" / "save.py"), f"chapter {n}{' (rewrite)' if keep_state else ''}: {title}"] + (["--trailer", trailer] if trailer else [])
    r = subprocess.run(cmd, capture_output=True, text=True, cwd=ROOT)
    print((r.stdout or "")[-200:], (r.stderr or "")[-200:])
    v = subprocess.run([sys.executable, str(ROOT / "tools" / "validate.py"), f"{n}-{n}"], capture_output=True, text=True, cwd=ROOT).stdout
    print([l for l in v.splitlines() if "ERROR" in l or "VALIDATION" in l][:5])
    # World Architect (owner order 2026-12-15): every 5th chapter run the 0-token world scan and ledger check; every 10th say the pass is due
    if int(n) % 5 == 0:
        for tool in ("world_scan.py", "ledger_check.py"):
            w = subprocess.run([sys.executable, str(ROOT / "tools" / tool), f"{max(1, int(n) - 4)}-{n}"], capture_output=True, text=True, cwd=ROOT)
            print((w.stdout or "").strip()[-1200:])
    # Canon sweep (owner order 2026-12-15, after chapter 1, 9, 10, 11, 14, 20 and 22 carried wrong looks and years): every 10th chapter,
    # re-run the look, fact and cast checks over the last ten chapters. Errors print as CANON SWEEP ERRORS; the Planner logs them.
    if int(n) % 10 == 0:
        lo = max(1, int(n) - 9)
        sweep = []
        for tool, args in (("appearance_check.py", [f"{lo}-{n}"]), ("cast_check.py", [f"{lo}-{n}"]), ("world_check.py", [f"{lo}-{n}"])):
            w = subprocess.run([sys.executable, str(ROOT / "tools" / tool)] + args, capture_output=True, text=True, cwd=ROOT)
            sweep += [l for l in (w.stdout + w.stderr).splitlines() if "ERROR" in l]
        if sweep:
            print(f"CANON SWEEP ERRORS chapters {lo}-{n} (fix before the next chapter):")
            for l in sweep[:20]:
                print("  " + l[:200])
        else:
            print(f"CANON SWEEP OK chapters {lo}-{n}: looks, facts, cast and world checks clean.")
        print(f"WORLD ARCHITECT PASS DUE after chapter {n}: follow roles/world-architect.md (inline, one role at a time).")


if __name__ == "__main__":
    main()
