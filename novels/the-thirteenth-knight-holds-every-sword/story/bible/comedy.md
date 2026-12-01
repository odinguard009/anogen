# Comedy plan (reference)

## Rhythm
- A light chapter (type: comic or slice-of-life) every 5-8 chapters, plus small jokes inside serious chapters. Never inside a key emotional or tense scene; a light chapter may follow a heavy one to let the reader breathe.
- Each 50-chapter arc has 6-8 light chapters; a 25-chapter arc has 3-4. Arc 18 (801-835) is a warm slice-of-life finale trimmed to 35, with three weddings.

## Recurring comic engines
- The Argentine household: the Duke's disguises and ballads, Bertram and the Duke's tea war, Greta's ladle, Pim and Odessa's gossip intelligence.
- Discipline Committee raids: Lysette's attendance warrants, Eden's legal loopholes, the roof as contested territory.
- The Rooftop Garden Club: grows from one member to a ridiculous club (Felix, Seraphine, later Ishani) arguing over tomatoes.
- Seraphine's mission to make Felix laugh; Felix's literal answers.
- Ishani's dream pranks on Valerius; his formal complaints and memos.
- Landlord vs Tutor bickering through Eden (the Landlord is only a voice on the page until ch 199); Gorrath's thirteen voices; Form 13-B; Brandmeier's terror; Han's grandfather jokes; Kirana's sailor bluntness; the cooking club's explosions.

## Planned light chapters (examples; fill the rest by rhythm)
- Arc 1: 7, 14 (attendance raid), 19 (cooking club), 28 (Silverfell weekend), 35 (Wall rations), 42.
- Arc 2: 53 (garden club founded), 58, 69 (tourney betting), 76, 85 (Duke disguised at the academy), 93.
- Arc 3: 103 (Year 6 festival), 113, 119 (Ishani vs Valerius memo war), 127, 135, 147.
- Arc 4: 152, 164 (household after the reveal), 171, 181, 189.
- Arcs 13-15: see outline/arc-13.md to arc-15.md.
- Arcs 5-16: field kitchens, ship life, Heaven Gate's bureaucracy of relics, Tawanqar condor flights, the hosts' council dinner (532), a coalition snowball fight at the pole (571).
- Arc 18: alumni festival (805), the Duke "retires" for one day (810), cooking contest of three nations (818), the Pillars' farewell feast (824), three weddings (828, 830, 832), epilogue (835).

## Study notes from the reference novel (owner upload, 2026-11-30; patterns only, nothing copied)
- Dry reversal lines that cut an assumption: a short "No, wrong." after a question the reader half-expects to be answered. Use for Felix, Seraphine, Okoru, Merrow.
- Set up a grand claim, then drop it on something plain: "a weapon that is the best and the worst". Use in the police's or the Duke's grand speeches, then a plain answer.
- A helper with a comic side act (a rotund creature that entertains children; a sidekick who scratches its head). For us: the Duke's bear in slippers, Okoru's cat on the water barrel, Greta's ladle.
- A chorus of over-eager admirers, and the protagonist's grudging care for them. For us: the cadets and the boys at the gate, and Eden's counting of Rowan and Clara.
- The lead's outburst is a human sound, not a joke: "Man... This is way too hard!" For us it goes to Rowan or Felix. Eden never does it.
- Self-mocking names for effort ("revival training"). For us: Felix's names for his practice, Seraphine's hat drills.

## PERMANENT RULES (owner order 2026-11-30: solve the flat-feel problem for good)
Why it happened (audit of chapters 1-121 and the outlines): (1) no outline line carries a comedy plan (arc 2 and arc 3: 0 of 100 lines have `comedy:`); (2) the critic scored plain reading and battle only, never the smile; (3) nothing measured smile density, so the average (about 3 smile lines per chapter) went unnoticed; (4) the comedy plan above was never written into the outline lines the writer reads.

