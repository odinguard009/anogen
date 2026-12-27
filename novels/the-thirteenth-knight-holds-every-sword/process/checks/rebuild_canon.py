#!/usr/bin/env python3
"""Rebuild v5 canon checks (owner order 2026-12-13). Loaded by tools/novel_checks.py through canon_check (validate, CI).

Checks, each a pure function over text so tools/test_tools.py can plant errors:
  1. duplicate chapter numbers or chapter IDs across the arc outlines;
  2. carded rows have the required card fields; battle rows have a card;
  3. Eden's age in a carded row matches the row's date (born 3 March PR 94);
  4. the age column of the timeline ledger matches each arc's dates;
  5. the reader secret: no hidden-gear label in a carded row before the reader-reveal chapter;
  6. forbidden spellings and phrases (Valkhovar, "last Aster", the Aster line called extinct);
  7. Warden Index anchors: the four owner anchors are stated, and no live file gives an anchor a different number;
  8. unresolved placeholders (TBD, TODO, FIXME, ???) in live input files;
  9. retired size plans (835 chapters, 600-1000) only on lines that say they are retired;
 10. every arc in the series map has an arc file; the canon register uses only the five status words.
Usage: canon_dates-style plugin; run() returns (LEVEL, where, message) tuples.
"""
import datetime
import re

from common import STORY, read

BIRTH = datetime.date(94, 3, 3)          # PR 94 (only month/day matter; year arithmetic is in PR years)
REVEAL_CH = 8                            # outline/arc-1.md section 2 (owner order 2026-12-14)
HIDDEN_LABELS = ("[Exa]", "[Inead]", "[Noctyrr Gate]", "[Vault Gate]")  # Umra is shown from REVEAL_CH on; the Thirteenth is known to the reader then
REQUIRED = ("date:", "id:", "goal:", "conflict:", "payoff:", "hook:", "htype:", "pov:", "type:", "romance:", "comedy:", "world:")
STATUS = {"LOCKED", "ADOPTED", "PROPOSED", "OPEN", "RETIRED"}
ANCHORS = {"Dragomira": 1, "Aldous": 3, "Black Reaper": 7, "Krov": 8}
MON = {m: i + 1 for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split())}
ROW = re.compile(r"^Ch (\d+) \| (.*)$")


def eden_age(pr_year, month, day):
    age = pr_year - 94
    if (month, day) < (3, 3):
        age -= 1
    return age


def arc1_year(month):
    """Arc 1 runs Nov-Dec PR 112 and Jan-Feb PR 113 (bible/timeline.md)."""
    return 112 if month in (11, 12) else 113


def row_problems(name, text, carded=True):
    out, seen_n, seen_id = [], {}, {}
    for line in text.split("\n"):
        m = ROW.match(line)
        if not m:
            continue
        n, body = int(m.group(1)), m.group(2)
        if n in seen_n:
            out.append(("ERROR", name, f"chapter {n} has two rows"))
        seen_n[n] = True
        idm = re.search(r"\bid: (\S+?) \|", body + " |")
        if idm:
            if idm.group(1) in seen_id:
                out.append(("ERROR", name, f"chapter id {idm.group(1)} is used twice"))
            seen_id[idm.group(1)] = n
        if carded:
            missing = [f for f in REQUIRED if f not in body]
            if missing:
                out.append(("ERROR", name, f"ch {n}: card fields missing: {', '.join(missing)}"))
            if re.search(r"\| type: battle\b", body) and "card:" not in body:
                out.append(("ERROR", name, f"ch {n}: battle row without a battle card"))
            agem = re.search(r"\bage: Eden (\d+)", body)
            datem = re.search(r"date: [^|]*?(\d{1,2}) (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)", body)
            if agem and datem:
                mo = MON[datem.group(2)]
                want = eden_age(arc1_year(mo), mo, int(datem.group(1)))
                if int(agem.group(1)) != want:
                    out.append(("ERROR", name, f"ch {n}: Eden's age {agem.group(1)} does not match the date (should be {want})"))
            if n < REVEAL_CH and re.search(r"\bpov: [^|]*eden", body):
                hit = [h for h in HIDDEN_LABELS if h in body]
                if hit:
                    out.append(("ERROR", name, f"ch {n}: reader secret broken in an Eden-view row: {', '.join(hit)} before ch {REVEAL_CH}"))
    return out


