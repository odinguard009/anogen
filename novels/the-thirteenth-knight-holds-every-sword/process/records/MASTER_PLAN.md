# MASTER_PLAN — Anogen (13th Knight) Canon/Process Optimization
Kind: WORK | Owns: execution plan for MASTER_CANON single-source migration + process/tool optimization | Not here: canon facts -> MASTER_CANON.md
Status: LOCKED (plan) — execute only by phases in order
Last updated: 2026-12-27
Owner approval: user agreed to single-source MASTER_CANON + derived machine files + archive inputs (2026-12-27)

## 0) Non-Negotiables (must not violate)
| ID | Rule | Status |
|---|---|---|
| MPL-001 | MASTER_CANON.md is the ONLY authoritative/editable canon source. | LOCKED |
| MPL-002 | Machine files (JSON guards/rules read by tools) are DERIVED only; never source of truth. | LOCKED |
| MPL-003 | On conflict: MASTER_CANON wins. Fix MASTER_CANON first if wrong, then regenerate derived files. Never patch prose to match stale derived files. | LOCKED |
| MPL-004 | No git push unless owner explicitly asks. Never commit `.serena/`. | LOCKED |
| MPL-005 | No chapter prose edits until the relevant canon/rule migration phase is complete and gates are green. | LOCKED |
| MPL-006 | Gates required per phase: `python tools/canon_check.py` = 0/0 and `python tools/calendar_check.py` = 0/0 minimum. Add `python tools/validate.py 1-100` and `python tools/format_check.py` when phase can affect chapters/format/tool-read files. | LOCKED |
| MPL-007 | One domain per step. No mass blind edits. No hidden retcons. | LOCKED |
| MPL-008 | Archive, do not delete. Every moved input remains recoverable. | LOCKED |
| MPL-009 | Preserve what already works (gates, release flow, layout conventions, chapter format). | LOCKED |
| MPL-010 | Every canon change recorded in MASTER_CANON Changelog + owner-input record when owner decides. | LOCKED |

## 1) Target Architecture (final)
| Layer | Role | Files | Editable? |
|---|---|---|---|
| A. Canon Source | Single source of truth | `process/records/MASTER_CANON.md` | YES (only source) |
| B. Derived Machine Files | Tool-readable mirrors generated from A | `input/rules/world-lock.json`, `input/rules/reveal-guard.json`, other guard JSONs used by tools (`text-guard.json`, `appearance-guard.json`, `lang-exceptions.json`) | NO manual edits (sync only) |
| C. Engine/Tool Config | Runtime/tool configuration | `engine/layout.json`, tool scripts/config needed by runtime | YES only for tool/config needs, not canon |
| D. Process Records | Work/audit artifacts | `process/records/*`, plot cards, summaries, drafts, audits | YES (operational), must reference MASTER_CANON IDs |
| E. Archive | Historical input snapshots | `input/_archive/<YYYY-MM-DD>/...` | NO (read-only archive) |
| F. Chapters/Output | Story output | `output/chapters/*` | YES only in Fase 4 retrofit with gates |

## 2) What to Keep / Fix / Improve
### Keep (already good)
- MASTER_CANON v1.1 table+ID system and changelog discipline.
- Gate stack: `canon_check.py`, `calendar_check.py`, `validate.py`, `format_check.py`.
- Layout convention (`engine/layout.json` Owns/Not-here/Kind/Status).
- Release pattern (cumulative CH-001..N, EPUB+DOCX, 2 assets) when requested.
- No-push/no-.serena discipline.

### Fix (broken/risky now)
- Duplicate canon sources (`input/bible/*`, `input/outline/*`, old rules/notes can drift from MASTER_CANON).
- Derived machine files may conflict with MASTER_CANON (Vault/Unbind/Eden names/dragon rules/Noctyrr Gate remnants).
- Eden Unbind/Overbloom old names and old Vault/Zirconia/Vacuss remnants in active canon files.
- Missing explicit sync/check mechanism for derived files.

