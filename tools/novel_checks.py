#!/usr/bin/env python3
"""Novel plugin loader: runs the extra checks a novel keeps in its own folder `novels/<slug>/checks/*.py`.

A plugin is any .py file there that defines `run()` returning a list of (LEVEL, where, message) tuples. The engine
knows nothing about what they check (calendar, timeline, ...). A novel without a checks/ folder adds nothing.
Usage: novel_checks.py   (prints findings; exit 1 on any ERROR)
"""
import importlib.util
import sys

from common import ROOT


def run():
    out = []
    d = ROOT / "checks"
    if not d.is_dir():
        return out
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
