# Plot audit ledger
Kind: LEDGER | Owns: one row per chapter line: read, hole, fix, files changed (plot audit) | Not here: the chapter lines -> input/outline/arc-N.md; the security model -> input/rules/world-lock.md section 21
> NOTE (2026-12-17): Historical audit snapshot. Some items resolved by owner decisions on 2026-12-17; see process/decisions.md for final decisions.

Kind: LEDGER | Owns: one row per chapter line: read, hole, fix, files changed (plot logic audit) | Not here: the chapter lines -> input/outline/arc-N.md; the security model -> input/rules/world-lock.md section 21

| ch | read | hole | fix | files |
|---|---|---|---|---|

## Continuity register 2026-12-13 (rebuild v5; audit register)
Severity: BLOCKER, HIGH, MEDIUM, LOW. Status: FIXED (in the files), OPEN (needs the owner or a later arc), WATCH (a rule a later arc must keep). Authority order: owner decisions (2026-12-13 prompt and package) > stable canon > old prose > old outlines > assistant additions (PROPOSED).

| # | Item | Current source(s) | Conflict | Authority | Decision | Files affected | Validation | Severity | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Chapter total | novel.md N8, modules.json, series.md, validate.py | 600-1000 / 835 / 620 caps vs "no fixed cap" | owner | no fixed total; open bounds in config | novel.md, modules.json, series.md, brief.md note | rebuild_canon (retired plan stated live) | HIGH | FIXED |
| 2 | Chapter 1 opening | old ch 1 (roof only), old arc-1.md | owner orders a back-alley Veil opening | owner (doc 19) | ch 1 card with alley + rooftop | arc-1.md, world-lock 24b, brief.md | canon-facts pin; card fields check | HIGH | FIXED |
| 3 | Rooftop first meeting | brief ("noticed him in Year 5"), relationships.md | "first meeting, not reunion" | owner | first meeting on the roof; never spoke before | relationships.md, characters.md, world.md | canon-facts pin | MEDIUM | FIXED |
| 4 | Reader secret (stranger = Eden) | doc 19 vs N6 (Eden POV), public job "Black Lancer" | close-third on Eden would reveal him | owner (doc 19) + advisor | reveal at arc 1 ch 42; cut-away rule; declared job "Lancer" | novel.md N6, kits.md, systems.md, equipment.md, arc-1.md | reveal-guard eden_thirteenth; rebuild_canon row check | HIGH | FIXED (owner confirm R2, R3) |
| 5 | Eden's power limits | systems.md 15k, kits.md, equipment.md, brief.md (2026-12-02 "no limits") | owner now requires cost, range, counter, failure, aftermath | owner (2026-12-13) | limits table 15k; RETIRED no-limit lines | systems.md, kits.md, equipment.md, brief.md note | read-through; register | HIGH | FIXED |
| 6 | Sepiroth Gate vs Inead Conduit | systems.md 15/15g ("any weapon") | two mechanics for one thing; "any weapon" vs limited | owner + advisor | one mechanic through Inead; Conduit at Evrin | systems.md 15g, kits.md | read-through | HIGH | FIXED |
| 7 | Vault Cards | absent in repo | owner names a system that did not exist | owner | defined with lifecycle and edge cases; mechanism ADOPTED | systems.md, glossary.md, creatures.md, arc-1.md ch 17 | canon-facts pin; edge-case table | HIGH | FIXED (owner confirm R5) |
| 8 | Aster line | absent; Liora a Valkyrie, cover "extinct House Wren" | "dispersed, not extinct" | owner | Valkyrie-descended human line; Keepers; origin PROPOSED | characters.md, systems.md | rebuild_canon (extinct / last Aster) | MEDIUM | FIXED |
| 9 | Liora made Umra and Inead | characters.md (Inead reforged), systems.md (Umra Door gear) | Umra had no Liora work | owner | Liora's lattice in Umra; Inead interface | systems.md 15j/15g, kits.md, characters.md | read-through | MEDIUM | FIXED |
| 10 | Umra at Unbind | not in repo | owner: evolves at Unbind | owner | [Keeper's Mantle]/[Keeper's Lattice] at Evrin (arc 11) | systems.md, kits.md | read-through | MEDIUM | FIXED |
| 11 | Rowan's arms | systems.md, kits.md, equipment.md, combat.md, glossary.md, characters.md, appearance.md, techniques.md, creatures.md (Helio) | short sword + riot shield vs long spear + broad shield | owner | spear and shield everywhere | those files | canon-facts pins; grep "short sword" | HIGH | FIXED |
| 12 | Unbind placement | kits.md (201-350), systems.md | chapter window from the retired plan | owner | arc + trigger per person | kits.md, systems.md 14 | read-through | MEDIUM | FIXED |
| 13 | Warden Index | systems.md "no ranks" | owner anchors a public Top Ten / Top Hundred | owner | service index, not power; 4 anchors | systems.md, world-lock 24d | rebuild_canon anchors | HIGH | FIXED |
| 14 | Veyr Krov | absent | owner names him #8 | owner | LOCKED name and rank; Iron Bell Master PROPOSED | systems.md, groups.md, glossary.md | rebuild_canon anchors | LOW | FIXED |
| 15 | Volkhovar forces | world.md (Ice Legions, Frost Hand) | package Eight Banners | package (PROPOSED names) | Banners exist (ADOPTED), names PROPOSED, legions and Frost Hand kept | groups.md | register | MEDIUM | FIXED (R7 open) |
| 16 | Non-nations in world.md | world.md "National military/arms identity" | regions listed as nations | stable canon (14 nations) | list retired; dossiers by nation | world.md, groups.md | read-through | MEDIUM | FIXED |
| 17 | Aurelis "Sunward Guard" | world.md | same name as Rowan's shield | one-thing-one-name rule | Sanctuary Wardens | world.md, glossary.md, world-lock.json retired_names | setting audit | MEDIUM | FIXED (owner confirm R4) |
| 18 | Seraphine's kidnapping | timeline.md (PR 106, age 12, Frost Hand) vs secrets.md (age 15, Saltmoor, Ashen) | internal contradiction | timeline wins (its own rule) | secrets.md corrected | secrets.md | canon-facts pin kept | HIGH | FIXED |
| 19 | Police commissioner name | groups.md/kits.md (Beatrix) vs archived prose (Elara) | prose error | stable canon | Beatrix; prose retired | migration map | n/a (prose archived) | LOW | FIXED |
| 20 | Hushborn command | creatures.md (kinds only) | no command/relay limits | package (ADOPTED) | command and limits section; Hollow Marshals PROPOSED | creatures.md | read-through | MEDIUM | FIXED |
| 21 | Mana WMD | systems.md (nuclear: none) | no reason for no mana bomb | owner | Vein Recoil; Well Accord and Sable Basin PROPOSED | systems.md | canon-facts pin | MEDIUM | FIXED |
| 22 | Timeline to age 34 | timeline.md (to PR 125, age 31) | owner: end about 34 | owner | ledger to PR 128; skip rules | timeline.md | rebuild_canon ledger ages; canon_dates | HIGH | FIXED |
| 23 | Romance placement | relationships.md, romance-plan.md, romance-pairs.json (450/500/637) | quota-like chapter beats | owner | by arc; confession arc 12, engagement arc 13, wedding arc 16 | those files | canon-facts pins | MEDIUM | FIXED |
| 24 | Lysette's crush on Rowan | romance-plan (window to 128) | must mature naturally, no triangle | owner | outgrown by arc 2; Rowan kind | romance-plan.md, arc-1.md | romance_check windows | LOW | FIXED |
| 25 | Old outlines arcs 2-18 and old prose 1-96 | input/outline, output/chapters | conflict with the rebuild | owner | archived with migration map | output/archive/superseded-2026-12-13-pre-restart | layout; docs check | HIGH | FIXED |
| 26 | Plugin folder | tools/novel_checks.py read checks/, layout allows process/checks/ | novel plugins could not be both legal and loaded | factory bug | loader reads process/checks (and old checks/) | tools/novel_checks.py | test_tools rebuild_canon_tests | MEDIUM | FIXED |
| 27 | Calendar plugin archived by the reset | process/checks/canon_dates.py | factory tests import it | factory | restored; PR years to 128 | process/checks/ | test_tools canon_tests | HIGH | FIXED |
| 28 | Interim chapter numbers in guards | reveal-guard.json, romance-pairs.json (past arc 1) | from the retired plan | assistant | kept as safe interim guards; re-pin per arc | proposals R6 | reveal guard tool | LOW | OPEN (WATCH) |
| 29 | Chapter length band | AGENTS.md E4 (2000-3000, owner 2026-12-17) | package: no word quota | updated | resolved | proposals R1 | check_chapter.py/common.py | MEDIUM | RESOLVED (owner 2026-12-17) |
| 30 | Arc 1 chapter count | arc-1.md (44) | provisional | N8 | locks at the arc gate | arc-1.md | engine arc plan | LOW | WATCH |
| 31 | Pella Dunmore's loss | arc-1.md ch 3-8 | deaths policy asks for long foreshadowing | reveals.md policy | accepted: her meaning lands in arc 2; listed in planned deaths | reveals.md | read-through | LOW | WATCH |
| 32 | Hald on the old dock roof | archived old ch 74-75 | Hald is Pillar VII | stable canon | old prose retired | migration map | n/a | LOW | FIXED |

