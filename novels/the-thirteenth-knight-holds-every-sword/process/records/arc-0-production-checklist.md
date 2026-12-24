# Arc 0 Production Checklist
Kind: WORK | Owns: project record | Not here: canon facts -> input/bible/; chapter prose -> output/chapters/

Kind: PROCESS
Status: active
Scope: Arc 0 (CH-001..CH-010) - Rooftop Before the Case
Rule: quality-first, 1 chapter per production cycle (draft -> QA -> record -> continue). Do not batch-produce without confirmation.

## 0) Gate before starting (must be green)
- [ ] Read `process/records/active-canon-locks.md` (active lock summary).
- [ ] Check character/setting facts from bible/world-lock (age, year, rank, name, relation, storage, tech). **No guessing.**
- [ ] Check `process/records/locked-rule-trace.md`: relevant active rules (Vault/tech/progression/world-slice) must appear naturally in prose, not only in docs. Mark planned/shown/gap.
- [ ] Write `world:` / world-building type in summary and plotline/beat sheet per chapter (so it is not missed).
- [ ] `python tools/canon_check.py` = PASS (0 errors, 0 other/warnings)
- [ ] `python tools/calendar_check.py` = PASS (0 errors, 0 warnings)
- [ ] No warnings remain (if one appears: fix it, or add explicit factual exemption with evidence).
- [ ] `input/rules/world-lock.md` read (Aevum v4, storage/vault, tech 1980+mana, progression log, world slice)
- [ ] `process/records/arc-0-beat-sheet.md` + target card read
- [ ] `process/records/world-reveal-ledger.md` checked (avoid repeating facts)
- [ ] `process/records/character-progression-ledger.md` checked (carry-over wounds/gains)
- [ ] `process/records/ch-001-known-qa-baseline.md` checked (isolate CH-001 noise)
- [ ] `process/records/opencode-production-workflow.md` used for OpenCode sessions
- [ ] `process/records/war-registry.md` checked when chapter has a war-scene

## 1) Arc 0 production order
- [x] CH-001 - The Rooftop (active final)
- [ ] CH-002 - Aevum Doctrine and Field Law (NEXT)
- [ ] CH-003 - Registry Card
- [ ] CH-004 - The Runner
- [ ] CH-005 - Ash-Frost
- [ ] CH-006 - The Wrong Face
- [ ] CH-007 - Service Corridor
- [ ] CH-008 - Mana Lamp
- [ ] CH-009 - Second Case
- [ ] CH-010 - The Alley with No Name

## 2) Required pre-draft check per chapter
- [ ] Card exists: `process/drafts/cards/ch-00N-logic.md`
- [ ] Story anchor clear (1 sentence)
- [ ] Must-show beats (2-4) listed
- [ ] Forbidden (drift) listed
- [ ] Hook/out question set
- [ ] At least 1 battle scene (>=400 words) or explicit reason if none (normally 1 per chapter)
- [ ] 1 World Slice set (domain + delivery action/object/procedure + Known->New)
- [ ] Progression deltas set (who changes, gain, cost/limit)

## 3) Chapter write gate (per CH)
- [ ] Draft follows card + world-lock v4
- [ ] No Aevum v1/v2 terms in active canon (Tenet/abyssal mana default/cost permanent default)
- [ ] No forbidden tech (microchip/digital computer/internet/phone/satellite/rocket/nuke/space travel)
- [ ] Battle A/X/Y/Z clear
- [ ] Ability activation clear (show, not explain)
- [ ] Progression log recorded (before->after, gain, cost)
- [ ] Romance/comedy/horror/heart-touching/aftermath present as required
- [ ] World Slice shown (action/object/procedure), not lore dump
- [ ] POV/voice consistent (close 3rd past)

## 4) QA gate per chapter (real command output)
- [ ] `python tools/validate.py N N` (record key results)
- [ ] `python tools/canon_check.py` (PASS)
- [ ] `python tools/calendar_check.py` (PASS)
- [ ] New warnings triaged (fix now / fix next / exempt with reason)
- [ ] CH-001 old warnings remain baseline (not new regression)

## 5) Record gate per chapter
- [ ] `process/records/summaries.md` updated (include world: and open:)
- [ ] `process/records/plotline-arc-0.md` updated
- [ ] `process/records/timeline.md` / continuity notes updated if needed
- [ ] `process/records/character-progression-ledger.md` updated
- [ ] `process/records/world-reveal-ledger.md` updated
- [ ] `process/records/locked-rule-trace.md` updated (mark shown/gap for active rules)
- [ ] Memory refreshed if needed (`python tools/memory_refresh.py --limit 20`)

## 6) Arc 0 close gate
- [ ] CH-001..CH-010 all pass chapter + QA + record gates
- [ ] No unresolved canon contradiction
- [ ] Arc 0 summary/plotline/handoff ready for Arc 1
- [ ] Arc 0 release decision (owner) documented

## Latest evidence snapshot (2026-12-21)
- canon_check: PASS (0 errors, 0 other)
- calendar_check: PASS (0 errors, 0 warnings)
- validate 1 10: PASS at gate level for scope; known residual warnings include CH-001 baseline and some style/logic warnings to triage per chapter
- CH-002 card: ready (`process/drafts/cards/ch-002-logic.md`)
