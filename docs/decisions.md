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
