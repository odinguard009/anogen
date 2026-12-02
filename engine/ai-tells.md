# AI-tell scan (avoid-ai-writing, vendored)
<!-- contract: factory rule file. One page: how the vendored avoid-ai-writing skill is used on chapters. Not part of the style lock. -->

Source: https://github.com/conorbronsdon/avoid-ai-writing (MIT, v3.41.0, commit b9aba8d). Copy in `engine/avoid-ai-writing/` (skill.md, references/patterns.md, detector/, scripts/, license, notice.md). Local changes to the copy (needed by the setting audit, which wants lowercase names and no old-era words): SKILL.md, NOTICE.md, LICENSE and detector/CATEGORIES.md are renamed to lowercase (skill.md, notice.md, license, detector/categories.md); one example word in references/patterns.md line 803 ("A cart" -> "A truck"). Code comments in detector/ still say the old names; that is harmless. Otherwise do not edit the copy; to update it, copy a newer release and log it in `docs/decisions.md`.

## Where it runs
Writer role, step 5 (cold read), after the four revision passes and before the gate. Only when `story_language` is `en` (the patterns are English; other languages skip it, like the other English-only checks, E5).

## How to run
`node engine/avoid-ai-writing/scripts/detect.js --file process/drafts/ch-NNN.md --context general --source-mode rendered-markdown`

It is read-only and prints JSON: `score`, `label`, `issues` (type, text, severity). Node is optional: if `node` is missing, read the P0 and P1 lists in `engine/avoid-ai-writing/references/patterns.md` by hand instead and say so in the record.

## Rules for fiction (these win over the vendored text)
1. ADVISORY ONLY. It never blocks the gate and is never wired into `tools/gate.py` or `tools/check_chapter.py` (E6, E7).
2. The novel's style pack wins on any conflict (E7). Do not change the style pack, writer-guide, craft-skills or the checker because of a hit.
3. Fix hits in NARRATION by hand, as targeted sentence edits (no script that cuts or swaps words). The skill's own contract agrees: minimal edits, keep what is already human.
4. DIALOGUE and a character's own voice are exempt: a person may say "that said" or speak in a stiff or formal way. Judge a spoken hit by whether that person would talk so.
5. Never add evidence, facts or lore to fix a hit. Never remove a plant, clue, debt or hook to fix a hit.
6. Marketing, LinkedIn or blog advice in the skill (voice profiles, `--context linkedin` and the like) does not apply to chapters. Use `--context general`.
7. Old chapters are not rewritten because of a hit (E7: forward only).
8. A clean scan proves nothing. Read the chapter (E7).
