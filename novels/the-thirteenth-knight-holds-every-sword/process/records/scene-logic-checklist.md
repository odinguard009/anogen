# Scene Logic Checklist
Kind: RECORD | Owns: mandatory pre-write/revision checklist to ensure every scene beat has clear logic, canon, and reader comprehension | Not here: story canon -> input/bible/; prose rules -> input/rules/world-lock.md; chapter history -> summaries.md

Use this before drafting and in the four revision passes (owner order 2026-12-09: every event, placement, object and line of dialogue has a reason that the page shows, however small). Rule text: engine/writing-standard.md section I and the novel's world-lock section 23.

Revision passes: Pass 1 logic and cause (B, C), Pass 2 canon and props (D, F), Pass 3 staging and clarity (E), Pass 4 style and proofread.

## A. Scene Card (one block per scene; save as `process/drafts/cards/ch-NNN-logic.md` BEFORE drafting)
`python3 tools/scene_logic_check.py N` reads this exact shape. Every field is filled. "Present" and "Props" lines say `because <reason>; without: <what the scene loses>`. "without: nothing" means cut it (rule 40). The chain uses `->`.

```md
## Scene 1
- Purpose: plot | character | evidence | risk | relationship | setup-payoff (say which, in one line)
- Want: what the hero (or the viewpoint) wants in this scene, in one sentence
- Why now: the trigger (what in the previous scene or the world makes this happen now)
- Location and time: where, when
- Map: the opening picture in one line (place + one everyday comparison + where people stand + the one object that matters)
- Camera: whose eyes (one viewpoint per scene; a new viewpoint needs a scene break)
- Present:
  - Name at position, facing what, holding what because reason for being here; without: what breaks in the chain, a choice, a clue or a cost if this person is cut
- Props:
  - Object because why it exists in this place; without: what breaks if it is cut; used to do what (named once only if marked `plant: ch N`)
- Machine: the one device and its parts (max three, one name each, purpose and the visible cause of failure), or none
- Chain: trigger -> mechanism -> failure or success -> visible result -> consequence (or "none: why no mechanism")
- Dialogue: who speaks to do what (ask, order, hide, test, calm, bait, bargain)
- Close: states that change and are closed (door open -> shut, wings open -> folded, wire taut -> slack)
- Terms: system words that appear (mana, aura, tenet, job, class, orb tone) and the action that explains each
- Risk: what a first-time reader could misread
```

## B. Beat Justification Test (every beat/dialog/action, no matter how small)
For each beat, answer:
1. Who acts/speaks? (clear subject)
2. What do they do/say?
3. To whom/what? Where exactly? (clear object/placement)
4. Why now? (cause/trigger)
5. Why this method/object/word? (canon/practical/social reason)
6. What changes immediately? (result)
7. What must the reader understand?

8. Subtraction test (rule 40): delete this person, object or line. Does the chain, a choice, a clue, a cost or a relationship beat change? If not, cut it. "It belongs in this place" is a reason to stand there, not a job.
9. Attention test (rule 41): does it have its own sentence, description, name or explanation? Then it must act in this scene or be a marked plant. Ambient dressing gets a clause at most.
10. Patch test (rule 42): the fix for a missing reason may only use things already in the scene. A new object or bystander added to carry a hint is cut.

If any answer is missing: rewrite or cut the beat.

## C. Mechanical Scene Chain (required for fights, devices, magic, traps, travel, investigations)
Write the chain explicitly on the page:
- Trigger:
- Mechanism (how it works):
- Failure/success point:
- Visible result:
- Consequence:

No sudden success/failure without visible cause.

## D. Continuity / State Closeout
- [ ] Object states closed (opened/closed, drawn/stored, wings opened/folded, wire tight/slack, armor on/off).
- [ ] Two named items = two names shown when relevant.
- [ ] Pronouns/titles point to the right person.
- [ ] "Class" (school) not confused with "class" (power system).
- [ ] No unexplained prop (especially mana orb, wards, seals, wires, locks, weapons).

