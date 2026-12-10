#!/usr/bin/env python3
"""Introduction and consistency check (owner order 2026-12-01, after the chapter 1 review). A gate step.

Three mistakes the owner found in a finished chapter, now caught by the tool:
 1. ONE THING, ONE NAME: a named term ("Spell Grammar") and a loose phrase for the same thing ("spell verbs") in one chapter.
    The check finds a multi-word capitalised term whose first word also starts a lowercase phrase elsewhere in the chapter.
 2. A PLACE OR GROUP IS NEVER EXPLAINED: the first mention of a capitalised term that is new to the story (not in an earlier
    chapter) must say what it is in the same or the next sentence: a comma, "of", "the ... of", or a kind word (school, city, ...).
 3. A NAME NEEDS A WHO: the first mention of a person name that is new to the story must say who this is: a role or tag
    (", the ...", "a boy", "the clerk"), a word like named/called/knew, or the name spoken in dialogue (relaxed 2026-12-10, D7 A).
Escape for a real exception (a pun, a nickname): add the word or phrase to "intro_ok" in input/rules/lang-exceptions.json.
Usage: intro_check.py N-M | N     Exit 1 on any ERROR line. Standard library only."""
import json
import re
import sys

from common import BIBLE, CHAPTERS, RULES, canon_names, chapter_files, load_json, read

KIND = re.compile(r"\b(school|academy|college|city|town|village|kingdom|realm|palace|castle|hall|tower|garden|roof|river|lake|sea|"
                  r"mountain|forest|army|order|guard|police|committee|council|court|house|family|guild|corps|service|command|"
                  r"class|lesson|subject|festival|dance|ball|custom|rite|law|rule|year|day|land|world|planet|continent|"
                  r"observatory|library|inn|shop|market|street|lane|bridge|wall|gate|nation|assembly|temple|church)\b", re.I)
NAME_CUE = re.compile(r"\b(named|called|name was|knew|known|recogni[sz]ed|everyone|heard of|famous|reputation|vice-chair|chair|captain|"
                      r"master|teacher|student|girl|boy|man|woman|prince|princess|king|queen|duke|lord|lady|friend)\b", re.I)
ADJ = {"old", "new", "royal", "great", "high", "grey", "dark", "white", "black", "red", "long", "low", "big", "small", "young"}
COMMON = {"The", "A", "An", "He", "She", "It", "They", "We", "I", "His", "Her", "Their", "Its", "This", "That", "These", "Those",
          "One", "Two", "Three", "Spell", "Old", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday", "January", "February", "March", "April", "May",
          "June", "July", "August", "September", "October", "November", "December", "Chapter", "Yes", "No", "Not", "Then", "There"}


def body_of(n):
    for k, p in chapter_files():
        if k == n:
            lines = [l for l in read(p).splitlines() if l.strip() and not l.startswith(("#", ">"))]
            return "\n".join(lines)
    return ""


def earlier_text(n):
    return "\n".join(read(p) for k, p in chapter_files() if k < n)


def sentences(par):
    return [s.strip() for s in re.split(r"(?<=[.!?])[\"')\]]*\s+", par) if s.strip()]


