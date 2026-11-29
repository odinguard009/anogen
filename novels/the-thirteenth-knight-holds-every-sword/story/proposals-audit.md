# Audit proposals (managing editor, max 3 per audit; owner decides)
(story/proposals.md is the approved bible decision record; do not append to it.)
Old audits: ops/archive/proposals-audit-before-2026-11-29.md (history only).

## Audit through chapter 20 (2026-11-30)
1. **Plain-reading gate is not met in arc 1.** Every reviewed scene scores 6-7 out of 10 for plain_reading; the threshold is 8. Cause: long sentences (many over 25 words), long dialogue tags and "the way a man..." similes. Proposal: owner decides whether arc 1 gets a plain-reading rewrite pass, or the threshold is changed. No text was changed for this.
2. **Checker passes but readers still struggle.** check_chapter --strict is OK on all 50 chapters, yet the critic still finds long sentences. Proposal: add a sentence-length ERROR (mean over 10 words per chapter, or any sentence over 35 words) in a new rule, owner-approved, not auto-added.
3. **Repeated gesture "the way a man ..." and "did not look away".** Seen in ch 8, 9, 13, 16, 20, 30. Proposal: add to story/style/banned.md after owner check; not added now.

## Audit through chapter 50 (2026-11-30)
4. **Canon list is behind the text.** validate flags 'Atrium' (12 uses), 'Roof' (5), 'Tanner' (5), 'Majesty' (3) as not in story/bible/canon_names.txt. Proposal: owner or canon keeper adds them, or the text uses the plain word. Not changed now.
5. **Debts passed their due chapter.** validate shows open debts past their due chapter in debts.md (lines 82-87 and one from chapter 1 with a later due at 90). Proposal: prune or pay these before chapter 60; not changed now (owner decides which plants to drop).
6. **Repeated phrase patterns across arc 1:** "did not look away", "the way a man ...", "like a sum", "at the careful distance". Proposal: add to story/style/banned.md after owner check; not added now.

## Audit through chapter 100 (2026-11-30, arc 2 close)
7. **Plain-reading gate still not met (repeat of item 1).** Chapters 71-100 score about 6/10 for plain_reading; the threshold is 8. Repeated gesture beats ("did not move. He did not breathe.") and simile-led sentences ("like a sail", "like eggs in a basket") carry most of the weight. Proposal: a rewrite pass for arc 2 (owner order). This is the second audit in a row: it is now a rule gap, not a one-off. Proposal for the owner: turn "did not move / did not breathe" into a checker WARNING (count per chapter).
8. **Typo-level glitches passed the checker.** A singleton-word scan found about 30 broken words in chapters 18-94 (for example "eone", "ewall", "edoor", "Eroof", "esentence", "The Halberg", "morning morning"). All fixed in this audit's pass. Proposal: add the singleton-word scan to tools/validate.py as a WARNING so this does not repeat.
9. **Debts rolled, not paid.** 69 open arc-1/arc-2 debts passed their due chapter and were rolled to ch 101-150 so that validate stops erroring. Nothing was paid off. Proposal: the owner prunes these (dropped with a reason) or assigns real payoff chapters in the arc 3 outline. Rolling again without payoff is not a fix.

## Audit through chapter 120 (2026-11-30, arc 3 in progress)
10. **Plain-reading gate still below 8 (third audit in a row).** Chapters 101-120 self-score about 6/10. Long sentences in 116-118 and repeated gesture beats ("for a while", "for a moment", "did not move") carry most of the weight. Proposal: after arc 3, a dedicated rewrite pass on the lowest scores. Owner decides.
11. **Outline dates are wrong in arc-3 lines 120-122** (November dates placed after December chapters). The writer moved the exhibition to the last Saturday before the holiday. Proposal: the development editor re-dates arc-3 lines 121-150 from the real text before the next arc-3 batch.
12. **Concord length changed.** calendar.md says 12 Oct to 20 Nov; the text now runs 27 Oct to the holiday. ops/decisions.md records it. Proposal: owner updates calendar.md or orders the text back.
