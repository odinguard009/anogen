# Plot audit ledger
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
| 29 | Chapter length band | AGENTS.md E4 (2000-2500, locked) | package: no word quota | factory lock E4/E7 | kept; owner may order a novel band | proposals R1 | check_chapter.py | MEDIUM | OPEN (owner) |
| 30 | Arc 1 chapter count | arc-1.md (44) | provisional | N8 | locks at the arc gate | arc-1.md | engine arc plan | LOW | WATCH |
| 31 | Pella Dunmore's loss | arc-1.md ch 3-8 | deaths policy asks for long foreshadowing | reveals.md policy | accepted: her meaning lands in arc 2; listed in planned deaths | reveals.md | read-through | LOW | WATCH |
| 32 | Hald on the old dock roof | archived old ch 74-75 | Hald is Pillar VII | stable canon | old prose retired | migration map | n/a | LOW | FIXED |

### Quality-gate record (rebuild v5)
Results of the gates run for the rebuild are logged in process/decisions.md (2026-12-13 entries) with the commit that holds them.
