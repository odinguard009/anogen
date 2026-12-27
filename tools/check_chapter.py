#!/usr/bin/env python3
"""Mechanical quality check for a chapter (0 tokens). Exits 0 unless --strict is given; read the SUMMARY line.

Usage: check_chapter.py chapters/chapter-012.md [--strict]   (--strict: exit 1 when any ISSUE remains)
"""
import difflib
import json
import re
import sys
from pathlib import Path

from common import (chapter_word_range, story_language, STORY, TOOLS, RULES, body_text, load_json, canon_tokens, chapter_files, clean_body, heading_issue, BIBLE, STYLE, OUTLINE,
                     novel_cfg, read, sentences, setting_int, settings, words)

STOP = set("""a an the and or but if then so of to in on at by for with from as is are was were be been being
it its he she they them his her their i me my we us our you your this that these those there here not no
do did does had has have will would could should can may might shall just very too also than into out up
down over under again once only own same such what which who whom when where why how all any both each few
more most other some about after before above below between through during while until""".split())


def load_banned():
    _b = STYLE / "banned.md"
    if not _b.exists():
        _b = STORY / "_archive" / "2026-12-27" / "style" / "banned.md"
    txt = read(_b)
    m = re.search(r"^##\s+Phrases\s*$(.*?)(?=^##\s|\Z)", txt, re.S | re.M)
    lines = m.group(1).splitlines() if m else read(TOOLS / "banned_default.txt").splitlines()
    out = []
    for ln in lines:
        s = ln.strip().lstrip("-* ").strip()
        if not s or s.startswith("#"):
            continue
        mx = 0
        if "|" in s:
            s, opt = s.split("|", 1)
            mm = re.search(r"max\s*=\s*(\d+)", opt)
            mx = int(mm.group(1)) if mm else 0
        out.append((s.strip().lower().replace("’", "'"), mx))
    return out


def content_words(text):
    return [w.lower() for w in words(text)]


def ngrams(seq, n):
    return [tuple(seq[i:i + n]) for i in range(len(seq) - n + 1)]


def content_ngrams(text, n):
    cw = [w for w in content_words(text) if w not in STOP]
    return set(ngrams(cw, n))


ACTION_RE = re.compile(r"\b(struck|swung|cut|drove|caught|stepped|knocked|opened|shut|threw|fell|dropped|pushed|ran|lunged|blocked|parried|shot|slid|turned|hit|kicked|jumped|dodged|slashed|thrust|grabbed|pulled)\b")


def battle_check(num, body):
    """Battle clarity guard (rule E7). Returns (warnings, errors). Supporting guard only: it measures
    sentence length and crowding, not whether the fight is clear. The fight card in the outline is the real fix.
    Findings are errors for every chapter (owner order 2026-11-29: production restarted, no legacy leniency)."""
    if not num:
        return [], []
    _arc_files = sorted((OUTLINE).glob("arc-*.md")) + sorted((STORY / "_archive" / "2026-12-27" / "outline").glob("arc-*.md"))
    _seen=set(); _af=[]
    for _f in _arc_files:
        if _f.name in _seen: continue
        _seen.add(_f.name); _af.append(_f)
    outline = "\n".join(read(f) for f in _af)
    m = re.search(rf"^Ch {num} \|(.*)$", outline, re.M)
    if not m or "type: battle" not in m.group(1):
        return [], []
    found = []
    ap = [p for p in body.split("\n\n") if len(ACTION_RE.findall(p)) >= 2 and not p.lstrip().startswith(('"', "'"))]
    sl = [len(words(s)) for p in ap for s in sentences(p)]
    if sl:
        mean = sum(sl) / len(sl)
        if mean > 16:
            found.append(f"battle: action sentences average {mean:.1f} words (max 16, owner order 2026-12-10): one action per sentence, joined to its cause")
        longs = sum(1 for x in sl if x >= 25)
        if longs > 2:
            found.append(f"battle: {longs} action sentences of 25+ words (max 2)")
    for label, cap in (_CFG.get("label_caps") or {}).items():  # novel rule (world-lock.json): a power label may not be overused in a fight chapter
        hits = len(re.findall(r"\b" + re.escape(label) + r"s?\b", body))
        if hits > cap:
            found.append(f"battle: '{label}' appears {hits} times (max {cap}): say what the reader sees, not the word")
    if "card:" not in m.group(1):
        found.append("battle: the outline line has no 'card:' (fight card: place=...; foe=...; stakes=...; clock=...; beats=bait>ahead>turn>finish>witness; new=one mechanic)")
    # engine/battle.md part 2 (owner order 2026-12-01): length, phases and cost.
    # ERROR for every chapter (new draft restarts at chapter 1, owner order 2026-12-01).
    long_found = []
    action_words = sum(len(words(p)) for p in ap)
    if action_words < 500:
        long_found.append(f"battle craft: only {action_words} words of action (min 500): the fight is too short, show every exchange")
    if len(ap) < 5:
        long_found.append(f"battle craft: only {len(ap)} action paragraphs (min 5 distinct exchanges)")
    if "phases=" not in m.group(1) or "cost=" not in m.group(1):
        long_found.append("battle craft: the outline card has no 'phases=' and 'cost=' (probe>escalate>low>turn>finish>aftermath; cost=...)")
    return ([], found + long_found)


