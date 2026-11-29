#!/usr/bin/env python3
"""Publish the cumulative arc EPUB as a downloadable GitHub Release asset.

Usage: release_epub.py K
Requires: gh CLI authenticated, build_epub.py --arc K already run.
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
        sys.exit("brief.md output_dir is empty")
    epub = folder / f"arc-{k}.epub"
    if not epub.exists():
        sys.exit(f"missing EPUB: {epub}")
    tag = f"arc-{k}"
    title = f"{conf.get('title', 'Novel')} - {arc.get('name') or f'Arc {k}'}"
    notes = (f"Cumulative EPUB, chapters 1-{arc['end']} (Arc {k}: "
             f"{arc.get('name') or k}). Includes all earlier arcs.")
    view = run(["gh", "release", "view", tag], check=False)
    if view.returncode == 0:
        run(["gh", "release", "upload", tag, str(epub), "--clobber"])
    else:
        run(["gh", "release", "create", tag, str(epub), "--title", title, "--notes", notes])
    url = run(["gh", "release", "view", tag, "--json", "url", "--jq", ".url"]).stdout.strip()
    print(f"RELEASED {tag}: {url}")
    print(f"ASSET: {epub}")


if __name__ == "__main__":
    main()
