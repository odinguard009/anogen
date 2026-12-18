# Factory decisions (changes to the engine that serve every novel)
A change to tools/, engine/, roles/, templates/ or AGENTS.md is logged here; a change to one novel is logged in that novel's `ops/decisions.md`. One line: date, what, why.

- 2026-12-01 Factory refactor (owner order: do all review suggestions and separate the engine from the novels so several titles can be worked on). Rules renumbered E1-E11 (factory) and N1-N11 (per novel, in `novels/<slug>/novel.md`). Two roles (planner, writer). The 10-chapter critic gate, the batch prompts and eight tools were removed; `gate.py` (one check per chapter) and `bk.py` (one record per chapter, validate before commit) replace them. Any tool takes `--novel <slug>`; `ANOGEN_LOCK_SCOPE=novel` gives one lock per novel. `setting_audit.py` fails if a factory file names any novel's cast or enemy. The full old-to-new setting map and the file list are in `novels/the-thirteenth-knight-holds-every-sword/ops/decisions.md` (entries dated 2026-12-01).

## 2026-12-01 engine/novel separation, round 2
- Novel-only checks (calendar) moved out of tools/ into `novels/<slug>/checks/`; the engine loads them through `tools/novel_checks.py` (plugin entry `run()`); a novel without `checks/` adds nothing. canon_check.py calls it.
- context_pack.py reads its situational words and style cuts from `story/context.json` of the novel (empty defaults in the template).
- Removed the stale "arc 1 to be written" series check and the "Seal" special case in world_check.py.

## 2026-12-01 genre advisor
- New tools/genre_advisor.py: the owner's genres and sub-genres live in the novel's story/genres.json (entries with terms, scope, min_hits); checked at story level, arc-plan level and (only for fully written arcs) chapter level; advice only, never blocks. Wired into start.py (one line), engine_state arc-complete and roles/planner.md. The older tools/genre_check.py (per-window chapter guard, validate.py) is unchanged.

## 2026-12-01 two novels at once (owner order)
- E1 relaxed: two sessions may write two DIFFERENT novels simultaneously; default lock is now per novel (ANOGEN_LOCK_SCOPE=global restores one global lock). Same novel twice stays forbidden; no sub-agents. Sub-genres: place exists (story/genres.json, genre_advisor.py add), none defined yet.

## 2026-12-01 optional tools are ordered by the novel
- story/modules.json (per novel) lists optional tools; common.module_on() gates genre_check, genre_advisor, romance_check, their context-pack sections and rewrite-card lines. Template novel orders nothing. tools/modules.py list|on|off. The genre tools cover the 8 genres of the first novel only; a novel with a new genre gets a new tool built first.

## 2026-12-01 plan: standard files per group
- docs/plan-standard-files.md: DRAFT plan (nothing moved) for fixed files and fixed section headings in INPUT, PROCESS, OUTPUT; awaits owner decisions A-E.
- 2026-12-01 plan v2 (generic slots by content kind, advisor-reviewed twice); novel ops/migration-map.md lists every current file's destination (script-checked, 108/108). Still a draft; decisions A-F open.

## 2026-12-01 lowercase names (owner order)
- Every file and folder name is lowercase (readme.md, novel.md, index.md, engine/writer-guide.md, engine/craft-skills.md, docs/story_memory_engine.md, novels/active). Exceptions: AGENTS.md and CLAUDE.md, because AI tools look for exactly those names. Enforced by setting_audit name_case(). Style locks re-hashed.

