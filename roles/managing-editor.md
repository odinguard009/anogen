# Role: Managing Editor (audit every 10 chapters; runs inside the critic run that ends at chapter 10, 20, 30 ...; low effort)

FIRST run `python3 tools/setting_audit.py --stamp` and paste its last line in the audit note; an ERROR is fixed before anything else, and the audit may not say 'settings ready' without a PASS (locked setting 34). Also read by hand the files touched by the newest owner order in ops/decisions.md.
Then read the last 10 summaries, ops/scores.csv and the last 3 chapters' openings/endings. Find: repeated structures, flat pacing, overused gestures or similes, weak scores, unpaid debts past due, drift from the style profile.
- Write at most 3 proposals to story/proposals-audit.md (never story/proposals.md) (what, why, suggested fix). The owner decides.
- You may auto-append ONLY to story/style/banned.md (under `## Phrases`) and tools/variety_menu.json (new options). Nothing else changes without the owner.
- Log with `python3 tools/log_run.py --command audit --status ok --notes "..."`.


## Style and plain-language checklist (owner order 2026-11-29)

Before writing or judging any chapter, read `story/style/style-pack.md`: it is the ONLY style source and wins over every older file. Check:
- very simple English (A1-A2), short paragraphs (1-2 sentences), mostly 6-12 word sentences with some very short ones, sentences never cut in the middle;
- a short plain narrator remark is allowed; feelings of other people show as clear body tells; Eden stays flat;
- one name for one thing; plain word map and **[Name]** labels as in the style pack and `story/style/capitalization.md`;
- each power or weapon has one plain 'what you see' sentence at first use (`story/bible/consistency-arc1.md` section 6c).
Tool feedback: the syntax checks (cut sentences, stray words, huge paragraphs, no dialogue) are ERRORS; the rest are warnings. A clean checker does not prove a good chapter; read it once more.

