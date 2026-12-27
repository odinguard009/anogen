# Arc 0 Production Checklist (Fase 4 ready)
Kind: WORK | Owns: project record | Not here: canon facts -> master-canon.md; chapter prose -> output/chapters/

Status: active (updated for Fase 4 / master-canon workflow)
Scope: Arc 0 (CH-001..CH-010) - Rooftop Before the Case
Rule: quality-first, 1 chapter per production cycle (draft -> QA -> record -> continue). Do not batch-produce without confirmation.

## 0) Current state (2026-12-27)
- Pre-rebuild: CH-001 active anchor; CH-002..CH-100 archived to `output/archive/pre-rebuild-2026-12-27/chapters/`.
- Canon source: `process/records/master-canon.md` (single source). Derived rules synced via `tools/sync_master_canon.py`.
- Fase 4.0 owner approval: recorded in `process/records/fase-4-readiness-packet.md` (owner approved 2026-12-27).
- Do not start Fase 4.1 bulk rebuild without following this checklist per chapter.

## 1) Gate before starting a chapter (must be green)
- [ ] `python tools/sync_master_canon.py --check` = OK
- [ ] Read `process/records/master-canon.md` relevant IDs/sections (CHAR/LOCA/REL/POWR/RUL/ARC/PLOT).
- [ ] Read `process/records/active-canon-locks.md` (derived pointer) + `process/records/locked-rule-trace.md`.
- [ ] Check character/setting facts from master-canon (age, year, rank, name, relation, storage, tech). **No guessing.** If unknown: mark UNKNOWN in record, do not fabricate.
- [ ] `python tools/canon_check.py` = PASS (0 errors, 0 other/warnings)
- [ ] `python tools/calendar_check.py` = PASS (0 errors, 0 warnings)
- [ ] `python tools/setting_audit.py` = 0 errors
- [ ] No warnings remain (fix, or explicit factual exemption with evidence).
- [ ] `input/rules/world-lock.json` / `world-lock.md` (derived) reviewed for relevant locks.
- [ ] `process/records/arc-0-beat-sheet.md` (or Fase 4 beat sheet) + chapter card read.
- [ ] `process/records/world-reveal-ledger.md` checked (avoid repeating facts / forbidden reveal).
- [ ] `process/records/character-progression-ledger.md` checked (carry-over wounds/gains).
- [ ] `process/records/ch-001-known-qa-baseline.md` checked when touching CH-001 context.
- [ ] `process/records/opencode-production-workflow.md` used for OpenCode sessions.
- [ ] `process/records/war-registry.md` checked when chapter has a war-scene.

## 2) Arc 0 production order (Fase 4 rebuild)
- [x] CH-001 - The Rooftop (active anchor; revise only if needed)
- [ ] CH-002 - Aevum Doctrine and Field Law (NEXT when Fase 4.1 starts)
- [ ] CH-003 - Registry Card
- [ ] CH-004 - The Runner
- [ ] CH-005 - Ash-Frost
- [ ] CH-006 - The Wrong Face
- [ ] CH-007 - Service Corridor
- [ ] CH-008 - Mana Lamp
- [ ] CH-009 - Second Case
- [ ] CH-010 - The Alley with No Name

## 3) Required pre-draft check per chapter
- [ ] Plot card exists (copy `template-plot-card.md`) with master-canon IDs filled.
- [ ] Story anchor clear (1 sentence)
- [ ] Must-show beats (2-4) listed
- [ ] Forbidden (drift/reveal/secret leak) listed
- [ ] Hook/out question set
- [ ] At least 1 battle scene (>=400 words) or explicit reason if none
- [ ] 1 World Slice set (domain + delivery action/object/procedure + Known->New)
- [ ] Progression deltas set (who changes, gain, cost/limit)
- [ ] Anti-filler plan set: what changes by end + concrete beats if short

## 4) Chapter write gate (per CH)
- [ ] Draft follows card + master-canon + derived world-lock
- [ ] No Aevum v1/v2 terms in active canon (Tenet/abyssal mana default/cost permanent default)
- [ ] No forbidden tech (microchip/digital computer/internet/phone/satellite/rocket/nuke/space travel)
- [ ] Battle A/X/Y/Z clear
- [ ] Ability activation clear (show, not explain)
- [ ] Progression log recorded (before->after, gain, cost)
- [ ] Romance/comedy/horror/heart-touching/aftermath present as required (natural, not filler)
- [ ] World Slice shown (action/object/procedure), not lore dump
- [ ] POV/voice consistent (close 3rd past)
- [ ] Epigraph checked against `input/outline/epigraphs.md` when used

## 5) QA gate per chapter (real command output)
- [ ] `python tools/gate.py N` (promotion gate; includes ai_tells, rhythm, format, canon-related checks)
- [ ] `python tools/validate.py N N --novel the-thirteenth-knight-holds-every-sword` (record key results)
- [ ] `python tools/canon_check.py` (PASS, 0 errors, 0 other)
- [ ] `python tools/calendar_check.py` (PASS, 0 errors, 0 warnings)
- [ ] `python tools/format_check.py N N --novel the-thirteenth-knight-holds-every-sword` (ok)
- [ ] `python tools/ai_tells.py N --novel the-thirteenth-knight-holds-every-sword` (0 errors; Node required)
- [ ] New warnings triaged (fix now / fix next / exempt with evidence)
- [ ] CH-001 anchor warnings/issues tracked separately (not new regression)

## 6) Record gate per chapter
- [ ] `process/records/summaries.md` updated (include world: and open:)
- [ ] `process/records/plotline-arc-0.md` / beat sheet updated
- [ ] `process/records/timeline.md` / continuity notes updated if needed
- [ ] `process/records/character-progression-ledger.md` updated
- [ ] `process/records/world-reveal-ledger.md` updated
- [ ] `process/records/locked-rule-trace.md` updated (mark shown/gap for active rules)
- [ ] Memory refreshed if needed (`python tools/memory_refresh.py --limit 20`)

## 7) Arc 0 close gate
- [ ] CH-001..CH-010 all pass chapter + QA + record gates
- [ ] No unresolved canon contradiction
- [ ] Arc 0 summary/plotline/handoff ready for Arc 1
- [ ] Arc 0 release decision (owner) documented

## Latest evidence snapshot (2026-12-27)
- sync_master_canon --check: OK
- canon_check: PASS (0 errors, 0 other)
- calendar_check: PASS (0 errors, 0 warnings)
- setting_audit: 0 errors
- validate 1-100: PASS (1 chapter active, pre-rebuild mode)
- format_check 1-1: ok
- ai_tells 1: 0 error(s), 0 warning(s)
- ci.py: GREEN
- test_tools.py: ALL TESTS PASSED
- CH-002 next in Fase 4.1, but Fase 4.1 not started yet
