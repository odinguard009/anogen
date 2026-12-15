# Battle rules (engine rule B1; owner orders 2026-11-26 and 2026-12-01; applies to every novel)
Fights must be clear, long enough and a climax. Part 1 is the clarity contract, part 2 is the craft (length, phases, cost). Where they disagree on length, part 2 wins. Novel-specific words (power names, a label cap) live in the novel's `input/rules/world-lock.json` and novel.md, never here.

# PART 1. CLARITY
Owner's complaint: fights are confusing and do not feel cool. Cause: no map, mechanics explained late, long action sentences, too many actors, no visible peak. This contract is the permanent fix. The scripts are only a supporting guard (they count sentence length and crowding; they cannot tell if a fight is clear). The fight card is the real fix.

## 1. Fight card (before the action, 3-4 plain sentences, in narration or in the writer's notes and obvious on the page)
- PLACE and POSITIONS: where everyone stands (left/right/behind, step distances), light and shadow.
- OPPONENT: what it is and what it can do.
- STAKES: what is lost if the hero fails.
- CLOCK: how long, or what is about to happen.
The outline line of every battle chapter carries `card: place=...; foe=...; stakes=...; clock=...; beats=bait>ahead>turn>finish>witness; new=one mechanic`.

## 2. Beat order (mandatory)
bait (the hero lets the enemy see a weakness or a plan) -> enemy ahead (the enemy looks like it is winning) -> hero turns it (the setup the reader SAW pays off) -> clear finishing move (one picture) -> witness reaction (someone sees, flinches or says one line).
Show the setup, surprise with the result: never hide what the hero is doing; hide only what it will cost the enemy.

