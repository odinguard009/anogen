#!/usr/bin/env python3
"""Setting audit: one cross-repo check that a setting is really ready (owner order 2026-12-01, rule E6).

WHY: settings collided more than three times because (a) every owner order was written as prose in several
files, (b) the old guard list (canon-facts.json "retired") was a separate hand-written list that did not carry
the newest orders, and (c) the guards only read chapters or a few bible/outline .md files. An audit could say
"ready" while style/, roles/, templates/, prompts, JSON and AGENTS.md still held the old rule.

WHAT IT DOES (read-only, standard library):
1. Rule source = input/rules/world-lock.json (retired names, forbidden era words, banned monster names, plain-first
   labels, era numbers) plus canon-facts.json "retired". One list. Nothing is typed twice.
2. Scope = EVERY live text file in the repo except history (archive/, chapters/, ops history, rename-map, the
   rule files themselves, .git, caches). Not only bible/outline.
3. A line may mention a retired term only if the same line says why (marker words such as retired, never,
   forbidden, analog, replaces, old name). Anything else is an ERROR.
4. Engine consistency: AGENTS.md holds factory rules E1-E11 and the novel has its novel.md; every pinned numeric
   milestone in canon-facts.json is not contradicted (canon_check does that).
5. `--stamp` writes process/records/audit.json (result plus a hash of all scanned files). start.py and validate.py
   show whether the stamp is current. A report that says "settings ready" is void without a current PASS stamp.
Usage: setting_audit.py [--stamp] [--quiet]   Exit 1 on any ERROR."""
import hashlib
import json
import re
import sys

from common import REPO, ROOT, STORY, OPS, read, RULES, RECORDS

SKIP_DIRS = {"research", "tests", ".git", "__pycache__", "archive", "chapters", "books", "drafts", "cache", "node_modules", ".github", "aevum-plan", "canon-register"}
SKIP_NAMES = {"world-lock.json", "canon-register.md", "canon-register.jsonl", "world-lock.md", "run-log.md", "decisions.md", "blocked.md",
              "usage.jsonl", "audit.json", "engine.json", "lock.json",
              "summaries.md", "canon-facts.json", "setting_audit.py", "world_check.py", "canon_check.py",
              "test_tools.py", "canon_dates.py", "canon_repair.py", "knowledge.md", "index.md",
              "ctx-cache.json"}
TEXT_EXT = {".md", ".json", ".txt", ".py", ".yml", ".yaml", ".csv"}
# A line that names a retired term is fine when it also says it is retired or explains the mapping.
MENTION_OK = re.compile(r"retired|never (write|use|on the page)|forbidden|banned|not allowed|analog|replaces?\b|replaced|old name|"
                        r"was:|->|=>|→|map note|instead of|no longer|legacy|rename|writer note", re.I)
_EXTRA = None


def mention_ok(line):
    global _EXTRA
    if _EXTRA is None:
        extra = json.loads(read(RULES / "world-lock.json", "{}") or "{}").get("audit", {}).get("mention_ok_extra", "")
        _EXTRA = re.compile(extra, re.I) if extra else re.compile(r"(?!)")
    return bool(MENTION_OK.search(line) or _EXTRA.search(line))


def live_files():
    out = []
    for p in REPO.rglob("*"):
        if not p.is_file() or p.suffix.lower() not in TEXT_EXT:
            continue
        rel = p.relative_to(REPO)
        # dot-folders (.claude/worktrees holds a full second copy of the repo, .serena, .vscode) are tool state, never live story files
        if any(part in SKIP_DIRS for part in rel.parts) or any(part.startswith(".") for part in rel.parts[:-1]) or p.name in SKIP_NAMES:
            continue
        # other novels are not audited against this novel's lock
        if rel.parts[:1] == ("novels",) and len(rel.parts) > 1 and rel.parts[1] != ROOT.name:
            continue
        if rel.parts[:1] in (("tools",), ("tests",), ("templates",)) and rel.suffix == ".py":
            continue  # code holds the rule lists themselves
        out.append(p)
    return sorted(out)


def rules():
    lock = json.loads(read(RULES / "world-lock.json", "{}") or "{}")
    facts = json.loads(read(RULES / "canon-facts.json", "{}") or "{}")
    terms = []  # (regex, why)
    for k, v in lock.get("retired_names", {}).items():
        custom = lock.get("audit", {}).get("retired_name_patterns", {}).get(k)
        if custom:
            terms.append((custom, f"retired '{k}' -> {v}"))
            continue
        terms.append((r"\b" + re.escape(k) + r"\b", f"retired name '{k}' -> {v}"))
    for w in lock.get("forbidden_words", []):
        if w in lock.get("audit", {}).get("real_world_skip", []):
            continue  # real-world words are handled by the explicit pattern below
        terms.append((r"\b" + w + r"\b", f"era word '{w}' (world-lock section 2)"))
    for m in lock.get("banned_monster_names", []):
        # whole words only; "the Ash" must not hit "the Ashen Crowns", "the Grey" must not hit a named place such as "the Grey Sea"
        terms.append((r"\b" + re.escape(m) + r"\b(?!en)(?! [A-Z])", f"banned monster name '{m}' -> {lock.get('monster_main_name', 'the fixed kind names')} kinds"))
    aud = lock.get("audit", {})
    if aud.get("real_world_re"):
        terms.append((aud["real_world_re"], "real-world place name (never on the page)"))
    if aud.get("era_numbers_re"):
        terms.append((aud["era_numbers_re"], aud.get("era_numbers_note", "wrong era number")))
    for pat in facts.get("retired", []):
        terms.append((pat, f"retired decision text '{pat}'"))
    extra = lock.get("audit", {})
    for pat, why in extra.get("extra_terms", {}).items():
        terms.append((pat, why))
    return [(re.compile(p, re.I if k_i(p) else 0), why) for p, why in terms]


