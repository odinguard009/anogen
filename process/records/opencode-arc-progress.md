# OpenCode Arc Progress Checkpoint

## STATUS: IN_PROGRESS

## Scope
- Novel: `the-thirteenth-knight-holds-every-sword`
- Branch: `prod/arc-1`
- Worktree: `D:\Dino Personal File\Anogen\.claude\worktrees\sync-github-local-repo-20dcab`
- Canon source: `novels/the-thirteenth-knight-holds-every-sword/process/records/master-canon.md`
- Beatsheet: `novels/the-thirteenth-knight-holds-every-sword/process/records/fase-4-3-story-beatsheet-arc-0-4.md`

## Rules
- Main = sole writer/editor/final authority. QA optional read-only. Max 2 agents total. No parallel chapter writing.
- Per chapter: `format_check` + `ai_tells` + `validate` = 0 errors before commit. Batch `canon_check`+`calendar_check` 0/0 every <=5 chapters and before release.
- CH-001 seed baseline; CH-002+ full rebuild. 2500-3200 words, no filler. No `.serena/` commit.
- Releases: cumulative EPUB+DOCX from CH1 every 10 chapters, tag `By Opencode` (naming `By-Opencode-001-0XX`). Verify assets. Re-release only latest/largest if fix needed.
- Report to user only every 10 chapters/release milestone (to save context).

## Last verified
- Last commit pushed: `c70a4ffb` (`arc1: fix ch28-29 hook bridges`)
- Chapters committed/gated (0 errors): CH-001..CH-030 (30/60)
- Batch gates 026-030: `canon_check` 0 error(s), 0 other; `calendar_check` 0 error(s), 0 warning(s)
- GitHub releases verified (cumulative, EPUB+DOCX, tag By Opencode):
  - `By-Opencode-001-010` https://github.com/odinguard009/anogen/releases/tag/By-Opencode-001-010
  - `By-Opencode-001-020` https://github.com/odinguard009/anogen/releases/tag/By-Opencode-001-020
  - `By-Opencode-001-030` https://github.com/odinguard009/anogen/releases/tag/By-Opencode-001-030 (assets: chapters-1-30.epub, chapters-1-30.docx)

## WIP (not committed / not gated)
- None.

## Missing
- Chapters missing/not done: CH-031..CH-060 (30 chapters)
- Releases missing: `001-040`, `001-050`, `001-060` (cumulative from CH1, EPUB+DOCX, tag `By Opencode`)

## Next exact step (resume here)
1. Draft/gate CH-031 (beat 031: Lysette pulls Eden into night archive work; ledger name routes; Veil access hint; near-miss almost caught by staff). 2500-3200, `format_check 31 31` + `ai_tells 31` + `validate 31 31` = 0 errors, commit+push.
2. Draft/gate sequentially CH-032..CH-035 per beatsheet (032 market escort junior cadets, 033 social nobility etiquette/Isolde rumor, 034 Umra dispatch fragment "asset intact", 035 Rowan reckless training injury/Clara heals). Full per-chapter gates; commit+push each.
3. Run batch `canon_check --range 31-35 --novel the-thirteenth-knight-holds-every-sword` and `calendar_check --range 31-35 --novel the-thirteenth-knight-holds-every-sword` = 0/0.
4. Draft/gate CH-036..CH-040 per beatsheet (036 vice commander Neris Volt notice, 037 POV Neris battlefield aftermath/Umra, 038 library micro-clue Veil logistics, 039 rain ambush bridge, 040 curfew fallout/dorm raid scare). Full gates + commit+push each.
5. Run batch canon/calendar 0/0 for 036-040 (and confirm 031-035 clean).
6. Build cumulative 001-040: `python tools/export.py --upto 40 --formats epub,docx --novel the-thirteenth-knight-holds-every-sword`.
7. Publish GitHub release `By-Opencode-001-040` (EPUB+DOCX, cumulative from CH1, tag By Opencode), verify assets. Re-release only latest/largest if needed.
8. Repeat for 041-050 -> `001-050`, 051-060 -> `001-060`. When CH-060 + 001-060 verified, set `STATUS: DONE`.

## Update protocol
- Update this file after every chapter commit and every release publish (last commit, last gated chapter, gate results, next beat/chapter, release links).
- If interrupted mid-chapter, record WIP path + wordcount + which gates passed.
