# OpenCode Arc Progress (Resume Checkpoint)

> Tujuan: resume lossless antar turn. Update file ini setiap chapter selesai gate+commit dan setiap rilis.

## Status
- STATUS: IN_PROGRESS
- Branch: `prod/arc-1`
- Worktree: `D:\Dino Personal File\Anogen\.claude\worktrees\sync-github-local-repo-20dcab`
- Novel: `the-thirteenth-knight-holds-every-sword`
- Source of truth canon: `process/records/master-canon.md`
- Beatsheet: `process/records/fase-4-3-story-beatsheet-arc-0-4.md`
- Gate checklist: `process/records/opencode-chapter-gate-checklist.md`

## Last verified
- Last commit pushed: `d5ab5f40` (`arc1: fix ch27 lysette grief`)
- Chapters committed/gated (0 errors): CH-001..CH-027 (27/60)
- Beat fixes applied: CH-026 rewritten to beat 026 (combat ethics class); CH-027 rewritten to beat 027 (Lysette dorm grief / Corentin nightmare / RSG-007)
- Last full batch canon/calendar (verified earlier): `CANON CHECK: 0 error(s), 0 other` | `CALENDAR CHECK: 0 error(s), 0 warning(s)` (must re-run for 026-030 batch before 001-030 release)
- GitHub releases verified (cumulative, EPUB+DOCX, tag By Opencode): 
  - `By-Opencode-001-010` https://github.com/odinguard009/anogen/releases/tag/By-Opencode-001-010
  - `By-Opencode-001-020` https://github.com/odinguard009/anogen/releases/tag/By-Opencode-001-020

## WIP (not committed / not gated)
- `output/chapters/chapter-028.md` — beat 028 scaffolded (POV-Eden hidden, Hallowcrest rooftop, hears rumor of Lysette grief, almost reacts, holds back, remembers PR110 first Veil kill in brief internal flash, resolve hardens, silent guilt / BRV-009 setup). Current: ~757 words. NOT format/ai_tells/validate gated. DO NOT COMMIT.

## Missing
- Chapters missing/not done: CH-028..CH-060 (33 chapters)
- Releases missing: `001-030`, `001-040`, `001-050`, `001-060` (cumulative from CH1, EPUB+DOCX, tag `By Opencode`)

## Next exact step (resume here)
1. Expand `chapter-028.md` to 2500-3200 words per beat 028 + master canon, pass `format_check 28 28`, `ai_tells 28`, `validate 28 28` (0 errors), then commit+push.
2. Draft/gate sequentially CH-029 (beat 029: small dungeon simulation exam, Squad passes, Eden rank still 88) and CH-030 (beat 030: canteen breathing beat, Felix cynicism, shared food). Full per-chapter gates.
3. Run batch gates for 026-030 (and confirm 021-025 already clean): `canon_check --range ...` and `calendar_check --range ...` must be 0/0; fix any issue.
4. Build cumulative 001-030: `python tools/export.py --upto 30 --formats epub,docx --novel the-thirteenth-knight-holds-every-sword` (verify files start CH1).
5. Publish GitHub release cumulative 001-030 (EPUB+DOCX) tag/name `By Opencode` (same naming convention as existing: `By-Opencode-001-030`), verify assets. If fix requires re-release, re-release ONLY latest/largest (001-030).
6. Repeat for 031-040->001-040, 041-050->001-050, 051-060->001-060.

## Rules (must follow)
- 2 agents max (Main writer/editor/final authority + optional QA read-only). No parallel chapter writing.
- CH-001 seed baseline; CH-002+ full rebuild. 2500-3200 words/chapter. No filler.
- Per-chapter gate before next: format_check + ai_tells + validate 0 errors. Batch canon_check+calendar_check 0/0 every <=5 / before release.
- Master canon = source of truth. Beatsheet alignment required. Squad 9 = Eden, Rowan, Clara, Piers, Mira, Tomas, Felix, Lysette (squad leader/same-year).
- Eden/Umra/Vigil/Noctyrr/Veil rules; BRV/LCT/RSG as per canon; no forbidden terms/names; no `.serena/` commit.
- After finishing task: ask (1) apa ada yang kurang? (2) apa hasil sudah maksimal? Fix until both sudah.

## Update protocol
- Update this file after every chapter commit and every release publish.
- Record: last commit, last gated chapter, gate results, next exact beat/chapter, blocker (if any).
