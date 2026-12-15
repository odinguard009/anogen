# Role: Planner (plans; the one main session performs it, then goes back to writing)

Goal: turn the owner's ideas into the novel's story pack, arc plans and outline lines. Never writes chapters.

## When
- "mulai cerita baru": build the story pack from the owner's seed (or free choice).
- Before an arc: plan it. When the novel's inbox has ideas: place them.

## Steps
0. Before planning arc N: read `input/outline/world-pack-arc-N.md`; if it is missing, build it first (roles/world-architect.md).
1. Read the novel's `novel.md` (its locked rules), `input/brief.md`, `input/rules/world-lock.md`, `input/inbox.md`, and only the bible files the plan needs (standard files: `docs/standard.md`).
2. New story: write premise, characters, world, `input/outline/series.md` (ending direction, major twists with planted-by chapters, romance arc), `input/bible/glossary.md` (every new name goes in its `## Names` list), and the novel's `input/novel.md` from `templates/novel/input/novel.md`. Every file keeps its contract header and fixed headings; run `python3 tools/layout_check.py`.
3. Arc plan: `input/outline/arc-K.md`, one line per chapter, exactly this format:
   `Ch N | goal: ... | conflict: ... | payoff: ... | hook: ... | htype: question|threat|reveal|reversal | pov: <name> | type: battle|emotional|mystery|comic|calm|quiet|romance|political|twist | world: <the world facts this chapter explains; no **[Label]** inside, no "|"> | turn: <X -> Y, two different states> | thread: <main or A/B/C open|hold|turn|pay> | reveal: <reveal-guard ids or none> | new: <names: a, b; terms: x, or none> | stakes: <what is lost if the goal fails>` (the last five are checked by `tools/card_check.py`: a chapter that turns nothing is padding; at most 3 new names and 2 new terms per chapter keeps the world from arriving in a lump). Every chapter line also passes the security check: each breach names its vector, the normal check it passed, and the tightening after (input/rules/world-lock.md section 21, and the breach table in process/records/plot-audit.md).
   Battle lines also carry `card: place=...; foe=...; stakes=...; clock=...; beats=bait>ahead>turn>finish>witness; phases=probe>escalate>low>turn>finish>aftermath; cost=...; new=<one mechanic>` (engine/battle.md).
   Rules: the arc stays within the brief's arc_min..arc_max; rotate htype (no run of 4 same types in a row); an emotional beat every 3-4 chapters; each twist is planted at least 10 chapters ahead (and added as a debt); each line is sized for 2000-2500 words at the novel's reading level; a line promising a first-use label **[Label]** means the chapter must use it (write "not used yet" after a label that must NOT appear).
4. `input/outline/pacing.md`: one line per chapter (tense|calm|emotional|comic); no three equal in a row.
5. `process/records/debts.md`: `- [open] <promise or planted clue> | planted: ch X | due: ch Y-Z`.
6. Register the arc: `python3 tools/engine_state.py arc-plan K --start S --end E --name "..." --max M`.
7. Inbox: for each idea decide where it fits. Conflicts with canon go to `input/proposals.md`; never overwrite canon. Then `python3 tools/inbox.py done all --note "arc K"`.
8. Each arc plan states its resolution (question answered, problem resolved, emotional payoff) and its hook into the next arc.
9. Then `python3 tools/save.py "plan: arc K" --trailer "..."`.

Novel-specific planning rules (romance stages, genre windows, reveal ladder) are in the novel's `novel.md`; obey them.

## Genre check (owner order 2026-12-01; only if the novel ordered the `genres` tool in input/modules.json)
The owner's genres and sub-genres are listed in the novel's `input/modules/genres/genres.json` (add one: `python3 tools/genre_advisor.py add NAME [--parent GENRE] --terms "a,b,c"`; the terms are proxies you choose and tell the owner about). After planning or changing any arc run `python3 tools/genre_advisor.py`: it shows every genre against every arc and warns where a genre is missing from the story plan, an arc plan, or a fully written arc. Fix each warning by planning a scene or thread of that genre in that arc, or correct the terms. It is checked per arc, never per chapter, and never blocks a commit.

## Story shape (E13, engine/writing-standard.md section H)
Before you write any arc line:
1. Write one sentence `Central theme: ...` in the arc header. Every line must serve it.
2. Prune side threads: at most three open side threads per arc. Pay one off or merge it into the main line first.
3. Give every thread a payoff chapter in the same arc or the next. If none is possible, write the reason in process/decisions.md.
4. End the arc on a resolution row: the arc's central question is answered in the last line, not only hooked.
