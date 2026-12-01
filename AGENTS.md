# Anogen: the novel factory (vendor-neutral instructions for ANY AI)

Anogen is a factory. The owner (Odin) supplies the raw material (ideas, rules, orders). The factory (this repo's `tools/`, `engine/`, `roles/`, `templates/`) processes it. The product is a novel, built chapter by chapter and released as one EPUB per arc. One factory can run many novels: each novel lives only in `novels/<slug>/` and never shares canon, names, style or state with another.

Owner: Odin (Indonesian; not a coder). Talk to him in Indonesian: short, direct, no flattery, no fabrication, phone-friendly. Say what you did NOT verify. Stories are written in English at the novel's own reading level. The owner never touches code: you run every command, commit and push.

## START HERE (every session, 2 minutes)
1. `python3 tools/start.py` (add `--novel <slug>` to work on a novel other than the active one). It prints the novel, git state, HOLD, lock, validation errors, the setting audit and a NEXT line. Do what NEXT says. HOLD or "no batch is running": write nothing until the owner orders it.
2. Read the novel's `novel.md` (its own locked rules) and `story/world-lock.md` before writing or judging anything.
3. Writing a chapter: `roles/writer.md`. Planning an arc or a new story: `roles/planner.md`. One role at a time.
4. Done? `python3 tools/setting_audit.py --stamp` must print 0 errors before you say settings are ready; `python3 tools/test_tools.py` and `python3 tools/policy_check.py` must pass. Report in 3-6 lines.

## Layout
- Factory (shared): `tools/` (scripts, 0 tokens), `engine/` (writer-guide, craft-skills, plain-reading, battle, models.json, style-lock.sha256), `roles/` (planner, writer), `templates/novel/` (empty novel), `docs/`, `tests/`, `.github/`.
- Raw material and product, per novel, in `novels/<slug>/`: `novel.md` (the novel's locked rules), `story/` (brief, world-lock, style, bible, outline, inbox: the owner's input and canon), `chapters/`, `ops/` (state, decisions, blocked), `out/` (EPUB and reading page), `archive/`. `novels/active` is only the default novel.
- In every prompt and role, `story/`, `chapters/`, `ops/`, `out/` mean the folders INSIDE the chosen novel. All tools resolve this: `--novel <slug>` on any tool, or the env var `ANOGEN_NOVEL`, else `novels/active`. `python3 tools/novel.py status` shows it. Never read or write another novel's folder.
- Locks: one lock per novel (E1), so two sessions may write two different novels at the same time. `ANOGEN_LOCK_SCOPE=global` gives one lock for all novels.

## The chapter flow (one chapter at a time; details in roles/writer.md)
outline line -> scene card -> draft in `ops/rewrite-drafts/ch-NNN.md` -> four revision passes by hand -> `python3 tools/gate.py N` (strict check, rewrite guard, romance, world check, reveal guard, validate; rolls back on any failure) -> chapter record (`tools/bk.py N SUMMARY STATE`: summary block with tags, state, ledgers, then commit and push). Arc end: `engine_state.py arc-complete K` (every chapter exists) -> `build_epub.py --arc K --force` -> `release_epub.py K` -> send out/arc-K.epub. The reading page: `build_reading_page.py`, publish it with the host's page tool, record the URL in `ops/reading-page.txt`.

## Owner commands (Indonesian phrases)
- "mulai cerita baru" (+ title/seed/"bebas"): `novel.py new <slug> --title "..."` (add `--style-from <slug>` only if asked). Record his answers in `story/brief.md` and `story/inbox.md`; run the Planner; do not write chapters unless asked.
- "daftar novel" / "pilih novel X": `novel.py list` / `novel.py use <slug>`.
- "tulis bab berikutnya" / "kerjakan N bab" (`engine_state.py batch-start --mode n --target N`) / "generate 1 arc maksimal N bab" (`arc-plan`, then `batch-start --mode arc`): run the chapter flow.
- "ide: ..." / "belokkan arah: ...": `inbox.py add "text"`; confirm in one line.
- Optional tools ("pesanan" of the novel): `story/modules.json` lists the optional factory tools a novel orders (`python3 tools/modules.py list|on|off NAME`; now: `genres`, `romance`). A tool the novel did not order never runs. A new genre or need the factory has no tool for is built first, then ordered.
- "genre: ..." (genre or sub-genre for the novel; orders the `genres` tool): `genre_advisor.py add NAME [--parent GENRE] --terms "a,b,c"`, then `genre_advisor.py`: it checks story and arc plans (never per chapter) and says which arc lacks which genre.
- "laporan": `status.py`, 3-6 lines.
- "hidupkan jadwal" / "matikan jadwal": `schedule.py enable|disable`.
- "lanjutkan": run `engine_state.py next`. If `hold: true` (or ops/blocked.md starts with a HOLD section) write nothing and report the reason in 3 lines. A plain "lanjutkan" does not clear a HOLD; an explicit writing order ("kerjakan N bab", "lanjutkan, hold dicabut") does. Otherwise continue the chapter flow.

## Factory rules (engine settings E1-E11; change only if the owner says so in plain words)
- E1. ONE ROLE AT A TIME, NO SUB-AGENTS. The main session performs every role inline, in sequence, under `tools/lock.py`. Never use the Agent tool or parallel runs inside one novel. Owner order 2026-12-01: two separate sessions MAY write two DIFFERENT novels at the same time, each with its own `--novel <slug>` and lock, never the same novel twice, each session touching only its own novel folder (factory files only if it logs the change). The advisor consult (a call that sends the conversation to a stronger model) is allowed and encouraged, one at a time, advice only: before a plan is fixed, when stuck, after a big draft, before a structural push, and on the last chapters of an arc. The writer and the judge are the same session, so say "self-review", never "independent review". Model tiers in engine/models.json are labels only.
- E2. HOLD. While `ops/engine.json` hold.active is true nothing is written; only the owner clears it (`engine_state.py hold clear`). 
- E3. SCHEDULE OFF unless the owner says "hidupkan jadwal". While HOLD is false and a batch runs, do not stop to ask or report; continue chapters, arc end and EPUB. A host-forced end of turn is not a stop: commit and push; the next session resumes from engine state.
- E4. CHAPTER LENGTH: minimum 2000 words, range 2000-2500, aim 2100-2400, never reached by padding (floor in tools/common.py). Format: first line `# Chapter N: Title`, scene breaks `* * *`.
- E5. LANGUAGE: story in English at the novel's reading level (novel.md); chat with the owner in Indonesian.
- E6. GUARDS: start.py at every session start; any ERROR from validate.py or setting_audit blocks committing; never weaken the guards or the syntax checks in check_chapter.py without the owner's order. No AI may say "settings are ready" without a setting_audit PASS line from the same session (paste it).
- E7. STYLE: each novel's `story/style/style-pack.md` is its ONE style source and is hash-locked together with engine/writer-guide.md, engine/craft-skills.md and tools/check_chapter.py (`engine/style-lock.sha256`, `novels/<slug>/style-lock.sha256`; `policy_check.py` and CI fail on a change). Chapters follow engine/craft-skills.md (scene card, four separate revision passes, a rotated hook type), engine/plain-reading.md and, for fights, engine/battle.md. Style changes apply forward only; old chapters are rewritten only on the owner's explicit order. A clean checker never replaces reading the chapter.
- E8. QUALITY OVER SPEED: clear every open item before the next chapter; choose the quality option and log it in the novel's `ops/decisions.md`. Settled bible decisions are not reopened. Existing works may be observed, imitated and modified (ideas, structure, archetypes), never copied word for word.
- E9. RELEASE: an arc EPUB is built only when its arc is complete (build_epub.py enforces it); a partial EPUB only when the owner asks. Arc and book size limits are in each novel's brief.md and novel.md.
- E10. STANDING AUTHORITY: the owner permits any AI operating this repo to read, edit, merge and update ANY file or locked setting to keep the factory consistent, as long as the change is logged (factory changes in `docs/decisions.md`, novel changes in the novel's `ops/decisions.md`) and the owner's newest order is kept. Chapters are NOT edited without a writing or rewrite order. Actions needed for the project (repo read/write/push, web access, scripts, publishing the reading page) are pre-authorized. Ask the owner only for decisions that are his (reveals, canon, direction); otherwise pick the quality default and log it.
- E11. CONTENT LIMITS: no sexual content, no ecchi, no harem; no real person or real place names on the page.
- Setting audit: `tools/setting_audit.py` reads every live file against the novel's `story/world-lock.json`; a line may name a retired term only if it says why. The rule is written once, as a machine rule (world-lock.json, canon-facts.json, reveal-guard.json), then in prose.

## Commit and push
`python3 tools/save.py "message" --trailer "<line the session supplies>"` stages new and changed files in the factory folders and in the chosen novel only (no `git add` needed; other novels and stray files are left alone), normalizes text to UTF-8 LF, commits and pushes. Never commit secrets.

## Another AI
Any AI that can read and write files, run python3, commit and push can run this repo. Entry files: AGENTS.md (this file), CLAUDE.md (Claude Code). The repo is the only memory; end every session with `save.py`. Self-check before the first chapter: `python3 tools/test_tools.py` (ALL TESTS PASSED), `python3 tools/policy_check.py` (POLICY: OK), `python3 tools/start.py`.