Rules, each enforced by a tool or a prompt:
R1. Every outline chapter line has a `comedy:` field naming who speaks the beat, the object or gag, and where in the scene. Use `comedy: none (tense chapter; dry aside after the danger only)` only for the battle, death and graft-horror chapters. Enforced by validate.py (WARNING per missing line, arc-1/2/3 files now; block-format outlines for arcs 4-18 must carry one comedy beat per block).
R2. Density: a non-tense chapter has at least 6 smile lines (measured by tools/feel_check.py); tense chapters at least 3. Any six consecutive chapters together have at least 18. Enforced by feel_check.py through validate.py (WARNING below 3 per chapter, window below 3 total today; raise to the 6 and 18 targets after the sweep).
R3. Comedy comes from the voices in story/bible/comedy-voices.json (canon characters only) and from the lexicon objects. Eden never has a comic voice; his line is one plain answer while others laugh. No new named jokes that the canon does not already hold (Duke's bear in slippers, Okoru's cat, Greta's ladle, Felix's almonds, Seraphine's hats, Rowan's bread).
R4. A comic beat is one to four lines inside an existing scene. It never adds a scene unless the outline marks the chapter `type: comic`, and it never sits inside a tense or grief moment (the Vault, the Wound, the graft horror, Lysette's blank page, the Hush reveals, Rowan's refusal, the first sitting's Theodora question). It goes before or after the key beat.
R5. Writer step: after drafting, run `python3 tools/feel_check.py N`. If the chapter is below its floor, add comic beats from R3 inside existing scenes, then re-run check_chapter.py and feel_check.py. Never pad.
R6. Critic step: confirm the outline's `comedy:` beat is realized in the text, and count one smile line the critic can quote. A missing beat is a failed chapter until fixed.
R7. Callbacks over new jokes: a running gag returns at most once every three chapters.
R8. The reference novel is studied for rhythm only (short deadpan answers after a grand claim; a helper's comic side act; overreaction met with a flat line). Its words, names and scenes are never copied.

Status (2026-11-30): rules R1 (validate WARNING, arcs 1-3), R2 (feel_check, WARNING), R3 (comedy-voices.json), and R5/R6 (prompts) are in place. The sweep over chapters 1-121 and the comedy field for arc 2 and 3 outlines are NOT done yet; they wait for the owner's order.

## NATURAL HUMOUR (owner order 2026-11-30: never forced, never cringe)
Test for every beat: would the character say this on that day, in that room, to that person? If the line exists only to be funny, cut it.
- Humour comes from what a person would really notice or say: a small mismatch, a habit, a practical complaint, a misheard word, a tired remark.
- One beat, plain words, then the scene moves on. No second joke on the same beat. No character explains his own joke.
- Do not put the wit in narration as a clever line. Narration stays plain; the laugh is in dialogue or in a concrete detail.
- No cute nicknames, no catchphrases, no "as a joke, mostly" set-ups, no characters trading quips in a row.
- Never make a serious character a clown to get a laugh. Okoru is dry, Ysolde is exact, Valerius is tired; their lines are funny only because they are true to them.
- Eden stays flat. Others react; he answers with one plain line, or none.
- Density is the floor (R2), not a quota to fill. Two natural lines beat five strained ones.

Examples (invented for this story; not from any reference novel):
FORCED: "Do walls get tired?" asked Felix. "Ask the wall!" said Okoru, and everybody laughed for a long time.
NATURAL: Felix leaned his shoulder on the stone and sighed. "This wall has been standing here since before my grandmother." Okoru did not look round. "Then it has earned a rest. Lift your elbow."
FORCED: Seraphine: "I have a joke about a hat!" Felix: "Oh, no." Seraphine: "Why did the hat cross the road?" (three lines of set-up for a joke nobody wants)
NATURAL: Seraphine: "My hat is missing a button." Felix: "It has never had one. That is what you said last year." She put the hat on anyway, a little crooked, and kept walking.
FORCED: The Duke bellowed a ballad about a nap, and the whole staff applauded, and Greta laughed until she cried.
NATURAL: The Duke began to sing. Greta put the ladle down on the table, very hard, and the song stopped halfway through a line.
