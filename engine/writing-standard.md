# Writing standard (permanent; for ANY AI and any novel)

Kind: RULE | Owns: the writing rules that apply to every novel in this factory, in one place | Not here: a novel's canon (its input/bible), a novel's own style details (its input/style/style-pack.md)

Owner order 2026-12-08 (permanent, "tidak perlu minta lagi"): these rules are binding for every chapter written or rewritten from now on. Each rule says how it is checked. A rule with "by reading" has no tool; the writer must read the chapter and check it by hand.

## A. Scope and process
1. **One chapter at a time, in order.** Scene card, draft in `process/drafts/ch-NNN.md`, four revision passes by hand, gate, record. (roles/writer.md)
2. **Edit by hand only.** Repairs are made with the Edit tool on the draft. Never fix text with a script that cuts, joins or swaps words (AGENTS.md E7). Scripts may count, not write. By reading, plus `tools/gate.py N`.
3. **Gate before record.** `python3 tools/gate.py N` must print PASS. It promotes the draft to `output/chapters/`. Then `python3 tools/bk.py N SUMMARY STATE --trailer ...` records it. (gate.py, bk.py)
4. **HOLD is the owner's switch.** Write nothing under HOLD. Only the owner's writing order clears it. (engine_state.py hold)
5. **Log every owner order and every rule change** in the novel's `process/decisions.md`, or in `docs/decisions.md` for factory changes. (AGENTS.md E10)

## B. Length and shape
6. **Chapter length:** 2000 to 2500 words (gate). Aim 2100 to 2400. Never padded. (check_chapter.py)
7. **Battle chapters:** the outline line carries `type: battle`, `card:` (place, foe, stakes, clock, beats, new=one mechanic) and `phases=` and `cost=`. The action in the chapter is at least **500 words** (owner order 2026-12-14; no upper limit), with at least **5 distinct exchanges**, and the finish paragraph is clear and one picture. (engine/battle.md; check_chapter.py, ERROR)
8. **Battle beats in order:** bait, enemy ahead, hero turns it, one finishing move, witness reaction. Show the setup. Hide only what it will cost the enemy. (engine/battle.md section 2; by reading)
9. **One new mechanic per battle**, stated plainly before or at its first use. (engine/battle.md section 3; by reading)
10. **Fights may have less dialogue** than the usual 25 to 40 percent guide. Other scenes keep the guide. (style-pack section 4; check_chapter shows the share as a warning)

## C. Scene opening and description
11. **First three sentences of every scene:** say when (day, hour, or a time word) and who is there. Say where too. The place may come through the character's movement (a door, a stair, a cold corridor). Give one light or weather cue only when it matters to what the character does. (style-pack section 2; check_chapter.py warns when no time cue is found)
12. **One scale cue per chapter:** a distance, a travel time, a crowd or a map (world-lock). (by reading)
13. **One adjective per noun at first sight.** At a noun's first appearance, use at most one adjective. The rest of the look comes from action or consequence: a singed edge, soot on the hands, a chill in the fingers. Never stack three adjectives ("raven-black, alabaster, gleaming silver"). (style-pack section 5; check_chapter.py warns on stacked adjectives)
14. **Describe a look once.** A recurring character, object or place gets its look cues at the first mention, then never again except for a look change or a first reveal. (style-pack section 2 and 10; cast_check.py N13 ledger)
15. **No info dump at a scene's opening.** A character's history comes through dialogue or an event, not as a block of narration. (style-pack section 10; by reading)

## D. Feeling, voice and dialogue
16. **The flat protagonist shows nothing in narration.** The reader sees what he does and what others see of him. (style-pack section 1; by reading)
17. **Quiet beats need a visible reaction.** Avoid "did not" and "said nothing" as the whole beat. Give a hand, a step, a look away, or a short line instead. More than six such beats in a chapter gives a warning. (check_chapter.py)
18. **Explanations are spoken.** Plans, rules and backstory come from characters in short question-and-answer lines, not from narration. (style-pack section 4; by reading)
19. **Each speaker keeps a habit**, and every line answers the line before it. (style-pack section 4; by reading)

## E. Names and knowledge
20. **First mention of a name explains it.** The page says what the name is, or who the point-of-view character knows it from. (intro_check.py, a gate step)
21. **Who may know what, when.** `process/records/knowledge.md` and the novel's canon files decide it. A reveal before its chapter is an error. (reveal_guard.py, cast_check.py)
22. **At most two new named people per chapter** (style-pack section 5). Not mechanically checked yet: count them by reading and log any deviation in `process/decisions.md`.
23. **Canon names come from the bible** (glossary and characters). Never invent a canon fact in a chapter: if the outline does not give it, do not add it. (world_check.py, cast_check.py)