RIDDLES = ["that is not an answer", "it is the only one i have", "it is the only one", "that is not a reason", "that is not the same", "that is not the test", "that is not a good sum"]


def plain_check(num, body):
    """Plain Reading guard (rule E7). Supporting guard only: it finds riddle replies, unlinked surnames and
    long runs of bare dialogue; it cannot tell whether a scene makes sense. ERROR for every chapter (restart 2026-11-29)."""
    if not num:
        return [], []
    found = []
    low = body.lower()
    rid = sum(low.count(r) for r in RIDDLES)
    if rid > 1:
        found.append(f"plain: {rid} riddle replies ('That is not an answer.' type; max 1): say the meaning in plain words")
    chars = read(BIBLE / "characters.md")
    # Titles and role words are not surnames; a surname is fine once it has been linked
    # to a first name anywhere in the chapter, including inside a letter or a list.
    TITLE_WORDS = {"The", "A", "An", "Lord", "Dame", "Sir", "Lady", "Count", "Prince", "Princess", "King", "Queen", "Master", "Doctor"}
    for m in re.finditer(r"\*\*([A-Z][a-z]+)(?: [A-Z][a-z]+)* ([A-Z][a-z]+)\*\*", chars):
        first, last = m.group(1), m.group(2)
        if first in TITLE_WORDS or last in TITLE_WORDS or first in _EXEMPT or last in _EXEMPT:
            continue
        uses = [x.start() for x in re.finditer(rf"\b{last}\b", body)]
        if not uses:
            continue
        linked = re.search(rf"\b{first}(?: [A-Z][a-z]+)* {last}\b", body)
        if not linked:
            # Skip when the linked full form would violate an active reveal guard for this chapter.
            full = f"{first} {last}"
            blocked = False
            try:
                rg = json.loads(read(RULES / "reveal-guard.json"))
                for e in rg.get("entries", []):
                    if int(e.get("first_allowed", 1)) <= (num or 0):
                        continue
                    for pat in e.get("patterns", []):
                        try:
                            if re.search(pat, full):
                                blocked = True
                                break
                        except re.error:
                            pass
                    if blocked:
                        break
            except Exception:
                blocked = False
            if not blocked:
                found.append(f"plain: surname '{last}' is never linked to '{first}' in this chapter: write '{first} {last}' once")
    # Readability grade (Flesch-Kincaid, approximate): a GUIDE only. A hard grade-6 ceiling pushed writers to chop sentences.
    soft = []
    def _syllables(w):
        w = w.lower().strip(".,;:!?\"'()-")
        if not w:
            return 0
        groups = re.findall(r"[aeiouy]+", w)
        n = len(groups)
        if w.endswith("e") and n > 1:
            n -= 1
        return max(1, n)
    _words = words(body)
    _sents = sentences(body)
    if _words and _sents:
        _syll = sum(_syllables(w) for w in _words)
        _grade = 0.39 * (len(_words) / len(_sents)) + 11.8 * (_syll / len(_words)) - 15.59
        if _grade > 8:
            soft.append(f"plain: reading grade {_grade:.1f} is high (guide only, owner order 2026-11-29): use commoner words; never fix it by cutting sentences")
    run = best = 0
    for para in body.split("\n\n"):
        if para.lstrip().startswith('"') and para.count('"') == 2 and len(para.split()) < 14:
            run += 1; best = max(best, run)
        else:
            run = 0
    if best >= 8:
        found.append(f"plain: a run of {best} bare short dialogue lines with no action or narration (max 7): show who speaks and what is meant")
    return (soft, found)



