# Audit: chapters 101-121 (2026-11-30). No chapter was revised. Findings and proposed permanent fixes, for the owner to order.

## Method
- Metrics: tools/prepass.py 101-121 (sentence length, dialogue share, repeated 5-grams); dialogue gaps measured per chapter.
- Threads: every named open question and object in chapters 101-121, traced forward with grep across the same range.
- Limit: this audit did not re-read all 21 chapters line by line. Reading was targeted (chapters 109, 116, 117, 120, 121 and the lines that carry the threads). A full read is needed before any revision.

## A. Plot holes (threads opened and dropped or contradicted)
1. **Merrow's threat (ch 112) is never answered.** Merrow says his men will take Eden from the river steps "tonight". Ch 113 (Lysette POV) does not mention it. Ch 114 shows only Ysolde at the river door and two men on the steps who found nothing. Merrow does not appear again in 113-121. Reader asks: what did Merrow do, and does he know Eden is protected?
2. **The bridle and the man with no horse (ch 102).** A stranger with a bag touched a Volkhovar-oiled bridle, and the harness hook is empty at the end of ch 104. Nothing later explains the man, the harness, or why Volkhovar's oil is there.
3. **"Room twelve" (ch 117).** Someone else practises the swap in the Tanmere room. The steward wrote it down three times and a grey line was drawn across the threshold. Ch 118-121 never return to it.
4. **The second car (ch 116-117).** Ch 116 builds it as the next danger: a card "Second car. Dusk.", a man in brown looking at the wall, a badge turned inward. Ch 117 reveals only bread and onions. The card's sender, the badge, and the purpose of the car are left unexplained. This reads as a deflation, not a payoff.
5. **The badge turned inward (ch 116).** Mentioned again only in 119, with no link to the Concord guards' firm.
6. **Garth / buyer of the poison bottles (ch 106).** The receipt names no buyer. Not pursued in 107-121.
7. **Valerius's count of lies (ch 121).** Ch 112 has one lie (to Belozerov). Ch 121 has him say "I have told two lies... Not once. Twice." The second lie is not in the text. Either add it in the text (with a plain reference) or fix the line.
8. **Han Shuzhen's question (ch 120)** "Who taught you to give ground?" is answered only by Eden's "No one". Han says he will ask again. The question is not raised in 121 (the next chapter).
9. **Concord timeline (already logged in ops/decisions.md).** The first sitting moved from 12 Oct (calendar.md) to 27 Oct. Ch 118-120 run into December. Calendar.md still says 20 Nov.

## B. Flat or weak passages (feel)
1. **Ch 109 (dialogue 8%, 14 dialogue paragraphs of 101).** The sitting is a long run of Eden counting. Only the Duke's blank face and Theodora's question carry any charge; the sitting itself has no argument the reader follows. Suggestion: give one delegate a real exchange with Halberg, and let Eden's count end on a sharp concrete line, not a number.
2. **Ch 116 (longest dialogue-free run 48 paragraphs).** Funicular, pylons, shadows, a winch man. The emotional stake is the danger to Eden, but no one speaks to him for most of the chapter. Suggestion: give Okoru or the winch man a real argument about whether to act.
3. **Ch 120 (longest run 58; dialogue 11%).** The duel is well built, but the middle of the fight is mostly narration. The rail scene that follows carries the warmth; move a line from it into the middle.
4. **Ch 117 changes tone abruptly.** Comedy after the tension of 116 with no bridge. The swap joke is good; the onions are the flat part. Suggestion: if the second car is kept, end ch 117 on the room-twelve mystery, not on the Duke's mood.
5. **Repetitive gesture beats across neighbouring chapters.** The 5-gram scan shows "at the foot of the", "with his hands at his sides", "did not look at the", "at the edge of the" recurring in 111, 112, 115, 116, 120. Also "he noted the time" and "he wrote the time" appear in most Eden chapters as a mechanical rhythm.
6. **Similes.** Ch 116 averages 13.9 words per sentence and carries several "the way a man..." comparisons. The style pack asks for few comparisons.
7. **Lysette's silence (ch 119).** Strong, but ch 113 and 121 already give her the same blank-page beat. Vary it.

## C. Process causes (why these appeared)
1. Threads are opened in a hook ("open: ...") and in the text, but there is no ledger that forces a payoff. debts.md covers only plants from the early arcs. Ch 102, 106, 116 and 117 added open threads that never entered debts.md.
2. The critic judges each chapter alone. Nothing checks that a thread introduced in one chapter is closed or carried within N chapters.
3. The dialogue floor is only a warning (25-40% guide). Ch 109, 116, 120 fell far below it and passed.
4. The 5-gram repetition check is a prepass note, not a rule.

## D. Proposed permanent fixes (not applied; owner decides)
1. **Thread ledger (new tool).** threads_check.py reads every "open:" item in summaries.md and every hook question, and flags any that is not mentioned again within 8 chapters unless it is marked closed, carried to debts.md with a due chapter, or dropped with a reason. Make an unpaid thread a WARNING now and an ERROR after one arc.
2. **Dialogue gap rule.** validate.py WARNING when any chapter has a dialogue-free run longer than 30 paragraphs, and ERROR above 45. (Current runs: 48 in ch 116, 58 in ch 120.)
3. **Repeated phrase rule.** WARNING when a 5-word run appears in 3 or more of the last 10 chapters (excluding names and the chapter heading).
4. **Critic checklist item.** "Name each question this chapter opens and where it is closed." Add to engine/batch-critic-prompt.md; the critic must answer it for every chapter.
5. **Lie and secret ledger.** For characters who lie or hide something (Valerius, Lysette, Ysolde), a short line in secrets.md updated per chapter, so counts like "two lies" are checked against the record.
6. **Timeline check.** Weekday and date mentions checked against calendar.md by script (manual today).

## E. Suggested order of work (when the owner orders it)
1. Decide the open threads: Merrow's men, the bridle, room twelve, the second car, the badge, Garth, Valerius's lies. Each one: pay off, carry in debts.md with a due chapter, or drop with a reason.
2. Fix the flat passages (ch 109, 116, 120) with the suggestions above.
3. Re-run the full critic on 101-121; then re-release only if the owner orders an arc change.
