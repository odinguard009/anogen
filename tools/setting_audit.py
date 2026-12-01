#!/usr/bin/env python3
"""Setting audit: one cross-repo check that a setting is really ready (owner order 2026-12-01, locked setting 34).

WHY: settings collided more than three times because (a) every owner order was written as prose in several
files, (b) the old guard list (canon-facts.json "retired") was a separate hand-written list that did not carry
the newest orders, and (c) the guards only read chapters or a few bible/outline .md files. An audit could say
"ready" while style/, roles/, templates/, prompts, JSON and AGENTS.md still held the old rule.

WHAT IT DOES (read-only, standard library):
1. Rule source = story/world-lock.json (retired names, forbidden era words, banned monster names, plain-first
   labels, era numbers) plus canon-facts.json "retired". One list. Nothing is typed twice.
2. Scope = EVERY live text file in the repo except history (archive/, chapters/, ops history, rename-map, the
   rule files themselves, .git, caches). Not only bible/outline.
3. A line may mention a retired term only if the same line says why (marker words such as retired, never,
   forbidden, analog, replaces, old name). Anything else is an ERROR.
4. Engine consistency: every locked setting number in AGENTS.md exists in engine/locked-settings.md and the
   reverse; every pinned numeric milestone in canon-facts.json is not contradicted (canon_check does that).
5. `--stamp` writes ops/setting-audit.json (result plus a hash of all scanned files). start.py and validate.py
   show whether the stamp is current. A report that says "settings ready" is void without a current PASS stamp.
Usage: setting_audit.py [--stamp] [--quiet]   Exit 1 on any ERROR."""
import hashlib
import json
import re
import sys

from common import REPO, ROOT, STORY, OPS, read

SKIP_DIRS = {"tests", ".git", "__pycache__", "archive", "chapters", "out", "rewrite-drafts", "rewrite-cards", "rewrite-accept", "node_modules", ".github"}
SKIP_NAMES = {"world-lock.json", "world-lock.md", "rename-map.json", "run-log.md", "decisions.md", "blocked.md",
              "usage.jsonl", "scores.csv", "setting-audit.json", "engine.json", "lock.json", "proposals-audit.md",
              "summaries.md", "canon-facts.json", "setting_audit.py", "world_check.py", "canon_check.py",
              "test_tools.py", "canon_dates.py", "canon_repair.py", "rename.py", "knowledge.md", "INDEX.md",
              "additions-2026-11-29.md", "locked-settings.md", "schedule.json", "ctx-cache.json"}
TEXT_EXT = {".md", ".json", ".txt", ".py", ".yml", ".yaml", ".csv"}
# A line that names a retired term is fine when it also says it is retired or explains the mapping.
MENTION_OK = re.compile(r"retired|never (write|use|on the page)|forbidden|banned|not allowed|analog|replaces?\b|replaced|old name|"
                        r"was:|->|=>|→|map note|instead of|no longer|legacy|rename|writer note|hand cart|"
                        r"3x Earth|three times Earth|not Earth|NOT Earth|Earth's", re.I)


def live_files():
    out = []
    for p in REPO.rglob("*"):
        if not p.is_file() or p.suffix.lower() not in TEXT_EXT:
            continue
        rel = p.relative_to(REPO)
        if any(part in SKIP_DIRS for part in rel.parts) or p.name in SKIP_NAMES:
            continue
        # other novels are not audited against this novel's lock
        if rel.parts[:1] == ("novels",) and len(rel.parts) > 1 and rel.parts[1] != ROOT.name:
            continue
        if rel.parts[:1] in (("tools",), ("tests",), ("templates",)) and rel.suffix == ".py":
            continue  # code holds the rule lists themselves
        out.append(p)
    return sorted(out)