def ledger_problems(text):
    """Timeline ledger rows: | k Title | Dates (PR) | Eden | ... ; the age range must fit the dates."""
    out = []
    for line in text.split("\n"):
        m = re.match(r"^\| (\d+) [^|]+\| ([^|]+)\| (\d+)(?:-(\d+))? \|", line)
        if not m:
            continue
        arc, dates, a1, a2 = int(m.group(1)), m.group(2), int(m.group(3)), int(m.group(4) or m.group(3))
        prs = [int(x) for x in re.findall(r"\b1[12]\d\b", dates)]
        if not prs:
            continue
        lo, hi = min(prs), max(prs)
        possible = {eden_age(y, mo, 15) for y in range(lo, hi + 1) for mo in range(1, 13)}
        if a1 not in possible or a2 not in possible:
            out.append(("ERROR", "bible/timeline.md", f"arc {arc}: Eden's age {a1}-{a2} does not fit the dates {dates.strip()}"))
    return out


# Retired facts (owner orders 2026-12-13 and 2026-12-14). A live line that states one as true is an ERROR.
# A line that says it is retired, superseded or negated is allowed. Logs (decisions, proposals, plot audit) and archives are not scanned.
RETIRED = [
    (r"strent[^.\n]{0,40}\btailor\b|\btailor\b[^.\n]{0,40}\bstrent\b", "Strent is not the Tailor (owner order 2026-12-14)"),
    (r"liora's boy", "the Hush does not hunt Liora's boy (owner order 2026-12-14)"),
    (r"sends regards", "the Tailor sends no regards to Eden's family (owner order 2026-12-14)"),
    (r"tailor'?s lullaby|the tailor hums", "the Tailor has no lullaby (owner order 2026-12-14)"),
    (r"thirty-one veils|dozens of veils", "the Thirteenth has killed over two hundred Veils (owner order 2026-12-14)"),
    (r"piers holt", "Piers Lund, Year 5 (proposals T, R6)"),
    (r"address and contract", "a Vault Card is a storage key (owner order 2026-12-14)"),
    (r"mana-keyed|bound to one person", "Vault Card rule: listed holders plus seal word (owner order 2026-12-14)"),
    (r"city watch office", "the Rangers are scouts (proposals T, R9)"),
    (r"600 words of action|600 action words|600-word battle", "battle minimum is 500 action words (owner order 2026-12-14)"),
    (r"chapter 600\b|ch 600\b|ch 563\b|ch 588\b", "retired chapter pins (owner order 2026-12-13)"),
    (r"wendell[^.\n]{0,60}(wears|wore|took the identity)", "Wendell is not a body the Tailor wears (owner order 2026-12-14)"),
    (r"ch(apter)? 30 \(duke interlude\)", "v6 chapter 30 is Clara's (arc 1 v6)"),
    (r"\\belsmar\\b", "the planet is spelled Elysmar"),
    (r"\[Unbind: (Auda|Tirra|Ressa|Esk|Durn|Vant|Cathra|Vael|Hesk|Mirren|Ilm|Orrin|Evrin)\]", "one-word Unbind names are retired; use the full name (owner order 2026-12-14)"),
    (r"keeper.s mantle|keeper.s lattice|vault conduit|aultra", "retired generic or unapproved names (owner order 2026-12-14)"),
    (r"before worlds|pour into every world|devoured worlds|every world eaten|dead world", "Nexus-leak phrasing: the Ten keep the balance of Elysmar (owner order 2026-12-14)"),
    (r"Spotlight: [0-9]", "chapter-number spotlight pins are retired; the arc card sets them (owner order 2026-12-14)"),
    (r"breaks their bodies to make the first humans of all races \(existing canon", "the dated order in world-lock 19 places the first humans; no generals in the same bullet (owner audit 2026-12-14)"),
    (r"Murk[^\n]{0,40}carries \[Nera\]|Murk and \[Nera\] act as one", "the rifle [Nera] is called by the Vault Card locker, not carried by Murk (owner audit 2026-12-14)"),
    (r"\b(?:ch|chapter)\s?\d{1,4}\b", "chapter numbers are not fixed facts; cite the arc card (owner order 2026-12-14)"),
    (r"\bat \d{3}\b", "three-digit chapter pins are retired; cite the arc card (owner order 2026-12-14)"),
    (r"sunward guard", "Sunward Guard is retired; Sanctuary Wardens (owner order 2026-12-13)"),
    (r"\bBR 550\b|more than 600 years|500-600 years", "the Breach is BR 1050; the invasion is more than 1000 years old (owner order 2026-12-14)"),
    (r"(a|the) veil( of the [a-z ]*cell)? killed liora|veil of the [a-z ]*cell killed her", "Liora was killed by a Hierarch, Vennaq, not a Veil (owner order 2026-12-14)"),
]
RETIRED_NEG = re.compile(r"\b(retired?|superseded|replaces|no longer|not|never|no|former|old|was|were|negated)\b", re.I)
PIN_PATTERNS = (r"\b(?:ch|chapter)\s?\d{1,4}\b", r"\bat \d{3}\b")   # the two chapter-pin rules added 2026-12-14
RETIRED_EXEMPT = ("output/archive/", "proposals.md", "process/decisions.md", "process/records/plot-audit.md", "process/records/releases.md", "process/records/canon-register.md", "process/records/canon-register/")


