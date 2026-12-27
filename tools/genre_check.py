#!/usr/bin/env python3
"""Genre guard (owner decision 2026-11-30; charter in input/modules/genres/genres.md, thresholds in genre-guard.json).

Genres: action, adventure, fantasy, comedy, horror (battle and ambience only), romance, mystery, shounen.
- action, adventure, fantasy, shounen: lexicon hits per chapter (paragraphs), and a window (ten chapters) minimum.
- comedy: smile lines from feel_check.py, summed per window.
- horror: a horror cue in dialogue, or in a comic-typed chapter, is a WARNING; at least one horror chapter per window.
- mystery: every chapter summary (process/records/summaries.md) has an open: question.
- romance: delegated to romance_check.py (reported, not duplicated here).
Lexicons are proxies. They find where a genre can be felt, not whether the writing is good. The critic judges the rest.
Read-only. Usage: genre_check.py [A-B]
"""
import json
import re
import sys

from common import STORY, chapter_files, read, OUTLINE, MODDIR, RECORDS
import feel_check

CFG = MODDIR / "genres" / "genre-guard.json"
SUMMARIES = RECORDS / "summaries.md"
OUTLINE_DIR = OUTLINE


def load():
    return json.loads(read(CFG, "{}") or "{}")


def has_any(text, words):
    for w in words:
        if re.search(r"\b" + re.escape(w) + r"s?\b", text, re.I):
            return True
    return False


def outline_types():
    types = {}
    _arc_files = sorted(OUTLINE_DIR.glob("arc-*.md")) + sorted((STORY / "_archive" / "2026-12-27" / "outline").glob("arc-*.md"))
    _seen=set(); _af=[]
    for _f in _arc_files:
        if _f.name in _seen: continue
        _seen.add(_f.name); _af.append(_f)
    for f in _af:
        for line in read(f).split(chr(10)):
            m = re.match(r"^Ch (\d+) \|.*?\btype: ([a-z]+)", line)
            if m:
                types[int(m.group(1))] = m.group(2)
    return types


def summary_open_chapters():
    """Chapters whose summary section carries an open: question."""
    text = read(SUMMARIES)
    parts = re.split(r"^## Ch (\d+)\b", text, flags=re.M)
    ok = {}
    for i in range(1, len(parts) - 1, 2):
        n = int(parts[i])
        body = parts[i + 1]
        ok[n] = bool(re.search(r"\bopen:", body, re.I)) or bool(re.search(r"\bopen\b", body, re.I))
    # inline format: "Ch N (...) — ... | open: ... | ..."
    for m in re.finditer(r"^Ch (\d+)\b.*$", text, flags=re.M):
        n = int(m.group(1))
        line = m.group(0)
        if n not in ok:
            ok[n] = bool(re.search(r"\bopen\s*:", line, re.I)) or bool(re.search(r"\bthread\s*:", line, re.I)) or bool(re.search(r"\bhook\s*:", line, re.I))
    return ok


def analyse(lo=None, hi=None):
    cfg = load()
    window = int(cfg.get("window", 10))
    genres = cfg.get("genres", {})
    types = outline_types()
    open_ok = summary_open_chapters()
    smile = {n: c for n, c in feel_check.check(lo, hi)[0]}

    rows = []
    for n, path in chapter_files():
        if lo is not None and n < lo:
            continue
        if hi is not None and n > hi:
            continue
        text = read(path)
        counts = {}
        horror_dialogue = []
        horror_narration = 0
        for g in ("action", "adventure", "fantasy", "shounen"):
            lex = genres.get(g, {}).get("lexicon", [])
            counts[g] = sum(1 for para in text.split("\n\n")
                            if para.strip() and not para.strip().startswith("#") and has_any(para, lex))
        hz = genres.get("horror", {}).get("lexicon", [])
        mood_words = genres.get("horror", {}).get("horror_mood", hz)
        for para in text.split("\n\n"):
            p = para.strip()
            if not p or p.startswith("#") or not has_any(p, hz):
                continue
            if p.startswith('"') or p.startswith(chr(8220)):
                if has_any(p, mood_words):
                    horror_dialogue.append(p[:60])
            else:
                horror_narration += 1
        counts["horror_narration"] = horror_narration
        mood = genres.get("horror", {}).get("horror_mood", hz)
        counts["horror_mood_narration"] = sum(
            1 for para in text.split(chr(10) * 2)
            if para.strip() and not para.strip().startswith(("#", chr(34), chr(8220))) and has_any(para, mood)
        )
        counts["horror_dialogue"] = len(horror_dialogue)
        counts["comedy"] = smile.get(n, 0)
        counts["mystery_open"] = 1 if open_ok.get(n) else 0
        rows.append((n, counts, horror_dialogue, types.get(n, "")))
    return rows, cfg, window


