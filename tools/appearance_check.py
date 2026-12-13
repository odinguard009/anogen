#!/usr/bin/env python3
"""Appearance/canon-name guard.

Loads novel-specific banned names/patterns from
input/rules/appearance-guard.json (if present).
"""
from __future__ import annotations

import re
import sys

from common import chapter_files, read, load_json, RULES


def parse_range(spec: str):
    if "-" in spec:
        a, b = spec.split("-", 1)
        return int(a), int(b)
    n = int(spec)
    return n, n


def load_rules():
    p = RULES / "appearance-guard.json"
    if not p.exists():
        return {"banned_names": {}, "banned_surnames": {}, "banned_patterns": []}
    return load_json(p, {})


def check_text(n: int, text: str, rules: dict) -> list[str]:
    errs = []
    for bad, good in (rules.get("banned_names") or {}).items():
        if re.search(re.escape(bad), text):
            errs.append(f"ch {n}: forbidden name '{bad}' (use '{good}')")
    for bad, good in (rules.get("banned_surnames") or {}).items():
        if re.search(r"\b" + re.escape(bad) + r"\b", text):
            errs.append(f"ch {n}: forbidden surname '{bad}' ({good})")
    for item in (rules.get("banned_patterns") or []):
        rx = item.get("pattern", "")
        msg = item.get("message", "appearance/canon mismatch")
        if rx and re.search(rx, text, flags=re.IGNORECASE):
            errs.append(f"ch {n}: {msg}")
    return errs


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    spec = args[0] if args else None
    lo, hi = (1, 10**9)
    if spec:
        lo, hi = parse_range(spec)
    rules = load_rules()
    errs = []
    checked = 0
    for item in chapter_files():
        if len(item) == 3:
            _, n, p = item
        else:
            n, p = item
        if n < lo or n > hi:
            continue
        checked += 1
        errs.extend(check_text(n, read(p), rules))
    if errs:
        for e in errs:
            print("ERROR:", e)
        print(f"APPEARANCE CHECK: {len(errs)} error(s) in {checked} chapter(s)")
        sys.exit(1)
    print(f"APPEARANCE CHECK: 0 error(s) in {checked} chapter(s)")
    sys.exit(0)


if __name__ == "__main__":
    main()