def retired_problems(name, text):
    """A retired fact is an ERROR unless a negation word sits within 40 characters before it in the same line."""
    out = []
    if name.startswith(RETIRED_EXEMPT):
        return out
    pins_checked = name.startswith(("bible/", "rules/world-lock"))   # chapter-number pins are checked only here (owner order 2026-12-14)
    for i, line in enumerate(text.split("\n"), 1):
        for pat, msg in RETIRED:
            if pat in PIN_PATTERNS and not pins_checked:
                continue   # outline/ arc cards and the other folders may keep chapter numbers
            for m in re.finditer(pat, line, re.I):
                before = re.split(r"[.;]", line[max(0, m.start() - 40):m.start()])[-1]   # same clause only
                after = re.split(r"[.;]", line[m.end():m.end() + 40])[0]
                if RETIRED_NEG.search(m.group(0)) or RETIRED_NEG.search(before) or RETIRED_NEG.search(after):
                    continue
                out.append(("ERROR", f"{name}:{i}", "retired fact stated as live: " + msg))
    return out


def text_problems(name, text):
    out = []
    for i, line in enumerate(text.split("\n"), 1):
        low = line.lower()
        if "valkhovar" in low and "misspell" not in low and "typo" not in low:
            out.append(("ERROR", f"{name}:{i}", "misspelling: the empire is Volkhovar"))
        if re.search(r"\blast aster\b", low) and "never" not in low:
            out.append(("ERROR", f"{name}:{i}", "the Aster line is dispersed, not extinct (no 'last Aster')"))
        if re.search(r"\baster (clan|line|house)\b[^.]{0,40}\b(is|was) extinct\b", low):
            out.append(("ERROR", f"{name}:{i}", "the Aster line is dispersed, not extinct"))
        if re.search(r"\b(TBD|TODO|FIXME)\b|\?\?\?", line):
            out.append(("ERROR", f"{name}:{i}", "unresolved placeholder"))
        if re.search(r"\b835 chapters\b|\b600-1000\b|\b620 chapters\b", line) and not re.search(r"retire|not targets|replaces|old plan", low):
            out.append(("ERROR", f"{name}:{i}", "a retired fixed chapter plan is stated as live"))
        if re.search(r"as of PR 1(1[3-9]|2\d)|Index revision of PR", line):
            continue   # a later, dated Index revision may move a ranker (anchors are as of PR 112)
        for who, rank in ANCHORS.items():
            for m in re.finditer(rf"#(\d+)\s+(?:the\s+|Empress\s+|Duke\s+|Marshal\s+)?[A-Za-z ]{{0,20}}{who}", line):
                if int(m.group(1)) != rank:
                    out.append(("ERROR", f"{name}:{i}", f"Warden Index: {who} is #{rank}, not #{m.group(1)}"))
    return out


