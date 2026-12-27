# Fase 3 Conflicts and Issues Log
Kind: RECORD | Owns: conflicts/issues found during Fase 3 execution | Not here: canon decisions -> master-canon.md
Status: ACTIVE (auto-logged during execution; owner decision needed where marked)
Last updated: 2026-12-27

## How to read
- `BLOCKS`: must be resolved before a dependent phase.
- `WARN`: safe for now, but needs decision/follow-up.
- `DONE-WORKAROUND`: fixed with safe workaround; owner may confirm.

## Issues

| ID | Severity | Phase | Issue | Evidence/impact | Proposed resolution | Owner decision |
|---|---|---|---|---|---|---|
| ISS-001 | WARN | 3.2/3.5 | `sync_master_canon.py` is a scaffold (metadata + key-marker check), not full generator from master-canon. | `python tools/sync_master_canon.py --check` = OK; but cannot auto-generate all derived JSON fields. | A dulu: keep scaffold+checks now. B nanti: full generator + stricter checks after pilot. | A dulu lalu B (confirmed 2026-12-27) |
| ISS-002 | BLOCKS (3.3) | 3.3 | Archive not executed. Many ABSORB->ARCHIVE files remain active to avoid breaking tool-coupled paths. | `dependency-map.md` lists DM-001..068 classifications. | Refactor tool paths gradually, then archive in small safe batches until complete (before Fase 4). | A (confirmed 2026-12-27) |
| ISS-003 | WARN | 3.2 | `world-lock.json` cast is a plain name list (legacy schema). Detailed Lysette weapon entry not stored there. | setting_audit/canon_check pass; stale-name scanner would miss detail drift in this field. | Update to richer schema + adjust tools/checks. | B (confirmed 2026-12-27) |
| ISS-004 | DONE-WORKAROUND | 3.2 | "Eclipse Sovereign" and "Vacuss Door/Vaccus Door" exist as old keys in `world-lock.json` retired_names mapping. | Intentional for detection; not active canon values. | Keep as retired mapping; no action unless policy changes. | None |
| ISS-005 | CONFIRMED | 3.2 | master-canon wording adjusted to avoid retired-token collision: "Heart Lock Sovereign Seal" -> "Heart Lock Sovereign Signet", "butler/retainer" -> "butler/aide". | Needed because `world-lock.json` retired_names includes broad `Seal` and setting_audit flagged it. Meaning preserved. | Keep wording (owner chose A). | A (confirmed 2026-12-27) |
| ISS-006 | WARN | 3.2 | Bible files still contain stale/legacy terms outside the specific fixes (e.g. old weapon names/door names/retired terms) and were not fully rewritten. | Fixed only blocking cases found by gates: equipment Tollis->Tesk, creatures/glossary Eclipse Sovereign, rebuild_canon Vacuss Door. Other stale terms may remain in source bibles. | Sync/update now until aligned with master-canon (safe batches). | A (confirmed 2026-12-27) |
| ISS-007 | BLOCKS (Fase 5) | 3.6/5 | Release overwrite policy conflict (DPN-001). | `release_upto.py` refuses overwrite existing tag; owner asked clobber/replace old assets. | Owner asked to archive/delete current chapters and releases now, then release new later. Need safe scope split: local archive first; remote GitHub release/tag deletion only after explicit confirmation. | 6 (confirmed intent 2026-12-27; scope needs explicit confirm) |
| ISS-008 | DONE-WORKAROUND | 3.0 | Repo naming rule required lowercase filenames; renamed MASTER_* to lowercase (`master-canon.md`, `master-plan.md`, `dependency-map.md`) and updated layout.json/refs. | setting_audit/layout_check now pass. | Keep lowercase filenames; keep uppercase concept names in text headings. | None |
| ISS-009 | DONE-PARTIAL | 3.6 | `release_gate.py` created; `ci.py` extended (sync_master_canon); `battle_check.py` extended (PWR1 WARN-only). `canon_check.py` relies on retired_names + existing checks, but not all planned prose rules added as blockers. | `release_gate 1-1 --skip-build` GREEN. | Decide calibration/blocking scope for remaining rules (ISS-015). | None (follow-up) |
| ISS-010 | WARN | 3.4 | `world-lock.md` still contains old narrative lock content (v4-era) and may drift from master-canon details. | Marked with DERIVED/REFERENCE NOTE at top; not fully regenerated. | Sync/update now until aligned with master-canon. | A (confirmed 2026-12-27) |
| ISS-011 | WARN | 3.7 | Fase 3.7 templates created (plot card/summary/arc tracker/relationships/gate checklist) but no real chapter has used them yet. | Templates exist in process/records. | Validate usability during Fase 4.0/4.1 pilot (CH 002-020). | Pending |
| ISS-012 | INFO | 3.1 | Arc baseline table (ARCB-001..021) is source-structure absorbed; many old arc files have thin metadata. | Master-canon section 5.4 shows missing period/target/location for most arcs. | This is expected; final 20-arc replan is Fase 4.0 draft (owner-approved). | None |

