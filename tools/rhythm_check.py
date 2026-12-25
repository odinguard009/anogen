#!/usr/bin/env python3
"""Rhythm, duplicate and merge check: the defects the strict checker never sees (0 tokens, standard library only).

Usage: rhythm_check.py [A-B] [--novel SLUG] [--summary] [--all]
Rules come from the "rhythm" block of input/rules/text-guard.json. Chapters >= rhythm.enforce_from: ERROR; older chapters: WARNING.
  one-sentence      more than single_sentence_narration_max of the narration paragraphs hold a single sentence (owner order 2026-12-15).
  staccato          staccato_run sentences in a row of staccato_words words or fewer in a paragraph, or tiny_narration_run narration paragraphs in a row of tiny_narration_words words or fewer.
  short paragraphs  more than short_para_ratio_max of the paragraphs have short_para_words words or fewer (staccato drift).
  duplicates        a paragraph or a sentence of 6+ words that appears twice in a chapter (merge artefact, copy-paste loop).
  loops             the same loop_ngram-word run repeated more than loop_repeat_max times (a fight or a beat that circles).
  double ending     the last paragraph repeats or paraphrases (similarity >= 0.8) one of the 25 paragraphs before it.
  ending            the chapter must end on . ! ? or a closing quote (a cut-off last sentence).
  lowercase start   a paragraph that starts with a lowercase letter (a cut sentence).
  tics              word or phrase counts above the limits in "tics" (a tic repeated until it is a signature).
  floor             fewer than min_words_warn words: WARNING only (E4 sets the hard floor of 2000).
Exit 1 only on ERROR. It never edits a chapter; a finding is fixed by rewriting the passage by hand."""
import re
import sys
from collections import Counter
from difflib import SequenceMatcher

from common import chapter_files, read, load_json, RULES, clean_body, word_count

SENT = re.compile(r"(?<=[.!?])[\"”')\]]*\s+")


def paras(text):
    """(number, text) with the same numbering as cast_check and the audit appendix: non-empty lines, heading = 1."""
    from cast_check import paragraphs
    return [(i, ln.strip().replace("*", "")) for i, ln in paragraphs(text)]


def norm(s):
    return re.sub(r"[^a-z0-9 ]", "", s.lower().replace("’", "'")).strip()


