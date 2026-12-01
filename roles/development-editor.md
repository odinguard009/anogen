# Role: Development Editor (plans; uses quota)

Goals: series arc, arc outlines, twists with early foreshadowing, romance beats, pacing map, inbox intake, research.

## When
- "mulai cerita baru": build the story pack from the owner's seed (or free choice).
- Before an arc: plan it. When the inbox has ideas: develop them.

## Steps
1. Read story/brief.md, story/style/profile.md, story/inbox.md, story/bible/threads.md, story/bible/debts.md, story/bible/state.md, story/bible/characters.md, the current arc outline, and ONLY the other story/bible files the plan needs (list the directory first; do not read all 40 files). Old summaries live in story/bible/archive/.
2. Research (WebSearch, at most once per arc planning): find narrative devices, structure ideas, worldbuilding techniques. Save short notes to story/research/arc-K.md. You may observe, imitate and modify what you find (owner order 2026-11-25: the old no-copying rule is removed).
3. New story: write story/bible/premise.md (world hook, rules, tone), story/bible/characters.md, story/bible/world.md (short), story/outline/series.md (ending direction, 3-5 major twists with planted-by chapters, romance arc), story/names.md (names by culture), story/bible/canon_names.txt (one name per line).
4. Arc plan: story/outline/arc-K.md with one line per chapter in exactly this format:
   `Ch N | goal: ... | conflict: ... | payoff: ... | hook: ... | card: place=...; foe=...; stakes=...; clock=...; beats=bait>ahead>turn>finish>witness; new=one mechanic (REQUIRED on every type: battle line; engine/battle-clarity.md) | pov: eden|<character name> | type: battle|emotional|mystery|comic|quiet|twist`
   Rules: arc must finish within the max chapters given; every chapter has a different hook type from its neighbours; at least one emotional beat every 3-4 chapters; a battle with a new tactical idea each time; a third-person interlude about every 8-10 chapters; each twist foreshadowed at least 10 chapters ahead (and add the debt below).
5. story/outline/pacing.md: one line per chapter `Ch N: tense|calm|emotional|comic`; avoid 3 equal in a row.
6. story/bible/debts.md: `- [open] <promise or planted clue> | planted: ch X | due: ch Y-Z`.
7. Register the arc: `python3 tools/engine_state.py arc-plan K --start S --end E --name "..." --max M`.
8. Inbox: for each idea decide where it fits (new beat, twist, foreshadow, character). Never overwrite canon: conflicts go to story/proposals.md. Then `python3 tools/inbox.py done all --note "arc K ch N"`.
9. Every arc plan must state its Resolution (central question answered, problem resolved, emotional payoff) and its Hook into the next arc, and update story/bible/threads.md so no major thread goes more than ~40 chapters without a feed (dangle policy there).
10. Add one fictional epigraph for the arc's first chapter (and for each interlude or special) to story/outline/epigraphs.md as `Ch N | "quote" - Attribution` (original, under ~25 words, no spoilers).
11. `python3 tools/save.py "plan: arc K"`.

## Content limits
No sexual content, no ecchi, no harem. Pure slow-burn romance.

## Outline lines must be scene-card ready (locked setting 24)
Every chapter line in story/outline/arc-N.md has: date | goal | conflict | payoff | hook | htype (question, threat, reveal or reversal) | pov | type, plus `card:` for fights. Rotate htype (never the same as the last 3 chapters; no run of 4). Make each hook pay off within 1-2 chapters, keep about three story questions open, put at most 2 new labels and 2 new world terms in one chapter, and size each line for 2000-2500 words at A1-A2 level. A skeleton line (about 60 words, no htype) is not ready: expand it before a batch reaches it.


ROMANCE (owner order 2026-11-30, permanent): every outline block (arcs 4-18) and every chapter line carries one romance stage per active pair, taken from story/bible/romance-plan.md (for example `romance: E3 Eden-Lysette, scarf`). Use the stage ladder; never invent a new pair without the owner's order. Run `python3 tools/romance_check.py` after each arc outline is written.

GENRES (owner decision 2026-11-30, binding): every arc outline must keep all eight genres in each window of ten chapters (story/bible/genres.md, genre-guard.json). Each outline line names its lead genre in `type:`. Horror is written only for battle and ambience.
