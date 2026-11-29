# Decisions log (auto-decided under ops/sop.md; one line each)

> Older decisions (2026-11-25 to 2026-11-28) are in ops/archive/decisions-2026-11-25-to-28.md: history only, their style rules are void. Live rules: engine/locked-settings.md and story/style/style-pack.md.

## 2026-11-29 — owner order: restructure story repo around one style source (no chapters produced)

- Created `story/style/style-pack.md` as the single source of style. `tools/context_pack.py` loads it FIRST in the static pack.
- Archived `story/style/model-scenes/old-chapter-001.md` and `old-chapter-002.md`; profile.md no longer permits them as models.
- Removed the old 2026-11-26 reference standard from `engine/plain-reading.md`; the 50-chapter Holy Emperor study is now the only reference standard.
- Rewrote analogy wording in `first-use.md`, `power-system.md`, `mechanics.md`, and `outline/arc-1.md` into plain "what you see" sentences (example: a Veil's face no longer "turns to glass").
- Tightened `banned.md`: as if = 0, like a = 1, the way = 1, rectangle/knuckle/grey-blue/glass-face = 0.
- Prompts and roles now point to style-pack.md as the only style sample.
- No chapter was written or changed in this order. Chapters are expected to fail the tightened rules until they are rewritten; the owner will order that separately.


## 2026-11-29 — full repo audit fixes

- Removed the stale OWNER EXCEPTION from profile.md; style-pack.md is the only style sample.
- Unified enforcement: banned.md holds only old limits; tools/check_chapter.py audience_check plus brief.md plain_language_strict is the single switch for the new plain-language rules. validate 1-50 is back to 0 ERROR.
- Added `.github/workflows/quality-check.yml` with correct paths so CI actually runs validate and milestone_check.
- Added `output_dir` to brief.md and build_epub.py now copies every built EPUB to `~/Novel Output`.
- HOLD set: arc 1 chapters are not to be produced until the owner gives a writing order.
- Known unresolved: tools/test_tools.py still has 1 pre-existing fixture failure (ctx_compare golden State rebuild); the rename skip-list and canon_names failures were fixed by writing LF bytes and normalising path separators. The tests workflow may remain red on that one fixture failure.

## 2026-11-29 — owner order: eleven component additions before the Arc 1 rewrite (no chapters changed)

- Owner ordered outlines, world bible and every story component updated with eleven points before chapter work: (1) Exa's shield modelled on IXA (a lance that opens into a TALL flat shield, not a round one; research: tokyoghoul.fandom.com/wiki/IXA#Defensive); (2) class, job, mana and job gauge shown naturally in arc 1; (3) 1990s-Earth setting checked and fixed everywhere (profile.md had "late 1890s" — corrected); (4) every armor/weapon gets one visible trait tied to its user; (5) spirit/magic-beast contracts added; (6) grand scale shown by one object and one reaction, no tour; (7) invaders not public news, spotted by the middle-name test and by eyes going grey for one breath in clean light; (8) the release phase formalised as Seed -> Warrant -> Full Form under **[Unbind]**, with Forms for all main characters; (9) capitalization and grammar rules; (10) Eden wins with shadow soldiers, Holy Emperor-style command structure; (11) human enemies, monster invaders and general-class Hierarchs (Tharn is the arc 1 Nest-Keeper).
- New canon files: `story/bible/additions-2026-11-29.md`, `gear.md`, `enemies.md`, `story/style/capitalization.md`. Updated: power-system, armor, tech, invaders, spirits, world, glossary, mechanics, consistency-arc1, first-use, writer-digest, canon_names, outline/arc-1, brief, style-pack, profile, writer/rewrite/self-review prompts.
- Later owner correction in the same order: Lysette uses a PAIR OF SHORT GUNS **[Rill]**, not batons. Every active component changed; old chapter drafts still say baton and are stale — they will be rewritten under this rule when the HOLD is cleared.
- HOLD remains active. No chapter file was written or edited in this change. `plain_language_strict` stays false until the owner orders it after the rewrite.

## 2026-11-29 — owner order: flexible arc lengths, novel 600-1000 chapters (no chapters changed)

- Owner: arcs need not be 50 chapters; trim dragging arcs, restructure to insert story, minimum 600 and maximum 1000 chapters total.
- New canon: brief.md `arc_min: 25`, `arc_max: 60`, `novel_min_chapters: 600`, `novel_max_chapters: 1000`; locked setting 21 in AGENTS.md and engine/locked-settings.md; schedule.json updated. `tools/validate.py` now checks arc lengths and the total against series.md.
- `story/outline/series.md` rewritten: 18 arcs, 835 chapters (was 17 x 50 = 850). Arc 9 split at the mother-truth anchor into Arc 9 The Vault (401-425) and Arc 10 The Trial (426-450); this inserts a clean structural boundary, not new filler. Old arcs 10-17 renumbered +1, their chapter numbers unchanged. Epilogue trimmed from 50 to 35 (Arc 18, 801-835); weddings moved to 828/830/832 and the last page to 835.
- Updated in step: arcs-1b (unchanged), arcs-2, arcs-3, arcs-4, calendar, battle-craft, comedy, gods-hosts, politics, mother, reveal-ladder, romance, epigraphs, proposals, proposals-audit. All pinned anchors kept: graduation 200, mother truth 425, proposal 600, confession 637.
- No chapter file written or edited. HOLD still active.

## 2026-11-29 — owner standing approval: automatic guards and EPUB release

- Owner approves ALL locked settings and guards applied automatically, with no further per-action order: `check_chapter --strict`, 2000-word floor, critic every 10 chapters, arc-complete EPUB gate, and all other locked rules.
- Explicitly approved in advance: at each arc end, run the critic, mark the arc complete, build and publish the cumulative EPUB (arc 1 = chapters 1-50 only; arc 2 = chapters 1-100) without waiting for a separate "rilis" order.
- Important: this is approval to ENFORCE and run automatically, not to lower or skip hard limits. The 2000-word floor, arc-complete gate and critic cadence stay exactly as written unless the owner gives a new explicit numeric order.
- Continue batches without stopping for dialog. If session capacity ends, commit and push; the next "lanjutkan" resumes from `ops/engine.json` with no repeated work.
- Owner order 2026-11-29: each completed arc is published as a GitHub Release so the EPUB is downloadable. `build_epub.py --arc K` now builds a CUMULATIVE EPUB (chapters 1 through arc K's end), and `release_epub.py K` creates/updates a GitHub Release tagged `arc-K` with the EPUB attached. Release URL is recorded in `ops/run-log.md`.
- CHAIN MODE added by owner in the same order: once a batch is running and HOLD is false, do not stop voluntarily. Keep writing, critiquing and releasing cumulative EPUBs until all ordered arcs are done. A host-forced turn end is not a stop: state on disk resumes automatically in the next session without a new order. HOLD, content limits and the STOP list still apply.

## 2026-11-29 owner order: one style source, locked (locked setting 23)
- Owner: language must stay very simple (B1 too hard) but read like his favourite web novel. Analysis of 6 sample chapters (50, 57, 61, 76, 92, 100): paragraphs 16-20 words, mean sentence 10-12, 8-17% over 18 words, 15-27% under 6 words, narrator remarks, clear body tells.
- New: story/style/style-pack.md (single source). Removed: mean 9-12 band, 18-word cap, 22% opener ERROR, no-analogy and no-mood-metaphor rules, 'Reference standard' excerpts, low-level shorter-chapter rules. Duplicate rule blocks in 8 prompt/role files replaced by one pointer. Chapter length 2000-2500 (floor 2000 kept; brief max 3000 -> 2500; engine.json quality_gate min_sentence_mean removed).
- check_chapter.py: new ERRORS (cut sentences, stray opener word, repeated function word, paragraph > 120 words, no dialogue); audience_check keeps only the word map. Tests added; test_tools.py and policy_check.py pass.
- Not changed: chapters, canon/bible, outlines, milestone_check.py (locked), HOLD state. Chapters 1-109 still contain the old damage; the new ERRORS will fail them until they are rewritten.

## 2026-11-29 collision scan and style lock hardening (owner order)
- Scan of the whole repo for rules that fight the new style found: (1) check_chapter.py reading-grade ceiling 6 (an ERROR from ch 51; it pushed writers to chop sentences) -> now a warning above grade 8 only; (2) critic prompt and PORTABILITY.md still pointed at profile.md LEVEL/READABILITY -> now point to WRITER-GUIDE.md and style-pack.md; (3) new-novel template profile.md had an open LEVEL line -> now points to the style pack. Bible and outline text had no style conflicts (outline name load avg 5, max 8 capitalized words per chapter line).
- Lock: engine/style-lock.sha256 holds sha256 of style-pack.md and engine/WRITER-GUIDE.md; tools/policy_check.py and CI fail on any change; CLAUDE.md, GEMINI.md, AGENTS.md and locked-settings.md state it. Only the owner can order a change.
- Tests: tamper detection, soft grade, and real-lock match added; test_tools.py, policy_check.py and ctx_compare.py pass.

## 2026-11-29 owner order: ignore old chapters, restart production from chapter 1; senior-novelist skills (locked setting 24)
- Owner: ignore the old chapters; produce new chapters from zero. `engine_state.py reset-draft --confirm --date 2026-11-29-restart2` archived chapters 1-109 to archive/superseded-2026-11-29-restart2/chapters; review state, scores and variety log cleared; arcs back to planned. Old summaries, state, first-use ledger and arc-1/arc-2 EPUBs copied or moved to the same archive folder (NOT canon). state.md, summaries.md and the first-use 'on the page' sections are now empty. Kept: bible, outline, style pack, canon_names, calendar, debts/threads/secrets plans.
- Research (web, 2026-11-29): craft fundamentals, editing stages, web-novel hooks, long-series continuity, scene-sequel, graded-reader writing. Result: engine/CRAFT-SKILLS.md (15 skills, where each is used), scene card + four revision passes + hook rotation in the writer prompt, craft checks in the critic role, `hook:` tag in summaries. Hash-locked in engine/style-lock.sha256.
- No batch started: engine idle, HOLD false. Chapter 1 waits for the owner's writer model (Haiku writer + Opus advisor planned) and a 3-chapter pilot the owner reads.

## 2026-11-29 outline consistency pass (advisor consult)
- Owner order: consult the advisor often for outlines and important decisions.
- Rule written in outline/series.md: chapter NUMBERS follow outline/arc-N.md; WHAT HAPPENS follows the bible. Bible lines for arcs 2-3 (arcs-1.md, arcs-3.md) were moved to the outline numbers (Rowan let go 85, grafts 91, Volkhovar money 79/92, parade 86-89, arc 2 ends 26 June, Rowan's blood 106, Lists lost at 63).
- Stale restart wording removed from series.md and arc-1.md; arc-14 ch 637 is an emotional chapter (no comedy); arc-9 "floors 1-3" removed (not in canon).
- OPEN: tools/check_chapter.py gives only WARNINGS for battle and plain checks on chapters 1-50 (legacy leniency, lines 80 and 136). After the restart this weakens the guards for the new arc 1. Needs the owner's order to change (locked tool).

## 2026-11-29 guards for every chapter and final lock (owner order: fix and prepare everything, then lock)
- tools/check_chapter.py: battle and plain checks are ERRORS for every chapter (no legacy leniency for ch 1-50). Rule text in AGENTS.md, engine/locked-settings.md (settings 18, 19), battle-clarity.md, plain-reading.md, batch-critic-prompt.md matches.
- arc-3.md battle lines 120, 132, 146-149 got fight cards (a missing card is now an error from chapter 1).
- tools/start.py no longer reports an error on a fresh start (no chapters yet). The Quality Check workflow validates only written chapters.
- engine/style-lock.sha256 now also locks tools/check_chapter.py (changing it without the owner's order fails policy_check and CI).
- 2026-11-29 production arc 1 (Haiku writer): ch 8 moved Sile (Mirelle) out of the chapter, outline marked "not used yet". Ch 2 introduced three named people (Brandmeier, Felix, Valerius) over the two-new-names guide; Felix and Valerius are needed for the hook. Rowan and Clara named in ch 1 (names allowed). Checker passed each chapter.
- 2026-11-29 critic pass ch 1-10 (advisor): secrecy and contradictions fixed by exact replacement, not regex. Ch 3 call now reaches the dormitory hall (not a bakery). Ch 5 hides the opening behind the shield face (Lysette sees only the ring). Ch 8 the sleeve is caught in a split in the frame (cover kept, the "Vigil boy" line cut). Ch 1 flowers changed to green grass near Lysette (white flowers belong to Clara). Hook rotation rule: "never the same type as the last 3" is the writer's rule; validate only catches runs of 4. Where a fixed outline htype would break it, the writer may change it in the scene card and log it here.
- 2026-11-29 critic pass ch 11-20 (advisor): secrecy leaks fixed (ch 11 "Nice luck", ch 13 exit through the gap, ch 15 deflection, ch 16 "test papers" and no "shadows" in assembly). Hinge is Eden's own pivot; Latch is named by Eden. Ch 10 letter points to the brother, unnamed. Ch 14 napkin count is sixty-eight. Ch 17 duel call is "Touch... the shoulder". Ch 18 Rowan says "Ask Lysette!". Ch 20: Merrow's question is "which hall", Valerius writes "lanterns". Orphan mysteries cut (grey shape at the gate, goat, Lanternhouse card). The Ball is named the Ball again. Milestone labels added: Silent Assassin (ch 6, 8), Rill (ch 11), Injunction (ch 17, 20), Exa (ch 19), Tamu (ch 9). Ch 3 "breastplate" changed to "chest plate" for the lewd-word check.
- 2026-11-29 owner order (setting check): (1) armor applies at once, Garo-style, not piece by piece: armor.md, power-system section 13 and 16, writer-digest, profile.md, ch 3. (2) Eden's weapons and armor come out of his shadow, no case or sling: armor.md, gear.md, ch 3, ch 5, ch 19. (3) Every armor and weapon carries a corak (base colour, accent pattern, light or texture): armor.md rule and Eden's gear rows in gear.md (Umra gold seams; Exa gold rim and grain; Inead a gathering of gold motes). The other circle rows in gear.md still need their corak filled. (4) Spirit contracts and Forms (Unbind) are canon in spirits.md and power-system section 14; battle rules now in battle-craft.md (spirits in one beat, Form only on canon dates, Seed and Warrant in arc 1). World canon already states 3x Earth area and 80% of Earth population (world.md line 5, premise.md, continents.md).
- Ch 3 lust false positive: "cluster" replaced by "gathering" (milestone_check). Ch 21 repaired: boys scene moved out of Lysette's speech; "lust" word removed.
- 2026-11-29 owner order (canon sweep, no chapter edits in this step): (1) Spirit beasts are MECHANICAL magical animals, never human-shaped, except Eden's [Corvine] centaur mode. (2) Spirits are called only when needed, may come alone or with armor, and are never always present or only in titan fights. (3) Each spirit: base form plus at most two transform modes (mount, armor layer, vehicle, weapon), Eidolon-style. (4) Style of each spirit is set by its knight. Canon: story/bible/spirits.md; aligned in gear.md, armor.md, battle-craft.md, combat-style.md, characters.md, world.md (battle system summary: jobs, mana, gauge, spirits, Forms, storage), mana.md, tech.md, glossary.md, first-use.md, consistency-arc1.md, additions-2026-11-29.md, cast-combat-1.md, mechanics.md, power-system.md, outline arc-1 (ch 4, 11, 47), arcs-2.md and outline arc-8 (Felix's shooting shoulder).
- 2026-11-29 owner order (weapons, modern 1990s setting): Felix uses a mana-lock sniper rifle [Nera] (job Silent Assassin keeps its name); Rowan uses a riot baton [Oris] and riot shield [Sunward] (job Paladin); Seraphine uses a compact submachine gun [Liss] (job Red Blade). Every user keeps gear in their own way (gear.md rule 2). Chapter 4-11 weapon changes were applied in working files and are NOT yet committed; waiting for owner order.
- 2026-11-29 owner order: Corvine (Eden's horse) has NO centaur mode and NO weapon mode: only its mount form and its armor layer. No spirit has a human-shaped or human-torso mode. Rule added: every armor, weapon, spirit, technique, ability and Unbind looks cool and carries visible aura (armor.md, gear.md rule 4, spirits.md, power-system.md, battle-craft.md, style/profile.md). locked style-pack.md and WRITER-GUIDE.md NOT changed (they need an explicit owner order and a new hash).
