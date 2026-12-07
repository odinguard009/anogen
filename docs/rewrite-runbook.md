# Rewrite runbook (any AI, any novel)

For an owner order to rewrite written chapters. Without that order no written chapter is edited (E10). One role at a time, no sub-agents (E1).

## Before the first chapter
1. `python3 tools/start.py --novel <slug>`: 0 ERROR lines, setting audit PASS. A HOLD or a running batch of another session stops you.
2. `python3 tools/ci.py` prints GREEN (add `--full` once per session). If it is red, fix that first; never push red.
3. Read AGENTS.md, `engine/writer-guide.md`, the novel's `input/novel.md`, `input/rules/world-lock.md`, `input/style/style-pack.md`, `input/bible/appearance.md`. Note the describe-once rule (N13): a character, object or place is described once, at its first mention in the novel; never repeated afterwards.
4. `python3 tools/rewrite_queue.py --write` builds `process/records/rewrite-queue.md` (tier per chapter, in chapter order).

## For every chapter, in chapter order
1. `python3 tools/rewrite_cards.py N-N` writes the card (outline line, debts, reveal limits, romance stage). Read it, the outline line, the old chapter and the previous chapter's last page.
2. Write the new text to `process/drafts/ch-NNN.md` (heading `# Chapter N: Title`, scene breaks `* * *`, 2000-2500 words, aim 2100-2400). Rewrite whole scenes; do not patch sentences and never run a script that swaps words or cuts sentences.
3. Four revision passes by hand (engine/craft-skills.md). Check by hand what no tool can: does each scene make sense, is the first mention of every character described once, does the ending hand over to the next chapter.
4. `python3 tools/gate.py N`. It runs the strict check, the rewrite guard, cast and N13, rhythm and duplicates, calendar, world, language, AI tells, reveal guard and validate, all at full strength on this chapter. Any failure rolls the chapter back; fix the text, not the rule.
5. `python3 tools/bk.py N SUMMARY STATE` records the chapter and commits (it calls `save.py`, which runs `tools/ci.py` first). Then `python3 tools/rewrite_queue.py --write`.

## Rules that save time
- Quoted dialogue of the old chapter may change in a rewrite; the gate runs the rewrite guard in rewrite mode. Debts planted in the chapter, the outline payoff and the hook must still be carried (the card lists them).
- A name the glossary lacks is an ERROR in a new chapter: register it in `input/bible/glossary.md` (`- Name | home file | meaning`) or correct the spelling. A wrong name, title, weapon or eye colour is an ERROR: the list is `input/rules/text-guard.json` and the bible wins.
- A look may be shown again only for a real change; put `look-change: <id>` on that chapter's outline line first.
- Weekdays in the first scene must fit the outline `date:` of the chapter.
- If a guard is wrong (a false positive), fix `input/rules/text-guard.json` and log it in the novel's `process/decisions.md`. Never weaken `tools/check_chapter.py` or the locked style files without the owner's order.

## When the whole queue is done
- `python3 tools/rewrite_queue.py` shows only clean chapters.
- In `input/rules/text-guard.json` set `enforce_from` and `rhythm.enforce_from` to 1, empty the `grandfathered` lists in `input/rules/reveal-guard.json`, log it, run `python3 tools/ci.py --full`.
- Arc EPUBs are rebuilt with `export.py --arc K` and `release_epub.py K` (E9) only on the owner's order.
