# Arc Close Checklist
Kind: RECORD | Owns: end-of-arc verification checklist | Not here: story content

- [ ] All chapter files exist for arc range; strict check BAD_COUNT=0.
- [ ] `python3 tools/validate.py` clean (0 errors).
- [ ] `python3 tools/world_check.py` 0 errors.
- [ ] `python3 tools/calendar_check.py` reviewed (0 errors; warnings understood).
- [ ] `process/records/summaries.md` has every chapter summary block (hook tags).
- [ ] `process/records/state.md` updated (active arc, chapter range, carry-over, unresolved hooks).
- [ ] `process/decisions.md` updated with arc decisions/release notes.
- [ ] `input/outline/arc-N.md` status/rows match final canon; plotline synced.
- [ ] Reveals/secrets matrix still holds (who knows what; reader-only reveals marked).
- [ ] EPUB+DOCX built once after all fixes pass; assets uploaded once to cumulative release.
- [ ] Release links recorded in state/decisions.