### Quality-gate record (rebuild v5)
Results of the gates run for the rebuild are logged in process/decisions.md (2026-12-13 entries) with the commit that holds them.

## Audit 2026-12-14 (owner order: audit all files; no chapter edits; advisor consulted four times in this session, before scope, after the checkers, after the draft table, and after the chapter read)
Checkers run read-only: validate (22 chapters, 0 errors), reveal_guard (0), canon_check (0), calendar_check (6 warnings: hook breaks ch 17->18, 18->19, 20->21), cast_check (0), romance_check (2 milestone notes), rhythm_check (16 warnings), setting_audit (0), novel_checks/rebuild_canon (0). The checkers pass and the story problems below still exist: the checkers do not test where a character's knowledge comes from.

| ID | Sev | Where | Finding | Who decides | Status |
|---|---|---|---|---|---|
| A1 | HIGH | process/engine.json, start.py | engine said next_chapter 1 and batch "running"; start.py NEXT said "write chapters 23-27" | mechanical | FIXED: HOLD set (owner 2026-12-14), batch stopped; owner must clear the hold |
| A2 | HIGH | tools (validate, rebuild_canon, canon_check) | all pass while story and canon problems stand; no check for knowledge source or retired pins | mechanical | OPEN: add checks after the owner's decisions |
| A3 | MED | output/books chapters-1-10 and 1-20 (epub, docx) | partial releases built from chapters with no writing order under the new canon (E9) | owner | OPEN |
| A4 | HIGH | output/chapters 1-22 | written outside the factory order (opencode iceman, on main) and not reviewed against rebuild v5 canon | owner | OPEN: keep, rewrite or archive |
| B1 | HIGH | Strent on the page in ch 2, 5, 9, 12, 14 (Hallowcrest) | The Tailor (as Strent) moves freely inside the school: signs files, takes the slip, signs the drain form. Same plausibility complaint the owner raised for Silverfell. Advisor advice: give the owner options; do not redesign | owner | OPEN: see R4 for chapter lines |
| B2 | HIGH | ch 14 ("Your mother must have sung that too"; he hums the lullaby); secrets.md:31 "knows the lullaby and the name Thornmere" | the Hush knows Eden is Liora's son and knows the forged name Thornmere (Ysolde's PR 86 identity). No source is written in knowledge.md | owner | OPEN |
| B3 | HIGH | timeline PR 104 vs yesterday's Saltmill fix | Wendell was the house physician for ten years (inside Silverfell), but the fix says the Tailor "cannot walk into Silverfell". The fix removed the one mechanism that explains B2 | owner | OPEN: my own error from 2026-12-14 |
| B4 | HIGH | ch 17 lines 157 and 161 | "not a key you can hand around" and "bound to one person" / "mana-keyed"; the new Vault Card rule says listed holders and the seal word | owner (rewrite order) | OPEN: chapter not edited |
| B5 | MED | reveal-guard.json first_allowed 425 and 183; romance pins | interim chapter numbers still gate reveals (R6) | mechanical after arc cards | OPEN (R6) |
| B6 | LOW | kits.md, systems.md:194, combat.md:99, appearance-guard.json | one-armed Harrow is described as "iron arm" in bible and banned in prose by the guard | owner (wording) | OPEN |
| B7 | MED | brief.md:43; glossary Liora line | stale chapter pins (600, 563, 588, 175, 425) | mechanical | FIXED (arc references) |
| C1 | MED | ch 19, 20, 21 | rhythm check: word counts 2006-2013 hug the 2000 floor (target 2100-2400); 16 rhythm warnings | owner (rewrite order) | OPEN |
| C2 | MED | ch 17->18, 18->19, 20->21 | calendar check: the ending hook is not picked up in the next chapter's first 12 paragraphs | owner (rewrite order) | OPEN |
| C3 | LOW | ch 22 | "a iron door" (lang_check did not catch it) | owner (rewrite order) | OPEN |
| C4 | LOW | romance-pairs / romance-plan | milestones not yet written (expected before the arc is written) | none now | NOTE |