### Improve (optimize)
- Make MASTER_CANON the only editable canon source.
- Add sync/check script for derived JSON (`--write` / `--check`).
- Archive absorbed inputs with clear index.
- Add dependency map so tool-coupled files are never moved by mistake.
- Use IDs from MASTER_CANON in plot cards/summaries/process records.

## 3) Phase Plan (execute in order)

### Fase 3.0 — Dependency Map & Safety Audit (NO content migration)
**Goal:** know every input file and every tool dependency before moving anything.
**Actions**
- Inventory all files under `novels/the-thirteenth-knight-holds-every-sword/input/` and relevant `engine/tools/process` references.
- Create MASTER_CANON section (or record table) mapping each file to: `ABSORBED` / `DERIVED-KEEP` / `TOOL-CONFIG` / `PROCESS-KEEP` / `ARCHIVE`.
- Identify scripts that read fixed paths (`canon_check.py`, `validate.py`, format/style guards, release scripts, layout).
- Confirm which JSON schema/keys are required by tools.
**Deliverable:** `MASTER_PLAN.md` (this file) + dependency map table (in MASTER_CANON or companion record).
**Gate:** no behavior change; canon_check/calendar_check still 0/0.

### Fase 3.1 — Complete MASTER_CANON (absorb remaining input content)
**Goal:** MASTER_CANON fully covers all canon-relevant input.
**Actions (add sections, table+ID)**
- Arc detail 0-20 (goal/conflict/key beats/reveal/end state) from `outline/arc-0..20.md` + `series.md`.
- Style/format rules from `style/*` (style-pack, capitalization, techniques, profile, audience, banned names/words).
- Module/genre/romance rules from `modules/*` (genre/romance plan).
- Proposals/decision history from `proposals.md`, `proposals-audit.md` (LOCKED/REJECTED/OPEN historical record).
- Glossary completion (remaining terms/names/objects/locations not yet in master tables).
- Research index (reference-only, not canon facts unless locked).
- Validation/tool rule index (what gates check).
**Rule:** do not delete old inputs yet; mark as ABSORBED pending archive.
**Gate:** canon_check + calendar_check 0/0.

### Fase 3.2 — Build Derived Machine Files from MASTER_CANON
**Goal:** machine files match MASTER_CANON exactly.
**Actions**
- Sync/update `input/rules/world-lock.json` and `world-lock.md` from MASTER_CANON decisions.
- Sync/update `input/rules/reveal-guard.json`.
- Sync/update tool-read guard JSONs only where needed (`text-guard`, `appearance-guard`, `lang-exceptions`) with schema preserved.
- Add metadata/companion note: derived from MASTER_CANON v1.1 (do not hand-edit).
- Resolve known stale items: Zerphinia-only Vault, Noctyrr Gate, Eden Unbind/Overbloom names, Kaurveth->Felix resolution, dragon armor Arc 17+/300s/pact+relic, Exa/Inead relic identity, Hollowbrand.
**Gate per step:** canon_check + calendar_check 0/0. Run validate 1-100 after rule-file changes.

### Fase 3.3 — Archive Absorbed Inputs (single-source cleanup)
**Goal:** no duplicate active canon inputs remain.
**Actions**
- Create `input/_archive/2026-12-27/` and move absorbed duplicates:
  - `input/bible/*`
  - `input/outline/*`
  - `input/style/*`
  - `input/modules/*`
  - `input/brief.md`, `input/index.md`, `input/novel.md`, `input/inbox.md`, `input/proposals.md`, `input/proposals-audit.md`
  - any other ABSORBED input files
- Keep in place only DERIVED-KEEP / TOOL-CONFIG files required by tools.
- Add `input/README.md` pointer: "Canon source = process/records/MASTER_CANON.md. Files in this folder are derived machine files or archive only."
**Gate:** canon_check + calendar_check + validate 1-100 = 0/0; verify tool paths still resolve.

