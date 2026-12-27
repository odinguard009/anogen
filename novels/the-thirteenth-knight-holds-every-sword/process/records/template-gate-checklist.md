# Template - Chapter Gate Checklist
Kind: WORK | Owns: pre-gate self-check before running tools | Not here: tool source-of-truth -> tools/*
Status: TEMPLATE (Fase 4 update)

## Pre-Gate (manual)
- [ ] Plot card filled (goal/obstacle/action/consequence/hook + master-canon IDs)
- [ ] Master-canon IDs verified (no guess)
- [ ] No filler/padding (every paragraph has function; wordcount from substance)
- [ ] Wordcount target 2500-4000 (substance only)
- [ ] Power clarity (if used): Aevaseed Call + conduit + effect + cost/limit + enemy response + state change
- [ ] Bracket rule ok (gear/technique/Aevaseed/Unbind/Overbloom only)
- [ ] No real-world refs / no forbidden terms
- [ ] Reveal/secret locks safe (Eden secret gear private/no-witness only)
- [ ] REL delta logged if relationship changed
- [ ] Summary updated with factual beats/state changes

## Tool Gate (when drafting/rebuilding chapters)
- [ ] python tools/sync_master_canon.py --check
- [ ] python tools/gate.py N  (promotion gate)
- [ ] python tools/ai_tells.py N --novel the-thirteenth-knight-holds-every-sword (0 errors; Node required; NOTE missing-node = NOT PASS)
- [ ] python tools/canon_check.py  (0 errors, 0 warnings/other)
- [ ] python tools/calendar_check.py (0 errors, 0 warnings)
- [ ] python tools/validate.py N-N --novel the-thirteenth-knight-holds-every-sword (0 errors, 0 warnings)
- [ ] python tools/format_check.py N-N --novel the-thirteenth-knight-holds-every-sword (ok)

## Infra checks (when tools/config changed)
- [ ] python tools/ci.py (GREEN)
- [ ] python tools/test_tools.py (ALL TESTS PASSED) when tool/engine changed
