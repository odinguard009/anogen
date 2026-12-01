# Anogen standard (files and code)
Kind: FACT | Owns: the standard layout of a novel and the rules for writing files and code | Not here: story canon (it lives in each novel)

Owner order 2026-12-01. Machine form: `engine/layout.json`. Check: `python3 tools/layout_check.py` (also part of `setting_audit.py`, so `start.py`, `validate.py` and every save run it).

## Three folders per novel
- `input/`: what the owner and the Planner decide (rules, style, canon, plan, orders, settings, research). Nothing here changes by itself while chapters are written, except `inbox.md`.
- `process/`: what the factory records while chapters are written (summaries, state, threads, debts, knowledge, decisions, drafts, cache, checks).
- `output/`: finished chapters, books (every ordered format), reading page, archive.

## Rules for files
1. One file = one purpose = one kind. One fact = one home; other files point to it, never copy it.
2. Every markdown file: line 1 `# Title`, line 2 `Kind: X | Owns: ... | Not here: ...`. JSON files carry `"_kind"`.
3. Kinds: RULE (what is forbidden or fixed), FACT (canon that is true), PLAN (not yet happened), STYLE, ORDER (the owner's words), CONFIG (settings), LEDGER (open and paid items), RECORD (what happened), STATE (the present moment), DECISION (history only), PRODUCT, REFERENCE, WORK.
4. Fixed `##` headings per bible file; headings are not renamed. A new topic with no home needs a new slot in `engine/layout.json` (and a test), not a new loose file.
5. Optional slots (creatures, combat, equipment, genres, romance) exist only when the novel orders them in `input/modules.json` ("slots", "modules"). `modules.py on NAME` creates their files.
6. Names: every proper name is in `input/bible/glossary.md` under `## Names` (`- Name | home | meaning`). The retired-name list is machine-checked.
7. Settings (language, heading word, formats, limits, title, author) live only in `input/modules.json` under "settings". Change them with `novel.py set`.
8. File and folder names: English, lowercase, hyphens.
9. `decisions.md` is history; canon is never read from it.

## Rules for code
- Standard library only. Every path comes from the constants in `tools/common.py` (ROOT, STORY, RULES, BIBLE, STYLE, OUTLINE, MODDIR, RECORDS, DRAFTS, CACHE, OUTPUT, CHAPTERS); no hand-typed folder strings.
- A tool that overwrites a standard file keeps its contract header (`layout_check.with_header`).
- A tool never edits chapter text by cutting sentences or swapping words (rule E7).
- Every new tool or setting gets a test in `tools/test_tools.py` and a line in AGENTS.md.

## File table (generated from `engine/layout.json`)
| Path | Kind | Owns | Not here |
|---|---|---|---|
| `input/novel.md` | RULE | the novel's own locked rules (N1-N11) | world facts -> bible/; style -> style/style-pack.md; machine rules -> rules/ |
| `input/brief.md` | ORDER | the owner's original request and size limits, in the owner's words | new ideas -> inbox.md; settings -> modules.json |
| `input/inbox.md` | ORDER | queue of the owner's ideas and changes of direction, dated | processed content -> its home file (leave a pointer) |
| `input/proposals.md` | ORDER | proposals waiting for the owner's decision (from audits and reference novels); nothing here is canon | approved content -> its home file |
| `input/modules.json` | CONFIG | production settings, ordered optional tools and slots, context settings; no prose | prose of any kind |
| `input/rules/world-lock.json` | RULE | machine rules: allowed and forbidden words and names, cast list for the guards | explanations -> world-lock.md and bible/world.md |
| `input/rules/world-lock.md` | RULE | the world lock in words, derived from world-lock.json | new rules (write them in the json first) |
| `input/rules/canon-facts.json` | RULE | pinned facts: pattern plus the file that must contain it | the fact text itself -> its home file |
| `input/rules/reveal-guard.json` | RULE | earliest chapter where each secret may appear, with patterns | the secret itself -> bible/secrets.md |
| `input/rules/lang-exceptions.json` | RULE | words and phrases the language-rule check must not flag | prose |
| `input/style/style-pack.md` | STYLE | the one style source (hash-locked) | story content |
| `input/style/profile.md` | STYLE | point of view, voice and reading level of this novel | story content |
| `input/style/audience.md` | STYLE | the target reader and reading level | story content |
| `input/style/banned.md` | STYLE | banned phrases and words | story content |
| `input/style/capitalization.md` | STYLE | capital letters and bracket marks for names and powers | story content |
| `input/style/techniques.md` | STYLE | novel-specific writing techniques (first-use description, humor, intrigue) | story content; fixed rules of the world -> bible/ |
| `input/bible/premise.md` | FACT | the promise of the story: pitch, central question, tone | world -> world.md; ending direction -> outline/series.md |
| `input/bible/world.md` | FACT | places, societies, institutions, daily life | special rules -> systems.md; dated history -> timeline.md |
| `input/bible/systems.md` | FACT | special rules of the world (magic, technology, law, sport or school rules): limits, costs, levels | one person's abilities -> characters.md; items -> equipment.md |
| `input/bible/characters.md` | FACT | fixed profile of each named individual | current state -> process/records/state.md; hidden truths -> secrets.md; story beats -> outline/ |
| `input/bible/groups.md` | FACT | organizations and opposing parties | single characters -> characters.md |
| `input/bible/relationships.md` | FACT | bonds that exist at the start: family, history, rivalries | how bonds develop -> process/records/ and modules/romance |
| `input/bible/secrets.md` | FACT | hidden truths (what is true but not yet known) | who knows what -> process/records/knowledge.md; when it may appear -> rules/reveal-guard.json |
| `input/bible/timeline.md` | FACT | calendar rules and fixed dated events | chapter plans -> outline/; chapter history -> process/records/ |
| `input/bible/glossary.md` | FACT | registry of names and terms: spelling, one-line meaning, home file; retired names | long explanations -> the home file |
| `input/bible/creatures.md` | FACT | kinds of beings that are not named characters (monsters, spirits, gods) | named characters -> characters.md |
| `input/bible/combat.md` | FACT | rules and roles of fighting; fight cards | general magic rules -> systems.md |
| `input/bible/equipment.md` | FACT | weapons, armor, objects | abilities -> systems.md |
| `input/outline/series.md` | PLAN | map of arcs and the direction of the ending | per chapter -> arc-K.md |
| `input/outline/reveals.md` | PLAN | plan of each reveal and twist: steps, chapters, order; planned deaths | the secret itself -> bible/secrets.md |
| `input/outline/pacing.md` | PLAN | rhythm between chapters | world facts |
| `input/outline/epigraphs.md` | PLAN | planned chapter epigraphs | world facts |
| `input/modules/genres/genres.json` | CONFIG | the novel's genres and sub-genres with proxy terms | prose |
| `input/modules/genres/genre-guard.json` | RULE | thresholds of the genre guard | prose |
| `input/modules/genres/genres.md` | RULE | genre charter | story content |
| `input/modules/genres/comedy-voices.json` | CONFIG | comic voices for the feel check | prose |
| `input/modules/romance/romance-plan.md` | PLAN | romance stages per pair | fixed bonds -> bible/relationships.md |
| `input/modules/romance/romance-pairs.json` | RULE | pairs and stage limits for the romance check | prose |
| `process/blocked.md` | STATE | why work stopped, or the HOLD | history -> decisions.md |
| `process/decisions.md` | DECISION | dated history of decisions (not a source of canon) | canon text -> its home file |
| `process/records/summaries.md` | RECORD | one block per written chapter with tags (written by bk.py) | plans -> input/outline/ |
| `process/records/state.md` | STATE | snapshot now: where characters are, wounds, ranks, open situation (overwritten each chapter) | fixed profiles -> input/bible/characters.md |
| `process/records/threads.md` | LEDGER | story threads with chapter opened, due arc and status | single events -> summaries.md |
| `process/records/debts.md` | LEDGER | small promises that must be paid | big threads -> threads.md |
| `process/records/knowledge.md` | LEDGER | who knows what since which chapter | hidden truths -> input/bible/secrets.md |

Also allowed without a contract (tool-owned or free-form): `input/outline/arc-N.md`, `input/research/**`, `input/style/style-lock.sha256`, `process/engine.json`, `process/records/{variety-log.json,audit.json,reading-page-url.txt,arc-digest-N.md,archive/**}`, `process/drafts/**`, `process/cache/**`, `process/checks/*.py`, `output/**`.
