#!/usr/bin/env python3
"""Novel plugin loader: runs the extra checks a novel keeps in its own folder `novels/<slug>/process/checks/*.py`
(the folder engine/layout.json allows; the older `novels/<slug>/checks/*.py` is still read).

A plugin is any .py file there that defines `run()` returning a list of (LEVEL, where, message) tuples. The engine
knows nothing about what they check (calendar, timeline, ...). A novel without a checks/ folder adds nothing.
Usage: novel_checks.py   (prints findings; exit 1 on any ERROR)
"""
import importlib.util
import sys

from common import ROOT


def plugin_dirs():
    """process/checks/ is the folder engine/layout.json allows (kind CONFIG, *.py); checks/ at the novel root is the
    older location, still read so nothing breaks (fix 2026-12-13: the loader and the layout disagreed)."""
    return [d for d in (ROOT / "process" / "checks", ROOT / "checks") if d.is_dir()]


def run():
    out = []
    for d in plugin_dirs():
        if str(d) not in sys.path:
            sys.path.insert(0, str(d))   # plugins may import each other by name
        for f in sorted(d.glob("*.py")):
            spec = importlib.util.spec_from_file_location("novelcheck_" + f.stem, f)
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            if hasattr(mod, "run"):
                out += list(mod.run())
    return out


if __name__ == "__main__":
    res = run()
    for lv, where, msg in res:
        print(f"{lv}: {where}: {msg}")
    errs = sum(1 for r in res if r[0] == "ERROR")
    print(f"NOVEL CHECKS: {errs} error(s), {len(res) - errs} other")
    sys.exit(1 if errs else 0)
