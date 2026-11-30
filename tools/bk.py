#!/usr/bin/env python3
"""Bookkeeping for one chapter (owner order 2026-11-30: replace, never append).

Usage: bk.py N WORDS SCORES SUMMARY_FILE STATE_FILE
- summaries.md: the '## Ch N' block is REPLACED if it exists, otherwise appended in chapter order.
- state.md: overwritten with STATE_FILE.
- run log, commit and push through log_run.py and save.py; validate 1-N runs and prints errors.
"""
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NOVEL = ROOT / "novels" / (ROOT / "novels" / "ACTIVE").read_text().strip()
BIBLE = NOVEL / "story" / "bible"
TRAILER = os.environ.get("ANOGEN_TRAILER", "")  # the commit trailer lines the running session supplies; empty = none


def replace_summary(text, n, block):
    pat = re.compile(rf"^## Ch {n}\b.*?(?=^## Ch \d+\b|\Z)", re.M | re.S)
    if pat.search(text):
        return pat.sub(lambda m: block.rstrip() + "\n\n", text, count=1)
    return text.rstrip() + "\n\n" + block.rstrip() + "\n"


def main():
    n, words, scores, sumf, statef = sys.argv[1:6]
    block = Path(sumf).read_text(encoding="utf-8").strip()
    if not block.startswith(f"## Ch {n}"):
        sys.exit(f"summary file must start with '## Ch {n}'")
    sp = BIBLE / "summaries.md"
    sp.write_text(replace_summary(sp.read_text(encoding="utf-8"), int(n), block), encoding="utf-8", newline="\n")
    (BIBLE / "state.md").write_text(Path(statef).read_text(encoding="utf-8"), encoding="utf-8", newline="\n")
    subprocess.run([sys.executable, str(ROOT / "tools" / "log_run.py"), "--chapter", n, "--words", words, "--scores", scores], capture_output=True)
    title = block.split("\n")[0].replace(f"## Ch {n}", "").strip(" :-")
    r = subprocess.run([sys.executable, str(ROOT / "tools" / "save.py"), f"chapter {n}: {title}", "--trailer", TRAILER], capture_output=True, text=True)
    print((r.stdout or "")[-200:], (r.stderr or "")[-200:])
    v = subprocess.run([sys.executable, str(ROOT / "tools" / "validate.py"), f"1-{n}"], capture_output=True, text=True).stdout
    print([l for l in v.splitlines() if "ERROR" in l or "VALIDATION" in l][:5])


if __name__ == "__main__":
    main()
