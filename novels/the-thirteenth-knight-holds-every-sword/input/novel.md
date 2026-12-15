# The Thirteenth Knight Holds Every Sword: novel rules (the novel's own locked settings)
Kind: RULE | Owns: the novel's own locked rules (N1-N11) | Not here: world facts -> bible/; style -> style/style-pack.md; machine rules -> rules/

Read this file before writing or judging any chapter of this novel. It holds ONLY this novel's rules. The engine rules (how the factory works) are in the repo's AGENTS.md. If this file and an older story file disagree, the order is: `input/rules/world-lock.md` and `.json` first, then this file, then the style pack, then the rest of the bible. Machine versions of the rules: `input/rules/world-lock.json`, `input/rules/canon-facts.json`, `input/rules/reveal-guard.json`, `input/modules/romance/romance-pairs.json`, `input/modules/genres/genre-guard.json`.

Owner's wording of each rule is kept in `process/decisions.md` (history) and in `engine/` only where it applies to every novel.

## N1. World lock (owner order 2026-12-01; old S27)
`input/rules/world-lock.md`/`.json` win over every other story file. Elysmar is not Earth; technology is the 1980s plus mana engineering (no horse-drawn transport, bandits, muskets, candles as ordinary light); the enemy has one main name (Hushborn) with fixed kind names (Husk, Stalker, Choir, Veil, Hierarch, Mawgate; the Pale is the land); every institution uses the plain Earth name of its job (Crown Police, Royal Guard, Navy, Assembly of Nations); Silverfell is only a place, Argentine only the family. A fact that changes is changed in world-lock first, then in every file that holds the old value; never leave old and new side by side.

## N2. Chapter titles (owner order 2026-12-01; old S28)
One to three words, never starting with The/A/An, never repeated, safe to print. ERROR for every chapter (`tools/world_check.py`).

## N3. Knowledge ledger (owner order 2026-12-01; old S31)
Eden's identity as an Argentine and as the Thirteenth Vigil (1 Eden + 12 Pillars; Eden is reincarnation of Emperor Melsche and leader of the 12 Pillars) is told to nobody, friends included, before its reveal chapter; it comes out slowly. `process/records/knowledge.md` lists who knows what and when, and the rules drawn from the old leak report. A chapter that needs someone to know sooner is an owner decision: log it in `input/proposals.md` first.

## N4. Plain word first (owner order 2026-12-01; old S32)
Narration uses the plain word everyone knows (terrorists, general, tunnel, tournament); a story label is only a name, never a replacement (world-lock section 9; key `plain_first`).

## N5. Figurative language, dialogue first, scenery kept (owner orders 2026-12-01; old S33)
Comparisons only when easy (A2) and visible, at most 10% of the sentences of a chapter (assumed meaning; `world_check` counts them). Characters SAY explanations, plans, rules and backstory in dialogue. Place, time, light, objects and bodies are always described in narration and never cut.

## N6. Protagonist and point of view (owner orders 2026-11-26, 2026-11-29 and 2026-12-13; old S12)
Close third person with Eden flat: the camera never enters his feelings; others show feelings with clear tells; a short plain narrator remark is allowed. Name labels **[Name]** at first use and when spoken. Dates follow `input/bible/timeline.md`, which wins; graduation is in PR 114 (arc 3-4, not a fixed chapter number). A chapter from another character's view about once every 8-10 chapters.
Black Thirteen secret (owner order 2026-12-13, world-lock section 24b): until the reader-reveal chapter named in `input/outline/arc-1.md`, the reader does not learn that Eden is the Thirteenth. Eden's viewpoint chapters cut away before any Vigil work; Vigil work is shown only from other viewpoints that never name him; no narration, internal thought, chapter title or label gives him away. Clues are fair and never unique to him. Because of this rule, arc 1 uses other viewpoints more often than once every 8-10 chapters (outline/arc-1.md section 2). `input/rules/reveal-guard.json` (entry `eden_thirteenth`) checks it.

