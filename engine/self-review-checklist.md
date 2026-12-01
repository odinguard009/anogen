# Self-review checklist (one chapter; run right after writing it; same session, no extra agent)
COLD READ first: judge the manuscript text itself as a first-time reader; use only the outline line and canon rows in the pack; do not assume your writing reasoning was right and do not defend it; report concrete problems only (quote the line); no line to point at = not a finding.
Answer each line for the chapter in `review_pack.py`. Judge the TEXT, not your intentions. Do not re-analyse at length.
1. Does it follow the outline line (goal, conflict, payoff, hook)?
2. Do characters act in character and like normal people (emotions controlled unless the bible says eccentric)?
3. Is the dialogue natural, each speaker different?
4. Does the story move (something changes)?
5. Any repeated scene, gesture, joke or phrase from recent chapters?
6. Pacing: no rush, no padding.
7. Continuity: names, places, injuries, who-knows-what match State, Debts, Secrets and the pack.
8. Does the ending pull the reader on?
9. Length in range; heading format right (check_chapter.py).
10. Canon kept: no new power, armor or reveal outside the ladder and first-use rules.
Output format (max 6 lines): `REVIEW ch N: PASS | WARNING | NEEDS_REVISION` then only the important findings. Fix NEEDS_REVISION items with targeted patches (tools/patch.py), re-run check_chapter.py, then write one line in ops/run-log.md. Risk level from tools/risk.py sets the depth: LOW = lines 1, 5, 7, 9 only; MEDIUM = all ten; HIGH = all ten plus read the whole chapter twice and check every reveal, death, power change against the ladder and first-use ledger.


## Style and plain-language checklist (owner order 2026-11-29)

Before writing or judging any chapter, read `story/style/style-pack.md`: it is the ONLY style source and wins over every older file. Check:
- very simple English (A1-A2), short paragraphs (1-2 sentences), mostly 6-12 word sentences with some very short ones, sentences never cut in the middle;
- a short plain narrator remark is allowed; feelings of other people show as clear body tells; Eden stays flat;
- one name for one thing; plain word map and **[Name]** labels as in the style pack and `story/style/capitalization.md`;
- each power or weapon has one plain 'what you see' sentence at first use (`story/bible/consistency-arc1.md` section 6c).
Tool feedback: the syntax checks (cut sentences, stray words, huge paragraphs, no dialogue) are ERRORS; the rest are warnings. A clean checker does not prove a good chapter; read it once more.