def check(n):
    body = body_of(n)
    if not body:
        return [("ERROR", f"ch {n}: no chapter text")]
    ex = load_json(RULES / "lang-exceptions.json", {}) or {}
    ok = {x.lower() for x in ex.get("intro_ok", [])}
    before = earlier_text(n).lower()
    out = []
    # 1. one thing, one name
    terms = set(re.findall(r"(?<![.!?\"“]\s)(?<=[a-z,;:] )([A-Z][a-z]+(?: [A-Z][a-z]+)+)", body))
    for t in sorted(terms):
        if t.lower() in ok:
            continue
        w, rest = t.split(" ", 1)
        head = rest.split(" ")[-1].lower()
        for m in re.finditer(r"\b" + re.escape(w.lower()) + r" ([a-z]{3,})\b", body):
            nxt = m.group(1)
            if w.lower() in ADJ or re.search(r"(ed|ing|ly)$", nxt):
                continue  # 'old grass', 'lantern worked': an adjective or a verb, not a second name
            if nxt != head and nxt not in ("and", "the", "that", "with", "from", "was", "were", "for", "but", "not", "who", "had"):
                out.append(("ERROR", f"ch {n}: '{t}' and '{w.lower()} {nxt}': one thing, one name (use '{t}' every time, or add it to intro_ok)"))
                break
    # 2. new terms are explained on first mention
    for t in sorted(terms):
        if t.lower() in ok or t.lower() in before:
            continue
        i = body.find(t)
        pars = [p for p in body.split("\n") if t in p]
        sents = sentences(pars[0]) if pars else []
        j = next((k for k, s in enumerate(sents) if t in s), 0)
        win = " ".join(sents[j:j + 2]) if sents else ""
        around = win.replace(t, " ")
        if not (KIND.search(t) or KIND.search(around) or re.search(r",|\bof\b", around)):
            out.append(("ERROR", f"ch {n}: first mention of '{t}' does not say what it is (add a plain kind word or a short gloss in the same or next sentence)"))
    # 3. person names are known on the page; single-word places are explained like other new terms
    glossary = sorted(x for x in canon_names() if re.fullmatch(r"[A-Z][a-z]+", x) and x not in COMMON)
    counts = {x: len(re.findall(r"\b" + x + r"\b", body)) for x in glossary}
    present = [x for x in glossary if counts[x]]
    pov = max(present, key=lambda x: counts[x]) if present else ""
    for name in present:
        if name.lower() in ok or name.lower() in before or name == pov:
            continue
        pat = re.compile(r"\b" + name + r"\b")
        pars = [p for p in body.split("\n") if pat.search(p)]
        first = pars[0]
        placelike = all(re.search(r"\b(of|in|at|to|from|near|across|over|toward)\s+(the\s+)?" + name + r"\b", m_) or
                        re.search(name + r"\s+(Academy|Royal|School|Palace|Castle|Wall|Bridge|Street|Lane)\b", m_)
                        for m_ in [s_ for p in pars for s_ in sentences(p) if pat.search(s_)])
        if placelike:
            sents = sentences(first)
            j = next(k for k, s_ in enumerate(sents) if pat.search(s_))
            ws = sents[j].split()
            k = next(i for i, w_ in enumerate(ws) if name in w_)
            win = " ".join(ws[max(0, k - 5):k] + ws[k + 1:k + 6])
            if not (KIND.search(win.replace("yard", "")) or "," in " ".join(ws[k:k + 1] + ws[k + 1:k + 2]) or ws[k].endswith(",")):
                out.append(("ERROR", f"ch {n}: first mention of the place '{name}' does not say what it is (kind word or a short gloss in the same or next sentence)"))
            continue
        in_quote = any(pat.search(q) for q in re.findall(r"[\"\u201c][^\"\u201d]+[\"\u201d]", first))
        # Owner order 2026-12-10 (D7 A): a new person may be met in action or dialogue. A role or kind word
        # (", the captain", "the clerk", "a boy") or an apposition is enough; "X knew Y from Z" formulas are no longer required.
        cue = NAME_CUE.search(first) or re.search(r"\b" + name + r"\s*,\s*(the|a|an|his|her|their)\b", first)
        if in_quote or cue:
            continue
        out.append(("ERROR", f"ch {n}: first mention of '{name}': the reader is not told who this is "
                             "(give a role or tag, ', the captain', 'a boy', or let a speaker say the name)"))
    return out


def main():
    a = sys.argv[1] if len(sys.argv) > 1 else ""
    m = re.match(r"^(\d+)(?:-(\d+))?$", a)
    if not m:
        sys.exit(__doc__)
    lo, hi = int(m.group(1)), int(m.group(2) or m.group(1))
    res = []
    for n in range(lo, hi + 1):
        res += check(n)
    for lvl, msg in res:
        print(f"{lvl} {msg}")
    print(f"INTRO CHECK: {len(res)} problem(s) in ch {lo}-{hi}")
    sys.exit(1 if res else 0)


if __name__ == "__main__":
    main()
