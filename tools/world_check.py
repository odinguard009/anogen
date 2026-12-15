#!/usr/bin/env python3
"""World lock guard (owner order 2026-12-01). Reads input/rules/world-lock.json of the active novel.

Checks every chapter for: era words that the world forbids (1980s level plus mana engineering, horse-drawn
transport, bandits, muskets...), retired institution names, banned monster names, chapter title rules
(1-3 words, no leading The/A/An, no repeats) and the figurative-language rate.
Chapters from `enforce_from` on get ERRORs; earlier chapters get ONE aggregated WARNING per chapter
(they are fixed in the rename pass, see input/rules/world-lock.md section 8).
Usage: world_check.py [A-B]   Exit 1 when there is an ERROR. Standard library only."""
import json
import re
import sys

from common import STORY, chapter_files, chapter_word, read, RULES

LOCK = RULES / "world-lock.json"


def load():
    try:
        return json.loads(read(LOCK, "{}") or "{}")
    except ValueError:
        return {}


def check(lo=None, hi=None):
    cfg = load()
    out = []
    if not cfg:
        return out
    enforce = int(cfg.get("enforce_from", 1))
    allowed = [re.compile(p, re.I) for p in cfg.get("allowed_phrases", [])]
    forb = re.compile(r"\b(" + "|".join(cfg.get("forbidden_words") or ["(?!x)x"]) + r")\b")
    retired = list(cfg.get("retired_names", {}))
    retired_re = re.compile(r"\b(" + "|".join(re.escape(k) for k in sorted(retired, key=len, reverse=True)) + r")\b") if retired else None
    banned_mon = [m for m in cfg.get("banned_monster_names", [])]
    tcfg = cfg.get("title", {})
    fig = cfg.get("figurative", {})
    fig_res = [re.compile(p, re.I) for p in fig.get("patterns", [])]
    titles = {}
    rows = []
    for n, path in chapter_files():
        if lo is not None and n < lo:
            continue
        if hi is not None and n > hi:
            continue
        text = read(path)
        first = text.split("\n", 1)[0]
        body = text.split("\n", 1)[-1]
        lvl = "ERROR" if n >= enforce else "WARNING"
        found = {}
        for m in forb.finditer(body):
            ctx = body[max(0, m.start() - 12): m.end() + 12]
            if any(a.search(ctx) for a in allowed):
                continue
            found[m.group(0).lower()] = found.get(m.group(0).lower(), 0) + 1
        for m in (retired_re.finditer(body) if retired_re else []):
            found[m.group(0)] = found.get(m.group(0), 0) + 1
        for b in banned_mon:
            c = len(re.findall(re.escape(b), body))
            if c:
                found[b] = c
        if found:
            top = ", ".join(f"{k} x{v}" for k, v in sorted(found.items(), key=lambda kv: -kv[1])[:6])
            out.append((lvl, f"ch {n}", f"world lock: forbidden or retired words: {top}"))
        tm = re.match(r"#\s*" + re.escape(chapter_word()) + r"\s+\d+:\s*(.+)", first)
        if tm and tcfg:
            title = tm.group(1).strip()
            words = title.split()
            probs = []
            if not (tcfg.get("min_words", 1) <= len(words) <= tcfg.get("max_words", 3)):
                probs.append(f"{len(words)} words (need {tcfg.get('min_words', 1)}-{tcfg.get('max_words', 3)})")
            if words and words[0].lower() in tcfg.get("banned_first_words", []) and tcfg.get("owner_titles", {}).get(str(n)) != title:
                probs.append(f"starts with '{words[0]}'")
            key = title.lower()
            if tcfg.get("no_repeat") and key in titles:
                probs.append(f"same title as ch {titles[key]}")
            titles.setdefault(key, n)
            if probs:
                out.append((lvl, f"ch {n}", "title '" + title + "': " + "; ".join(probs)))
        if fig_res:
            sents = [x for x in re.split(r"(?<=[.!?])\s+", body) if x.strip()]
            hit = sum(1 for x in sents if any(r.search(x) for r in fig_res))
            share = hit / max(len(sents), 1)
            if share > float(fig.get("max_sentence_share", 0.10)):
                out.append((lvl, f"ch {n}", f"figurative language in {share:.0%} of sentences (max {float(fig.get('max_sentence_share', 0.10)):.0%}): use plain words"))
        for label, plain in cfg.get("plain_first", {}).items():
            lc = len(re.findall(r"\b" + re.escape(label) + r"\b", body))
            pc = len(re.findall(r"\b" + re.escape(plain) + r"\b", body, re.I))
            if lc > pc and lc >= 2:
                out.append((lvl, f"ch {n}", f"plain word first: '{label}' used {lc}x but '{plain}' only {pc}x (say the plain word, keep the label as a name)"))
    return _aggregate(out, enforce)


def _aggregate(res, enforce):
    """Chapters before enforce_from: one warning per kind (they are fixed in the rename pass)."""
    keep, words, titles, fig, plain_old = [], [], [], [], []
    for level, where, msg in res:
        n = int(where.split()[1])
        if n >= enforce:
            keep.append((level, where, msg))
        elif " title " in " " + msg[:6] or msg.startswith("title"):
            titles.append(n)
        elif "figurative" in msg:
            fig.append(n)
        elif "plain word first" in msg:
            plain_old.append(n)
        else:
            words.append(n)
    if words:
        keep.append(("WARNING", "world-lock", f"{len(words)} chapters before ch {enforce} still use retired or forbidden words (first: {words[:6]}); fixed in the rename pass (world-lock.md section 8)"))
    if plain_old:
        keep.append(("WARNING", "world-lock", f"{len(plain_old)} chapters before ch {enforce} use a label more often than its plain word (first: {plain_old[:6]}); fixed in the rename pass"))
    if fig:
        keep.append(("WARNING", "world-lock", f"{len(fig)} chapters before ch {enforce} have too much figurative language (first: {fig[:6]})"))
    if titles:
        keep.append(("WARNING", "world-lock", f"{len(titles)} chapter titles break the title rule (1-3 words, no leading The/A/An, no repeats) (first: {titles[:6]}); retitled in the rename pass"))
    return keep


def main():
    lo = hi = None
    if len(sys.argv) > 1 and re.match(r"^\d+-\d+$", sys.argv[1]):
        lo, hi = map(int, sys.argv[1].split("-"))
    res = check(lo, hi)
    for level, where, msg in res:
        print(f"{level}: {where}: {msg}")
    errs = [r for r in res if r[0] == "ERROR"]
    print(f"WORLD CHECK: {len(errs)} error(s), {len(res) - len(errs)} warning(s)")
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