def check(lo=None, hi=None):
    rows, cfg, window = analyse(lo, hi)
    genres = cfg.get("genres", {})
    out = []
    # per-chapter scope rules
    for n, c, hd, typ in rows:
        for line in hd:
            out.append(("WARNING", f"ch {n}", f"horror cue in dialogue (horror is for battle and ambience only): '{line}...'"))
        if typ == "comic" and c["horror_mood_narration"] > 0:
            out.append(("WARNING", f"ch {n}", "horror cue in a comic-typed chapter (horror is for battle and ambience only)"))
    # mystery per chapter
    for n, c, hd, typ in rows:
        if c["mystery_open"] == 0:
            out.append(("WARNING", f"ch {n}", "summary has no open: question (mystery guard)"))
    # windows
    if rows:
        first, last = rows[0][0], rows[-1][0]
        for start in range(first, last + 1, window):
            end = start + window - 1
            if end > last:
                break  # the unfinished last window is judged when it is full
            win = [r for r in rows if start <= r[0] <= end]
            if not win:
                continue
            label = f"ch {start}-{min(end, last)}"
            for g in ("action", "adventure", "fantasy", "shounen"):
                spec = genres.get(g, {})
                carrying = sum(1 for _, c, _, _ in win if c[g] >= int(spec.get("per_chapter_min", 1)))
                if carrying < int(spec.get("window_min", 1)):
                    out.append(("WARNING", label, f"{g}: {carrying} chapter(s) carry it; minimum {spec.get('window_min', 1)} per window"))
            com = sum(c["comedy"] for _, c, _, _ in win)
            cmin = int(genres.get("comedy", {}).get("window_min", 6))
            if com < cmin:
                out.append(("WARNING", label, f"comedy: {com} smile line(s) in the window; minimum {cmin}"))
            hor = sum(1 for _, c, _, _ in win if c["horror_narration"] > 0)
            hmin = int(genres.get("horror", {}).get("window_min", 1))
            if hor < hmin:
                out.append(("WARNING", label, f"horror (battle and ambience): {hor} chapter(s); minimum {hmin} per window"))
    return rows, out


TYPE_GENRES = {
    "battle": {"action", "horror"},
    "threat": {"action", "adventure"},
    "calm": {"romance"},
    "emotional": {"romance"},
    "comic": {"comedy"},
    "mystery": {"mystery"},
    "reveal": {"mystery"},
    "question": {"mystery"},
    "twist": {"mystery"},
    "reversal": {"mystery"},
}


def outline_genre_check(lo=None, hi=None):
    """Outline windows (ten lines) must carry every genre, by type tag or by lexicon in the line."""
    cfg = load()
    genres = cfg.get("genres", {})
    lines = []
    _arc_files = sorted(OUTLINE_DIR.glob("arc-*.md")) + sorted((STORY / "_archive" / "2026-12-27" / "outline").glob("arc-*.md"))
    _seen=set(); _af=[]
    for _f in _arc_files:
        if _f.name in _seen: continue
        _seen.add(_f.name); _af.append(_f)
    for f in _af:
        for line in read(f).split(chr(10)):
            m = re.match(r"^Ch (\d+) \|", line)
            if m:
                lines.append((int(m.group(1)), line))
    out = []
    window = int(cfg.get("window", 10))
    for k in range(0, len(lines), window):
        win = lines[k:k + window]
        if not win:
            continue
        if lo is not None and win[-1][0] < lo:
            continue
        if hi is not None and win[0][0] > hi:
            continue
        seen = set()
        for _, line in win:
            tms = list(re.finditer(r"(?<![a-z])h?type: ([a-z]+)", line))
            for tm in tms:
                seen |= TYPE_GENRES.get(tm.group(1), set())
            for g in ("action", "adventure", "fantasy", "shounen", "horror"):
                lex = genres.get(g, {}).get("lexicon", [])
                if has_any(line, lex):
                    seen.add(g)
            if "romance:" in line:
                seen.add("romance")
            if "comedy:" in line:
                seen.add("comedy")
        missing = [g for g in ("action", "adventure", "fantasy", "comedy", "horror", "romance", "mystery", "shounen") if g not in seen]
        if missing:
            out.append(("WARNING", f"outline ch {win[0][0]}-{win[-1][0]}", "genres not planned in this window: " + ", ".join(missing)))
    return out


def main():
    lo = hi = None
    if len(sys.argv) > 1 and "-" in sys.argv[1]:
        a, b = sys.argv[1].split("-", 1)
        lo, hi = int(a), int(b)
    rows, out = check(lo, hi)
    out = out + outline_genre_check(lo, hi)
    tally = {}
    for n, c, _, _ in rows:
        for g in ("action", "adventure", "fantasy", "shounen"):
            tally[g] = tally.get(g, 0) + (1 if c[g] >= 1 else 0)
        tally["comedy"] = tally.get("comedy", 0) + c["comedy"]
        tally["horror"] = tally.get("horror", 0) + (1 if c["horror_narration"] else 0)
        tally["mystery"] = tally.get("mystery", 0) + c["mystery_open"]
    print("chapters with each genre present (comedy = smile lines): " + ", ".join(f"{k} {v}" for k, v in tally.items()))
    for level, where, msg in out:
        print(f"{level}: {where}: {msg}")
    print(f"GENRE CHECK: {len(out)} finding(s)")


if __name__ == "__main__":
    main()
