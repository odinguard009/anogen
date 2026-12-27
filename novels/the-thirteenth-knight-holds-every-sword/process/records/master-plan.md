# MASTER_PLAN â€” Anogen (13th Knight) Canon/Process Optimization
Kind: WORK | Owns: execution plan for master-canon.md single-source migration + process/tool optimization | Not here: canon facts -> master-canon.md
Status: LOCKED (plan) â€” execute only by phases in order
Last updated: 2026-12-27
Owner approval: user agreed to single-source master-canon.md + derived machine files + archive inputs (2026-12-27)

## 0) Current Focus
- **FOKUS SEKARANG: FASE 3 (3.0â€“3.7).**
- Fase 4/5 belum dijalankan.
- Sebelum eksekusi Fase 4: wajib buat **draft arc & plot (Fase 4.0)** dulu dan dapat approval owner.

## 0A) Non-Negotiables (must not violate)
| ID | Rule | Status |
|---|---|---|
| MPL-001 | master-canon.md is the ONLY authoritative/editable canon source. | LOCKED |
| MPL-002 | Machine files (JSON guards/rules read by tools) are DERIVED only; never source of truth. | LOCKED |
| MPL-003 | On conflict: master-canon.md wins. Fix master-canon.md first if wrong, then regenerate derived files. Never patch prose to match stale derived files. | LOCKED |
| MPL-004 | No git push unless owner explicitly asks. Never commit `.serena/`. | LOCKED |
| MPL-005 | No chapter prose edits until the relevant canon/rule migration phase is complete and gates are green. | LOCKED |
| MPL-006 | Gates required per phase: `python tools/canon_check.py` = 0/0 and `python tools/calendar_check.py` = 0/0 minimum. Add `python tools/validate.py 1-100` and `python tools/format_check.py` when phase can affect chapters/format/tool-read files. | LOCKED |
| MPL-007 | One domain per step. No mass blind edits. No hidden retcons. | LOCKED |
| MPL-008 | Archive, do not delete. Every moved input remains recoverable. | LOCKED |
| MPL-009 | Preserve what already works (gates, release flow, layout conventions, chapter format). | LOCKED |
| MPL-010 | Every canon change recorded in master-canon.md Changelog + owner-input record when owner decides. | LOCKED |

## 1) Target Architecture (final)
| Layer | Role | Files | Editable? |
|---|---|---|---|
| A. Canon Source | Single source of truth | `process/records/master-canon.md` | YES (only source) |
| B. Derived Machine Files | Tool-readable mirrors generated from A | `input/rules/world-lock.json`, `input/rules/reveal-guard.json`, other guard JSONs used by tools (`text-guard.json`, `appearance-guard.json`, `lang-exceptions.json`) | NO manual edits (sync only) |
| C. Engine/Tool Config | Runtime/tool configuration | `engine/layout.json`, tool scripts/config needed by runtime | YES only for tool/config needs, not canon |
| D. Process Records | Work/audit artifacts | `process/records/*`, plot cards, summaries, drafts, audits | YES (operational), must reference master-canon.md IDs |
| E. Archive | Historical input snapshots | `input/_archive/<YYYY-MM-DD>/...` | NO (read-only archive) |
| F. Chapters/Output | Story output | `output/chapters/*` | YES only in Fase 4 rebuild with gates (CH 001 locked) |

## 2) What to Keep / Fix / Improve
### Keep (already good)
- master-canon.md v1.1 table+ID system and changelog discipline.
- Gate stack: `canon_check.py`, `calendar_check.py`, `validate.py`, `format_check.py`.
- Layout convention (`engine/layout.json` Owns/Not-here/Kind/Status).
- Release pattern (cumulative CH-001..N, EPUB+DOCX, 2 assets) when requested.
- No-push/no-.serena discipline.

### Fix (broken/risky now)
- Duplicate canon sources (`input/bible/*`, `input/outline/*`, old rules/notes can drift from master-canon.md).
- Derived machine files may conflict with master-canon.md (Vault/Unbind/Eden names/dragon rules/Noctyrr Gate remnants).
- Eden Unbind/Overbloom old names and old Vault/Zirconia/Vacuss remnants in active canon files.
- Missing explicit sync/check mechanism for derived files.

