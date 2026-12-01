#!/usr/bin/env python3
"""Docs check (owner order 2026-12-01: Anogen must be understandable to any AI). Read-only, standard library.

Checks every backticked file path in the entry and role docs (AGENTS.md, CLAUDE.md, roles/, engine/*.md, docs/standard.md)
and reports:
  ERROR  a path that exists nowhere (not in the factory, not in the active novel folder): a broken or old name
  ERROR  an old layout name (story/, ops/, out/, chapters/ outside a novel's output folder, schedule.py)
A path such as input/novel.md is resolved inside novels/<active>/ (the novel's own folder), as AGENTS.md says.
Exit 1 on any ERROR. Usage: docs_check.py"""
import re
import sys
from pathlib import Path

from common import REPO, ROOT

DOCS = [REPO / "AGENTS.md", REPO / "CLAUDE.md"] + sorted((REPO / "roles").glob("*.md")) + sorted((REPO / "engine").glob("*.md")) + [REPO / "docs" / "standard.md"]
FACTORY = ["", "tools", "engine", "roles", "docs", "templates/novel", "tests", ".github/workflows"]
NOVEL = ["", "input", "process", "output"]
OLD = re.compile(r"(^|/)(story|ops|out|schedule\.py|chapters)(/|$)")
SKIP = re.compile(r"[<>*]|\.\.\.|^novels/|^chapter-|\bNNN\b|\bK\b|\bN\b")


def resolve(p):
    for f in FACTORY:
        if (REPO / f / p).exists():
            return True
    if ROOT != REPO:
        for f in NOVEL:
            if (ROOT / f / p).exists() or (ROOT / f / p.split("/", 1)[-1]).exists() and "/" in p:
                return True
        if (ROOT / p).exists():
            return True
    return False


def main():
    errs = []
    checked = 0
    for d in DOCS:
        if not d.is_file():
            continue
        for i, line in enumerate(d.read_text(encoding="utf-8").splitlines(), 1):
            for m in re.finditer(r"`([^`\s]+\.(?:py|md|json|sh|txt|yml))`", line):
                p = m.group(1)
                if SKIP.search(p):
                    continue
                checked += 1
                where = f"{d.relative_to(REPO)}:{i}"
                if OLD.search(p) and not p.startswith("docs/"):
                    errs.append(f"ERROR {where}: old layout name `{p}` (new names: input/, process/, output/, tools/schedule.py was removed)")
                    continue
                if not resolve(p):
                    errs.append(f"ERROR {where}: `{p}` exists nowhere (factory, templates or the active novel)")
    for e in errs:
        print(e)
    print(f"DOCS CHECK: {len(errs)} error(s), {checked} path(s) checked in {len([d for d in DOCS if d.is_file()])} docs")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
