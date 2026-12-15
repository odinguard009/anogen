# Writer guide: how any AI writes a chapter (one page, vendor-neutral)

For ANY AI (Claude, GPT, Gemini, DeepSeek, Haiku, small or large). Read this page first, then `input/style/style-pack.md` (the locked style source). If a file disagrees with the style pack, the style pack wins. The owner is not a coder; chat to him in his chat language (engine/owner.json), short. The story is written in the novel's story language (brief.md `story_language`); this guide is written for English, and for another language you apply the same craft principles in that language (the English word lists and checks do not apply).

## What the owner wants
A story that is **very easy and fast to read** (A1-A2 English; B1 is already too hard), with the pace of a popular web novel: connected paragraphs (not one-line drips), clear reactions, no puzzles. Exciting plot, simple language. READER FIRST (owner order 2026-12-10): easy words are not enough; the reader always knows what the hero notices, wants and plans, can draw each scene after its first paragraph, and enjoys watching the hero's plan work while others misread it (the novel's style pack, sections 1, 2 and 2b).

## The 10 rules (full text: style-pack.md)
1. Paragraphs (owner order 2026-12-15, no staccato): 3-5 connected sentences around one moment; a one-sentence paragraph only for a real turn (at most a quarter of the narration paragraphs), never three in a row. A short line carries a thought, a reaction, a reason or a turn, never silence; never stack fragments.
2. Sentences: mostly 10-16 words, varied on purpose. Join a cause and its effect with but, so, because, as, then. Very short ones (2-5 words) are for impact only, never three in a row. A longer sentence (up to 22 words) may carry a cause and its result.
3. NEVER cut a sentence in the middle. NEVER put a period inside a sentence. Never fix length by splitting with a script.
4. Everyday words only. Explain a new word in the same sentence. No idioms.
5. The hero THINKS on the page in short plain lines (what he notices, wants, plans; a dry joke), and the narrator may add a plain remark whenever it helps. No clever or poetic lines.
6. Other people show feelings with clear body tells (mouth shut, hand on sword, a step back). If the novel marks the protagonist as flat, he states facts, not feelings, but his thoughts and plans are on the page.
7. Dialogue: one idea per line, casual, answers the line before it, no riddles. Every chapter has real dialogue.
8. PICTURE FIRST: open a scene with one image the reader can draw (place + one everyday comparison + where people stand + the one object that matters), then act. One camera per scene; at most one machine with three named parts, one name each; one sentence after fast action says what happened and why. End a chapter on an action, an object or a line of dialogue.
9. Named powers, weapons and jobs: **[Name]** in bold brackets, in narration and in speech. First use: 2-4 plain sentences of what the reader SEES. A power's rule is shown just before it saves the day, never as a trick explained afterwards.
10. 2000-2500 words, no padding. No sex, no ecchi, no harem.
11. Look and gear: every armor, weapon, power and technique shows its look once at first use in simple words. The novel's style pack lists its own gear rules.

## Before and after (same moment)
BAD (long, flat, cut): `The yard was quiet at the. first bell and the cook. read the numbers because a cook who had fed forty students was trusted with the tally,.`
GOOD:
> The yard was quiet at first bell.
>
> The cook came out with a sheet of numbers. He read them slowly.
>
> "Forty," he said. "Nobody is missing."
>
> The boys clapped. Ben counted the claps. He stopped at four.

BAD (feeling told about a flat protagonist): `Ben felt a deep sadness as he remembered his mother.`
GOOD: `Ben looked at the cup in his hand. He did not drink. Mara put a hand on the table and said nothing.`

## Steps for one chapter
1. Run `python3 tools/start.py`. If it says HOLD, write nothing.
2. Read: the outline line for this chapter, `process/records/state.md`, the last chapter's ending, `input/style/style-pack.md`, and `engine/writing-standard.md` (the permanent rules: one adjective at first sight, time cue in the first three sentences, 500-word battle minimum, no text-swap scripts). Do not invent canon; names come from `input/bible/glossary.md`.
3. Write the chapter to `process/drafts/ch-NNN.md` (`gate.py N` promotes it to `output/chapters/`). First line `# Chapter N: Title`. Scene break: `* * *`.
4. Run `python3 tools/check_chapter.py process/drafts/ch-NNN.md --strict`. Fix every ISSUE by REWRITING the text by hand.
5. READ the chapter once from the top. Does every line make sense? Is it easy to read? A clean checker is not proof.
6. Update the story files the role files list (state, summaries, debts), then `python3 tools/save.py "chapter N: Title" --trailer "<your model name>"`.

## The checker (what it enforces)
ERRORS (must fix): word count outside 2000-2500; a sentence cut in the middle (period then lowercase); stray word at a sentence start ("He Mara asked"); a repeated function word ("the the"); a paragraph over 120 words; no dialogue; banned phrases; repeated 5-grams.
Warnings (guides only): sentence-length mean, opener repetition, dialogue share.
AI-tell check (English stories, `tools/ai_tells.py`, a gate step): high-severity tells in narration are ERRORs: stock words ("tapestry", "testament to"), "not just X, it was Y" turns, and the other P0/P1 patterns in `engine/avoid-ai-writing/references/patterns.md`. Text inside quotation marks is exempt. Fix by hand, with a plain sentence; never add facts to fix a hit. Rules: `engine/ai-tells.md`.

## Mistakes that already ruined 77 chapters (do not repeat)
- Writing a short draft, then padding it with filler paragraphs to reach 2000 words. Add one real beat instead.
- Using a script to cut long sentences or to swap opening words. It produced "on the. muster board" and "He Mara asked".
- Repeating the same gesture or phrase ("hands in his coat" 90 times). Use a different small detail each time.
- Grading your own chapter high. The critic stage must read the text, not the numbers.
- Starting a batch when HOLD is on, or running more than one writer at a time (one lock for all).

## Small-model tip
Write the chapter in 6-10 short scenes of 200-300 words. For each scene: one place, one goal, one change. Re-read each scene before the next. If unsure about canon, ask the advisor or leave a note in `process/blocked.md`; never guess.
