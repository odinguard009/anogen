#!/usr/bin/env python3
"""Compact status report (0 tokens). Usage: status.py"""
import csv

from common import OPS, STORY, chapter_files, load_json, read, settings, word_count
import engine_state
import inbox


def main():
    st = settings()
    cf = chapter_files()
    total = sum(word_count(read(p)) for _, p in cf)
    print(f"Title: {st['title']}")
    print(f"Chapters written: {len(cf)} (~{total} words)")
    print(f"Next chapter: {engine_state.compute_next()['next_chapter']}")
    arcs = load_json(OPS / "engine.json", {}).get("arcs", {})
    for k, v in sorted(arcs.items(), key=lambda kv: int(kv[0])):
        have = sum(1 for n, _ in cf if v["start"] <= n <= v["end"])
        print(f"Arc {k}: {v['start']}-{v['end']} [{v['status']}] {have}/{v['end'] - v['start'] + 1} written")
    b = engine_state.load()["batch"]
    print(f"Batch: {b['mode']} / {b['status']} {b.get('stop_reason', '')}".rstrip())
    nx = engine_state.compute_next()
    print(f"Inbox: {len(inbox.unprocessed_ideas())} unprocessed idea(s)")
    _prop = STORY / "proposals.md"
    if not _prop.exists():
        _prop = STORY / "_archive" / "2026-12-27" / "proposals.md"
    prop = read(_prop)
    if prop.strip():
        print(f"Proposals pending: {sum(1 for l in prop.splitlines() if l.lstrip().startswith(('-', '*')))} entries in input/proposals.md (owner decides)")
    print("Schedule: none (the factory runs only when the owner orders it)")


if __name__ == "__main__":
    main()
