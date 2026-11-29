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