## F. Records after a chapter
24. **Debts and first uses are recorded.** A promise made on the page goes into `process/records/debts.md`. A first use of a power or gear goes into `input/style/techniques.md` (first-use ledger). What a character now knows goes into `process/records/knowledge.md`. (writer role step 7; by reading)
25. **Summary and state** are written for every chapter in the bk.py format. (roles/writer.md)

## G. Checks that run
- `tools/gate.py N` (blocking): length, syntax, rewrite guard, reveal guard, cast and N13, intro, battle craft, calendar, rhythm, validate, language rules, AI tells.
- `tools/check_chapter.py` (warnings): stacked adjectives, time cue in scene openings, 'did not' beats, dialogue share, sentence variety.
- Rules marked "by reading" have no tool. A clean checker never replaces reading the chapter (writer-guide step 5).

## H. Story shape (owner order 2026-12-08; from the manga structure chart)
26. **One central theme per arc, one sentence, from the first chapter to the last.** It is written in the arc's header as `Central theme: ...`. Every chapter serves it. (validate.py, ERROR when missing; by reading that each chapter serves it)
27. **Every detour adds to the story.** A side scene touches the central theme, or a named subplot that pays off in its arc or the next. A scene that only fills space is cut. (scene card line "theme link"; by reading; critic every 10 chapters)
28. **Few open subplots.** At most three open side threads per arc in `process/records/threads.md`. More than that: pay one off, or merge it into the main line first. (validate.py, WARNING above the limit)
29. **Every thread has a payoff.** A thread has a payoff chapter in its arc or the next. If not, the reason is written in `process/decisions.md`. (validate.py counts open threads; by reading the reason)
30. **The plot flows.** The hook of one chapter leads to the next chapter's goal. No unexplained jump in time, place or who knows what. (critic every 10 chapters; by reading)
31. **The ending resolves.** The last row of every arc answers that arc's central question. A hook alone is not an ending. The reader, who has not seen the author's notes, understands the ending. (arc-complete check; by reading)

