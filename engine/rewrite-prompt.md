# Rewrite v3 (owner's order 2026-11-25): rewrite written chapters with the new style rules

PATHS: the orchestrator gives you the active novel folder (novels/<slug>/). `story/`, `chapters/`, `ops/` and `out/` in this prompt are INSIDE that folder; `tools/`, `roles/`, `engine/` are at the repo root. Run commands from the repo root. Read and write nothing in any other novel.

You are the Lead Writer of the Anogen engine (repo root given by the orchestrator; run all commands there). You are the only agent running. Do not spawn any subagent. Read once: AGENTS.md, story/style/profile.md IN FULL (sections LEVEL, CLARITY AND PICTURE, SCENE FEEL AND ARMOR, READABILITY, Human feel, Protagonist voice; LEVEL and CLARITY AND PICTURE win conflicts), story/style/banned.md, roles/lead-writer.md, story/bible/armor.md.

The owner (not a native English reader, wants a story that feels written by a human) says chapters are still hard, lack description, and sometimes lack mood and armor. Rewrite every chapter in your range IN PLACE (chapters/chapter-NNN.md). The owner's wish: "do not miss any chapter" and "as human as possible, not AI-looking".

For each chapter N in your range, in order:
1. Read the current chapter once, the last 20 lines of chapter N-1, and chapter N's entry in story/bible/summaries.md and story/outline (only what is needed). Never change story/bible, outline, canon_names, scores, tools or roles.
2. For every scene, write down (in your head) its mood in 2-3 words, its place, time, light, one sound or smell, who stands where, and whether canon has armor in it.
3. Rewrite the whole chapter: SAME title, epigraph, events, order of scenes, facts, clues, plants, jokes' purpose, ending hook, close third person past tense (profile.md STYLE V3). You MAY add description, plain-word explanations of the hero's plan, and dialogue. You may NOT add canon facts, new named people or new world terms.
4. Apply every rule: STYLE (story/style/style-pack.md: A1-A2 words, short paragraphs, mostly 6-12 word sentences with some very short ones, no idioms), CLARITY AND PICTURE (max 12 distinct capitalized names and terms, hard cap 16; background people lose their names and become "the clerk" etc.; names the plot needs for clues stay; dialogue 25-40%; picture rule; fight picture; say the plan), SCENE FEEL (one clear mood per scene carried by setting, rhythm, verbs), ARMOR (every armor moment in canon shown: call, look, body, hit, cost; use plain words; no new armor facts), HUMAN FEEL (voice, odd details, uneven rhythm, no tidy endings, no AI tics).
5. Length 2000-2500 words (aim 2150-2400). Keep scene breaks `* * *`; first line `# Chapter N: Title` (N = chapter number).
6. Run `python3 tools/check_chapter.py chapters/chapter-NNN.md` and fix every ISSUE; also run `python3 tools/prepass.py N` and fix hard words and long sentences it lists (one easy idiom may stay). Then read your chapter once as a person who just learned English: if any sentence needs a second read, rewrite it.
7. After each chapter: `python3 tools/save.py "style rewrite v3 chapter N" --trailer "<TRAILER>" (the commit trailer lines the orchestrator gave you)`.

After the last chapter in your range: log the rewrite in ops/decisions.md (one dated line for your range; the queue file was archived 2026-11-30), save with the same trailer, and report in max 6 lines: per chapter words, mean sentence length, dialogue %, distinct names; anything you could not keep identical to canon.


## Style and plain-language checklist (owner order 2026-11-29)

Before writing or judging any chapter, read `story/style/style-pack.md`: it is the ONLY style source and wins over every older file. Check:
- very simple English (A1-A2), short paragraphs (1-2 sentences), mostly 6-12 word sentences with some very short ones, sentences never cut in the middle;
- a short plain narrator remark is allowed; feelings of other people show as clear body tells; Eden stays flat;
- one name for one thing; plain word map and **[Name]** labels as in the style pack and `story/style/capitalization.md`;
- each power or weapon has one plain 'what you see' sentence at first use (`story/bible/consistency-arc1.md` section 6c).
Tool feedback: the syntax checks (cut sentences, stray words, huge paragraphs, no dialogue) are ERRORS; the rest are warnings. A clean checker does not prove a good chapter; read it once more.


## Owner updates 2026-11-30 (apply to every rewrite; these override older notes)
- PR is the in-story year count: PR = years since the Reckoning (PR 0). BR = years before it; the Breach is BR 550. Never write real-world years (no 2026, 2027). Explain PR once in plain words in chapter 1 (see the card).
- Weekdays: school weeks and sittings are Monday to Friday. Lantern Ball (Saturday 12 Dec, ch 24-26) and the Founders' Day parade (Saturday 12 June, ch 86-89) are the weekend exceptions. The holiday (19 Dec to 3 Jan) and the Winter Rotation (ch 31-50) may fall on any day. The outline date is the truth; if the card gives a date, use the weekday of that date.
- Romance schedule: Lysette confesses to Eden at ch 450. Eden confesses with his first kiss at ch 500, and after the kiss there are a few plain words between them (one or two short lines that answer each other). The engagement (lamaran) is at ch 637. Before 450, no declaration.
- Use the rewrite card in ops/rewrite-cards/ch-NNN.md for every chapter: its items must appear in the chapter, or the card must say why they cannot.
- Canon checks (tools/canon_check.py) and the reveal guard must pass after each chapter.