_ABBREV = {"mr", "mrs", "ms", "dr", "st", "vs", "etc", "no"}
_REPEAT_OK = {"had", "that", "is", "very", "no", "so", "ha", "knock", "tick", "boom", "well", "bye", "yes", "now"}
_CFG = novel_cfg()
_NAMES = "|".join(re.escape(x) for x in _CFG.get("cast", [])) or "(?!)"
_EXEMPT = set(_CFG.get("surname_exempt", []))


def syntax_check(body, wc):
    """Hard syntax guards (owner order 2026-11-29): sentences cut in the middle, stray words, huge paragraphs, no dialogue.
    Returns a list of ISSUE strings. They catch the mechanical damage of chapters 33-109 that the old statistics missed."""
    issues = []
    cut = []
    for m in re.finditer(r"(?<!\.)\b([A-Za-z]+)\.\s+([a-z]\w*)", body):
        if m.group(1).lower() in _ABBREV:
            continue
        cut.append(m.group(1) + ". " + m.group(2))
    if len(cut) >= 3:
        issues.append(f"{len(cut)} sentences cut in the middle (period followed by a lowercase word), e.g. '{cut[0]}': write whole sentences")
    stray = re.findall(r"(?:^|[.!?]\s+)(?:He|She|They)\s+(?:He|She|They|" + _NAMES + r")\b", body, re.M)
    if stray:
        issues.append(f"stray word at a sentence start x{len(stray)} (like 'He Mara asked'): fix the sentence")
    fn = r"(?:the|a|an|and|of|to|in|on|at|he|she|it|they|was|were)"
    reps = [m.group(0) for m in re.finditer(r"\b(" + fn + r")\s+\1\b", body, re.I)]
    reps += [m.group(0) for m in re.finditer(r"\b([A-Z][a-z]+) ([a-z]+)\b", body)
             if m.group(1).lower() == m.group(2) and m.group(1).lower() not in _REPEAT_OK]
    if reps:
        issues.append(f"repeated word x{len(reps)}, e.g. '{reps[0]}': fix the sentence")
    paras = [x for x in re.split(r"\n\s*\n", body) if x.strip()]
    big = [len(words(x)) for x in paras if len(words(x)) > 120]
    if big:
        issues.append(f"{len(big)} paragraph(s) over 120 words (longest {max(big)}): split it into paragraphs of 3-5 sentences")
    if wc > 500 and not any(re.search("[\"“]", x) for x in paras):
        issues.append("no dialogue at all: add a real exchange")
    return issues