## 3. Limits
- At most 3 active characters per scene; others are named only to be placed (behind the wall).
- At most 1 new mechanic per scene, stated plainly at or before use as: what is seen, what happens, what follows (see the novel's power rules).
- Action sentences: one action each, about 12 words, never over 25.
- Never "something happened out of sight": the reader sees the cause of every result.
- Cool comes from a distinctive object or sound, a confident enemy, and witness reactions. The hero stays flat.

## 4. Self-test (writer; the advisor may repeat it)
From the text alone, write the positions and the five beats in five lines. If a line cannot be written, the fight is not clear: rewrite it. Self-score below 8/10 = FAIL, rewrite the scene.

## 5. Guard (tools/check_chapter.py `battle_check`)
For chapters marked `type: battle` in the outline: action sentence mean > 14 words, more than 2 action sentences of 25+ words, more than the label cap in world-lock.json (`label_caps`) of a named power label, missing `card:` in the outline. ERROR for every chapter (owner order 2026-11-29: production restarted).

# PART 2. CRAFT (length, phases, cost)
Owner's complaint: battles are too short and anticlimactic. Part 2 adds LENGTH, PHASES and COST on top of part 1.

HONEST NOTE ON SOURCES: the five samples below were analysed from the AI's memory of the works, not by watching them again (an AI here cannot watch video). They are structural patterns, not quotations. Do not copy scenes; use the shape. The owner may replace a sample by naming another.

## 1. Five reference fights and what each one teaches
1. **Garo (the 2014 series, the title knight vs a Horror).** A fixed clock (the armor can be worn only a short time) and a clear rule for the hero's power. The armor-up is a short ritual that the reader waits for. The finish is one clean sword stroke after the clock was shown running down. Lesson: show the clock, make the power visible, let the finish be one image.
2. **Jujutsu Kaisen (Gojo against Toji in the school-trip flashback, and Sukuna against Mahoraga).** The strong fighter is beaten by a rule he did not know (Toji has no cursed energy, so Gojo's defence does not see him). The fight is a chain of rule discoveries: each exchange shows one new rule and one new price. Lesson: every phase reveals one rule; the hero's worst moment comes from a rule he did not know.
3. **Bleach (Ichigo against Byakuya at the Soul Society).** A long duel in labelled steps: first contact (the gap in skill), the first power-up (not enough), the second (still behind), the wounded hero, and the win that costs him. Between steps there are short talks that state what each man wants. Lesson: a duel can run long if every step changes who is ahead and the talk says why it matters.
4. **ufotable, Demon Slayer (Rengoku and Tanjiro against Akaza on the train).** The stakes are people in the train cars (a clock and a reason). The enemy is confident and talks. The hero's turn is a decision made in a moment of strain, not a surprise power. The loss at the end is the emotional peak, and the aftermath is quiet. Lesson: stakes you can see (people), a confident enemy, a decision as the turn, and a quiet aftermath after the noise.
5. **ufotable, Fate/stay night (Archer against Shirou, and Saber against Lancer in Fate/Zero).** Every blow changes the place (floor cracks, walls fall). Two ideas fight as much as two bodies; the winner is the one whose idea is tested and holds. Lesson: the arena changes with each exchange, and the fight answers a question about who the hero is.

## 2. The set-piece shape (every major battle)
Use these phases in order. Each phase is at least one real paragraph of action.
1. **Fight card** (place and positions, foe, stakes, clock), 3-4 plain sentences, before the first blow.
2. **Probe**: a short first exchange that shows one rule of the enemy or the hero.
3. **Escalation**: the enemy shows a second ability and the hero loses ground. A real cost is paid here (a wound, a broken tool, a lost position, a hostage).
4. **Low point**: the hero is nearly beaten. The reader must see WHY, from rules already shown.
5. **Turn**: the hero uses a setup the reader SAW earlier (an object, a place, a habit of the enemy). Never a new power from nowhere.
6. **Finish**: one clear picture. Slow it down: charge, release, impact, in one connected paragraph of three or four clear sentences (no one-line drip). Name the technique with its **[Name]** label if it has one.
7. **Witness**: someone sees it and reacts in one line.
8. **Aftermath**: sound drops, the ground and the people show the price (damage, wounds, silence). One plain change for the story: what is different now.

## 3. Length rules
- A major battle chapter has at least **500 words of action** (owner order 2026-12-14; was 600, was 900 before 2026-12-08) (paragraphs that are mostly actions), at least **5 distinct exchanges**, and a finish paragraph block of at least **120 words**. Dialogue and quiet beats may fill the rest of the 2000-2500 words, but the fight is not summarised.
- A major battle may run **two or three chapters** (a battle arc). Each chapter ends on a reversal or a cost, never on a rest. The outline marks them `type: battle` with a `card:` line that also carries `phases=probe>escalate>low>turn>finish>aftermath; cost=...`.
- A minor fight (a skirmish, a duel on the way) may be shorter, but it still shows a probe, a turn and a finish.
- Never: "He won in two sentences", a fight told after it ended, a result with no visible cause, a foe that gives up without paying anything.

## 4. Cost and place
- Every battle leaves a cost the next chapter must carry (an injury, a lost relic, a changed alliance, a damaged street).
- Every exchange changes something in the place. Name the sound, the light and the ground after each blow.
- The hero stays flat (the camera never enters his feelings); the weight comes from objects, bodies, sound and the witnesses.

## 5. Checks
- `tools/check_chapter.py` `battle_check` (every chapter): action words below 500 (no upper limit), fewer than 5 exchanges, missing `phases=` or `cost=` in the outline card.
- A `battle_clarity` self-score below 8/10 fails the scene; an anticlimax (no turn, no cost, a finish under 120 words) is an automatic FAIL.

## 5. Named techniques and battle length (owner order 2026-12-01; permanent)
- Every exchange in a battle uses a named technique when the fighter has one. The technique is written in bold brackets with its label (**[Name]**), and at first use it gets a full description: what it looks like, what the body does, what it does to the target, and its limit (first-use rule, systems.md section 13). Techniques are the spectacle; a battle is not only "he swung".
- Gear and abilities are named too. Every knight has named armor that covers the whole body at once, named weapons and a named ability (bible/kits.md). Battles show those names when they act.
- Battles are long. A major battle runs at least two chapters and up to three (section 3). Each chapter of a battle ends on a reversal or a cost. A battle's chapters must not be summarised in one line; the phases of section 2 are each a real paragraph.
- Length of one chapter stays 2000-2500 words (novel rule E4, owner's plain words only). Longer battles come from more chapters, not from longer chapters.
- The outline of every battle chapter carries `phases=...; cost=...` (section 3) and a `card:` line. A battle with a named technique in each phase is the default; a fight without one is a skirmish and must be short.

## Part 3: gear, aura, wings and clarity (owner order 2026-12-15; applies to every novel with armor and winged or folding gear)
1. Armor is dark-fantasy plate: jagged, layered, thorned, with a long cloak that frays at the edge, one colour and one pattern per fighter, a light line in the seams. Describe the full look once (the first time a viewpoint sees it), then use short signs: the seam light, the frost, the cloak. It must look cool, never cute.
2. Aura at the moment armor is called: the plates come in one beat, and the place around the wearer changes: the light dims, the lamps lean, frost whitens the ground, the air is cold, the shadow stretches. Show it once per scene, then one short sign.
3. Folding gear (wings, flaps, shields that open): name the owner every time ("the lance's wings", "Exa's wings", never a bare "the wings"), say the moment they open, and the next sentence after the blow says they have folded. Gear that cannot attack while open must be shown closed before the thrust.
4. Every action sentence has one actor, one tool, one target part, one result. Name real body parts (head, throat, chest, left arm, wrist, knee). No figure of speech for a body part or a fighter. Say where each fighter stands at the start and after every move that changes the ground.
5. Veil baits: play the victim as real for a full beat (fear, hope, a plea) before the tell; the twist lands only if the reader believed her.
6. Checks: `tools/battle_check.py` (gate step) blocks a wing without an owner, wings left open, a thrust through open wings, armor with no aura sign and body-part figures.
