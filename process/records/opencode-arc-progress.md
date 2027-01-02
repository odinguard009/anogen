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
- Last commit pushed: `d5ab5f40` (`arc1: fix ch27 lysette grief`) + pending commit for CH-028
- Chapters committed/gated (0 errors): CH-001..CH-028 (28/60) after this commit
- Beat fixes applied: CH-026 rewritten to beat 026 (combat ethics class); CH-027 rewritten to beat 027 (Lysette dorm grief / Corentin nightmare / RSG-007)
- Last full batch canon/calendar (verified earlier): `CANON CHECK: 0 error(s), 0 other` | `CALENDAR CHECK: 0 error(s), 0 warning(s)` (must re-run for 026-030 batch before 001-030 release)
- GitHub releases verified (cumulative, EPUB+DOCX, tag By Opencode): 
  - `By-Opencode-001-010` https://github.com/odinguard009/anogen/releases/tag/By-Opencode-001-010
  - `By-Opencode-001-020` https://github.com/odinguard009/anogen/releases/tag/By-Opencode-001-020

## WIP (not committed / not gated)
- None.

## Missing
- Chapters missing/not done: CH-029..CH-060 (32 chapters)
- Releases missing: `001-030`, `001-040`, `001-050`, `001-060` (cumulative from CH1, EPUB+DOCX, tag `By Opencode`)

## Next exact step (resume here)
1. Draft/gate CH-029 (beat 029: small dungeon simulation exam, Squad passes, Mira shields, Rowan pulls, Clara heals, Eden cuts safe route (no named move), Squad passes, paper rank still "88" for Eden, competence vs score gap; 2500-3200, format/ai_tells/validate 0 errors), commit+push.
2. Draft/gate CH-030 (beat 030: canteen breathing beat after exam, Felix cynicism, shared food, bond rises; 2500-3200). Full per-chapter gates.
3. Run batch gates for 026-030: `canon_check --range 26-30 --novel the-thirteenth-knight-holds-every-sword` and `calendar_check --range 26-30 --novel the-thirteenth-knight-holds-every-sword` must be 0/0; fix any issue.
4. Build cumulative 001-030: `python tools/export.py --upto 30 --formats epub,docx --novel the-thirteenth-knight-holds-every-sword` (verify files start CH1).
5. Publish GitHub release cumulative 001-030 (EPUB+DOCX) tag/name `By-Opencode-001-030`, verify assets. If fix requires re-release, re-release ONLY latest/largest (001-030).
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