## I. Scene logic: no detail without a reason (owner order 2026-12-09, permanent)
32. **Every scene has one clear job.** Plot, character, evidence, risk or cost, relationship, or setup and payoff. Written on the scene logic card. (card check; by reading)
33. **Every person is in the place for a reason.** A task, a schedule, an order, a habit, or the result of the previous scene. The reason is on the card and, if the reader could ask "why is he here?", on the page. (card "Present ... because"; by reading)
34. **Staging comes before action.** Before any important action the reader knows who stands where, faces what, how far, and what each hand holds. (by reading, Pass 3)
35. **Every object has a reason to be there and a reason to be used.** Mana orb, wire, seal, key, gun, lantern, door: it belongs in that place by canon or by the place's function, and it appears on the page because an action needs it. (card "Props ... because"; by reading)
36. **Every line of dialogue has an intent.** Ask, order, hide, test, calm, bait, bargain. No line exists only so that someone speaks. (card "Dialogue"; by reading)
37. **Mechanics are written as a chain.** Trigger -> mechanism -> failure or success -> visible result -> consequence. No sudden success or failure without a visible cause. (card "Chain"; by reading, Pass 1)
38. **Every changed state is closed.** Opened then shut, drawn then stored, wings open then folded, wire taut then slack, armor on then off. (card "Close"; by reading, Pass 2)
39. **A new system word is explained by action and result, once, at its first use.** No lore block. (card "Terms"; `intro_check.py`; by reading)
40. **Subtraction test: a reason to be there is not a function.** For every person, creature, object and named term in a scene, delete it in your head. If the chain, a choice, a clue, a cost or a relationship beat stays the same, cut it. "It belongs in this place" (a mana orb in a Crown building, a badge on a clerk) explains why a thing may stand there; it does not give it a job. A thing earns its place only by doing something: it acts, blocks, reveals, costs, or is used later (a plant that pays off in a named chapter). Never add a prop or a bystander to carry a hint or to fill a gap; put the hint where a thing is already needed. (card "without:"; `scene_logic_check.py` mention count; by reading, Pass 1)
41. **Attention equals duty.** Whatever gets its own sentence, a description, a name or an explanation must act in that scene or be a named plant. Ambient dressing (a stove, a bucket, a banner) gets at most a clause, is never explained, and never has a person look at it. (by reading, Pass 3; `decor_scan.py` lists once-mentioned props as candidates)
42. **A fix may not add a decoration.** When a patch gives a missing reason, it uses things already in the scene. If the only fix is a new object or person, cut the beat that needed it instead. (by reading; every patch is checked against rule 40 before it is saved)
- The **Beat Justification Test** (`process/records/scene-logic-checklist.md` section B) is applied to every beat in Pass 1: who acts, what, on what and where, why now, why this way or tool, what changes, what the reader understands. A missing answer means rewrite or cut.
- Enforcement: the card is filled BEFORE drafting (`process/drafts/cards/ch-NNN-logic.md`); `tools/scene_logic_check.py` runs inside `tools/gate.py` (the card is required from the chapter number `scene_logic_from` in the novel's `input/rules/text-guard.json`, and any chapter that has a card is checked). The four revision passes are: Pass 1 logic and cause, Pass 2 canon and props, Pass 3 staging and clarity, Pass 4 style and proofread.
- A bug that repeats goes to `process/records/` and, if a machine can check it, into `input/rules/canon-facts.json`, `input/rules/text-guard.json` or a tool test. Old chapters are audited in batches of five on the owner's order, each failed beat patched by hand.

## J. Reader first (owner order 2026-12-10; decisions D1-D7, input/proposals.md of the novel; this section wins over older lines in A-D)
43. **The hero thinks on the page.** What he notices, wants, plans, guesses, and a dry joke, in plain sentences folded into the paragraph, about once every 150 words of narration. A flat hero states facts, not feelings, but his mind is never hidden. (`reader_check.py`: thought lines; by reading)
44. **The reader learns the secret with the story.** The hero's identity and secret are revealed to the reader only along the planned reveal ladder (reveal_guard). His thoughts show plans and caution, never the hidden identity before its chapter. Other characters misread him as they always do. (by reading; reveal_guard)
45. **A short line carries something.** A thought, a reaction, a reason or a turn. A silence or absence line at most once per chapter; never three fragments in a row; and no staccato drip (owner order 2026-12-15: paragraphs of 3-5 connected sentences, one-sentence paragraphs at most a quarter of the narration, checked by `rhythm_check.py`). (`reader_check.py`)
46. **Glue.** When one fact causes another, join them with but, so, because or then. (`reader_check.py`: connective rate)
47. **Picture first.** Each scene opens with one image the reader can draw: place + one everyday comparison + where people stand + the one object that matters. (card "Map"; by reading: the 5-second test)
48. **One camera per scene.** One viewpoint per scene; a new viewpoint needs a scene break. Witness scenes (an enemy, a bystander, a friend) may show the hero's feat through their eyes. (card "Camera"; by reading)
49. **One machine, three parts, one name each.** Purpose said before it fails; the cause of failure is visible; one sentence after fast action says what happened and why. (card "Machine"; `reader_check.py`: machine kinds and synonym swaps)
50. **Rule card before payoff.** A power's or item's rule is shown in 1-3 plain lines just before it saves the day; a twist is followed by its reason within a line or two. (by reading)
51. **People, not paper.** A document may start a scene but never carry it; the conflict goes to a person who acts. (`reader_check.py`: paperwork rate)
52. **Scene recipes.** Investigation = two people reasoning aloud with "because", then the culprit met in person. Meeting = a debate, each speaker one position. Aftermath = reward + consequence + new goal + new threat. Lesson = demonstration + one rule + one story. A side character's one flaw causes a turn. Plants are plain and pay off 5-20 chapters later. (outline lines; by reading)
- Bands (`tools/reader_check.py`, WARN, never filled by script; first calibrated on the references' ch 101+ (2026-12-10), then moved on 2026-12-15 to the no-staccato order (mean 9-16, tiny paragraphs 35%)): sentence mean 9-16; tiny paragraphs at most 35%; at most 1 run of 4+ tiny paragraphs per chapter (owner order 2026-12-15, no staccato; the old bands were 7-13, 45%, 2); glue words at least 5 per 1000; a thought word at least every 180 narration words (references: about every 130; ours before: every 256); silence lines at most 1 per chapter; paperwork words at most 3 per 1000; machine-part kinds at most 3 per scene; one device never named two ways in a scene; direction words at most 8 per 1000.