### Improve (optimize)
- Make master-canon.md the only editable canon source.
- Add sync/check script for derived JSON (`--write` / `--check`).
- Archive absorbed inputs with clear index.
- Add dependency map so tool-coupled files are never moved by mistake.
- Use IDs from master-canon.md in plot cards/summaries/process records.
- Extend existing gates (`battle_check`, `canon_check`, guards) instead of creating duplicate tools.
- Add `release_gate.py` orchestrator + CI parity.
- Add anti-filler writing policy and relationship-level tracking schema.
- Add "Aktif Agent" mode protocol (off by default).

## 3) Phase Plan (execute in order)

### Fase 3.0 â€” Dependency Map & Safety Audit (NO content migration)
**Goal:** know every input file and every tool dependency before moving anything.
**Actions**
- Inventory all files under `novels/the-thirteenth-knight-holds-every-sword/input/` and relevant `engine/tools/process` references.
- Create dependency map table (master-canon.md section or `process/records/dependency-map.md`) mapping each file to: `ABSORBED` / `DERIVED-KEEP` / `TOOL-CONFIG` / `PROCESS-KEEP` / `ARCHIVE`.
- Identify scripts that read fixed paths (`canon_check.py`, `validate.py`, format/style guards, release scripts, layout, build/export).
- Confirm which JSON schema/keys are required by tools.
- Mark "do not move before replacement" for tool-coupled files.
**Deliverable:** `master-plan.md` + dependency map table + tool-coupled file list.
**Gate:** no behavior change; canon_check/calendar_check still 0/0.

### Fase 3.1 â€” Complete master-canon.md (absorb remaining input content)
**Goal:** master-canon.md fully covers all canon-relevant input.
**Actions (add sections, table+ID)**
- Arc detail 0-20 baseline (goal/conflict/key beats/reveal/end state) from `outline/arc-0..20.md` + `series.md` (baseline only; final arc/plot draft happens in Fase 4.0).
- Style/format rules from `style/*` (style-pack, capitalization, techniques, profile, audience, banned names/words).
- Module/genre/romance rules from `modules/*` (genre/romance plan).
- Proposals/decision history from `proposals.md`, `proposals-audit.md` (LOCKED/REJECTED/OPEN historical record).
- Glossary completion (remaining terms/names/objects/locations not yet in master tables).
- Research index (reference-only, not canon facts unless locked).
- Validation/tool rule index (what gates check).
**Rule:** do not delete old inputs yet; mark as ABSORBED pending archive.
**Gate:** canon_check + calendar_check 0/0.

### Fase 3.2 â€” Build Derived Machine Files from master-canon.md
**Goal:** machine files match master-canon.md exactly.
**Actions**
- Sync/update `input/rules/world-lock.json` and `world-lock.md` from master-canon.md decisions.
- Sync/update `input/rules/reveal-guard.json`.
- Sync/update tool-read guard JSONs only where needed (`text-guard`, `appearance-guard`, `lang-exceptions`) with schema preserved.
- Add metadata/companion note: derived from master-canon.md v1.1 (do not hand-edit).
- Resolve known stale items: Zerphinia-only Vault, Noctyrr Gate, Eden Unbind/Overbloom names, Kaurveth->Felix resolution, dragon armor Arc 17+/300s/pact+relic, Exa/Inead relic identity, Hollowbrand.
**Gate per step:** canon_check + calendar_check 0/0. Run validate 1-100 after rule-file changes.

### Fase 3.3 â€” Archive Absorbed Inputs (single-source cleanup)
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
- Add `input/README.md` pointer: "Canon source = process/records/master-canon.md. Files in this folder are derived machine files or archive only."
**Gate:** canon_check + calendar_check + validate 1-100 = 0/0; verify tool paths still resolve.

### Fase 3.4 â€” Update References/Guardrails
**Goal:** all workflow docs point to master-canon.md.
**Actions**
- Update `process/records/active-canon-locks.md` to point to master-canon.md (or make it a short derived pointer).
- Update `engine/layout.json` entries for archived/moved files.
- Update AGENTS/project notes where needed (without changing owner voice rules).
- Ensure plot-card/summary templates reference master-canon.md IDs.
**Gate:** layout check (if available) + canon_check/calendar_check/validate 0/0.