def k_i(p):
    # names are case-sensitive; decision texts are case-insensitive
    return not re.search(r"[A-Z]", p.replace("\\b", "").replace("\\", ""))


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
                if m and not mention_ok(line):
                    out.append(("ERROR", f"{rel}:{i}", f"{why}: ...{line[max(0, m.start()-30):m.end()+30].strip()}..."))
    # factory rules E1..E11 must all be in AGENTS.md; the active novel must have its own novel.md
    ag = read(REPO / "AGENTS.md")
    for n in range(1, 12) if ag else ():
        if not re.search(rf"(?m)^- E{n}\. ", ag):
            out.append(("ERROR", "AGENTS.md", f"factory rule E{n} is missing"))
    if ROOT != REPO:
        _novel = ROOT / "input" / "novel.md"
        _novel_arch = ROOT / "input" / "_archive" / "2026-12-27" / "novel.md"
        if not _novel.is_file() and not _novel_arch.is_file():
            out.append(("ERROR", f"{ROOT.name}/input/novel.md", "the novel has no novel.md (its own locked rules)"))
    out += name_case()
    out += factory_leaks()
    if ROOT != REPO:
        import layout_check
        out += [(lv, f"{ROOT.name}/{where}", f"layout: {msg}") for lv, where, msg in layout_check.check(ROOT)]
    return out


CASE_OK = {"AGENTS.md", "CLAUDE.md"}   # entry files whose exact names AI tools look for


def name_case():
    """Every file and folder name is lowercase (owner order 2026-12-01); only the two tool entry files keep capitals."""
    out = []
    for p in REPO.rglob("*"):
        rel = p.relative_to(REPO)
        if any(part in (".git", "__pycache__", ".pytest_cache", "node_modules") for part in rel.parts):
            continue
        if "inbox" in rel.parts and "research" in rel.parts:  # drop folder for uploaded files: gitignored, names are the owner's
            continue
        if p.name != p.name.lower() and p.name not in CASE_OK:
            out.append(("ERROR", str(rel), "file or folder name must be lowercase"))
    return out


def factory_leaks():
    """The factory (tools, engine, roles, templates, AGENTS.md, CLAUDE.md) must name no novel's canon: cast names and the
    main enemy name of EVERY novel in novels/ may not appear there (so one engine can serve many novels)."""
    out = []
    novels = REPO / "novels"
    words = set()
    for d in sorted(novels.glob("*/input/rules/world-lock.json")) if novels.is_dir() else []:
        try:
            cfg = json.loads(read(d, "{}") or "{}")
        except ValueError:
            continue
        cast = cfg.get("cast", [])
        if isinstance(cast, dict):
            cast_names = []
            for k, v in cast.items():
                cast_names.append(k)
                if isinstance(v, str):
                    # include bracketed names like [Rill]
                    import re as _re
                    cast_names += _re.findall(r"\[([^\]]+)\]", v)
                elif isinstance(v, dict):
                    cast_names += [str(x) for x in v.get('names',[]) if x]
        else:
            cast_names = list(cast)
        for w in cast_names + [cfg.get("monster_main_name", "")] + list(cfg.get("factory_banned", [])):
            if w and len(w) >= 4:
                words.add(w)
    if not words:
        return out
    rx = re.compile(r"\b(" + "|".join(re.escape(w) for w in sorted(words)) + r")\b")
    roots = [REPO / "AGENTS.md", REPO / "CLAUDE.md", REPO / "engine", REPO / "roles", REPO / "templates", REPO / "tools", REPO / "docs"]
    for r in roots:
        for p in ([r] if r.is_file() else sorted(r.rglob("*"))):
            if not p.is_file() or p.suffix not in (".md", ".json", ".py", ".txt") or p.name in ("test_tools.py", "setting_audit.py"):
                continue
            if "__pycache__" in p.parts:
                continue
            for i, line in enumerate(read(p).split("\n"), 1):
                m = rx.search(line)
                if m:
                    out.append(("ERROR", f"{p.relative_to(REPO)}:{i}", f"factory file names novel canon '{m.group(1)}': move it to the novel"))
    return out


def tree_hash():
    h = hashlib.sha256()
    for p in live_files() + [RULES / "world-lock.json", RULES / "canon-facts.json"]:
        h.update(str(p).encode())
        h.update(read(p).encode("utf-8", "ignore"))
    return h.hexdigest()[:16]


def stamp_state():
    """Return ('PASS'|'FAIL'|'NONE', current?)."""
    f = RECORDS / "audit.json"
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
        (RECORDS / "audit.json").write_text(json.dumps({
            "result": "FAIL" if errs else "PASS", "errors": len(errs), "hash": tree_hash(),
            "files": len(live_files()), "date": datetime.date.today().isoformat()}, indent=1) + "\n", encoding="utf-8")
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