## E. Reader-Clarity Pass
- [ ] Reader can answer: who is here, where they are, what they are trying to do, why.
- [ ] Reader can picture positions/movement in important actions.
- [ ] Any canon/power term used is understandable from action + effect/cost.
- [ ] No info dump.
- [ ] Dialogue has intent (ask/answer/order/hide/test/comfort/threaten/bargain/etc.).

## F. Known Failure Patterns (must check)
- [ ] Wrong pronoun for known gender/title.
- [ ] Weapon/ability state left ambiguous (e.g., Exa wings open/folded).
- [ ] Power prop appears without location/function justification (e.g., mana orb).
- [ ] Mechanical setup unclear (e.g., wire/pulley/boat positions and cause chain).
- [ ] Character helps without reason/motivation.
- [ ] UK/US spelling drift (use US English per world-lock).

## G. Arc gate and scorecards (rebuild v5, owner order 2026-12-13)
An arc moves from beats (Gate B) to cards (Gate C) and is closed only when this gate passes. Production status words: BIBLE READY, ARC READY, CHAPTER READY, DRAFTED, REVISED, CANON CHECKED.
- **Gate B (arc beats):** arc question and answer; Eden's objective and misbelief; Lysette's own objective; cast goals and relationship changes; antagonist objective, information, resources and limits; world or institution change; clues planted and paid; cost and aftermath; quiet-life scenes; exit that makes the next arc necessary (outline/arc-N.md).
- **Gate C (chapter cards):** every outline row has the card fields (`date`, `id`, `goal`, `conflict`, `payoff`, `hook`, `htype`, `pov`, `type`, `romance`, `comedy`, `world`; `card:` for a battle) and the five planning fields `turn` (X -> Y), `thread` (main or A/B/C with open, hold, turn or pay), `reveal` (guard ids or none), `new` (names and terms the reader meets first; at most 3 names and 2 terms) and `stakes` (what is lost if the goal fails); `python3 tools/card_check.py` checks them; the logic card (section A) is written before drafting. `process/checks/rebuild_canon.py` checks the row fields.
- **Arc scorecard (score 0-2 each; pass 16/20, no 0 on 1, 2, 6, 7, 8):** 1 one clear dramatic question; 2 the antagonist has an aim and limits; 3 three characters change differently; 4 the world shown through several social layers; 5 quiet scenes where the time needs them; 6 the climax prepared by evidence and choices; 7 the outcome changes later options; 8 the arc keeps its own promise; 9 the next arc follows by cause; 10 the arc could not be cut without harm.
- **Before closing an arc:** the timeline reconciles (no unexplained jump over four months); every new mechanic is consistent; no major character vanishes without a reason; the reveal re-read is done (arc 1: ch 42 against ch 1-41); the evidence chain table in the arc file is paid or carried.

## H. Chapter card standard and chapter scorecard (rebuild v5)
- **The card (row + logic card) answers:** chapter id; date and Eden's age; one viewpoint (a new one needs a scene break); place and travel state; what the viewpoint character wants now; opposition; the turn; the outcome (success, failure, partial, costly); what the character believes or chooses differently after; one lived world detail; canon rules used; what is planted; what is paid off; continuity dependencies; the end hook (a question, a consequence or an emotional beat; not always a cliffhanger).
- **Battle card:** objective beyond "win"; terrain, light, weather, civilians; starting positions; communication limits; resources (stamina, mana, ammunition, healing, time); tactical phases and reversals; what each side can know; why the winner wins; cost and recovery; what changes after.
- **Chapter scorecard (0-2 each; pass 15/20, no 0 on causality, agency, rule consistency, continuity):** causality; character agency; emotional clarity; world integration; rule consistency; pacing; dialogue; continuity; consequence; ending.
- **Red flags (revise):** a rule appears only when the hero needs it; a villain explains the plan while captured; a battle won by an unmentioned ability; a nation shown by one costume or food; every opponent secretly evil; a wound or grief that vanishes; romance moved only by danger or jealousy; a policy change without enforcement or cost; the Hushborn can do anything but choose not to; the last victory fixes every social problem.
- **Revision order:** causality first, then agency, then rule consistency, then pacing, then prose.

