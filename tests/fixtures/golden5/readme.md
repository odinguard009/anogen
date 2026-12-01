# Golden 5-chapter fixture (context packs for chapters 23-27)

Frozen snapshot used by `tools/test_tools.py` (layout migrated 2026-12-01: input/ process/ output/). Do not edit by hand.

- `root/`: input/ (style, bible, outline with reveals.md, glossary Names), process/records (threads, archived summaries), output/chapters 22-25 (earlier chapters are stubs so numbering is continuous). Copied from main at 2026-11-25.
- `memory/pack23` ... `pack26`: REAL `state.md` and `debts.md` (now process/records) and `secrets.md` (input/bible) as they stood before each chapter's pack (taken from the chapter 23, 24 and 25 commits of this repo). In these real transitions debts and secrets did not change; only state changed.
- `memory/pack27`: SYNTHETIC. State got one extra marked line, one debt flipped from `[open]` to `[paid ch 26]`, secrets unchanged. It exists only to exercise the diff path for debts; it is not story text.
- `expected_retrieval.json`: sources that `memory_retrieve.py` must return for chapters 26 and 28 (hand-checked against the outline lines).