### Fase 3.5 â€” Sync/Drift Guard Tool (optimization)
**Goal:** make drift impossible.
**Actions**
- Add `tools/sync_master_canon.py` with:
  - `--write`: regenerate derived JSON files from master-canon.md.
  - `--check`: fail if derived JSON differs from master-canon.md-generated output.
- Document usage in master-canon.md + input/README.
- Wire `--check` into local gate routine / CI.
**Gate:** `python tools/sync_master_canon.py --check` + canon_check + calendar_check + validate 1-100 = 0/0.

### Fase 3.6 â€” Gate/Workflow Optimization (no duplicate tools)
**Goal:** strengthen gates without adding redundant tools.
**Actions (extend existing tools)**
- **Keep as-is:** `gate.py` (chapter promotion gate), `scene_logic_check.py` (logic), `battle_check.py` (battle/action), `canon_check.py`, `validate.py`, `ci.py`.
- **Extend `canon_check.py` / derived guards:** rules for Vault Zerphinia-only, Noctyrr Gate remnants, Eden Unbind/Overbloom locked names, Unbind/Overbloom window, Arc 17+ dragon armor window, 300s limit mention where required, relic-pact condition (deterministic checks only where text markers exist).
- **Extend `battle_check.py`:** optional/gradual "power clarity" rule for action scenes: when power is used, check presence of Aevaseed Call/conduit/effect/cost-limit markers in nearby context (heuristic, WARN first then ERROR after calibration).
- **Add `tools/release_gate.py` (orchestrator only, no new checker logic):** runs sync_master_canon --check + canon_check + calendar_check + validate A-B + format_check A-B + export/build dry check + asset/tag policy check. Single command before release.
- **CI parity:** add sync_master_canon --check and selected release checks to `ci.py` (or make ci call release_gate in check mode).
- **Release policy conflict (must resolve before implementation):** current `release_upto.py` refuses overwrite existing tag; owner previously asked "clobber/replace aset lama". Recommended safe rule: keep no-clobber default; allow explicit `--replace-assets` for same cumulative tag only when owner requests; never delete unrelated tags/releases; always log URL/assets. (Needs owner confirmation at Fase 5 implementation, DPN-001.)
- **Do NOT add** `logic.py` / `action.py` duplicates; improve `scene_logic_check.py` / `battle_check.py`.
**Gate:** tool tests/targeted runs green; canon_check/calendar_check/validate 0/0.

### Fase 3.7 â€” Production Format Upgrade (FORMATS ONLY, sampai optimal)
**Goal:** buat format produksi yang lengkap, jelas, dan memudahkan penulisan. (Bukan replan arc, bukan tulis chapter.)
**Timing:** setelah 3.6 hijau. **Fase 3 baru dianggap selesai setelah 3.0–3.7 + semua DoD Fase 3 hijau total.**
**Actions (buat/update template saja)**
- **Plot card (per chapter) â€” template final:**
  - ID/header: chapter, arc, date/time, location(s), POV, cast present.
  - Beat plan: scene goal / obstacle / action / consequence / hook (per scene).
  - Canon refs: master-canon.md IDs used (CHAR/WRLD/POWR/RELC/OVR/GRR etc.).
  - Power: Aevaseed call, conduit, effect, cost/limit, enemy response, state change.
  - POWER TRACK: Characters; Aevaseed call(s); Conduit(s); Effect+cost/limit; S-real/S-shown; Evolution/reforge; Secret/no-witness yes/no.
  - Relationship: REL Î” (who, A->B/B->A, before->after, reason).
  - Continuity: debts opened/paid, promises, injuries/resources, handoff to next chapter.
  - Safety: reveal/secret lock check, no forbidden leak, anti-filler check.
- **Summary (per chapter) â€” template final:**
  - factual beats (what happened), state changes (time/place/injury/resource/knowledge), REL Î”, debts opened/paid, ending hook.
- **Arc tracker template:** arc goal/conflict, chapter range, milestone (relic found/transfer, evolution per 4 arcs, Unbind/Overbloom window, dragon armor eligibility), reveal window, end-state.
- **Relationship record:** `process/records/relationships.md` (DPN-002 CONFIRMED) with columns: ID, Char A, Char B, Score A->B, Score B->A, Band, Last change, Reason, Chapter, Status.
- **Chapter gate checklist (pre-gate):** anti-filler (WQ), canon IDs, power clarity, REL Î” logged, reveal safe, format ok.
- **Rules:** templates reference master-canon.md IDs; no duplicate canon facts; simple to fill during production.
**Gate:** format/layout consistency; no tool break; templates reviewed/polished.