## 2026-12-01 language and output formats are per-novel settings (owner order)
- Owner order: Indonesian input / English output must not be permanent; output formats beyond EPUB (pdf, docx, doc, txt and other text formats) follow the owner's choice.
- brief.md Machine settings gain `story_language`, `chapter_word`, `output_formats` (set with `novel.py set`; `novel.py new` now REQUIRES `--language`, no silent default; the first novel is set explicitly to `en`/`Chapter`). Chat language is factory level: `engine/owner.json`, `novel.py chat-language`.
- Supported story languages: Latin-script only (common.LATIN_LANGS); other scripts are refused until a tool counts them.
- check_chapter.py (hash-locked, edited on the owner's order): English-only checks run only for `en`; output for English chapters is byte-identical (10 archived chapters compared before/after). engine/writer-guide.md notes that it is written for English. Style locks re-hashed.
- New tools: chapter_model.py (one markdown parser for every format; build_epub.py now renders from it), export.py (txt, md, html, rtf, docx stdlib; odt, doc, pdf via LibreOffice, pdf fallback reportlab + DejaVu), release_epub.py uploads every ordered format. A non-English novel gets fewer automatic checks.
- Plan note: the Machine settings block of brief.md (language, formats, limits) moves to the CONFIG file (modules.json) in phase F1 of docs/plan-standard-files.md.
- 2026-12-01 follow-up: German no longer trips the capitalized-names check (de skips it; em-dash issue only for en); gate+bk tested end to end on an Indonesian novel; EPUB text compared old vs new parser on 10 chapters (identical); export copies to output_dir like the EPUB; map v5 and plan v4 published.

## 2026-12-01 language-rule check and visible per-novel settings (owner order)
- New tools/lang_check.py, a gate step (not in the hash-locked check_chapter.py, so the style lock is untouched). Rule sets: `id` (common EYD rules: di/ke/dari apart from place words, -nya/-kah/-lah together, hyphen in reduplication, well-known spellings, capital after full stop, punctuation spacing, comma before a speech tag; informal words in narration are WARNING only) and `en` (lowercase i, doubled words, "could of", punctuation spacing, curated typos; a/an and US/UK mixing are WARNING). Other languages: a NOTE, never a block. Add a language by adding a function to RULES and a test.
- Calibrated on the 250 archived English chapters: 0 false ERRORs (4 real doubled words found: "night night", "morning morning", "Halvard Halvard", "stair stair"). No real Indonesian prose exists yet, so the id rules are tested on hand-written fixtures only.
- Honest limit: a curated rule list, no dictionary. It does not find general typos, wrong words or most di-/ke- prefix errors.
- Per-novel exceptions: `story/lang-exceptions.json` (template and the first novel). `novel.py settings [slug|--all]` prints every stored setting with its source file; start.py prints the language-rule status. Tests include two-novel isolation.
- Test filler no longer produces doubled words (real prose has none).

## 2026-12-01 reference-novel intake (owner order)
- New tools/ingest.py + roles/analyst.md. Up to 3 sources per request (epub, txt, md, docx, doc via LibreOffice, or http(s) link; a link to a table of contents is followed in page order, failures are listed). Extracted text is split into chunks of about 5000 words, measured (words, sentence length, dialogue share, person, candidate names), stored in `story/sources/src-N/` of the chosen novel and COMMITTED (the repo is the only memory; the repo is private; the original binary is not kept, only its hash).
- "Without missing anything" is implemented as a coverage ledger: the AI session reads every chunk and writes a note with seven fixed headings; `done` refuses empty headings and pasted passages (12 identical words); a note counts only while its stamp matches the chunk hash; `synthesize` is refused below 100% coverage. The script cannot judge note quality.
- Results are PROPOSALS in story/proposals-audit.md (style, characters, world, plot, pacing, dialogue, themes), never written into canon. Style files stay hash-locked (E7).
- story/sources/ is excluded from setting_audit (another novel's words must not break this novel's audit); no other tool reads it.
- Defaults chosen: "max 3" is per request; results arrive as proposals the owner approves; extracted text is committed.
- 2026-12-01 ingest hardening (advisor review): docx and EPUB parsed as XML (Word tabs, `../` hrefs, missing spine items reported); CRLF stored as LF; exact word equality check; numbered paragraphs in `next`; thicker note floor; generic User-Agent; drop folder story/sources/inbox/ is gitignored and skipped by the name audit; "terapkan analisis" owner command. Live check: HTTPS fetch works through the proxy (example.com, Wikisource); Project Gutenberg answered 503 (not investigated).

## 2026-12-01 standard layout done (owner order "kerjakan semua", plan docs/plan-standard-files.md phases F0-F5)
- Every novel now has the same three folders and files: input/ (novel.md, brief, inbox, proposals, modules.json, rules, style, bible, outline, research, modules), process/ (engine.json, blocked, decisions, records/, drafts/, cache/, checks/), output/ (chapters, books, reading-page, archive). Manifest engine/layout.json; standard text docs/standard.md; check tools/layout_check.py, called from setting_audit.py (so start.py, validate.py and every save run it). templates/novel and the first novel were migrated; the old template and tools/schedule.py are gone. Old names story, ops, chapters, out no longer exist anywhere (hard migration, no compatibility layer); every path comes from constants in tools/common.py.
- The first novel's 108 old files were merged into the standard files with their text kept byte for byte (heading levels demoted one step inside the merged files); settings moved from brief.md "Machine settings" to input/modules.json "settings"; canon_names.txt became the `## Names` list of glossary.md; canon-facts.json "file" entries point to the new homes; the retired-text/pinned-fact check passes (canon_check 0 errors).
- Locked files touched on the owner's order, hashes re-recorded with rehash_lock.py: engine/writer-guide.md (path words only: output/chapters/...), tools/check_chapter.py (import line and path constants only; its output on 10 sample chapters is identical to before except one note's wording: 'canon_names' became 'the glossary names'), style files got the contract header on line 2.
- Deviations from the plan, chosen by the quality-default rule (E10): (1) F6 (tools/ subfolders) not done: no benefit now, high risk; (2) input/proposals.md kept (the plan said delete) because ingest.py writes analysis proposals there; (3) LEDGER/STATE/RECORD files have a header and kind but no fixed headings (Open/Paid) yet; (4) the check for long lines copied between input files is a WARNING, not an ERROR, because merged old text may hold repeats the owner should judge; (5) the C9 `new:` tag (summaries promote new facts to the bible) and the audit of decisions.md for canon text are NOT built: still open, listed for the roadmap.
- Not verified: that every paragraph of the old power-system.md (about 11k words) sits under the best new heading (text is kept whole, placement was done by rule, not read line by line); tools are tested on the first novel's structure and on synthetic novels, not on a second real novel.
- Bugs found and fixed while testing: lang_check.py's RULES name clashed with the new path constant (gate step crashed); novel_cfg() and canon_check read the old file locations (the cast list was empty, so one stray-word check was silent); genre_advisor add on --novel could switch the active novel instead of the chosen one; modules.py on now creates the slot files; bk.py keeps the contract header when it overwrites state.md; memory_retrieve/memory_index read reveals.md instead of twists-N.md.
- 2026-12-01 follow-up (advisor review): golden5 expected paths and readme migrated; engine/writer-guide.md step 3-4 now name the draft path process/drafts/ch-NNN.md (the guide had skipped the gate; wording fix under E10, hashes re-recorded); CI also runs layout_check on the template and every novel, and setting_audit.