| ISS-013 | DONE-WORKAROUND | 3.2/3.6 | `Tollis` stale name still existed in multiple bible/outline/style/process/chapter/archive files. | After adding retired mapping in world-lock, gates flagged remaining occurrences. Replaced `Tollis -> Tesk` in affected files (including ch 42/43 and archive copies). | Keep Tesk as canon (locked). | None |
| ISS-014 | WARN | 3.3 | Full archive move not safe now (tools/context_pack and checks read bible/outline/style paths). | Created `input/_archive/2026-12-27/readme.md` and `input/readme.md` pointer; did not mass-move tool-coupled files. | Refactor tools to read master-canon/derived paths first, then archive in controlled batches (before Fase 4). | A (confirmed 2026-12-27) |
| ISS-015 | INFO | 3.6 | `release_gate.py` added (orchestrator). `ci.py` includes sync_master_canon check. `battle_check.py` has WARN-only PWR1 power-clarity heuristic. | Small-range release gate passes. `battle_check` PWR1 is advisory (WARN). | A dulu: keep WARN. B nanti: calibrate PWR1 to ERROR after pilot. | A dulu lalu B (confirmed 2026-12-27) |
| ISS-016 | RESOLVED | validate | `validate.py 1-100` previously showed `ch 42/43 not committed (M)` after Tesk fix. | Fixed by local commit `c05aaaf4` (no push). Current validate 1-100 = 0 errors/0 warnings. | None. | None |

## Owner Decisions Needed (ringkas)
1. **DPN-001 / ISS-007 (BLOCKS Fase 5):** Pilih kebijakan release overwrite. Rekomendasi aman: default no-clobber; boleh `--replace-assets` hanya untuk tag kumulatif yang sama saat owner minta; jangan hapus tag/release lain; log URL/assets.
2. **ISS-005 (confirm wording):** Konfirmasi wording workaround di master-canon: `Heart Lock Sovereign Seal` -> `Heart Lock Sovereign Signet`, `butler/retainer` -> `butler/aide` (makna dipertahankan agar tidak kena retired-name detector). Pilih: setujui wording baru, atau minta revert + perbaiki detector agar context-aware.
3. **ISS-002 / ISS-014 (BLOCKS 3.3 penuh):** Arsip massal ABSORB->ARCHIVE belum aman karena tool-coupling. Pilih: (A) lanjut refactor tool path bertahap lalu arsip batch kecil, atau (B) tunda arsip sampai setelah Fase 4/5.
4. **ISS-001 / ISS-015 (3.6 lanjut):** `sync_master_canon.py` masih scaffold (metadata/key-marker), belum full generator field. PWR1 battle_check masih WARN-only. Pilih: (A) cukupkan scaffold+WARN sekarang, (B) lanjut implement full sync generator + kalibrasi PWR1 jadi ERROR setelah pilot.
5. **ISS-003 (opsional):** `world-lock.json` cast masih list nama sederhana (schema lama). Pilih: pertahankan schema lama, atau extend schema + update tool.
6. **ISS-006 / ISS-010 (opsional, non-blocking):** sisa drift di bible/world-lock.md lama. Pilih: sync penuh sekarang, atau arsip/biarkan setelah refactor.

## Evidence (gates after fixes)
- `python tools/layout_check.py` -> 0 error(s), 0 warning(s)
- `python tools/canon_check.py` -> 0 error(s), 0 other
- `python tools/calendar_check.py` -> 0 error(s), 0 warning(s) (old-chapter debt)
- `python tools/setting_audit.py` -> 0 error(s) in 182 live files
- `python tools/sync_master_canon.py --check` -> SYNC_master-canon.md: OK
- `python tools/validate.py 1-100` -> rerun after fixes (see terminal evidence in session; rerun in background requested)

## Files changed/created in Fase 3 execution
- Created: `process/records/dependency-map.md`
- Created: `process/records/relationships.md`
- Created: `process/records/template-plot-card.md`
- Created: `process/records/template-summary.md`
- Created: `process/records/template-arc-tracker.md`
- Created: `process/records/template-gate-checklist.md`
- Created: `process/records/fase-3-conflicts-and-issues.md`
- Created: `tools/sync_master_canon.py` (scaffold)
- Updated: `process/records/master-canon.md` (section 8 absorbed index + arc baseline + small collision-safe wording)
- Updated: `process/records/master-plan.md` (v2.3, confirmed decisions/phase reorder)
- Updated: `process/records/active-canon-locks.md` (derived pointer, synced to master-canon)
- Updated: `input/rules/world-lock.json`, `input/rules/reveal-guard.json`, `input/rules/canon-facts.json` (derived markers + key sync)
- Updated: `input/rules/world-lock.md` (derived note)
- Updated: `input/bible/equipment.md`, `input/bible/creatures.md`, `input/bible/glossary.md` (minimal stale-name fixes for gate consistency)
- Updated: `process/checks/rebuild_canon.py` (Vacuss Door -> Noctyrr Gate)
- Updated: `engine/layout.json` and `tools/layout_check.py` (path/pattern alignment for lowercase + new records)
