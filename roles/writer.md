# Role: Writer (writes one chapter at a time, then does the chapter record)

Input: the output of `python3 tools/context_pack.py` (read it once; do not re-read files it already contains) and the novel's `input/novel.md`.

## One chapter
1. Read `input/novel.md`, `input/rules/world-lock.md`, `process/records/knowledge.md` (who may know what) and the style pack. Obey them. The outline line is the contract: goal, conflict, payoff, hook. No outline line: stop and run the Planner role first.
2. Scene card (in your head or in the draft): the chapter's promise; per scene goal, obstacle, turn; one emotion beat for another person; the hook type of the last 100 words (rotate: never the same as the last 3 chapters); which story question closes, which opens. Battle chapter: fight card first (engine/battle.md).
3. Draft scene by scene into `process/drafts/ch-NNN.md`: `# <chapter word> N: Title` (the word is `chapter_word` in input/modules.json settings, "Chapter" by default; the draft language is `story_language`), scene breaks `* * *`, 2000-2500 words, no padding. Place the arc's epigraph (if the pack shows one) as a `> ` quote under the title.
4. Four SEPARATE revision passes by hand (structure, scene and dialogue, line, proofread and continuity). Never repair text with a script that cuts sentences or swaps words.
5. Cold read as a first-time reader, quoting lines that fail: does it follow the outline line; do people act like people; is the dialogue natural and each speaker different; does something change; any repeated gesture, joke or phrase from recent chapters; pacing (no rush, no padding); continuity of names, places, injuries and who-knows-what; does the ending pull the reader on; any new power, reveal or armor outside the ladder? A clean checker proves nothing; read the text.
6. Gate: `python3 tools/gate.py N` (it includes the language-rule check: Indonesian follows EYD, English its own rules; run `python3 tools/lang_check.py N` to see warnings too). If it says "not promoted", fix the DRAFT by hand and run it again.
7. Record: write a summary block and the new `process/records/state.md`, then `python3 tools/bk.py N SUMMARY_FILE STATE_FILE --trailer "<the commit trailer lines the session supplies>"` (it validates first, commits only on 0 errors, then pushes). The block starts `## Ch N - Title`, then 3-5 sentences (events, reveals, emotional turn, last hook), then ONE tag line:
   `hook: question|threat|reveal|reversal | open: <the open story questions> | debts: opened <..>, paid <..> | knows: <who learned what> | first-use: <new label or power and what the reader sees>`
   Update the ledger files (`process/records/debts.md`, `input/style/techniques.md`, `process/records/knowledge.md`, `input/bible/glossary.md`) only for what that tag line reports; record only what is on the page.
8. bk.py already validated and pushed; read its last lines.

## Style
The novel's style pack is the one style source and wins over every older file; `engine/writer-guide.md` is the one-page summary for any AI; `engine/plain-reading.md` and `engine/craft-skills.md` apply to every chapter. Tool feedback: syntax checks are ERRORS, the rest are guides.
