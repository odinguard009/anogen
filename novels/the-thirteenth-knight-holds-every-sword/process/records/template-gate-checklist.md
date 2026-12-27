# Template - Chapter Gate Checklist
Kind: WORK | Owns: pre-gate self-check before running tools | Not here: tool source-of-truth -> tools/*
Status: TEMPLATE (Fase 3.7)

## Pre-Gate (manual)
- [ ] Plot card filled (goal/obstacle/action/consequence/hook)
- [ ] No filler (WQ-001..008): every paragraph has function
- [ ] Wordcount from substance (2500-4000 target)
- [ ] Power clarity (if used): Aevaseed Call + conduit + effect + cost/limit + enemy response + state change
- [ ] Bracket rule ok (gear/technique/Aevaseed/Unbind/Overbloom only)
- [ ] No real-world refs / no forbidden terms
- [ ] Reveal/secret locks safe (Eden secret gear private/no-witness only)
- [ ] REL delta logged if relationship changed
- [ ] Summary updated with factual beats/state changes

## Tool Gate (when drafting/rebuilding chapters)
- [ ] python tools/gate.py N  (or chapter gate workflow)
- [ ] python tools/canon_check.py  (0 errors, 0 warnings)
- [ ] python tools/calendar_check.py (0 errors, 0 warnings)
- [ ] python tools/validate.py A-B (0 errors, 0 warnings)
- [ ] python tools/format_check.py A-B (0 errors, 0 warnings) when relevant

## Fase 3 infra checks
- [ ] python tools/sync_master_canon.py --check (after tool exists)
- [ ] release_gate.py (after tool exists)