## 2026-12-01 merge into main (owner order "push dan merge otomatis")
- main (old line, 312 commits, chapters 1-250 written 2026-11-30 in the old layout and old tool versions) had diverged; this branch is its successor. Nothing of main was lost: its whole novel folder is stored unchanged in novels/the-thirteenth-knight-holds-every-sword/output/archive/main-2026-11-30/ (file names lowercased). The merge uses strategy "ours" (history of both kept, tree of this branch). main's factory-file edits were not carried over: the same tools exist here in newer form. Open question for the owner, not decided by me: whether the 250 old chapters are wanted again (they follow the old world, before the world-lock restart).
- Owner answer: the 250 old chapters stay archived only (output/archive/main-2026-11-30/), not used and not deleted; later they serve as a comparison against production with the newest system. No tool reads that folder (archive is skipped by setting_audit; chapter tools read only output/chapters/).

## 2026-12-01 first chapter, genre advisor, layout fixes (owner order "kerjakan")
- HOLD cleared on the owner's order; batch of 1 chapter run. Chapter 1 written by hand in the new layout (draft -> gate PASS 2103 words -> bk). Findings: gate's engine.json.bak was rejected by layout_check (now allowed and gitignored).
- genre_advisor.py: an arc plan with no chapter lines yet (block outline, arcs 6-18) is no longer judged against the genre minimums; the Planner's expansion step is where they are checked (info line instead of 62 warnings). Remaining open item: romance has 0 plan lines in arc 2 (romance-plan retrofit L2, S1-S2 for ch 60-100 is owner-ordered work), and validate warns that arcs 2-5 windows lack some pair lines. Both must be cleared by the Planner before ch 51; not needed for ch 2-50.

## 2026-12-01 owner review of chapter 1: introduction pass made permanent (owner order)
- Owner found in ch 1: (1) one lesson with two names (spell verbs / Spell Grammar); (2) Hallowcrest never explained; (3) the main character knows a girl's name when he first sees her. Chapter 1 rewritten by hand on this order (draft -> gate -> bk; 2179 words).
- Permanent fix: new gate step tools/intro_check.py (ERROR, blocks promotion): one thing one name (named term vs loose phrase), first mention of a new place or term says what it is, a new person name must be earned on the page (knew by sight, called, or spoken by someone; a role tag alone is not enough; the POV character is exempt). Escape: "intro_ok" list in input/rules/lang-exceptions.json. roles/writer.md has a new step 4b (introduction pass) so the writer checks the same four points by hand. Tested in test_tools (intro_tests).
- Honest limit: heuristics. They catch the three mistakes above and similar ones; they do not prove a chapter clear. False positives are possible (use intro_ok); misses are possible (reading remains required).
- Owner review point 5 (ch 1): the dream was too thin; rewritten by hand with the field, rust sky, smoke columns, torn banners, people lying in rows, and one green blade that matches the green roof grass (2359 words). The dream details are now a plant for the later war reveals; later chapters must keep them consistent.

## 2026-12-01 layout: one new kit file (owner order: complete the story assets)
- engine/layout.json: new FACT file input/bible/kits.md (four H2 sections) so that every main person's combat kit has one home. Template regenerated with layout_check --init; the layout check passes for the template and the novel. Test suite still passes (ALL TESTS PASSED).
- The novel's decisions are in its own process/decisions.md (not here, because factory files must not name a novel's people).

