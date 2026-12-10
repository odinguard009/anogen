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
