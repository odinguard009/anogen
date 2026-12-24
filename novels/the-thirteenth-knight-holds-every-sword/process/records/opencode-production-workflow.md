# OpenCode Production Workflow (Aevum v4)
Kind: CONFIG | Owns: opencode production workflow notes | Not here: story canon

Kind: PROCESS
Status: active
Applies when: user is working in OpenCode on this novel.
Scope: Arc 0 production now; reusable for Arc 1-20.

## Principles
- Main agent = orchestrator, canon decision maker, and ONLY writer of active files (canon/input/process/register/output).
- Subagents = read-only scout/audit/planner/QA. They return reports; main agent verifies and writes.
- 1 chapter per cycle. No batch chapter production without explicit owner confirmation.
- Evidence over claim: gates use real command output.
- Zero-warning gate: before and after production, `canon_check` + `calendar_check` + `validate` must be 0 error and 0 warning. If any warning remains, fix immediately. No warning is allowed in release files.

## Roles
- Orchestrator (Main): order work, lock decisions, final edits, CR.
- Context Scout (subagent explore/general, read-only): gather CH-N context (CH-001, card, beat sheet, world-lock, war registry, ledgers, threads).
- Continuity Auditor (subagent general, read-only): TL/Geo/object/name/injury/secret/disclosure risks.
- World+Battle Planner (subagent general, read-only): World Slice (1, Known->New, domain rotation) + battle A/X/Y/Z + progression before->after for all fighters.
- QA Narrative (subagent general, read-only): required beats, disclosure safety, hook, monotony, voice.
- QA Technical (Main shell): check_chapter/validate/canon_check.
- Record Keeper (Main): summaries/state/progress/threads/continuity/world-reveal/character-progression/engine.
- Release Operator (Main): export/copy By Opencode/gh release verify/release-state/CR.

## Per-chapter cycle
A. Preflight (Main)
1. Read checklist + card + beat sheet + world-lock + ledgers.
2. Read `process/records/active-canon-locks.md` and check `process/records/locked-rule-trace.md` (planned/shown/gap).
3. `python tools/canon_check.py` PASS.
4. Register new owner input/decision as CR.

B. Prep (parallel, read-only subagents)
4. S1 Context Scout.
5. S2 Continuity Auditor.
6. S3 World+Battle Planner.
7. Main agent locks plan/card adjustments (if any) and records CR.

C. Draft (Main)
8. Write `output/chapters/chapter-00N.md`.
9. Required: 2500-4000 words; battle>=400 when present; A/X/Y/Z; progression log (before->after|gain|cost) for all fighters; ability activation format; romance(all active pairs); comedy; horror/mystery; heart; aftermath/cost; disclosure; World Slice (domain/slice/delivery/Known->New, 70/30, no repeat).

D. QA + fix (parallel then main)
10. Run technical gates: `python tools/check_chapter.py N` (when applicable), `python tools/validate.py`, `python tools/canon_check.py`.
11. S4/S5 narrative+continuity audit on draft.
12. Main fixes until target chapter passes. Re-run gates.

E. Records (Main)
13. Update: `summaries.md` (`## Ch N` + hook tag line), `state.md`, `progress.md`, `threads.md`, `continuity-ledger.md`, `world-reveal-ledger.md`, `character-progression-ledger.md`, `engine.json` as needed.
14. Register CR (draft + QA/fix).

F. Release (every 10 chapters / arc, Main)
15. Confirm range complete and gates pass.
16. `python tools/export.py --arc <K> --formats epub,docx --force`.
17. Copy cumulative CH-001..end files to `output/releases/arc-<K>/` named By Opencode.
18. `gh release create ...` then `gh release view ...` verify assets.
19. Update `release-state.json`; register CR with URL.

## Definition of Done (chapter)
- Card followed.
- 2500-4000 words; battle>=400 when present.
- A/X/Y/Z + progression log present.
- World Slice present (new, action-delivered).
- Required beats present.
- Disclosure safe.
- canon_check PASS; validate checked (target CH-N errors resolved).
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
- `python tools/canon_check.py` and `python tools/calendar_check.py` must pass with **0 errors AND 0 warnings/other** before continuing/release. `python tools/validate.py <range>` must also be **0 errors AND 0 warnings** before and after production/release. If any warning remains, fix immediately; do not silently ignore or leave unresolved. No warning is allowed when files are released.
- No-guess canon rule: never invent character facts (age/year/rank/name/title/relation/storage/tech/timeline). Verify from bible/world-lock/records before writing.
- Locked-rule trace: when a rule is locked/changed, update checklist/cards and show it in prose at a natural scene (not docs-only).