### Fase 3.4 — Update References/Guardrails
**Goal:** all workflow docs point to MASTER_CANON.
**Actions**
- Update `process/records/active-canon-locks.md` to point to MASTER_CANON (or make it a short derived pointer).
- Update `engine/layout.json` entries for archived/moved files.
- Update AGENTS/project notes where needed (without changing owner voice rules).
- Ensure plot-card/summary templates reference MASTER_CANON IDs.
**Gate:** layout check (if available) + canon_check/calendar_check/validate 0/0.

### Fase 3.5 — Sync/Drift Guard Tool (optimization)
**Goal:** make drift impossible.
**Actions**
- Add `tools/sync_master_canon.py` with:
  - `--write`: regenerate derived JSON files from MASTER_CANON.
  - `--check`: fail if derived JSON differs from MASTER_CANON-generated output.
- Document usage in MASTER_CANON + input/README.
- (Optional) wire `--check` into local gate routine.
**Gate:** `python tools/sync_master_canon.py --check` + canon_check + calendar_check + validate 1-100 = 0/0.

### Fase 4 — Chapter Retrofit (only after 3.x green)
**Goal:** align existing chapters to locked canon decisions.
**Batches**
- 4A: CH 1-20 (pilot)
- 4B: CH 21-54
- 4C: CH 55-100
**Rules**
- Apply only canon-impacting changes: Eden Unbind/Overbloom names when/if present, Noctyrr Gate remnants, Vault/Zerphinia rule impacts, gear name drift, relic/dragon rule references when present.
- No filler. No new plot contradictions. Keep voice/scene quality.
- No reveal leaks.
**Gate per batch:** validate range + canon_check + calendar_check + format_check = 0/0.

### Fase 5 — QA / Template Packaging / Release (if requested)
**Goal:** stable template for future novels.
**Actions**
- Full recheck 1-100.
- Create a reusable "novel template" checklist from this structure (MASTER_CANON + derived JSON + sync check + gates + archive rule).
- Release only when owner requests.

## 4) Conflict Handling (mandatory)
When MASTER_CANON and machine files conflict:
1. Mark conflict (which field/file).
2. Confirm MASTER_CANON is correct.
3. Regenerate derived machine file from MASTER_CANON.
4. Run sync --check + canon_check + calendar_check (+ validate as needed).
5. Record changelog entry.
Never treat machine file as canon.

## 5) Risk Controls
| Risk | Control |
|---|---|
| Tool breaks due to moved path | Fase 3.0 dependency map first; keep DERIVED-KEEP paths stable. |
| Hidden canon drift | MASTER_CANON-only edit rule + sync --check. |
| Chapter regressions | No chapter edits before 3.x; batch retrofit with gates. |
| Schema break in JSON | Preserve schema/keys; change values only; test tools after each file. |
| Over-archive | Never archive TOOL-CONFIG/DERIVED-KEEP until confirmed unused. |
| Accidental git noise | No push; never add `.serena/`; inspect status before commit. |

## 6) Definition of Done (Anogen template-ready)
- [ ] MASTER_CANON.md is complete and only canon source.
- [ ] All absorbed inputs archived under `input/_archive/2026-12-27/`.
- [ ] Only derived/tool-config files remain active under `input/`.
- [ ] Derived JSONs synced from MASTER_CANON and drift-check passes.
- [ ] canon_check/calendar_check/validate/format_check green.
- [ ] Chapter retrofit completed for affected ranges with 0/0 gates.
- [ ] Process/docs point to MASTER_CANON.
- [ ] Template checklist documented for next novel.

## 7) Execution Commitments (assistant)
- I will follow phases in order (3.0 -> 3.1 -> 3.2 -> 3.3 -> 3.4 -> 3.5 -> 4 -> 5).
- I will not skip dependency map.
- I will not archive tool-coupled files before confirming replacements/needs.
- I will not mass-edit chapters before rule migration is green.
- I will report conflicts/blocks immediately with options.
- I will keep changes small, auditable, and gate-verified.