def check_chapter(n, text, c):
    r = c.get("rhythm", {})
    out = []
    pn = paras(text)
    ps = [p for _, p in pn]
    num = [i for i, _ in pn]
    wc = word_count(text)
    if not ps:
        return out
    dialog_ps = [p for p in ps if p[:1] in '"\u201c\u201d\'\u2018\u2019']
    narr_ps = [p for p in ps if p[:1] not in '"\u201c\u201d\'\u2018\u2019']
    short_base = narr_ps if narr_ps else ps
    short = sum(1 for p in short_base if len(p.split()) <= int(r.get("short_para_words", 6)))
    ratio = short / len(short_base)
    if ratio > float(r.get("short_para_ratio_max", 0.55)):
        out.append((f"short paragraphs: {short}/{len(short_base)} = {ratio:.0%} have <= {r.get('short_para_words', 6)} words (max {float(r.get('short_para_ratio_max', 0.55)):.0%}); join beats into paragraphs of 2-4 sentences", 0))
    # staccato, second layer (owner order 2026-12-15): narration must be built from connected paragraphs, not one-line drips
    is_dialog = lambda p: p[:1] in "\"“”'‘’" or p.startswith("* * *") or p.startswith("#")
    narr = [(i, p) for i, p in pn if not is_dialog(p)]
    if len(narr) >= 8:
        # exempt one-sentence narration paragraphs adjacent to dialog (dialog-own-line rule)
        one = []
        for idx, (i, p) in enumerate(narr):
            if len([x for x in SENT.split(p) if x.strip()]) > 1:
                continue
            # check adjacency to dialog in original pn
            pos = next((k for k,(pi,_) in enumerate(pn) if pi==i), None)
            adj_dialog = False
            if pos is not None:
                if pos > 0 and is_dialog(pn[pos-1][1]): adj_dialog = True
                if pos < len(pn)-1 and is_dialog(pn[pos+1][1]): adj_dialog = True
            if not adj_dialog:
                one.append((i,p))
        sr = len(one) / len(narr)
        lim = float(r.get("single_sentence_narration_max", 0.25))
        if sr > lim:
            out.append((f"one-sentence paragraphs: {len(one)}/{len(narr)} = {sr:.0%} of the narration paragraphs hold one sentence (max {lim:.0%}); fold the beats into paragraphs of 3-5 sentences and keep a one-line paragraph only for a real turn", one[0][0]))
    sw = int(r.get("staccato_words", 5))
    run_max = int(r.get("staccato_run", 3))
    hits = []
    for i, p in narr:
        run = 0
        for sent in [x for x in SENT.split(p) if x.strip()]:
            run = run + 1 if len(sent.split()) <= sw else 0
            if run >= run_max:
                hits.append((f"staccato: {run_max} sentences in a row of {sw} words or fewer in one paragraph: '{p[:60]}...'; join them with because, so, as, while or then", i))
                break
    pw = int(r.get("tiny_narration_words", 8))
    prun = 0
    prev_i = None
    for i, p in narr:
        # reset run if there was a non-narration (dialog) paragraph between
        if prev_i is not None and i != prev_i + 1:
            prun = 0
        prun = prun + 1 if len(p.split()) <= pw else 0
        if prun == int(r.get("tiny_narration_run", 3)):
            hits.append((f"staccato: {prun} narration paragraphs in a row of {pw} words or fewer (ending at paragraph {i}); join the beats", i))
        prev_i = i
    out.extend(hits[:4])
    if len(hits) > 4:
        out.append((f"staccato: {len(hits) - 4} more places like these; the whole chapter drips, rewrite its paragraphs", hits[4][1]))
    if wc < int(r.get("min_words_warn", 2050)):
        out.append((f"floor: {wc} words (target 2100-2400); the chapter hugs the 2000 floor", -1))
    seen = {}
    for i, p in enumerate(ps, 1):
        k = norm(p)
        if len(k.split()) >= 6 and k in seen:
            out.append((f"duplicate paragraph (same as paragraph {num[seen[k] - 1]}): '{p[:60]}...'", num[i - 1]))
        seen.setdefault(k, i)
    sseen = {}
    for i, p in enumerate(ps, 1):
        for s in SENT.split(p):
            k = norm(s)
            if len(k.split()) >= 7:
                if k in sseen and sseen[k] != i:
                    out.append((f"duplicate sentence (also in paragraph {num[sseen[k] - 1]}): '{s[:60]}...'", num[i - 1]))
                sseen.setdefault(k, i)
    # loops: one n-gram repeated too often
    ng = int(r.get("loop_ngram", 5))
    toks = norm(" ".join(ps)).split()
    grams = Counter(" ".join(toks[i:i + ng]) for i in range(len(toks) - ng + 1))
    stop = ("said", "asked", "looked at", "he said", "she said")
    bad = [(g, k) for g, k in grams.items() if k > int(r.get("loop_repeat_max", 3)) and not any(g.startswith(x) for x in stop)]
    for g, k in sorted(bad, key=lambda x: -x[1])[:3]:
        out.append((f"loop: '{g}' repeated {k} times (max {r.get('loop_repeat_max', 3)}): the scene circles; move it forward", 0))
    last = ps[-1]
    if not re.search(r"[.!?…][\"”')\]]*$", last):
        out.append((f"ending: the last paragraph does not end on a full stop, ! or ?: '{last[-60:]}'", num[-1]))
    for j, p in enumerate(ps[-26:-1], max(1, len(ps) - 25)):
        if len(p.split()) >= 5 and SequenceMatcher(None, norm(p), norm(last)).ratio() >= 0.8:
            out.append((f"double ending: the last paragraph repeats paragraph {num[j - 1]}: '{last[:60]}...'", num[-1]))
            break
    for i, p in enumerate(ps, 1):
        if p[0].islower():
            out.append((f"lowercase start: '{p[:50]}'", num[i - 1]))
    low = text.lower()
    for tic, mx in (r.get("tics") or {}).items():
        k = len(re.findall(rf"\b{re.escape(tic)}\b", low))
        if k > int(mx):
            out.append((f"tic: '{tic}' x{k} (max {mx})", 0))
    return out


def check(lo=None, hi=None):
    c = load_json(RULES / "text-guard.json", {}) or {}
    if not c.get("rhythm"):
        return []
    enforce = int(c["rhythm"].get("enforce_from", c.get("enforce_from", 1)))
    if "--enforce" in sys.argv:  # the gate checks the chapter it is promoting at full strength, old or new
        enforce = 0
    res = []
    for n, p in chapter_files():
        if lo and n < lo or hi and n > hi:
            continue
        for msg, para in check_chapter(n, read(p), c):
            soft = para == -1  # floor is always a WARNING
            res.append(("ERROR" if n >= enforce and not soft else "WARNING", n, f"[{n:03d}.{max(para, 0)}] {msg}"))
    return res


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    lo = hi = None
    if args and re.match(r"^\d+(-\d+)?$", args[0]):
        a, _, b = args[0].partition("-")
        lo, hi = int(a), int(b or a)
    res = check(lo, hi)
    errs = [r for r in res if r[0] == "ERROR"]
    warns = [r for r in res if r[0] == "WARNING"]
    if "--summary" in sys.argv:
        by = Counter(re.sub(r"^\[\d+\.\d+\] ", "", r[2]).split(":", 1)[0] for r in res)
        for k, v in by.most_common():
            print(f"{v:4d}  {k}")
    else:
        for lv, n, msg in res if "--all" in sys.argv else errs + warns[:30]:
            print(f"{lv}: {msg}")
        if len(warns) > 30 and "--all" not in sys.argv:
            print(f"... {len(warns) - 30} more warnings (older chapters; --all lists them, --summary counts them)")
    print(f"RHYTHM CHECK: {len(errs)} error(s), {len(warns)} warning(s) (old-chapter debt)")
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
