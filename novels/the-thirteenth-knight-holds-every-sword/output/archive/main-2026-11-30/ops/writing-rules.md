# Writing rules (owner order 2026-11-29; replaces the old 16-rule list)

The ONE style source is `story/style/style-pack.md`. This file is the short process contract.

1. One chapter at a time: write it, check it, fix it, then the next.
2. After every chapter run `python3 tools/check_chapter.py chapters/chapter-NNN.md --strict`. ERRORS must be fixed before the next chapter. A clean checker does not prove a good chapter: read it once more.
3. Word count 2000-2500 (floor 2000 never lowered). No padding.
4. Hard ERRORS: sentence cut in the middle (period + lowercase letter), stray word at a sentence start, paragraph over 120 words, no dialogue lines, glued words, banned phrases, repeated 5-grams, shared 6-grams with the last 5 chapters.
5. Guides (warnings only): average sentence length, share of very short and long sentences, opener repetition, dialogue share, 'not X but Y', rule-of-three lists.
6. No sexual content, no ecchi, no harem. Pure slow-burn romance.
7. First use of a named weapon/armor/power: 2-4 plain sentences (look, body use, effect, limit). Labels **[Name]** per style-pack.md section 6.
8. Critic pass every 10 chapters; audit every arc. The critic is a separate stage and reads the chapter, not only the checker output.
9. No milestone moved without the owner (mother truth ~ch 400, confession ~ch 500, graduation ball arc 4).
10. No bypass: no --force, no skipping a failed check.
