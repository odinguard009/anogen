#!/usr/bin/env python3
"""Epigraph gate step (owner order 2026-12-15): a chapter that has a line `Ch N | "quote" - source` in input/outline/epigraphs.md
must carry that quote right under its title as a `> ` blockquote. Usage: epigraph_check.py N [--novel SLUG]. Exit 1 on a missing or changed quote."""
import re
import sys

from common import CHAPTERS, ROOT


def planned(n):
    f = ROOT / "input" / "outline" / "epigraphs.md"
    if not f.exists():
        return ""
    for line in f.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\s*(?:[-*]\s*)?Ch\.?\s*(\d+)\s*\|\s*(.+)$", line)
        if m and int(m.group(1)) == n:
            return m.group(2).strip()
    return ""


def arc_start(n):
    import json
    f = ROOT / "process" / "engine.json"
    if not f.exists():
        return False
    arcs = json.loads(f.read_text(encoding="utf-8")).get("arcs", {})
    return any(isinstance(a, dict) and a.get("start") == n for a in arcs.values())


def main():
    n = int(sys.argv[1])
    want = planned(n)
    if not want:
        if arc_start(n):
            print(f"ERROR: ch {n}: first chapter of an arc has no planned epigraph; add `Ch {n} | \"quote\" - source` to input/outline/epigraphs.md")
            return 1
        print(f"epigraph: none planned for chapter {n}")
        return 0
    f = CHAPTERS / f"chapter-{n:03d}.md"
    lines = f.read_text(encoding="utf-8").splitlines()
    quote = " ".join(l[1:].strip() for l in lines[1:6] if l.startswith(">"))
    if quote.replace("  ", " ") != want:
        print(f"ERROR: ch {n}: epigraph planned in epigraphs.md is missing or changed; put exactly `> {want}` under the title")
        return 1
    print(f"epigraph: ok chapter {n}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