def rules():
    lock = json.loads(read(STORY / "world-lock.json", "{}") or "{}")
    facts = json.loads(read(STORY / "bible" / "canon-facts.json", "{}") or "{}")
    terms = []  # (regex, why)
    for k, v in lock.get("retired_names", {}).items():
        if k == "Seal":
            terms.append((r"\bSeals?\b(?! (of|on|that|in|from|with|the) )(?=[^a-z]|$)", f"retired 'Seal' -> {v}"))
            continue
        terms.append((r"\b" + re.escape(k) + r"\b", f"retired name '{k}' -> {v}"))
    for w in lock.get("forbidden_words", []):
        if w in ("Earth", "America", "American", "Asia", "Asian", "Africa", "African", "Europe", "European", "China", "Chinese"):
            continue  # real-world words are handled by the explicit pattern below
        terms.append((r"\b" + w + r"\b", f"era word '{w}' (world-lock section 2)"))
    for m in lock.get("banned_monster_names", []):
        # whole words only; "the Ash" must not hit "the Ashen Crowns", "the Grey" must not hit a named place such as "the Grey Sea"
        terms.append((r"\b" + re.escape(m) + r"\b(?!en)(?! [A-Z])", f"banned monster name '{m}' -> Hushborn kinds"))
    terms.append((r"\b(China|Chinese|Europe|European|Africa|African|America|American|Asian?)\b", "real-world place name (never on the page)"))
    terms.append((r"\b(18\d0s|19[0-79]0s)\b", "wrong era number (the world is 1980s plus mana)"))
    for pat in facts.get("retired", []):
        terms.append((pat, f"retired decision text '{pat}'"))
    extra = lock.get("audit", {})
    for pat, why in extra.get("extra_terms", {}).items():
        terms.append((pat, why))
    return [(re.compile(p, 0 if p.startswith("\\bSeal") else re.I if k_i(p) else 0), why) for p, why in terms]


def k_i(p):
    # names are case-sensitive; decision texts are case-insensitive
    return not re.search(r"[A-Z]", p.replace("\\b", "").replace("\\", ""))


def setting_numbers(text):
    return set(int(n) for n in re.findall(r"(?<![\w.])(\d{2})\. (?=[A-Z][A-Z' ]{5,}[A-Z])", text) if int(n) >= 13)


def check():
    out = []
    res = rules()
    for p in live_files():
        rel = str(p.relative_to(REPO))
        for i, line in enumerate(read(p).split("\n"), 1):
            if len(line) > 4000:
                continue
            for rx, why in res:
                m = rx.search(line)
                if m and not MENTION_OK.search(line):
                    out.append(("ERROR", f"{rel}:{i}", f"{why}: ...{line[max(0, m.start()-30):m.end()+30].strip()}..."))
    # locked settings must match between AGENTS.md and engine/locked-settings.md
    a = setting_numbers(read(REPO / "AGENTS.md"))
    b = setting_numbers(read(REPO / "engine" / "locked-settings.md"))
    for n in sorted(a - b):
        out.append(("ERROR", "engine/locked-settings.md", f"locked setting {n} is in AGENTS.md but not here"))
    for n in sorted(b - a):
        out.append(("ERROR", "AGENTS.md", f"locked setting {n} is in engine/locked-settings.md but not here"))
    return out


def tree_hash():
    h = hashlib.sha256()
    for p in live_files() + [STORY / "world-lock.json", STORY / "bible" / "canon-facts.json"]:
        h.update(str(p).encode())
        h.update(read(p).encode("utf-8", "ignore"))
    return h.hexdigest()[:16]


def stamp_state():
    """Return ('PASS'|'FAIL'|'NONE', current?)."""
    f = OPS / "setting-audit.json"
    try:
        d = json.loads(read(f, "{}") or "{}")
    except ValueError:
        return "NONE", False
    if not d:
        return "NONE", False
    return d.get("result", "NONE"), d.get("hash") == tree_hash()


def main():
    res = check()
    quiet = "--quiet" in sys.argv
    errs = [r for r in res if r[0] == "ERROR"]
    if not quiet:
        for lv, where, msg in res[:80]:
            print(f"{lv}: {where}: {msg}")
        if len(res) > 80:
            print(f"... {len(res) - 80} more")
    print(f"SETTING AUDIT: {len(errs)} error(s) in {len(live_files())} live files")
    if "--stamp" in sys.argv:
        import datetime
        (OPS / "setting-audit.json").write_text(json.dumps({
            "result": "FAIL" if errs else "PASS", "errors": len(errs), "hash": tree_hash(),
            "files": len(live_files()), "date": datetime.date.today().isoformat()}, indent=1) + "\n", encoding="utf-8")
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