def audience_check(num, body):
    """Plain word map for the audience (style-pack.md section 5). Style bans (as if, like a, mood shortcuts, analogy words)
    were REMOVED 2026-11-29: they pushed writers into flat, chopped prose. Returns (warnings, errors)."""
    conf = settings()
    strict = str(conf.get("plain_language_strict", "false")).strip().lower() in ("1", "true", "yes")
    low = body.lower()
    found = []

    caps = len(re.findall(r"\bDoors?\b", body))
    labels = len(re.findall(r"\[(?:Vacuss )?Door\]", body))
    if caps - labels > 0:
        found.append(f"audience: capital Door x{caps - labels} in narration: write 'a black opening' for the power")

    knock_magic = len(re.findall(r"\bknocked?\b[^.!?\n]{0,45}\bshadow|\bshadow[^.!?\n]{0,45}\bknocked?\b", low))
    if knock_magic:
        found.append(f"audience: 'knock' used for the power x{knock_magic}: write 'tap the shadow'")

    bare_dust = len(re.findall(r"(?<!grey )(?<!gray )(?<!stone )\bdust\b", low))
    if bare_dust:
        found.append(f"audience: bare 'dust' x{bare_dust}: say gray dust, dirt or stone dust")
    ash_hits = len(re.findall(r"\bash\b", low))
    if ash_hits and re.search(r"\b(veil|husk|ember|enemy|body)\b[^.!?\n]{0,40}\bash\b", low):
        found.append("audience: 'ash' used for remains: write gray dust")

    for m in re.finditer(r"\bLance (Nine|One)\b", body):
        near = body[max(0, m.start() - 90): m.end() + 90].lower()
        if "group" not in near:
            found.append("audience: 'Lance Nine/One' without a plain 'group' gloss nearby: say 'a group of five students'")
            break
    return ([], found) if strict else (found, [])


ADJ_WORDS = set("""tall short long small big large little thin thick dark black white grey gray red blue green gold golden
silver brown pale old new cold warm hot soft hard sharp quick slow heavy light bright dull broken wet dry clean neat plain
matte rough smooth faint deep wide narrow round flat iron brass copper wooden sun-brown pale-gold dark-brown""".split())
TIME_WORDS = re.compile(r"\b(morning|afternoon|evening|night|dawn|dusk|noon|midnight|hour|o'clock|before|after|tonight|today|"
                        r"yesterday|tomorrow|Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday|November|October|"
                        r"December|January|February|March|April|May|June|July|August|September|week|day|bell|minutes?|seconds?)\b", re.I)


def style_check(num, body):
    """Style guards added by owner order 2026-12-08. WARNINGS only (guides, not gates): two adjectives in a row before
    a noun (style-pack section 5: at most one adjective at a noun's first sight), and scene openings with no time cue
    (style-pack section 2: in the first three sentences of a scene say when and who). Also counts 'did not' beats."""
    if not num:
        return []
    notes = []
    pairs = []
    for m in re.finditer(r"\b([A-Za-z-]+),? (?:and )?([A-Za-z-]+) ([a-z][a-z-]+)\b", body):
        a, b = m.group(1).lower(), m.group(2).lower()
        if a in ADJ_WORDS and b in ADJ_WORDS:
            pairs.append(m.group(0))
    if pairs:
        notes.append(f"style: {len(pairs)} stacked adjectives (max 0 per noun at first sight): e.g. '{pairs[0]}'")
    scenes = [s for s in re.split(r"^\* \* \*$", body, flags=re.M) if s.strip()]
    missing = 0
    for sc in scenes:
        paras = [p for p in sc.split("\n\n") if p.strip() and not p.lstrip().startswith(("#", ">"))]
        head = " ".join(paras[:3])
        if not TIME_WORDS.search(head):
            missing += 1
    if missing:
        notes.append(f"style: {missing} scene(s) with no time cue in the first three sentences (say when, and who is there)")
    dn = len(re.findall(r"\bdid not\b|\bsaid nothing\b|\bdid not answer\b", body, re.I))
    if dn > 6:
        notes.append(f"style: {dn} 'did not' / 'said nothing' beats (max 6): give the quiet character one visible reaction instead")
    return notes