## Fase 4 — Arc/Plot Draft + Chapter Rebuild (HANYA SETELAH FASE 3 100% SELESAI)
> Fase 4 belum dieksekusi sekarang.
> **Syarat masuk Fase 4 (wajib semua):** Fase 3.0–3.7 selesai total; semua canon/rules/locks/derived/templates/gates/archive/sync hijau; tidak ada item Fase 3 pending.
> Sebelum eksekusi Fase 4, wajib buat draft arc & plot dulu dan disetujui owner.

### Fase 4.0 â€” Arc/Plot Draft (20 Arcs) + Lock Restructure (DRAFT FIRST)
**Goal:** susun draft arc/plot baru untuk 20 arc, lalu kunci setelah review owner.
**Actions (draft dulu)**
- Draft Arc 0-20 plan di master-canon.md (table+ID): arc goal, conflict, antagonist pressure, key beats, chapter range target, relic discovery/transfer (RLC), power evolution every 4 arcs, Unbind/Overbloom windows, dragon armor/relic milestones (Arc 17+), reveal windows, end-state.
- Draft lock restructure bersamaan:
  - `reveal-guard` (what can appear when)
  - `world-lock` / canon locks (windows/rules/secret constraints)
  - `active-canon-locks` pointer/derived summary
- Mark old 16-arc/old arc assumptions as superseded (archive/record), not mixed silently.
- Present draft to owner for review/approval.
- **No chapter rebuild before owner approves arc/plot draft + locks.**
**Gate (when executed):** canon_check + calendar_check 0/0; sync --check 0/0.

### Fase 4.1 â€” Chapter Rebuild/Rewrite (setelah 4.0 disetujui)
**Goal:** tulis ulang chapter bersih sesuai master-canon.md + arc/plot draft yang sudah disetujui.
**Scope (DPN-003 CONFIRMED):** CH 001 tetap; rebuild mulai CH 002 onward.
**Batches (proposal, bisa menyesuaikan arc plan baru)**
- 4.1A: CH 002-020 (pilot, kunci voice/format/anti-filler)
- 4.1B: CH 021-054
- 4.1C: CH 055-100
- 4.1D+: lanjut sesuai 20-arc plan
**Rules**
- Plot card wajib sebelum draft.
- No filler (WQ). Wordcount dari substansi.
- Power clarity: Aevaseed Call + conduit + effect + cost/limit + respons musuh.
- Relationship lewat behavior; log REL Î”.
- No reveal leaks; patuh lock windows.
- CH 001 tidak diubah kecuali owner minta eksplisit.
**Gate per batch/chapter:** gate.py (promotion) + validate range + canon_check + calendar_check + format_check = 0/0.

## Fase 5 — QA / Template Packaging / Release (HANYA SETELAH FASE 4 SELESAI)
> Syarat masuk Fase 5: Fase 4 selesai + semua gate hijau + owner minta release.
**Goal:** stabil dan jadi template novel berikutnya.
**Actions**
- Full recheck affected range.
- Run release gate (sync --check + canon + calendar + validate + format + build/export checks).
- Create reusable "novel template" checklist (master-canon.md + derived JSON + sync check + gates + archive rule + anti-filler + relationship scale + Aktif Agent mode + production templates).
- Release only when owner requests (resolve DPN-001 first).

## 3A) Writing Quality Policy â€” Anti-Filler (LOCKED)
**Problem:** writing filler just to reach minimum word count (e.g. 2500) creates bloat, repetition, and fake progress.
**Rule (must follow):** word count is filled by story substance, not padding.

