#!/usr/bin/env python3
"""Publish the cumulative arc files (every format the novel ordered) as downloadable GitHub Release assets.

Usage: release_epub.py K
Requires: gh CLI authenticated, export.py --arc K already run (build_epub.py alone makes only the EPUB).
"""
import os
import subprocess
import sys
from pathlib import Path

from common import OPS, load_json, settings


def run(args, check=True):
    return subprocess.run(args, text=True, capture_output=True, check=check)


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: release_epub.py K")
    k = int(sys.argv[1])
    arcs = load_json(OPS / "engine.json", {}).get("arcs", {})
    arc = arcs.get(str(k))
    if not arc:
        sys.exit(f"arc {k} is not planned")
    if arc.get("status") != "complete":
        sys.exit(f"arc {k} is not complete; release refused")
    conf = settings()
    folder = Path(os.path.expanduser(conf.get("output_dir", "").strip()))
    if not folder:
        sys.exit("output_dir is empty (set it with: novel.py set output_dir PATH)")
    ordered = [x.strip() for x in conf.get("output_formats", "epub").split(",") if x.strip()]
    files = [folder / f"arc-{k}.{x}" for x in ordered]
    missing = [str(f) for f in files if not f.exists()]
    if missing:
        sys.exit("missing output file(s), run export.py first: " + ", ".join(missing))
    tag = f"arc-{k}"
    title = f"{conf.get('title', 'Novel')} - {arc.get('name') or f'Arc {k}'}"
    notes = (f"Cumulative {', '.join(ordered)}, chapters 1-{arc['end']} (Arc {k}: "
             f"{arc.get('name') or k}). Includes all earlier arcs.")
    view = run(["gh", "release", "view", tag], check=False)
    if view.returncode == 0:
        run(["gh", "release", "upload", tag, *map(str, files), "--clobber"])
    else:
        run(["gh", "release", "create", tag, *map(str, files), "--title", title, "--notes", notes])
    url = run(["gh", "release", "view", tag, "--json", "url", "--jq", ".url"]).stdout.strip()
    print(f"RELEASED {tag}: {url}")
    for f in files:
        print(f"ASSET: {f}")


if __name__ == "__main__":
    main()
