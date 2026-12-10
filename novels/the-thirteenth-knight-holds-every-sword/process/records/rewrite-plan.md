# Rewrite plan: ch 1-96 under "Reader first" (owner order 2026-12-10)
Kind: RECORD | Owns: the step-by-step plan and status of the Reader-first rewrite of ch 1-96, for any AI | Not here: the reasons -> input/proposals.md; the rules -> input/style/style-pack.md and engine/writing-standard.md section J

## Why (one paragraph)
The owner found the novel hard to read and its scenes hard to picture. A study against two reference web novels (input/proposals.md, input/research/reference-patterns-2026-12-10.md) found: the narrator never says what Eden thinks, wants or plans; facts are chopped into fragments without "but / so / because"; conflicts are carried by documents and machines instead of people. The owner chose D1 A (Eden thinks on the page), D2 B (CHANGED 2026-12-10: the reader stays outside Eden's secret until the planned reveals; see style-pack section 1), D3 A (witness scenes at scene breaks), D4 B (length stays 2000-2500), D5 A (repair the outline first), D6 A (rewrite ch 1-96), D7 A (rule diet). He read three pilot chapters and approved: "Sudah enak, lanjut".

## Status
- DONE 2026-12-10: ch 1-23 rewritten or promoted under Reader first (ch 1-17 and 18-22 by hand, ch 23 from the approved pilot). Gate PASS, canon 0 error.
- RELEASED 2026-12-10: by-opencode-ch001-010 and by-opencode-ch001-020 (EPUB + DOC) uploaded with --clobber.
- NOT DONE: ch 24-96. Outline lines 24-50 and 51-96 still need their repair (step A) before each batch.
- PILOTS READY (already written to the new rules, owner-approved): process/drafts/pilot/chapter-005.md, chapter-023.md, chapter-094.md. Their outline lines are already repaired. For these three chapters: copy the pilot to process/drafts/ch-NNN.md, re-read it against the card, run the gate, record it.
- NEXT: ch 24, then 25 ... 96 in order, batch of 10 (repair outline -> card -> draft -> gate -> bk --keep-state -> release every 10 chapters).
- New chapters 97+ are NOT written until ch 96 is rewritten.

## Read first (every session)
1. AGENTS.md, then `python3 tools/start.py` (must show hold: no; a HOLD means stop).
2. engine/writer-guide.md, engine/writing-standard.md (sections I and J), input/style/style-pack.md (sections 1, 2, 2b are new and win over older lines), input/research/reference-patterns-2026-12-10.md.
3. One pilot chapter (process/drafts/pilot/chapter-005.md) as the model of the new voice.

## For each batch of 10 chapters
A. OUTLINE FIRST. For each chapter of the batch, edit its line in input/outline/arc-1.md or arc-2.md so it carries: Eden's want (one sentence), the opponent (a person), the visible stake, the one small question the chapter closes, the set-piece image (MAP), and the recipe it uses (writing standard rule 52: investigation, debate, aftermath, lesson, side character's flaw, plain plant, witness scene). Keep every canon event, plant, payoff, hook, date and reveal limit of the old line. Mark the line "(repaired YYYY-MM-DD, Reader first)". Physics puzzles become plain dangers; paperwork becomes a person who acts. Run `python3 tools/validate.py` (0 errors).
B. FOR EACH CHAPTER, in order:
   1. `python3 tools/rewrite_cards.py N-N`; read process/drafts/cards/ch-NNN.md (outline line, debts, reveal guard), the old chapter output/chapters/chapter-NNN.md, and the last page of chapter N-1.
   2. Write the scene logic card process/drafts/cards/ch-NNN-logic.md (shape: process/records/scene-logic-checklist.md section A, with Want, Map, Camera, Machine). Required from ch 51; strongly advised before.
   3. Write the new chapter to process/drafts/ch-NNN.md: `# Chapter N: Title`, scene breaks `* * *`, 2000-2500 words (aim 2100-2400). Keep the title unless the outline changed it. Rewrite whole scenes from the card; good old lines may be kept; never patch with a script.
   4. Four passes by hand (logic and cause; canon and props; staging and clarity with the 5-second test; style and proofread).
   5. `python3 tools/check_chapter.py novels/the-thirteenth-knight-holds-every-sword/process/drafts/ch-NNN.md` and `python3 tools/reader_check.py N` (it reads the draft): fix the text by hand until both are clean or only explained warnings stay.
   6. `python3 tools/gate.py N` (promotes on PASS, rolls back on FAIL; fix the text, never the rule).
   7. Write the summary block (`## Ch N - Title`, then one paragraph, then the tag line `hook: ... | open: ... | debts: ... | knows: ... | first-use: ...`) to a temp file and run `python3 tools/bk.py N SUMMARY_FILE --keep-state --trailer "<your commit trailer>"`. --keep-state is required for rewrites: state.md holds the snapshot of the newest chapter (96) and must not be overwritten.
C. AFTER THE BATCH: update threads.md, knowledge.md, the bible and timeline only if a fact changed; `python3 tools/chapter_canon.py A-B`; `python3 tools/ci.py`; push; report to the owner in Indonesian (3-6 lines) and ask him to read one chapter of the batch. Continue with the next batch unless he says stop.

## Known traps (from the work so far)
- intro_check: the first mention of a new name needs a role or an apposition (", a student in his fifth year,"); a sentence like "A boy named X" is not enough for a two-word name.
- check_chapter: at most 16 distinct capitalized names/terms (each "Eden" and "Eden Wren" counts once); "like a" at most 6; "nobody" at most 5; "for a long moment" is banned; "did not / said nothing" beats at most 6.
- A chapter marked `type: battle` in the outline needs 600 words of real action; a hazard that is not a fight should be `type: threat` (ch 5 was changed so).
- Recall Step needs a replay a minute old at most (bible/systems.md); Witness is not named before its first planned use.
- Canon: Okoru is one-armed; Exa is a lance with two plated wings, never a shield; Seraphine has illusions, swaps and a red thread, no wings; the Ashen (never "Embers"); King Theodric; Duke Aldous; Lysette Hollen (arc 2 had "Lysette Ward", now in the canon_fix list).
- Reveal guard: Eden may THINK that he is the Thirteenth Vigil and that his father is a duke; nobody may say it to him or hear him say it (input/rules/reveal-guard.json lists the exact forbidden phrases).
- Never edit the locked style files, check_chapter.py or style-lock.sha256 without the owner's order; never weaken a check to pass a chapter.

## Known traps (added 2026-12-10, after the ch 26-30 pass)
- Thornmere: Eden's thoughts may skip a fact, but never deny it. He was born in Thornmere; the public cover is Wren, a Thornmere-born commoner ward.
- The Duke is loud in company and grieves only alone, inside the helm. Never give him a quiet, dry voice in company. The ch 30 chapel is the one private scene.
- Silverfell: the Argentine lake palace (glossary). Naming it is allowed; the father link stays hidden until ch 160.
- Strent is vice-headmaster (bible), not bursar. Halvard Strent is the Tailor (reveal ch 185).
- Bertram Quell is the butler; Greta Vos is the head maid and bakes the honey-rye bread. Keep Tobin out of the household (he is a glossary name only, not canon in the house).
- Check the bible's look and voice entries for every character on the card before drafting.
