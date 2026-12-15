#!/usr/bin/env python3
"""Partial GitHub release: cumulative chapters 1..N as the novel's ordered formats (EPUB and DOCX).

Owner order 2026-12-15: a release every 10 chapters, and every release starts again from chapter 1.
Usage: release_upto.py N
Never overwrites: if the tag chapters-1-N already exists the script stops (hard stop: no clobber, no tag deletion).
Requires: gh CLI authenticated, the commit pushed to origin (the release points at HEAD's commit).
"""
import subprocess
import sys
from pathlib import Path

from common import OUT, settings

TOOLS = Path(__file__).resolve().parent


def run(args, check=True):
    return subprocess.run(args, text=True, capture_output=True, check=check)


def main():
    if len(sys.argv) != 2 or not sys.argv[1].isdigit() or int(sys.argv[1]) < 1:
        sys.exit("usage: release_upto.py N")
    n = int(sys.argv[1])
    tag = f"chapters-1-{n}"
    if run(["gh", "release", "view", tag], check=False).returncode == 0:
        sys.exit(f"release {tag} already exists; refused (never overwritten)")
    st = settings()
    ordered = [x.strip() for x in st.get("output_formats", "epub").split(",") if x.strip()]
    exp = subprocess.run([sys.executable, str(TOOLS / "export.py"), "--upto", str(n), "--formats", ",".join(ordered)])
    if exp.returncode != 0:
        sys.exit("export failed; nothing released")
    files = [OUT / f"chapters-1-{n}.{x}" for x in ordered]
    missing = [str(f) for f in files if not f.exists()]
    if missing:
        sys.exit("missing output file(s): " + ", ".join(missing))
    sha = run(["git", "rev-parse", "HEAD"]).stdout.strip()
    title = f"{st['title']} - chapters 1-{n}"
    notes = (f"Cumulative {', '.join(ordered)}, chapters 1-{n}. Partial release (arc 1 in progress); "
             f"the arc release comes when the arc is complete.")
    run(["gh", "release", "create", tag, *map(str, files), "--target", sha, "--title", title, "--notes", notes])
    url = run(["gh", "release", "view", tag, "--json", "url", "--jq", ".url"]).stdout.strip()
    print(f"RELEASED {tag}: {url}")
    for f in files:
        print(f"ASSET: {f}")


if __name__ == "__main__":
    main()
