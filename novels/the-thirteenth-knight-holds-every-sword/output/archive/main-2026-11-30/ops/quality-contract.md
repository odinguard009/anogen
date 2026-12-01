# Quality contract (owner order 2026-11-29; replaces the old contract)

Style source: `story/style/style-pack.md`. Process: `ops/writing-rules.md`.
- A chapter passes only if `check_chapter.py --strict` exits 0 AND the writer or critic has read it once more for sense and flow.
- Word count 2000-2500. Sentences are never cut in the middle. No stray words at sentence starts. No paragraph over 120 words. Dialogue present.
- Plain word map and **[Name]** labels follow the style pack and `story/style/capitalization.md`.
- No EPUB or release with a failing chapter; arc EPUB only when the arc is complete (build gate).
- Milestones and reveals: `tools/reveal_guard.py` (reveal-guard.json) and `tools/romance_check.py`. `tools/milestone_check.py` was archived 2026-11-30 by owner order (stale rules: confession before 500, 'breast' matched breastplate, armour labels).
- Rules change only on the owner's explicit order; log each change in `ops/decisions.md`.