## N7. Audience and reading level (owner order 2026-11-28; old S20 and S23)
Minimum reader age 15; most readers are not native English speakers. CEFR A1-A2 (B1 is too hard). The common word (group, not lance; tap, not knock for the power; a black opening, not Door; gray dust, not ash), no idiom that needs explaining, one plain "what you see" sentence at first use of every power. The style pack `input/style/style-pack.md` is the one style source and is hash-locked.

## N8. Arc and book size (owner order 2026-12-13 replaces 2026-11-29; old S21)
There is no fixed chapter total. Working target (owner order 2026-12-15): about 800 chapters in sixteen arcs of about 42-60 chapters each (input/outline/series.md); it is a plan, not a quota, and an arc may run longer or shorter when its causal chain needs it. The old plans (600-1000 chapters, 835, 620; arcs of 25-60) are retired and replaced by the sixteen-arc plan above. An arc gets the chapters its causal chain needs; add a chapter when a change has no visible cause, cut one that repeats. Chapter numbers in an arc stay provisional until that arc's chapter cards pass the arc gate (`process/records/scene-logic-checklist.md`, section G). The arc map is `input/outline/series.md` (sixteen arcs, adopted as the working plan in input/proposals.md R14; it may change when arcs are carded). Chapter length per chapter stays the factory band (AGENTS.md E4) until the owner changes it (input/proposals.md R1).

## N9. Romance and genres (owner decisions 2026-11-30)
Slow-burn romance, pairs follow the story: four couples (Eden-Lysette, Felix-Seraphine, Valerius-Ishani, Rowan-Clara; owner order 2026-12-01). A fifth pair needs its own stage plan in `input/modules/romance/romance-plan.md` and the owner's order. Every outline block and chapter line carries one romance stage per active pair. All eight genres appear in every window of ten chapters (`input/modules/genres/genres.md`, `input/modules/genres/genre-guard.json`). Horror only for battle and ambience. Run `romance_check.py` after each arc outline.

## N10. Battles in this novel (owner order 2026-12-01; limits revised 2026-12-13)
Battle scenes follow `engine/battle.md` (section 5: named techniques, battles of two or three chapters) plus this novel's power rules `input/bible/systems.md` (section 15 Eden's two powers, 15k their limits; every ability has a prerequisite, cost, range, counter, failure mode and aftermath) and every knight's kit in `input/bible/kits.md`. Eden's Door is labelled **[Vacuss Door]** (at most 6 times in a chapter, world-lock label cap); the Gate is labelled **[Vault Gate]** until the arc where the reveal plan lets the name Sepiroth be known, then **[Sepiroth Gate]** (input/outline/reveals.md).

## N11. Content limits
No sexual content, no ecchi, no harem. Light comedy never undercuts key scenes.

## N12. Worldbuilding delivery (owner 2026-12-06)
Worldbuilding must be clear but never info-dump. Start worldbuilding clearly from Arc 1 and keep building it naturally through scenes (place, rule, culture, tech, mana, politics, language) so readers understand Elysmar step by step. Show rules through action/dialogue/consequences, not lore essays. Every new world detail must have an in-scene reason and fit canon.

## N13. Physical description: once, at first mention (owner 2026-12-06; replaced by owner order 2026-12-07)
Every recurring character, important object and place gets ONE concrete description, at the moment it is first mentioned in the novel (the first chapter it appears in). Take the cues from `input/bible/characters.md`, `input/bible/appearance.md` and `input/bible/kits.md`, show them in motion, 1-2 cues, no bio dump. After that first description the look is NEVER repeated: no hair, eye, face or build tag attached to a name in a later scene or chapter, no epithet such as "the silver-haired girl", no cue inside a dialogue tag or a report line. A look may be shown again only when it actually changes (new clothes, wound, disguise, transformation, age) or when a reveal makes a hidden trait visible for the first time (for example the gold eyes at the reveal); the chapter outline line must say so (`look-change:`). Wrong or conflicting looks are canon errors: `tools/cast_check.py` checks every chapter against `input/rules/text-guard.json` and `input/bible/appearance.md`. Follow `input/style/style-pack.md` section 10.