## 2026-12-01 owner orders 5-9 (factory side)
- capitalization.md (style file, not hash-locked): names are one to three words (the one-word rule withdrawn).
- engine/battle.md: new section 5, named techniques and battles of two or three chapters (not hash-locked).
- engine/layout.json: kits.md now has five H2 sections (new "Unbind and the Pillars").
- tools unchanged; checks: test_tools, setting_audit, canon_check and layout_check pass. The label guard tool is not built yet (logged in the novel's decisions).

- 2026-12-01 (second order, the-thirteenth-knight): tools/context_pack.py world-lock section cap 11000 -> 14000 chars because the novel's world-lock.md grew (section 4b, two chains). No other tool change. tools/context_pack.py is not hash-locked.

## 2026-12-01 Permanent owner order: act without asking
Owner: "selalu melakukan hal yang perlu seperti verifikasi total, cek dan lain-lain tanpa bertanya pendapat saya. Perintah ini permanen." Added to AGENTS.md E10. Questions remain only for the owner's own decisions (reveals, canon, direction).

## 2026-12-02 avoid-ai-writing installed (owner order: "Pasang ... dan terapkan di anogen")
- Vendored https://github.com/conorbronsdon/avoid-ai-writing (MIT, v3.41.0, commit b9aba8d) into `engine/avoid-ai-writing/` (skill.md, references/patterns.md, detector/, scripts/, license, notice.md; lowercase names and one example word changed so the setting audit passes, listed in engine/ai-tells.md). Rules for use: `engine/ai-tells.md`; hook: writer role step 5b.
- Applied as an ADVISORY scan for English chapters only, narration only, style pack wins. Not added to gate.py or check_chapter.py, so no locked file changed and no rehash was needed. Reason: the skill is calibrated for expository English, flags dialogue-like phrasing, and its own text says its hits are signals, not proof; making it a blocker would change the locked syntax checks (E7) and could force bad edits.
- Node is needed to run the detector; the factory stays standard-library Python. The scan is optional if Node is absent.

## 2026-12-02 avoid-ai-writing applied fully (owner order: "Terapkan secara penuh, buka semua kunci jika perlu")
- Supersedes the "advisory only" part of the entry above. New `tools/ai_tells.py` runs the vendored detector and is a blocking gate step ("AI tells", English only, needs node; without node it prints a NOTE and passes). ERROR = any high-severity finding in narration or score >= 25; quoted dialogue is exempt by the detector. Tests added in test_tools.py (ai tells: 3 checks).
- Unlocked and changed: `engine/writer-guide.md` (one paragraph in "The checker": the AI-tell check). Locks rehashed with `rehash_lock.py`. `tools/check_chapter.py` and every style pack are unchanged.
- Calibration: chapter 1 scores 0 (one WARNING "that said"); a narration sample with "tapestry", "testament to" and "not just X, it was Y" gives 3 ERRORs. Only one real chapter exists, so thresholds are untuned on fiction; if a gate rolls back a good plain sentence, fix the sentence and log the false positive here.

## 2026-12-02: style locks rehashed
- The Thirteenth Knight's style-pack.md model beat changed by owner order (Exa has wings, no shield); `rehash_lock.py` run for engine and novel locks.

## 2026-12-07 audit of chapters 1-80 and of the factory (owner order: do every suggested fix in both repos)
Audit report: novels/the-thirteenth-knight-holds-every-sword/process/records/archive/audit-2026-12-07/ (audit-report.md and three appendices).
- CI was red for every push (100 of 100 runs). Causes fixed: the live novel lacked the three standard folders (`.gitkeep` added; `.gitignore` keeps `process/cache/.gitkeep`), the template lacked `input/bible/appearance.md` (layout check failed), `tools/test_tools.py` crashed on the Windows path separator and on a missing fixture, and the writer context pack was truncated on every run.
- NEW `tools/ci.py`: runs what both GitHub workflows run (validate, reveal guard, layout, policy, setting audit, docs check, writer context pack not truncated; `--full` adds test_tools). `tools/save.py` now runs it before commit and push (full tests when tools/, engine/ or templates/ changed); red = nothing committed or pushed; `--no-ci` only with `--no-push`. The gate applies only where `.github/workflows` exists.
- NEW `tools/cast_check.py`, `tools/rhythm_check.py`, `tools/calendar_check.py`; rules in the novel's `input/rules/text-guard.json` (layout.json lists it; the template has an empty one). They run in `gate.py` at full strength on the chapter being promoted (so a rewrite of an old chapter is held to the new standard) and in `validate.py` (ERROR only from `enforce_from`, older findings = one INFO line each). They do not touch the locked files (writer-guide, craft-skills, check_chapter.py).
- `tools/common.py read()` now turns CRLF into LF: a Windows checkout (autocrlf) made every blank-line paragraph split find nothing, which produced 86 "no smile line" warnings and blinded other checks. `.gitattributes` forces LF. Validation warnings went from 254 to 73.
- `tools/context_pack.py`: caps raised (Characters 5200 -> 26000, World lock 14000 -> 32000, Style pack 7500 -> 14000, Knowledge 5200 -> 7000, Premise 2500 -> 4000). Before this the writer saw only 24% of characters.md and 52% of the world lock. Novel setting `context_pack_max_chars` 90000 -> 125000 (the full pack is about 114000 characters).
- `reveal-guard.json`: `void_heir_reading` added (first allowed ch 175; ch 36 and 49 grandfathered as WARNING).
- `engine.json`: arc 1 marked complete, arc 2 = writing, next_chapter 87. `audit.json` is no longer tracked (regenerated by every run). `.gitignore` keeps the `C:*` guard for a stray build_epub.py Windows-path folder.
- `tools/test_tools.py`: new `textguard_tests` (14 checks); path-separator fix in the setting-audit test. Result: 285 PASS, 0 FAIL.
- 2026-12-07 handoff for other AIs (owner order): `setting_audit.live_files()` skips every dot-folder (a git worktree under `.claude/` holds a second copy of the factory; in the main checkout it produced 2 ERRORs that blocked every gate; test added). NEW `tools/rewrite_queue.py` and `docs/rewrite-runbook.md`; layout.json lists `process/records/rewrite-queue.md` (PLAN). A rewrite of an existing chapter through gate.py and bk.py is now covered by two tests (new draft over a recorded chapter passes; one summary block stays).
- 2026-12-07 (owner order) chapters 1-86 of the live novel archived with `engine_state.py reset-draft --confirm` (output/archive/superseded-2026-12-07/chapters), HOLD set, `output/chapters/.gitkeep` added so the standard folder survives in git. PR 65 merged into main after both GitHub jobs passed; the first language-flow test failure on the runner (no git identity) is fixed.
- 2026-12-08 (owner order): battle minimum 900 -> 600 action words (engine/battle.md, check_chapter.py). Added style WARNINGS to check_chapter.py (stacked adjectives, time cue in scene openings, did-not beats). Engine lock rehashed with rehash_lock.py.
- 2026-12-08 (owner order, permanent: make all improved rules permanent so any AI can use them; unlock and change the files needed): new engine/writing-standard.md (25 rules, each with its check or 'by reading'); AGENTS.md step 1 and E12; roles/writer.md standard section; engine/writer-guide.md step 2; novel profile section 13 scene-setting aligned with the style pack. Engine lock rehashed.
- 2026-12-08 (plot fix, arc 1): world-lock cap in context_pack.py raised 32000 -> 40000 because section 21 (security model and breach table) was added; otherwise the writer context pack truncates world-lock.
- 2026-12-08 (plot fix, review by advisor): the first plot pass of a novel's arc 1 was checked against its knowledge windows, security model and plant table; fixes are in that novel's process/decisions.md. Factory change: check_chapter.py audience regex accepts the novel's [Vacuss Door]-style labels (engine lock rehashed).
- 2026-12-08: context_pack_max_chars 125000 -> 135000 in the novel's modules.json: the security model (world-lock section 21) made the writer pack truncate.

## 2026-12-08 factory: hook rotation rule aligned to validate.py (owner permission, E10)
- engine/craft-skills.md step text changed from "different from the last 3 chapters" to "not the same four chapters running". Reason: with four hook types the old text forces a fixed period-4 cycle. validate.py already enforces "no run of 4 same types in a row". Locked hashes rehashed with tools/rehash_lock.py (engine/style-lock.sha256).
- Owner can reverse with a plain order.

## 2026-12-08 E13 story shape (owner order: rules from the manga structure chart, permanent)
- Added engine/writing-standard.md section H (rules 26-31): one central theme per arc; every detour serves it; at most three open side threads per arc; every thread pays off in its arc or the next (or the reason is logged); the plot flows; every arc ends with a resolution. Added E13 to AGENTS.md.
- roles/planner.md: write the central theme and prune branches before the arc lines. roles/writer.md: a `theme link:` line in every scene card. engine/craft-skills.md: two critic questions every 10 chapters.
- tools/validate.py: story_shape_problems (ERROR when an arc with chapter rows has no `Central theme:` line in its first 15 lines); open-thread warning (WARNING above 3 per arc with rows). Tests added in tools/test_tools.py.
- Locked files changed (writing-standard, craft-skills, AGENTS.md is not locked): engine/style-lock.sha256 rehashed with tools/rehash_lock.py.
- Owner rule for the 'open threads' count: counted from process/records/threads.md lines containing "| open". The plant table in arc-1.md is not counted; it lists plants that pay off inside the arc.

## 2026-12-08 canon check with automatic repair (owner order, novel: the-thirteenth-knight-holds-every-sword)
- AGENTS.md / roles/writer.md: after every chapter the canon check runs (`tools/chapter_canon.py N --fix`, inside `tools/gate.py N`). Known wrong names are repaired automatically from the novel's `canon_fix` list; meta words and narration "we/us/our" block promotion.
- Conflict noted: engine rules and the rewrite runbook say no script may swap words. The owner's order of 2026-12-08 explicitly asks for automatic repair; the repair is limited to whole-phrase name fixes from a reviewed list and never cuts a sentence. Logged here so the scope stays narrow.
- tools/chapter_canon.py (new), tools/gate.py (step added), tools/test_tools.py (tests for repair and flags). Engine/locked files are not changed.

## 2026-12-09 - Scene logic: no detail without a reason (owner order, permanent)
- engine/writing-standard.md section I (rules 32-39), roles/writer.md (scene logic card, four passes renamed: logic, canon and props, staging, style), world-lock section 23 (novel and template), process/records/scene-logic-checklist.md (card shape, Beat Justification Test).
- tools/scene_logic_check.py (new) runs in tools/gate.py: card present from `scene_logic_from` (novel text-guard.json; 51 here, so chapters 1-50 are not blocked), fields filled, "because" on present people and props, named people and props appear in the text. It cannot judge the quality of a reason; reading stays mandatory.
- Old chapters are audited in batches of five only on the owner's order. Engine locked files (style-pack, writer-guide, craft-skills, check_chapter.py) are not changed.

## 2026-12-09 - check_chapter.py follows US English (owner order, E10/E12)
- tools/check_chapter.py: the bare-dust rule accepts "gray dust" as well as "grey dust" and its messages say "gray dust" (owner order 2026-12-09: US English, world-lock section 22). Without this, 18 chapters failed validate after the gray/grey conversion. `rehash_lock.py` run; engine lock updated.
- tools/context_pack.py: the World lock section cap 40000 -> 44000 (the world lock grew with section 23).
- Chapter 5 trimmed by hand from 2551 to under 2500 words (a duplicated boat-stand beat and three filler lines cut).

## 2026-12-09 - Subtraction test, rules 40-42 (owner order, after the mana orb in ch 3)
- The ch 3 mana orb was added only to give a canon hint (the faint fourth tone) a source; it had no job in the scene. Owner: cut it, and find the same fault in every chapter and stop it for good.
- engine/writing-standard.md section I: rule 40 (a reason to be there is not a function: delete the thing in your head; if the chain, a choice, a clue, a cost or a relationship beat is unchanged, cut it), rule 41 (whatever gets its own sentence or explanation must act or be a named plant; ambient dressing gets a clause at most), rule 42 (a fix may not add a decoration).
- tools/scene_logic_check.py: every Present and Props card line needs `without: <what is lost>` ("nothing" is an ERROR); a prop named only once in the chapter is an ERROR unless marked `plant: ch N`. Tests added in tools/test_tools.py.
- tools/decor_scan.py (new, report only): lists once-mentioned props and glossary names as candidates for the subtraction test.
- Checklist (factory template and the novel), world-lock section 23 and roles/writer.md carry the same three tests.
- tools/new_things.py (new, report only): lists the capitalized words and watch-list props a patch adds to a chapter compared with git HEAD (rule 42). Honest limit: rules 40-42 are enforced by reading; the checks only catch once-named props and missing "without:" lines. The orb would have passed them, which is why the patch-time check exists and why every patch is read against the subtraction test before it is saved.

## 2026-12-10 - Reader first (owner order, decisions D1-D7 of the active novel)
- engine/writer-guide.md rules 1, 2, 5, 6, 8, 9 (hero thinks on the page, glue words, picture first, rule card before payoff); tools/check_chapter.py battle action mean 14 -> 16; engine/style-lock.sha256 rehashed (owner's plain-words order).
- engine/writing-standard.md section J "Reader first" (rules 43-52, bands); tools/reader_check.py (new, WARN only; bands calibrated on the owner's two reference novels: 38 of 55 of their chapters pass, 0 of ours); tools/intro_check.py name cue relaxed (a role, tag or speaker is enough); tools/scene_logic_check.py card fields Want, Map, Camera, Machine (template checklist too); tests in tools/test_tools.py.
- 2026-12-10: tools/bk.py `--keep-state` (a rewrite of an old chapter must not overwrite state.md); tools/rewrite_cards.py tolerates the optional text-fixes / weekday reports being absent; docs/rewrite-runbook.md section on Reader-first rewrites.
- 2026-12-10: tools/context_pack.py: the Style pack cap 14000 -> 16000 (the reader-first rules made the style pack longer; the pack was truncated and CI went red).
- 2026-12-10: tools/context_pack.py: Knowledge ledger cap 7000 -> 8000 (the reader-first knowledge notes grew the ledger; CI was red).

## 2026-12-13: novel plugin folder (factory fix, E10)
- tools/novel_checks.py loaded novel plugins from `novels/<slug>/checks/`, but engine/layout.json only allows `process/checks/*.py`; a plugin could be legal or loaded, not both. The loader now reads `process/checks/` first and still reads the old `checks/` folder. Test: tools/test_tools.py `rebuild_canon_tests` (also exercises the 13th Knight rebuild plugin with planted errors).
- The 13th Knight's modules.json now sets open bounds for `novel_min_chapters`, `novel_max_chapters`, `arc_min`, `arc_max`, `arc_default_max` (owner order 2026-12-13: no fixed chapter total). The factory defaults in tools/common.py are unchanged for other novels.

- 2026-12-14: tools/context_pack.py: world-lock cap 44000 -> 48000. The file is 45.3k after the owner's 2026-12-13 canon rebuild, so the writer pack was truncated and CI went red. Chosen over cutting canon (the world lock is the canon register; its detail stays). Total pack cap (novel setting context_pack_max_chars) is unchanged. Also: templates/novel/input/rules/appearance-guard.json added (empty guard) so the template matches engine/layout.json.

## 2026-12-14 Story delegation (owner order, permanent)
- All story decisions are delegated to the Planner; the owner is a reader and is not asked story questions. AGENTS.md E10 and hard stop (e) carry the note; hold, merge and chapter-writing orders are unchanged.


## 2026-12-15 No staccato, Vault Card in battle (owner order; factory change, E10, E12)
Owner order in plain words: avoid staccato (one-sentence paragraphs read as bad writing), keep anti-AI checks, battles use the Vault Card from arc 1. Changed: engine/writer-guide.md rules 1-2, engine/writing-standard.md (items 43, 45, bands), engine/battle.md (finish), engine/craft-skills.md (pass 3), the novel style-pack sections 1-2 and model beats; tools/rhythm_check.py (new ERROR checks "one-sentence paragraphs" and "staccato"), tools/reader_check.py (bands 9-16 / 35% / 1 run), tools/rewrite_queue.py (weights), tools/check_chapter.py (one message string only, no check weakened), tools/test_tools.py (two tests); engine/style-lock.sha256 rehashed. Why: the old rule (1-2 sentence paragraphs, sentences 8-12 words) produced a drip the owner dislikes. Other novels: none has chapters at this date, so no gate turns red; any novel with chapters keeps older chapters as WARN until rewritten on the owner's order (rhythm.enforce_from).

## 2026-12-15 Chapter card planning fields and tools/card_check.py (owner request, Planner; the advisor reviewed it after the first implementation and its findings are applied)
Outline rows gain five fields after `plants:` and `card:`: `turn` (X -> Y), `thread` (main or A/B/C open, hold, turn, pay), `reveal` (reveal-guard ids or none), `new` (names and terms the reader meets first) and `stakes`. They link a chapter to the rest of the book and can be checked; single-scene detail stays in the scene logic card. `tools/card_check.py` checks them (turn has two different sides, thread order and at most three letters, reveal ids exist and are not before first_allowed, at most 3 new names and 2 new terms per chapter as a WARNING, stakes of at least four words, a load warning) and `validate.py` runs it. A novel sets `"card": {"card_required": true}` in `input/rules/text-guard.json` to make a missing field an ERROR; otherwise a row with none of the fields is a WARNING. Tests added in `tools/test_tools.py`. Planner role and the scene logic checklist describe the fields.

## 2026-12-15 Per-chapter length ceiling (owner order, chapter 1 only)
`tools/common.chapter_word_range(n)` returns the chapter's word range: the factory band (E4) unless the novel's `input/rules/text-guard.json` lists a higher maximum for that chapter in `length_max_by_chapter`. `check_chapter.py` and `verify_batch.py` use it; the floor never changes. The novel the-thirteenth-knight-holds-every-sword allows 3000 words for chapter 1. Test in tools/test_tools.py; engine lock rehashed.

## 2026-12-15 Context pack: characters cap 26000 -> 30000
The Wystan Wren section (owner lore order) pushed bible/characters.md past the pack cap. The cap is raised so the writer pack carries the whole file.

## 2026-12-15 Short `without:` check; characters cap 33000
`scene_logic_check.py` now ERRORs when a `without:` clause has three words or fewer (the check hides circular filler). The context pack's characters cap is 33000 so small bible edits do not turn CI red. AGENTS.md E4 now points to the per-chapter ceiling above.

## 2026-12-15 Context pack caps raised
The novel's pack budget is 160000 characters and the world-lock section cap 54000, because the arc 1 rework and the new lore added bible text the writer must read whole. A production handoff record (process/records/production-handoff.md, layout slot and template) was added so any AI can continue production.

## 2026-12-15 World Architect role (owner order, one-shot)
New role `roles/world-architect.md` (E14 in AGENTS.md), strong tier, inline in the Planner's session (no extra agent, lock held during the run). Real-structure mapping of the order: the repo has novels/<slug>/ and roles/, not ops/ or story/, so the ledger is `process/records/world-ledger.json` (kind LEDGER: its status moves with chapters), the laws `input/rules/world-lock.md`, the clock `process/records/world-clock.md`, the foreshadowing book `process/records/foreshadowing.md`, packs `input/outline/world-pack-arc-N.md`, audit proposals `input/proposals-audit.md`. Tools (0 tokens): `world_ledger.py`, `world_scan.py`, `ledger_check.py` (the name world_check.py was taken by the older era-word guard, which stays), `world_slice.py`; `bk.py` runs scan and check every 5th chapter and announces the pass every 10th. Layout slots, templates, models.json, tests added.

## 2026-12-15 Partial releases every 10 chapters (owner order in /goal: release EPUB and DOC every 10 chapters, each from chapter 1)
Factory change: `tools/export.py --upto N` builds chapters 1..N in the novel's ordered formats (outputs `chapters-1-N.*`, no arc-complete gate; E9 still holds for arc releases). New `tools/release_upto.py N` builds those files and creates GitHub release tag `chapters-1-N` on the pushed commit. It never overwrites: an existing tag is refused. Arc releases (`release_epub.py K`) are unchanged. DOCX replaces DOC: LibreOffice (`soffice`) is not installed on this machine, so `.doc` cannot be built; `.docx` is built by the standard library.
- 2026-12-15 (same batch): `.gitignore` ignores `novels/*/output/books/*` (EPUB, DOCX and other built release files; `.gitkeep` kept). Partial and arc release files go to GitHub Releases only; the repo never tracks them.

## Context-budget test margin (2026-12-15, Haiku session, arc 1 close)
- tools/test_tools.py "ctx budget: low-priority section dropped whole": the test used a fixed 500-char margin. The retrieved-memory section for the current novel is now shorter than 500 characters, so dropping it could not reach the budget and the test failed on a pack-size fact, not on the tool. The margin is now the section length plus 20 (capped at 500). The check itself is unchanged: a low-priority section must be dropped whole with a PACK NOTE.

## AGENTS.md current-state line (2026-12-15)
- Item 7 said "No chapter is written yet". Arc 1 is written (ch 1-44). The line now states the arc 1 state and that arc 2 rows and cards are ready but unwritten. Owner order: arc 2 first, arcs 3-4 later.

## 2026-12-15: battle clarity and epigraph gate steps (owner order)
- Cause found for the missing chapter quotes: the epigraph tool (context_pack, build_epub) only shows a quote when `epigraphs.md` has a `Ch N |` line; since the 2026-12-13 rebuild only ch 1 was keyed, the writer never ran context_pack, and no gate step checked it, so nothing failed. Fix: `tools/epigraph_check.py` (gate step) blocks a chapter whose planned quote is missing and blocks the first chapter of any arc (engine.json arcs) that has no planned quote. Quotes are per arc opening by design. Ch 1, 45, 91, 143 are keyed.
- Cause of the unclear fights: the armor, aura, wing and figure rules lived only in the bible slices and no tool checked them. Fix: rules moved into `engine/battle.md` part 3 and `roles/writer.md`; `tools/battle_check.py` (gate step, enforced on the chapter being promoted) blocks a wing without its owner, wings left open, a thrust through open wings, armor with no aura sign and body-part figures. Tests added in `tools/test_tools.py`. The style lock files are untouched.
- Added `tools/format_check.py` (gate step): a scene break sharing a line with text, a lower-case word after a full stop (cut sentence) and a missing blank line after the heading are ERRORS; found in arc 1 ch 21, 30-33, 47 and fixed by hand. `world_check.py` accepts `title.owner_titles` (world-lock.json) so one chapter can keep an owner-chosen title that the first-word rule would block (chapter 1 "The Rooftop", owner order 2026-12-15). Tests added.
- gate.py docstring and AGENTS.md chapter-flow line now list the epigraph, format and battle clarity steps (2026-12-15).
- battle_check: 'administration wing' is a building, not Exa's wing (2026-12-15, false positive in ch 56).
- 2026-12-15 canon sweep: `bk.py` now runs appearance, cast and world checks over the last ten chapters after every 10th chapter (CANON SWEEP OK / ERRORS). The novel's `input/rules/appearance-guard.json` gains pattern rules for its named characters, dates and counts (kept in the novel, not here). The look rule uses one clause (no comma or full stop between the name and the colour) so a neighbour's eyes do not count.
- 2026-12-16 .gitignore: chapter drafts (process/drafts/ch-*.md) are not committed; a draft exists only until gate.py promotes it. Stops stray drafts from riding along in a record commit (advisor, canon sweep session).

## 2026-12-16 release_upto.py release note
- The note said "arc 1 in progress" for every partial release. It now says the release is cumulative from chapter 1 and built from the tagged commit, which is true for arc 2 as well. Only the note text changed; the release logic is the same.
- 2026-12-16 tools/test_tools.py "ctx budget" check: the budget margin was min(500, section+20). With the current memory section (262 chars) that margin is smaller than the PACK NOTE, so the pack can never be cut by dropping only the memory section and the test failed. The margin is now min(120, max(50, section//2)), which passes (checked: margins 100-200 give rc 0 with the note and no memory section; 240 gives rc 4). The check itself (dropping the low-priority memory section) is unchanged.

## 2026-12-16 Handoff to opencode
AGENTS.md item 7 updated to the arc 3 state; production-handoff.md of the novel got an "Arc 3 handoff" section (state, blocked chapter 94, release routine, gate rules learned). Owner is moving production to another AI (opencode).
