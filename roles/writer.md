# Role: Writer (writes one chapter at a time, then does the chapter record)

Input: the output of `python3 tools/context_pack.py` (read it once; do not re-read files it already contains) and the novel's `input/novel.md`.

## One chapter
1. Run `python3 tools/world_slice.py N-N` (only the world facts this chapter needs) and read `input/novel.md`, `input/rules/world-lock.md`, `process/records/knowledge.md` (who may know what) and the style pack. Obey them. The outline line is the contract: goal, conflict, payoff, hook. No outline line: stop and run the Planner role first.
2. Scene card: if `process/drafts/cards/ch-NNN-logic.md` exists, follow it and deepen it (never replace it or override the outline row); otherwise write it first. In short, the card holds: the chapter's promise; per scene goal, obstacle, turn; one emotion beat for another person; the hook type of the last 100 words (rotate: no run of 4 same types in a row); which story question closes, which opens. Battle chapter: fight card first (engine/battle.md). SCENE LOGIC CARD (owner order 2026-12-09): before drafting, fill one block per scene in `process/drafts/cards/ch-NNN-logic.md` (shape: `process/records/scene-logic-checklist.md` section A: purpose, why now, who is where and why, props and why, mechanism chain, dialogue intent, states to close, system terms, reader risk). `tools/scene_logic_check.py N` checks it inside the gate.
3. Draft scene by scene into `process/drafts/ch-NNN.md`: `# <chapter word> N: Title` (the word is `chapter_word` in input/modules.json settings, "Chapter" by default; the draft language is `story_language`), scene breaks `* * *`, 2000-2500 words, no padding. Place the arc's epigraph (if the pack shows one) as a `> ` quote under the title (the first chapter of every arc must have one: `tools/epigraph_check.py` blocks it). Fights, armor, aura and wings: read `engine/battle.md` part 3 and `bible/equipment.md` "Armor look, aura and wing wording" first (`tools/battle_check.py` blocks breaks).
4. Four SEPARATE revision passes by hand: Pass 1 logic and cause (Beat Justification Test on every beat, checklist B and C), Pass 2 canon and props (D and F), Pass 3 staging and clarity (E), Pass 4 style and proofread (structure, line, continuity). Never repair text with a script that cuts sentences or swaps words.
4b. INTRODUCTION PASS (owner order 2026-12-01; `python3 tools/intro_check.py N` runs inside the gate and blocks): (1) one thing, one name: the same class, place, group or object has the same words every time in the chapter, never a named term in one place and a loose phrase in another; (2) the first mention of every new place, school, group or term says what it is in plain words, in the same sentence; (3) the point-of-view character never knows a name the page has not earned: show how he knows it (he knew her by sight, someone says it, he reads it) before the narration uses it, and give the family name only when he knows it; (4) the reader meets every person with a look and a role before the story relies on them. A clean tool is still not proof: read for these four on purpose.
5. Cold read as a first-time reader, quoting lines that fail: does it follow the outline line; do people act like people; is the dialogue natural and each speaker different; does something change; any repeated gesture, joke or phrase from recent chapters; pacing (no rush, no padding); continuity of names, places, injuries and who-knows-what; does the ending pull the reader on; any new power, reveal or armor outside the ladder? A clean checker proves nothing; read the text.
5b. AI-tell scan (English only; also a BLOCKING gate step, `tools/ai_tells.py`): run `python3 tools/ai_tells.py process/drafts/ch-NNN.md` before the gate; fix ERROR hits in narration by hand under `engine/ai-tells.md`; dialogue is exempt.
6. Gate: `python3 tools/gate.py N` (it includes the language-rule check: Indonesian follows EYD, English its own rules; run `python3 tools/lang_check.py N` to see warnings too). If it says "not promoted", fix the DRAFT by hand and run it again.
7. Record: write a summary block and the new `process/records/state.md`, then `python3 tools/bk.py N SUMMARY_FILE STATE_FILE --trailer "<the commit trailer lines the session supplies>"` (it validates first, commits only on 0 errors, then pushes). The block starts `## Ch N - Title`, then 3-5 sentences (events, reveals, emotional turn, last hook), then ONE tag line:
   `hook: question|threat|reveal|reversal | open: <the open story questions> | debts: opened <..>, paid <..> | knows: <who learned what> | first-use: <new label or power and what the reader sees>`
   Update the ledger files (`process/records/debts.md`, `input/style/techniques.md`, `process/records/knowledge.md`, `input/bible/glossary.md`) only for what that tag line reports; record only what is on the page.