def register_problems(text):
    out = []
    i = text.find("## 24. Canon Status Register")
    if i < 0:
        return [("ERROR", "rules/world-lock.md", "the Canon Status Register (section 24) is missing")]
    subjects = {}
    for line in text[i:].split("\n"):
        cells = [c.strip() for c in line.split("|")]
        if len(cells) < 5 or cells[1] in ("Subject", "Item", "") or set(cells[1]) <= set("-"):
            continue
        words = set(re.findall(r"\b[A-Z]{4,}\b", cells[2]))
        bad = words - STATUS - {"NOTE"}
        if words and bad:
            out.append(("ERROR", "rules/world-lock.md", f"register row '{cells[1][:40]}': unknown status {sorted(bad)}"))
        if cells[1] in subjects:
            out.append(("ERROR", "rules/world-lock.md", f"register subject twice: '{cells[1][:40]}'"))
        subjects[cells[1]] = True
    return out


def series_problems(series, arc_files):
    out = []
    arcs = [int(m.group(1)) for m in re.finditer(r"(?m)^\| (\d+) \| [A-Z]", series)]
    for a in arcs:
        if a not in arc_files:
            out.append(("ERROR", "outline/series.md", f"arc {a} has no outline/arc-{a}.md"))
    return out


def anchors_stated(systems):
    need = "#1 Empress Dragomira of Volkhovar; #3 Duke Aldous Argentine of Verandel; #7 the Black Reaper"
    ok = need in systems and "#8 Marshal Veyr Krov" in systems
    return [] if ok else [("ERROR", "bible/systems.md", "the four Warden Index anchors are not stated")]


def run():
    out = []
    files = sorted((STORY / "outline").glob("arc-*.md")) + sorted((STORY / "_archive" / "2026-12-27" / "outline").glob("arc-*.md"))
    arc_files = {int(re.search(r"arc-(\d+)", f.name).group(1)) for f in files}
    for f in files:
        txt = read(f)
        carded = bool(re.search(r"(?m)^Ch \d+ \| date: .*\| id: ", txt))
        out += row_problems(f"outline/{f.name}", txt, carded)
    _tl = STORY / "bible" / "timeline.md"
    if not _tl.exists():
        _tl = STORY / "_archive" / "2026-12-27" / "bible" / "timeline.md"
    out += ledger_problems(read(_tl))
    for p in sorted(STORY.rglob("*.md")):
        if "_archive" in p.parts:
            relp = p.as_posix()
            if '/_archive/2026-12-27/bible/' not in relp and '/_archive/2026-12-27/outline/' not in relp:
                continue
        rel = p.relative_to(STORY).as_posix()
        if rel.startswith("sources/") or rel.startswith("research/"):
            continue
        out += text_problems(rel, read(p))
        out += retired_problems(rel, read(p))
    for p in sorted((STORY.parent / "process" / "records").glob("*.md")):
        rel = "process/records/" + p.name
        out += retired_problems(rel, read(p))
    out += register_problems(read(STORY / "rules" / "world-lock.md"))
    _ser = STORY / "outline" / "series.md"
    if not _ser.exists():
        _ser = STORY / "_archive" / "2026-12-27" / "outline" / "series.md"
    out += series_problems(read(_ser), arc_files)
    _sys = STORY / "bible" / "systems.md"
    if not _sys.exists():
        _sys = STORY / "_archive" / "2026-12-27" / "bible" / "systems.md"
    out += anchors_stated(read(_sys))
    return out


if __name__ == "__main__":
    import sys
    res = run()
    for lvl, where, msg in res:
        print(f"{lvl}: {where}: {msg}")
    errs = sum(1 for r in res if r[0] == "ERROR")
    print(f"REBUILD CANON CHECK: {errs} error(s), {len(res) - errs} other")
    sys.exit(1 if errs else 0)