| ID | Rule |
|---|---|
| WQ-001 | Minimum words are a byproduct of complete scene coverage, not a target to pad. |
| WQ-002 | Every paragraph must do at least one: advance plot, reveal character, show decision, show consequence, add concrete world detail used by scene, raise tension, or pay off/setup a hook. |
| WQ-003 | Forbidden filler patterns: repeating same emotion/observation in new words, empty atmosphere loops, overlong internal monologue with no decision, recap of what reader just saw, generic "he felt/did" padding, decorative similes that do not carry meaning. |
| WQ-004 | If chapter is under target, add substance: new beat, sharper conflict, consequence, sensory/action detail tied to POV, dialogue with subtext, tactical/logistical step, or reveal-safe mystery progression. Never add synonym-padding. |
| WQ-005 | Battle/action scenes must use real moves: Aevaseed Call, conduit, effect, cost/limit, enemy response, terrain/objective change. |
| WQ-006 | "Show, then move" cadence: each scene ends with changed state (information, position, relationship, resource, injury, promise, threat). |
| WQ-007 | Pre-draft micro-outline (internal): Scene goal -> obstacle -> action -> consequence -> hook. If a paragraph doesn't serve this chain, cut/replace. |
| WQ-008 | Self-check before gate: "Which sentence can be removed without losing meaning/progress?" Remove those. If short, add a real beat. |

**Practical checklist (per chapter)**
- [ ] New fact/progress exists (plot/state changed)
- [ ] No repeated beat in different words
- [ ] Dialogue/actions have consequence
- [ ] Scene end state is different from start
- [ ] Word count reached through substance
- [ ] No "padding paragraph" (would be cut without losing meaning)

**Enforcement points**
- Pre-draft: 3-5 beat outline (goal/obstacle/action/consequence/hook).
- Draft: write beats first, then expand only where consequence/emotion/action is under-shown.
- Pre-gate: manual anti-filler pass (WQ-008). Optional future lint heuristic (advisory only, not hard gate) for repeated phrases/low-progress long passages.