def main():
    strict = True  # LOCKED: always strict (owner order 2026-11-27)
    args = [x for x in sys.argv[1:] if x != "--strict"]
    if len(args) != 1:
        sys.exit(__doc__)
    path = Path(args[0])
    raw = read(path)
    if not raw.strip():
        print("SUMMARY: FAIL file empty or missing")
        return
    body = clean_body(raw).replace("’", "'").replace("‘", "'")
    wc = len(words(body))
    mm = re.match(r"chapter-(\d+)\.md$", path.name)
    lo, hi = chapter_word_range(int(mm.group(1)) if mm else None)
    issues, notes = [], []

    if wc < lo or wc > hi:
        issues.append(f"word count {wc} outside {lo}-{hi}")
    hi_ = heading_issue(raw, int(mm.group(1)) if mm else None)
    if hi_:
        issues.append(hi_)

    EN = story_language() == "en"   # English-specific checks run only for English; the others are language-neutral
    if not EN:
        notes.append(f"story language '{story_language()}': English-only checks (banned phrases, syntax, AI-tell, reading level, plain reading, battle craft) are skipped; the novel's style pack carries them")
    low = body.lower()
    for phrase, mx in (load_banned() if EN else []):
        c = len(re.findall(r"\b" + re.escape(phrase) + r"\b", low))
        if c > mx:
            issues.append(f"banned phrase '{phrase}' x{c}" + (f" (max {mx})" if mx else ""))

    cw = [w for w in content_words(body) if w not in STOP]
    seen = {}
    for g in ngrams(cw, 5):
        seen[g] = seen.get(g, 0) + 1
    reps = [" ".join(g) for g, c in seen.items() if c > 1]
    _rg_max = 3
    try:
        _rg_max = int((load_json(RULES / "text-guard.json", {}) or {}).get("repeated_5gram_max", 3))
    except Exception:
        _rg_max = 3
    if len(reps) > _rg_max:
        issues.append(f"{len(reps)} repeated 5-grams inside chapter, e.g. '{reps[0]}'")

    num = None
    m = re.search(r"chapter-(\d+)", path.name)
    if m:
        num = int(m.group(1))
    prevs = [c for c in chapter_files() if num is None or c[0] < num][-setting_int("repeat_window"):]
    mine6 = content_ngrams(body, 6)
    for pn, pp in prevs:
        ov = mine6 & content_ngrams(clean_body(read(pp)), 6)
        if len(ov) >= 3:
            issues.append(f"{len(ov)} 6-grams shared with chapter {pn}, e.g. '{' '.join(next(iter(ov)))}'")

    ss = sentences(body_text(raw))
    if ss and prevs:
        pss = sentences(body_text(read(prevs[-1][1])))
        if pss:
            for label, a, b in (("opening", ss[0], pss[0]), ("closing", ss[-1], pss[-1])):
                r = difflib.SequenceMatcher(None, a.lower(), b.lower()).ratio()
                if r > 0.6:
                    issues.append(f"{label} too similar to chapter {prevs[-1][0]} ({r:.2f})")

    canon = canon_tokens()
    if canon and story_language() != "de":
        unk = {}
        for s in sentences(body):
            toks = words(s)
            for w in toks[1:]:
                if w.endswith("'s"):
                    w = w[:-2]
                if w and w[0].isupper() and w.lower() not in canon and w.lower() not in STOP and w not in ("I",) \
                        and not w.lower().startswith("i'"):
                    unk[w] = unk.get(w, 0) + 1
        fresh = [w for w, c in unk.items() if c >= 2]
        if fresh:
            notes.append("capitalized words not in the glossary names (new names must be registered): " + ", ".join(sorted(fresh)[:15]))

    paras = [p for p in re.split(r"\n\s*\n", body) if p.strip()]
    dialog = sum(len(words(p)) for p in paras if p.lstrip().startswith(("\"", "“")))
    share = dialog / wc if wc else 0
    notes.append(f"dialogue share {share:.0%}; paragraphs {len(paras)}; avg {wc // max(len(paras), 1)} words/paragraph")
    if share > 0.65:
        issues.append(f"dialogue share {share:.0%} very high (talking heads)")
    if share < 0.1 and wc > 500:
        notes.append("very little dialogue")
    if share < 0.25 and wc > 500:
        notes.append(f"WARNING dialogue share {share:.0%} below the 25-40% guide (warning only, owner order 2026-11-26): do not pad; add a real exchange only if the scene needs it")
    names = set(re.findall(r"(?<=[a-z,;:] )[A-Z][a-z]+(?: [A-Z][a-z]+)*", body))
    _nt_max = 16
    try:
        _nt_max = int((load_json(RULES / "text-guard.json", {}) or {}).get("name_term_max", 16))
    except Exception:
        _nt_max = 16
    if len(names) > _nt_max and story_language() != "de":   # German capitalizes every noun, so capitals do not mean names there
        issues.append(f"{len(names)} distinct capitalized names/terms (max {_nt_max}, target 12): cut background names, see CLARITY AND PICTURE")
    glued = re.findall(r"\b[a-z]{2,}[A-Z][a-z]+\b|\b[a-z]{3,}\d+\b", re.sub(r"\*\*\[[^\]]*\]\*\*", "", body))
    if glued:
        issues.append("glued words or typos (missing space?): " + ", ".join(sorted(set(glued))[:6]))
    dash = (raw.count("—") + raw.count("--")) * 1000 / max(wc, 1)
    notes.append(f"em-dashes per 1000 words: {dash:.1f}")
    if dash > 12 and EN:   # Spanish, Indonesian and others open dialogue with a dash
        issues.append(f"em-dash overuse ({dash:.1f}/1000 words)")

    # AI-tell heuristics
    sl = [len(words(x)) for x in sentences(body)]
    if len(sl) > 20:
        mean = sum(sl) / len(sl)
        sd = (sum((x - mean) ** 2 for x in sl) / len(sl)) ** 0.5
        notes.append(f"sentence length mean {mean:.1f}, variation {sd / mean:.2f} (human prose usually > 0.45)")
        if mean < 6 or mean > 16:
            notes.append(f"WARNING sentence length mean {mean:.1f} is far from the usual 8-13 (guide only; never fix it by joining or cutting sentences mechanically)")
        short = sum(1 for x in sl if x <= 5) / len(sl)
        if sd / mean < 0.3 and short < 0.05:
            notes.append("rhythm is too even: add fragments and very short sentences")
    contrast = len(re.findall(r"\b(?:wasn't|weren't|isn't|aren't|not)\b[^.!?\n]{0,50}\b(?:but|just)\b", body, re.I)) \
        + len(re.findall(r"(?:wasn't|weren't|isn't|didn't)[^.!?\n]{0,40}[.!?]\s+It (?:was|is)\b", body, re.I))
    if EN and contrast > 3:
        issues.append(f"'not X but Y' contrast pattern x{contrast} (AI tell)")
    starts = {}
    for x in sentences(body):
        w = words(x)
        if w:
            starts[w[0].lower()] = starts.get(w[0].lower(), 0) + 1
    if sl and starts:
        top, c = max(starts.items(), key=lambda kv: kv[1])
        if c / len(sl) > 0.30 and c > 8:
            notes.append(f"WARNING {c} sentences start with '{top}' ({c / len(sl):.0%}): vary openers by hand, never with a script")
    triples = len(re.findall(r"\b\w+, \w+(?: \w+)?, and \w+", body))
    if EN and triples > 6:
        issues.append(f"rule-of-three lists x{triples}: cut most of them")

    if EN:
        issues += syntax_check(body, wc)
    bw, be = battle_check(int(mm.group(1)) if mm else None, body) if EN else ([], [])
    pw, pe = plain_check(int(mm.group(1)) if mm else None, body) if EN else ([], [])
    aw, ae = audience_check(int(mm.group(1)) if mm else None, body) if EN else ([], [])
    notes += ["WARNING " + x for x in bw + pw + aw]
    notes += ["WARNING " + x for x in (style_check(int(mm.group(1)) if mm else None, body) if EN else [])]
    issues += be + pe + ae
    print(f"Words: {wc} (target {lo}-{hi})")
    for n in notes:
        print("note:", n)
    for i in issues:
        print("ISSUE:", i)
    print("SUMMARY:", "OK" if not issues else f"{len(issues)} issue(s) to fix")
    if strict and issues:
        sys.exit(1)


if __name__ == "__main__":
    main()