Not checked yet: a line-by-line read of ch 1-22 for padding (the owner's "bertele-tele" point); the causal flow of each arc 1 card against the chapters written.

### Read-through of chapters 1-22 (2026-12-14, one read by the AI, read only, no chapter edited)
This is one pass by one reader. It is findings, not proof that nothing else is wrong.

| ID | Sev | Where (chapter line) | Finding | Who decides |
|---|---|---|---|---|
| R1 | HIGH | ch 2 end (Strent looks up at the observatory roof); ch 3 (Pella: "That boy on the observatory roof... Which one is he?") | The enemy knows Eden sleeps on the roof before any Veil has seen him. The page gives no source. The owner's surprise point breaks in ch 2-3, not only at ch 14 | owner (Hush knowledge, see B2) |
| R2 | HIGH | ch 6 (Veil Mrs. Pell's board: eleven calls to Hallowcrest, one "Answered"); ch 8 (the Veil waits at the lake store, the route is known) | The route and the school lines the enemy uses come from the exchange and the route board, but the page never says who handed the route to the Veil | owner |
| R3 | HIGH | ch 14 (Strent hums the lullaby: "Your mother must have sung that too"; "They stay in families") | Strent knows the lullaby. knowledge.md has no source. grep found no "Thornmere" in any chapter, so the name Thornmere is not on the page. secrets.md:31 says Strent knows it | owner |
| R4 | HIGH | Strent on the page in ch 2, 5, 9, 12, 14, 20 | The Tailor inside Hallowcrest signs files, takes the slip, and signs the drain form. Same plausibility problem the owner raised for Silverfell | owner |
| R5 | HIGH | ch 17 lines 153, 157, 161 | "mana-keyed", "not a key you can hand around like candy", "bound to one person": the old card rule. Owner order 2026-12-14 now says listed holders | owner (chapter rewrite order) |
| R6 | HIGH | ch 2 names the third student "Piers Lund", Year 5 (line 241); ch 13 lines 134-136 call him "Piers Holt", "the third missing first-year" | Name and year contradict. | owner (which name, which year) |
| R7 | HIGH | Hero side, no source shown: ch 18 line 243 "Lysette put the guest list beside the duty sheet" (the duty sheet was taken from the alley in ch 1, line 213, and no one in the chapters gets it back); ch 18 line 82 "the same eleven from the night roll" (the roll book has no eleven names, ch 3) | Lysette has a document the page never gives her | rewrite order (after the arc-1 evidence chain is checked) |
| R8 | MED | ch 19 line 140 "the same style in the boat-store report" | Eden cites a report he never read on the page | rewrite order |
| R9 | MED | ch 15 line 3 ("The Rangers, the city watch office his father worked for") | Canon: Rangers are forest and frontier scouts (world-lock line 47) or the Order of the Thorn under Defense (line 71). Not a city watch office | owner or rewrite order |
| R10 | MED | ch 15 (the pawnshop and station: Corby's statement is tagged to Felix; "Same name as—" is a non sequitur) | Corby's testimony is attributed to the wrong speaker in the sequence; the line is not clear | rewrite order |
| R11 | MED | ch 22 (mana-lock guns die in turn, a gun hangs in the air and drops at a man's feet, an iron lock opens at a touch, "graft marks... old metal lines") | Powers with no mechanism on the page; none of them is Door or Gate as canon defines them. "Graft marks" as metal lines conflicts with grafts being Hush flesh (groups.md, Gray Grafts) | owner (which powers are canon) then rewrite order |
| R12 | MED | ch 22 line 14 ("the shaft plan under the ball hall... where the gas would go") | "Gas" is not in systems.md or the arc-1 card (grep: arc-1 has only the row 22 "the ice house where the cell keeps its plan"). Check against the no-mana-bomb rule and the breach table | owner |
| R13 | MED | ch 22 (the hooded man "already knew another way in") | The knowledge source for the second route is not shown | owner (with R7) |
| R14 | MED | ch 12 (Lysette touches the lamp wire and sees the guard's hand; Witness shown as a private picture) | Canon (systems.md, Lysette's Tenet): Witness replays a place as ghost-light in the air, visible. The chapter shows a private memory with touch | rewrite order or canon note |
| R15 | MED | ch 16 (Valerius calls [Injunction] "his command tenet") | Kits (Verdict, around kits.md line 81-82) give Valerius the Tenet Verdict. Injunction is a Verdict skill | owner or rewrite order |
| R16 | MED | Paragraphs glued in ch 4, 7, 9, 11, 13, 14, 16, 17, 18, 19, 21, e.g. ch 7 line 27: "You again," she said. "Good morning," Eden said. "It is not a good morning." The same lines appear in commit a40ec75 (promotion of ch 1-20). Commit 2cad87d and d20aeb7 changed other lines in the same chapters | Two or more speakers share one paragraph; lines appear joined, which looks like a script or an automated join. Not yet known which commit did it. Do NOT repair with a script (E7). Owner decides when chapters are rewritten | owner, and check of a40ec75 |
| R17 | LOW | ch 20 line 73 ("Ysolde nodded. Ysolde nodded.") | Duplicated words | rewrite order |
| R18 | LOW | ch 22 line 17 ("behind a iron door"); about 12 whitespace-only lines in ch 22 | Typo and formatting debris (lang_check did not catch it) | rewrite order |
| R19 | LOW | the words "hated" or "hate" 46 times in 22 chapters; "one beat late" 7 times; "face stayed still" family 7 times | Verbal tics. The smile-one-beat-late is a Veil tell; the rest is padding | rewrite order |
| R20 | MED | ch 14 (the shoe-fainting gag: lines 9-73, 147-190, 325-331); ch 18 (lines 7-163 dance and spoon and ribbon gags, plot starts at 237); ch 19 (banter lines 7-67 and 259-300, clue at 92-152); ch 21 (escort argument lines 13-194, pencil beat at 198-260) | Padding before the plot. Owner's "bertele-tele" point is supported by these lines | rewrite order |
| R21 | INFO | ch 1, 3, 6, 8, 12, 15, 22 | Veil fights are clear and carry a cost; the first-use rules hold in most scenes | none |

Story flow (arc-1 cards vs chapters 1-22): the chapters follow the card order (alley, roof, Veil at the exchange, route draw, lake store, Tailor hunt, warrant, ball prep, ice house). The weakest links are R1-R3 and R7 (how the enemy and the hero know things), R16 (the text itself), and R20 (padding). Chapters 23-44 are not written.

## Retired facts table (2026-12-14, one pass; guarded by process/checks/rebuild_canon.py RETIRED list)
| Old fact | Canon now | Where it was fixed |
|---|---|---|
| Strent is the Tailor; Tailor wears Strent | Strent is innocent; a forger copies his hand | bible characters, creatures, kits, secrets, world; outline arc-1, reveals |
| The Tailor hunts Liora's boy; sends regards | The Hush regards Eden as unrelated to the Black Reaper and the Thirteenth Vigil; the council wants the essence but not who carries it | creatures 329, groups 72, arc-1 header, arc-11, world-lock |
| Tailor's lullaby / hums | no Tailor lullaby | arc-2 plants, reveals |
| Wendell is a body the Tailor wears | Wendell is a cell member who turned and warned the Duke | characters 105, timeline PR 104, secrets |
| 31 or dozens of Veils killed | over two hundred in five years | groups, arc-1, world-lock, characters |
| Piers Holt (first-year) | Piers Lund, Year 5 | arc-1 row 13 |
| Vault Card as address and contract; mana-keyed; bound to one person | a storage key; listed holders plus seal word | systems, glossary, world-lock, canon-facts, arc-1 row 17 |
| Rangers as city watch | scouts (world-lock section 4) | arc-1 row 15 |
| Gas in the ice-house plan; black powder under the hall | cracked mana stones (systems, what still exists) | arc-1 rows 19, 22, 23 |
| Umra or Exa named before ch 42 | not named (hidden label) | arc-1 rows 6, 26, 42 |
| Eden's armor with Tolls | Umra has no Tolls; Raiments do | systems primer item 3, arc-1 rows 6, 37, 42 |
| 600-word battle minimum | 500 action words, no maximum | engine, tools, AGENTS E12 |
| Chapter pins 600, 563, 588 | retired (Pillar schedule by arc) | brief, proposals P22 (history) |
| Duke interlude as ch 30 | ch 30 is Clara's (v6) | characters 72 |

Open (not yet done, honest list): techniques.md first-use ledger and romance-pairs arc-1 milestones are not yet resynced to v6; timeline.md has no "why Wren is safe" section, though characters.md refers to it; world.md:205 "the Tailor stole Clara" is not checked against the Tailor's location; whole-file reads of timeline PR 83-112, series.md and the arc 2/3/6 headers were not done in this pass.