8. bk.py already validated and pushed; read its last lines.

## Permanent writing standard (owner order 2026-12-08)
Read `engine/writing-standard.md` before every chapter. It sets the length, the 500-word battle minimum, the one-adjective rule, the time cue in each scene opening, the visible reaction for quiet beats, and the rule that repairs are made by hand with the Edit tool, never by a script that swaps words. Work on `process/drafts/ch-NNN.md` (copy from output for a rewrite), then gate, then record.

## Style
The novel's style pack is the one style source and wins over every older file; `engine/writer-guide.md` is the one-page summary for any AI; `engine/plain-reading.md` and `engine/craft-skills.md` apply to every chapter. Tool feedback: syntax checks are ERRORS, the rest are guides.

## Story shape (E13, engine/writing-standard.md section H)
- The scene card has one more line: `theme link:` which beat of the arc's central theme this chapter serves.
- A side scene that serves no theme beat and pays no thread is cut before drafting.
- A reader who has not seen these notes must follow the chapter; if a scene needs the author's notes to make sense, rewrite it.

## Canon check after every chapter (owner order 2026-12-08)
- After each chapter is written, `python3 tools/chapter_canon.py N --fix` runs inside `tools/gate.py N`. It repairs the known wrong names automatically (the list is `canon_fix` in the novel's `input/rules/text-guard.json`), prints each repair, and blocks promotion on any remaining flag: a meta word (outline, S0-S3, owner order, canon) or narration in "we/us/our" (close third person).
- The automatic repair replaces only the listed phrases. It never cuts a sentence and never changes another word. Every new wrong name found by hand is added to `canon_fix` with its canon source, in the same batch.
- A repaired chapter is re-read by hand before the gate; the repair does not replace the reading.

## Rhythm-safe drafting (prevent validate rhythm_check churn)
- Do not write 3 sentences in a row of 5 words or fewer in the same paragraph; join with because/so/as/while/then or merge the beat.
- Do not leave runs of 3 short narration paragraphs (<=8 words) in a row; fold into one paragraph.
- Keep narration paragraphs mostly 3-5 sentences; a one-line paragraph is only for a real turn/hook.
- Vary sentence length; avoid drip/staccato cadence. After drafting, self-scan the flagged shape before gate.

## Release discipline
- When fixing batch issues: fix all -> re-run checks/validate until clean -> rebuild EPUB/DOCX once -> upload once. Do not upload after every small fix.

## Scene logic (owner order 2026-12-09, engine/writing-standard.md section I)
- Subtraction test (rule 40-42): every person, object and named term must change the chain, a choice, a clue, a cost or a relationship beat, or it is cut. A reason to stand there is not a function. Whatever gets its own sentence or explanation must act in the scene. A patch never adds a new prop or bystander to carry a hint. `python3 tools/decor_scan.py N` lists once-mentioned props as candidates; `python3 tools/new_things.py N` lists what a patch adds (rule 42: run it before saving any patch); the card needs `without:` on every Present and Props line.
- No detail without a reason: events, who stands where, every object, every line of dialogue. If a reader could ask "why?", the page already answers it, or the mystery is deliberate and marked on the card.
- Card first, then draft, then the Beat Justification Test in Pass 1. A beat with a missing answer is rewritten or cut.
