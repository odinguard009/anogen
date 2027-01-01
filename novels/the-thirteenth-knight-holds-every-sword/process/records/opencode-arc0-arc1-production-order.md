# OpenCode Arc 0-1 Production Order (PERMANENT)
Kind: RECORD | Owns: Permanent execution order for Arc 0-1 (and reusable chapter-production sequence) when user commands production | Not here: canon truth, chapter prose

Apply this whenever user commands production (including Arc 0/Arc 1 or large batches).

## 0) Preflight (before CH 001 / before batch)
1. Read active sources: `master-canon.md` (source of truth), relevant beatsheet, `fase-4-brv-cadence-ability-qa-tracker.md`, `battle-format-move-card-template.md`, `opencode-production-workflow.md`, `opencode-chapter-gate-checklist.md`.
2. Lock scope from beatsheet: Arc 0 = CH 001-010, Arc 1 = CH 011-060 (total 60). No out-of-scope chapter edits.
3. Run gates (evidence): `python tools/sync_master_canon.py --check`, `python tools/canon_check.py`, `python tools/calendar_check.py` (target 0/0).
4. Rules: CH-001 seed/minor edit only; CH-002+ full rebuild. Max 2 agents (Main writes, optional QA read-only). No parallel chapter writing. Quality first, not speed.

## 1) Per-chapter cycle (mandatory, one chapter at a time, in order)
For each CH N:
1. Prep: read CH N beat + CH N-1 ending + relevant canon/rules (RUL-017/018/019/020/021, BRV/A2, cadence, Eden secret rules, ability clarity, world-lock/forbidden terms). Verify names/terms against canon/glossary/world-lock.
2. Draft CH N (2500-3200 words, real substance, no filler, consistent voice/POV/canon).
3. Gates (capture evidence):
   - `python tools/format_check.py N N --novel the-thirteenth-knight-holds-every-sword`
   - `python tools/ai_tells.py N --novel the-thirteenth-knight-holds-every-sword`
   - `python tools/validate.py N N --novel the-thirteenth-knight-holds-every-sword`
4. Fix loop: fix root cause, rerun until 0 error/0 warning content. "not committed" resolved at planned commit/release point.
5. Workflow artifacts: update required chapter card/status/ledger/register records. Any new file gets contract line and `engine/layout.json` entry.
6. Two-question rule: (1) apa ada yang kurang? (2) apa hasil sudah maksimal? If belum, fix.
7. Record evidence (wordcount + gate results + fixes + PASS). Only then start CH N+1.

## 2) Batch gates (every <=5 chapters and before release)
- Run `python tools/canon_check.py` and `python tools/calendar_check.py` (0/0).
- Check hook continuity, BRV, cadence, secret rules, forbidden terms.

## 3) GitHub release every 10 chapters (cumulative from CH 1)
Releases: 001-010, 001-020, 001-030, 001-040, 001-050, 001-060. For each:
1. Confirm range gates green.
2. Build EPUB + DOCX cumulative from CH 1 to CH N (use repo Anogen build tool/command; verify output).
3. Verify assets: correct names/range, open/downloadable.
4. Publish GitHub release with EPUB+DOCX, tag `By Opencode`.
5. Do not commit `.serena/`.

## 4) Arc 0-1 completion
1. Confirm CH 001-060 all PASS per-chapter gates.
2. Run final range/global checks with evidence: format_check, ai_tells, validate, canon_check, calendar_check.
3. Confirm 6 GitHub releases exist (001-010..001-060), each with EPUB+DOCX and tag By Opencode.
4. Report final evidence only.

## Permanent directive
- Large batch assignment (even 50+ chapters) does NOT change process: one chapter at a time, in order, full gates each.
- Do not optimize for speed/progress. Optimize for novel quality and Anogen rule compliance.