## 3B) Relationship Level System (Persona-inspired, adapted for novel)
**Source study (Megami Tensei Wiki, fetched 2026-12-27):**
- *Persona 5 Confidant* (https://megamitensei.fandom.com/wiki/Confidant): relationship mechanic with named Confidants; progression by events/Confidant points; ranks grant abilities/benefits; up to Rank 10. P5 Confidants are generally positive progression (no normal P3-style reverse/break loop).
- *Persona 3/4 Social Link* (https://megamitensei.fandom.com/wiki/Social_Link): 10 ranks per link; P3 can reverse/break under conditions (neglect, double-booking, wrong answers); P4 limited/reduced reversal/break cases.
**Adaptation decision:** novel needs both positive and negative relationship states (not only game-like positive rank-up). Use symmetric scale **-10..+10**, 0 neutral. Inspired by Persona rank progression, adapted for narrative continuity (no gameplay points/UI).

### Scale
| Score | Band | Meaning (narrative) | Typical behavior |
|---:|---|---|---|
| -10 | Nemesis | wants destruction/ruin | lethal intent, betrayal on sight |
| -8 to -9 | Hostile | active enemy hatred | sabotage, violence, no trust |
| -6 to -7 | Antagonistic | strong opposition | obstructs, blames, refuses cooperation |
| -4 to -5 | Distrustful | expects harm/deceit | withholds info, tests harshly |
| -2 to -3 | Cold | dislike/resentment | curt, avoids, minimal help |
| -1 | Wary | slight negative bias | cautious, skeptical |
| 0 | Neutral | no strong bond | transactional/professional |
| +1 | Aware | slight positive bias | polite, gives chance |
| +2 to +3 | Acquaintance/Friendly | basic goodwill | small help, casual trust |
| +4 to +5 | Trusted | reliable ally | shares info, backs up in risk |
| +6 to +7 | Close | strong personal bond | sacrifices time/safety, emotional openness |
| +8 to +9 | Devoted | deep loyalty/love-level trust | prioritizes other, high-stakes support |
| +10 | Bonded/Soulbound | unbreakable trust (earned) | life-defining loyalty; still not mind-control |

### Rules
| ID | Rule |
|---|---|
| RELS-001 | Score range is integer `-10..+10`, `0` default for no prior bond. |
| RELS-002 | Change is event-based (not random): betrayal, rescue, honesty, shared hardship, insult, protection, broken promise, etc. |
| RELS-003 | Most scenes change by `-2..+2`. Extreme events may change by `-3..-4` / `+3..+4` with clear cause. No jump from -8 to +8 in one scene. |
| RELS-004 | Relationship is directional when needed (`A->B` can differ from `B->A`), but default track is pairwise mutual note if symmetric. |
| RELS-005 | Score must be shown through behavior/dialogue choices, not number-dumping to reader. Numbers live in records. |
| RELS-006 | Romance requires consent + story buildup; score supports but does not replace character agency. No harem. |
| RELS-007 | Major relationship changes logged in chapter summary/plot card (`REL Î”`: who, from->to, reason, chapter). |
| RELS-008 | Canon anchors in `bible/relationships.md` / master-canon.md must not be contradicted without changelog.

### Tracking template (process record)
Create/maintain: `process/records/relationships.md` (table, ID per row `REL-###`), and mirror major anchors in master-canon.md.

| ID | Char A | Char B | Score A->B | Score B->A | Band | Last change | Reason | Chapter | Status |
|---|---|---|---:|---:|---|---:|---|---:|---|
| REL-001 | ... | ... | 0 | 0 | Neutral | 0->0 | baseline | - | DRAFT |

**Logging rule:** when a scene meaningfully changes relationship, update table + add `REL Î”` line in chapter summary/plot card.

## 3C) "Aktif Agent" Mode (subagent optimization plan)
**Default:** OFF (normal mode). No subagent orchestration unless owner explicitly activates.
**Activation trigger (owner instruction):** phrases like "Aktif Agent", "aktifkan agent", "pakai agent/subagent". 
**Deactivation:** "Nonaktif Agent", "matikan agent", "normal mode".

### When OFF (normal)
- Work directly in main session.
- No unnecessary subagent spawning.
- Use tools directly for read/check/edit.

### When ON (Aktif Agent)
Use subagents only for parallel, non-overlapping, high-value tasks. Main agent remains orchestrator and final verifier.
Activation must be explicit in the current conversation turn (not assumed from old messages).

| ID | Use case | Agent type | What to pass | Output expected |
|---|---|---|---|---|
| AG-001 | Repo-wide audit / dead files / reference map | `explore` or `general` (read-only) | exact scope, paths, question, "report only" | file list + evidence |
| AG-002 | Parallel canon scan by domain | `general` | master-canon.md section, target files, conflict question | conflicts table |
| AG-003 | Batch chapter diagnosis (separate ranges) | `general` | chapter range, checks to run, no edits | issues per chapter |
| AG-004 | Draft prose for independent chapters/scenes (only when owner asks) | `general` | full canon context, plot card, style rules, anti-filler rules | draft text |
| AG-005 | Post-write review gate | `general` | chapter path/range, checklist | pass/fail findings |

### Rules (Aktif Agent)
| ID | Rule |
|---|---|
| AGM-001 | Never spawn subagent for trivial single-file reads/edits. |
| AGM-002 | Maximize parallelism only for independent scopes (no same-file overlap). |
| AGM-003 | Main agent must pass full context: canon locks, file paths, IDs, constraints, "no push/no .serena/no filler". |
| AGM-004 | Subagent output is advisory; main agent verifies with actual files/gates before accepting. |
| AGM-005 | No subagent may be treated as having MCP/codebase-memory access unless confirmed; provide evidence in prompt. |
| AGM-006 | For canon-sensitive edits, main agent applies final edits (or verifies line-by-line) to avoid drift. |
| AGM-007 | Always report what subagents were used and result status. |

## 4) Conflict Handling (mandatory)
When master-canon.md and machine files conflict:
1. Mark conflict (which field/file).
2. Confirm master-canon.md is correct.
3. Regenerate derived machine file from master-canon.md.
4. Run sync --check + canon_check + calendar_check (+ validate as needed).
5. Record changelog entry.
Never treat machine file as canon.

## 4A) Pending Owner Decisions (block only their implementation)
| ID | Decision | Recommended default | Status |
|---|---|---|---|
| DPN-001 | Release overwrite policy | Keep no-clobber default; allow explicit `--replace-assets` same-tag only when owner requests | PENDING (confirm at Fase 5 implementation) |
| DPN-002 | Relationship record location | `process/records/relationships.md` + anchors in master-canon.md | CONFIRMED (owner 2026-12-27) |
| DPN-003 | CH 001 treatment during rebuild | Keep CH 001 as anchor; rebuild from CH 002 onward | CONFIRMED (owner 2026-12-27: "kecuali chapter 0001" = CH 001 tetap) |

## 5) Risk Controls
| Risk | Control |
|---|---|
| Tool breaks due to moved path | Fase 3.0 dependency map first; keep DERIVED-KEEP paths stable. |
| Hidden canon drift | master-canon.md-only edit rule + sync --check. |
| Chapter regressions | No chapter edits before Fase 3 green + 4.0 approved; batch rebuild with gates. |
| Schema break in JSON | Preserve schema/keys; change values only; test tools after each file. |
| Over-archive | Never archive TOOL-CONFIG/DERIVED-KEEP until confirmed unused. |
| Accidental git noise | No push; never add `.serena/`; inspect status before commit. |

## 6) Definition of Done

### 6A) DoD Fase 3 (WAJIB TOTAL sebelum Fase 4)
- [ ] `master-canon.md` lengkap, final, dan jadi satu-satunya sumber canon.
- [ ] Semua input canon-relevant sudah diserap ke master-canon (arc baseline, style, modules, proposals index, glossary, tool rules, research index).
- [ ] Dependency map selesai (`dependency-map.md`) dan semua tool-coupled path diketahui.
- [ ] Semua file ABSORB->ARCHIVE dipindah ke `input/_archive/2026-12-27/` (setelah verifikasi aman). Jika tool-coupled, refactor path dulu lalu arsip.
- [ ] Hanya file DERIVED-KEEP / TOOL-CONFIG yang tetap aktif di `input/`.
- [ ] `input/readme.md` menjelaskan struktur final (master-canon = source, input = derived/tool-config/archive).
- [ ] Semua derived JSON/MD (world-lock, reveal-guard, canon-facts, guards, world-lock.md, active-canon-locks.md) sinkron dari master-canon dan diberi marker derived.
- [ ] `sync_master_canon.py --check` lulus (drift 0). (Generator penuh dipakai jika sudah aman; minimal check harus nyata.)
- [ ] `canon_check`, `calendar_check`, `validate 1-100`, `format_check` hijau (0 error/0 warning).
- [ ] `setting_audit`, `layout_check` hijau.
- [ ] `release_gate.py` ada dan lulus.
- [ ] `battle_check`/`canon_check`/`ci` sudah di-extend sesuai aturan canon baru (deterministik; no false-positive blocker).
- [ ] Template produksi lengkap: plot card, summary, arc tracker, relationship tracker, gate checklist.
- [ ] `process/records/relationships.md` dibuat (DPN-002 confirmed).
- [ ] Anti-filler policy + relationship scale + Aktif Agent mode terdokumentasi.
- [ ] Tidak ada konflik canon terbuka (atau semua konflik dicatat dan diputuskan owner; keputusan diterapkan).
- [ ] Tidak ada item Fase 3 yang "ditunda ke Fase 4/5".

### 6B) DoD Fase 4 (setelah 3A total)
- [ ] Draft arc/plot 20 arc (Fase 4.0) dibuat, direview, dan di-approve owner.
- [ ] Lock restructure (reveal-guard/world-lock/active-canon-locks) selesai sesuai arc draft.
- [ ] Chapter rebuild selesai untuk scope yang disetujui (CH 001 tetap kecuali owner minta) dengan 0/0 gates.

### 6C) DoD Fase 5 (setelah 4B)
- [ ] Full recheck range affected hijau.
- [ ] Release gate hijau.
- [ ] Template/checklist novel berikutnya terdokumentasi.
- [ ] Release hanya jika owner minta (DPN-001 resolved).
## 7) Execution Commitments (assistant)
- I will follow phases in order (3.0 -> 3.1 -> 3.2 -> 3.3 -> 3.4 -> 3.5 -> 3.6 -> 3.7) until Fase 3 is 100% complete, then stop for owner review before Fase 4.
- **No Fase 3 item is deferred to Fase 4/5.** All canon/rules/derived/templates/gates/archive/sync/locks must be complete before Fase 4 starts.
- Fase 4 execution requires: Fase 3 DoD 6A fully green + 4.0 arc/plot draft + lock restructure approved by owner.
- I will not skip dependency map.
- I will not archive tool-coupled files before confirming replacements/needs; I will refactor/verify first.
- I will not mass-edit/rebuild chapters before Fase 3 100% green and 4.0 approved.
- I will keep CH 001 unchanged (DPN-003 confirmed).
- I will not use filler to chase wordcount; I will add substance or cut.
- I will not spawn subagents unless owner activates "Aktif Agent" mode.
- I will report conflicts/blocks immediately with options.
- I will keep changes small, auditable, and gate-verified.
