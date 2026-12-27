# Fase 4 Readiness Packet
Kind: WORK | Owns: pre-Fase-4 readiness/approval record | Not here: canon -> master-canon.md
Status: PAUSE (Fase 4 ditunda sampai update Anogen selesai; owner approval plan sudah dicatat)

## 1) Owner Approval
- Date: 2026-12-27
- Owner decision: "saya setujui semua rencana" (approve all plan workstreams A-E)
- Update decision (2026-12-27): **PAUSE Fase 4 execution until Anogen update complete; resume Fase 4.1 only after update gates/tests green + owner confirmation**.
- Conflict decisions: K0-A, K1-A, K2-A, K3-A, K4-B, K5-A.
- Scope approved now: Anogen update (docs/workflow/templates/tooling checks). Fase 4.1 rebuild = BLOCKED for now.
- D1/D2 final (owner-ordered): D1b+K1-A (minimal `name_count_exempt_terms`, update style-lock hash) and D2b+K2-A (cast dict full key + first token, update style-lock hash).
- K5-A: `ai_tells.py` missing-node NOTE = NOT PASS.

## 2) Current State (Pre-Rebuild)
- Active canon source: `process/records/master-canon.md` (single source of truth).
- Derived machine rules (synced): `input/rules/world-lock.json`, `input/rules/reveal-guard.json`, `input/rules/canon-facts.json`, `process/records/world-lock.md`.
- Active chapter anchor: `output/chapters/chapter-001.md` only.
- Archived old chapters: `output/archive/pre-rebuild-2026-12-27/chapters/chapter-002..100.md`.
- Archived old input canon duplicates: `input/_archive/2026-12-27/` (bible/outline/style/proposal etc. as mapped in dependency-map).
- Active derived/tool-config inputs kept: `input/bible/equipment.md`, `input/bible/glossary.md`, `input/outline/epigraphs.md`, `input/modules.json`, `input/modules/genres/*`, `input/rules/*`, `input/readme.md`.

## 3) Mandatory Gates Before Fase 4.1 / Before Each Chapter
Run and record output:
```bat
python tools/sync_master_canon.py --check
python tools/canon_check.py
python tools/calendar_check.py
python tools/setting_audit.py
python tools/layout_check.py
python tools/docs_check.py
python tools/policy_check.py
python tools/format_check.py 1-1 --novel the-thirteenth-knight-holds-every-sword
python tools/validate.py 1-100 --novel the-thirteenth-knight-holds-every-sword
python tools/ci.py
python tools/test_tools.py
```
For chapter promotion (per chapter N): also run `python tools/gate.py N` and chapter-scope checks (`format_check/validate/ai_tells` for N).

Pass criteria:
- canon_check: 0 errors, 0 other/warnings
- calendar_check: 0 errors, 0 warnings
- CI: GREEN
- test_tools: ALL TESTS PASSED

## 4) Workflow Files (Active)
- `process/records/master-canon.md` (canon)
- `process/records/master-plan.md` (plan)
- `process/records/active-canon-locks.md` (derived pointer)
- `process/records/opencode-production-workflow.md` (workflow)
- `process/records/arc-0-production-checklist.md` (checklist)
- `process/records/template-plot-card.md` (plot card)
- `process/records/template-summary.md` / `template-arc-tracker.md` / `template-gate-checklist.md`
- `process/records/locked-rule-trace.md` (rule trace)

## 5) Known Risks / Controls
- **Padding/filler risk:** controlled by process (plot-card function/beat), wordcount rules, rhythm/ai_tells/gate/manual read. No automatic perfect detector.
- **AI-tell:** `tools/ai_tells.py` active in `gate.py`; Node installed in this environment (`v24.22.2`). If Node missing -> NOTE, must not treat as pass.
- **Style-lock constraint:** do not update lock/checker without explicit owner order (E7).
- **Name-count vs capitalization conflict:** handle case-by-case (D1a).
- **Archive migration regressions:** fixed (memory_index/world_slice/common/layout/docs fallbacks); re-run `test_tools.py` after tool changes.

## 6) Fase 4.1 Start Condition
- [x] Fase 4.0 readiness packet created
- [x] Owner approval recorded
- [x] CI green / tests passing
- [ ] BLOCKED: Start CH-002 rebuild (only after Anogen update complete + all gates/tests green + owner confirms resume)
