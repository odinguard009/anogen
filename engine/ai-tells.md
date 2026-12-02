# AI-tell scan (avoid-ai-writing, vendored)
<!-- contract: factory rule file. One page: how the vendored avoid-ai-writing skill is used on chapters. Not part of the style lock. -->

Source: https://github.com/conorbronsdon/avoid-ai-writing (MIT, v3.41.0, commit b9aba8d). Copy in `engine/avoid-ai-writing/` (skill.md, references/patterns.md, detector/, scripts/, license, notice.md). Local changes to the copy (needed by the setting audit, which wants lowercase names and no old-era words): SKILL.md, NOTICE.md, LICENSE and detector/CATEGORIES.md are renamed to lowercase (skill.md, notice.md, license, detector/categories.md); one example word in references/patterns.md line 803 ("A cart" -> "A truck"). Code comments in detector/ still say the old names; that is harmless. Otherwise do not edit the copy; to update it, copy a newer release and log it in `docs/decisions.md`.

## Where it runs
1. Writer role step 5b: `python3 tools/ai_tells.py process/drafts/ch-NNN.md` after the four revision passes.
2. `tools/gate.py` runs it as the step "AI tells" (owner order 2026-12-02: apply fully, unlock if needed). Any ERROR rolls the chapter back like every other gate step.
Only when `story_language` is `en` (the patterns are English; other languages skip it with a NOTE, E5).

## What is an ERROR
Any finding of severity "high" in narration, or a detector score of 25 or more. Findings of lower severity are WARNINGs: read them in the cold read, fix when the narration is truly stiff, ignore when it is a plain true sentence. The detector skips text in quotation marks.
The raw detector (JSON): `node engine/avoid-ai-writing/scripts/detect.js --file FILE --context general --source-mode rendered-markdown`. If `node` is missing the check prints a NOTE and passes; then read the P0 and P1 lists in `engine/avoid-ai-writing/references/patterns.md` by hand and say so in the record.

## Rules for fiction (these win over the vendored text)
1. The gate step is the only blocking use. It is NOT part of `tools/check_chapter.py` (the syntax checker stays as locked) and it never edits text.
2. The novel's style pack wins on any conflict (E7). Do not change the style pack, craft-skills or the checker because of a hit. A false positive is handled by rewording the sentence, not by loosening the check.
3. Fix hits in NARRATION by hand, as targeted sentence edits (no script that cuts or swaps words). The skill's own contract agrees: minimal edits, keep what is already human.
4. DIALOGUE and a character's own voice are exempt: a person may say "that said" or speak in a stiff or formal way. Judge a spoken hit by whether that person would talk so.
5. Never add evidence, facts or lore to fix a hit. Never remove a plant, clue, debt or hook to fix a hit.
6. Marketing, LinkedIn or blog advice in the skill (voice profiles, `--context linkedin` and the like) does not apply to chapters. Use `--context general`.
7. Old chapters are not rewritten because of a hit (E7: forward only).
8. A clean scan proves nothing. Read the chapter (E7).
