#!/usr/bin/env python3
"""Append a canon-register entry safely (JSONL + MD index).

Usage:
  python tools/register_input.py --type RULE --source <path> --fact "..." --status active --date 2026-12-18
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

DEFAULT_JSONL = Path("novels/the-thirteenth-knight-holds-every-sword/process/records/canon-register.jsonl")
DEFAULT_MD = Path("novels/the-thirteenth-knight-holds-every-sword/process/records/canon-register.md")
ID_RE = re.compile(r"^CR-(\d+)$")


def last_id(jsonl_path: Path) -> int:
    last = 0
    if not jsonl_path.exists():
        return 0
    with jsonl_path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError:
                continue
            m = ID_RE.match(str(obj.get("id", "")))
            if m:
                last = max(last, int(m.group(1)))
    return last


def next_id(jsonl_path: Path) -> str:
    return f"CR-{last_id(jsonl_path) + 1:04d}"


def append_jsonl(jsonl_path: Path, entry: dict) -> None:
    jsonl_path.parent.mkdir(parents=True, exist_ok=True)
    needs_newline = False
    if jsonl_path.exists() and jsonl_path.stat().st_size > 0:
        with jsonl_path.open("rb") as f:
            f.seek(-1, 2)
            needs_newline = f.read(1) not in (b"\n", b"\r")
    with jsonl_path.open("a", encoding="utf-8", newline="\n") as f:
        if needs_newline:
            f.write("\n")
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")


def append_md(md_path: Path, entry: dict) -> None:
    md_path.parent.mkdir(parents=True, exist_ok=True)
    text = md_path.read_text(encoding="utf-8") if md_path.exists() else ""
    # Update total count if present.
    def bump_total(m: re.Match[str]) -> str:
        return f"Total entries: {int(m.group(1)) + 1}"

    new_text, n = re.subn(r"^Total entries: (\d+)", bump_total, text, count=1, flags=re.MULTILINE)
    if n == 0:
        # If no total line, just append row to whatever exists.
        new_text = text

    row = f"| {entry['id']} | {entry['type']} | {entry['source']} | {entry['fact']} |\n"
    if not new_text.endswith("\n"):
        new_text += "\n"
    new_text += row
    md_path.write_text(new_text, encoding="utf-8", newline="\n")


def main() -> int:
    p = argparse.ArgumentParser(description="Append a canon-register entry (next ID).")
    p.add_argument("--type", required=True, help="Entry type (RULE/OUTLINE/DECISION/SCENE/PLAN/FACT/PROCESS)")
    p.add_argument("--source", required=True, help="Repo-relative source path")
    p.add_argument("--fact", required=True, help="One-line fact/rule/decision/scene/plan")
    p.add_argument("--status", default="active", help="active/proposed/superseded/retired (default: active)")
    p.add_argument("--date", required=True, help="Date YYYY-MM-DD")
    p.add_argument("--key", default="", help="Optional legacy key")
    p.add_argument("--jsonl", default=str(DEFAULT_JSONL), help="Path to canon-register.jsonl")
    p.add_argument("--md", default=str(DEFAULT_MD), help="Path to canon-register.md")
    p.add_argument("--dry-run", action="store_true", help="Print entry without writing")
    args = p.parse_args()

    jsonl_path = Path(args.jsonl)
    entry_id = next_id(jsonl_path)
    entry = {
        "id": entry_id,
        "type": args.type,
        "source": args.source,
        "key": args.key,
        "fact": args.fact,
        "status": args.status,
        "date": args.date,
    }

    if args.dry_run:
        print(json.dumps(entry, ensure_ascii=False))
        return 0

    # Write JSONL first (source of truth for ID), then MD.
    append_jsonl(jsonl_path, entry)
    append_md(Path(args.md), entry)
    print(entry_id)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
