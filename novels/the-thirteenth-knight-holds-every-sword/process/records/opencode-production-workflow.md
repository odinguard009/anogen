# OpenCode Production Workflow (Aevum v5 / Fase 4)
Kind: CONFIG | Owns: opencode production workflow notes | Not here: story canon

Status: active
Applies when: user is working in OpenCode on this novel.
Scope: Fase 4 rebuild onward (Arc 0 first), reusable for Arc 1-20.

## Principles
- Main agent = orchestrator, canon decision maker, and ONLY writer of active files (canon/input/process/register/output).
- Subagents = read-only scout/audit/planner/QA. They return reports; main agent verifies and writes.
- 1 chapter per cycle. No batch chapter production without explicit owner confirmation.
- Evidence over claim: gates use real command output.
- Zero-warning gate: before and after production, `canon_check` + `calendar_check` must be 0 error and 0 warning/other. `validate` for target scope must be 0 errors/warnings before promotion/release. Fix immediately; do not silently ignore.
- No filler/padding: never add words just to hit minimum. Add concrete story substance (action, decision, consequence, reveal, emotion/state change).

## Canon Source (must follow)
- Canon source of truth: `process/records/master-canon.md`.
- Derived machine rules (sync only): `input/rules/world-lock.json`, `input/rules/reveal-guard.json`, `input/rules/canon-facts.json`, `process/records/world-lock.md`.
- On conflict: master-canon wins -> fix master-canon -> `python tools/sync_master_canon.py --write` -> `--check` -> gates.
- No-guess canon rule: never invent character facts (age/year/rank/name/title/relation/storage/tech/timeline). Verify from master-canon/derived rules/records before writing. If unknown: mark UNKNOWN in record, do not fabricate.

## Roles
- Orchestrator (Main): order work, lock decisions, final edits, CR.
- Context Scout (subagent, read-only): gather CH-N context (CH-001, card, beat sheet, master-canon IDs, rules, ledgers, threads).
- Continuity Auditor (subagent, read-only): TL/Geo/object/name/injury/secret/disclosure risks.
- World+Battle Planner (subagent, read-only): World Slice (1, Known->New, domain rotation) + battle A/X/Y/Z + progression before->after for all fighters.
- QA Narrative (subagent, read-only): required beats, disclosure safety, hook, monotony, voice, filler/ai-tell risk.
- QA Technical (Main shell): gate/check commands.
- Record Keeper (Main): summaries/state/progress/threads/continuity/world-reveal/character-progression/engine.
- Release Operator (Main): export/copy By Opencode/gh release verify/release-state/CR.

## Per-chapter cycle
A. Preflight (Main)
1. `python tools/sync_master_canon.py --check`
2. Read checklist + card + beat sheet + master-canon relevant IDs + active-canon-locks + locked-rule-trace.
3. `python tools/canon_check.py` PASS (0/0). `python tools/calendar_check.py` PASS (0/0).
4. Register new owner input/decision as CR.

B. Prep (parallel, read-only subagents)
5. S1 Context Scout.
6. S2 Continuity Auditor.
7. S3 World+Battle Planner.
8. Main agent locks plan/card adjustments (if any) and records CR.

C. Draft (Main)
9. Write draft (`process/drafts/ch-NNN.md` or active chapter path per current workflow).
10. Required: 2500-4000 words (substance only); battle>=400 when present; A/X/Y/Z; progression log (before->after|gain|cost) for all fighters; ability activation format; romance/comedy/horror/heart-touching/aftermath as required (natural); disclosure; World Slice (domain/slice/delivery/Known->New, 70/30, no repeat); epigraph when planned.

D. QA + fix (parallel then main)
11. Run technical gates: `python tools/gate.py N` (includes ai_tells, rhythm, format, reveal, canon-related checks).
12. Run/confirm: `python tools/canon_check.py`, `python tools/calendar_check.py`, `python tools/format_check.py N N --novel the-thirteenth-knight-holds-every-sword`, `python tools/validate.py N N --novel the-thirteenth-knight-holds-every-sword`, `python tools/ai_tells.py N --novel the-thirteenth-knight-holds-every-sword`.
13. S4/S5 narrative+continuity audit on draft.
14. Main fixes until target chapter passes. Re-run gates.

E. Records (Main)
15. Update: `summaries.md` (`## Ch N` + hook tag line), `state.md`, `progress.md`, `threads.md`, `continuity-ledger.md`, `world-reveal-ledger.md`, `character-progression-ledger.md`, `engine.json` as needed.
16. Register CR (draft + QA/fix).

F. Release (every 10 chapters / arc, Main)
17. Confirm range complete and gates pass.
18. `python tools/export.py --arc <K> --formats epub,docx --force`.
19. Copy cumulative CH-001..end files to `output/releases/arc-<K>/` named By Opencode.
20. `gh release create ...` then `gh release view ...` verify assets.
21. Update `release-state.json`; register CR with URL.

## Definition of Done (chapter)
- Card followed (master-canon IDs verified).
- 2500-4000 words; no filler/padding.
- Battle>=400 when present.
- A/X/Y/Z + progression log present.
- World Slice present (new, action-delivered).
- Required beats present.
- Disclosure safe.
- `gate.py N` pass.
- `canon_check` PASS (0/0); `calendar_check` PASS (0/0); target-scope validate/format pass.
- `ai_tells` 0 errors (and no missing-node NOTE accepted as pass).
- Records/ledgers/engine updated.
- CR recorded.

## Non-delegable
- Editing canon/input/process/register/output final files via subagent.
- Silent canon decisions.
- Batch chapter production without owner confirmation.
- Claims without command evidence.

## Fallback
- If subagents unavailable: main agent runs same steps serially.
- If a tool/check is noisy from known CH-001 baseline, do not hide it; isolate target-chapter errors.
- Locked-rule trace: when a rule is locked/changed, update checklist/cards and show it in prose at a natural scene (not docs-only).
