# Migration map and retired-material index (rebuild v5, owner order 2026-12-13)

This folder holds everything the rebuild retired. Nothing here is canon. A retired element returns only through a new arc file (input/outline/arc-N.md), with its plants named there. The register of changed facts is input/rules/world-lock.md section 24.

## 1. Old prose, chapters 1-96 (chapters/)
Decision: RETIRED as a whole. Reason: the new Chapter 1 (back-alley Veil opening), the reader secret (the reader must not know Eden is the Thirteenth before arc 1 ch 42), Rowan's new arms, and the new arc map change too much for targeted revision. The prose is kept for reuse of scenes and lines.

| Old chapters | Content | Decision | Reuse in the new plan |
|---|---|---|---|
| 1 | Roof garden, the handkerchief, first meeting | REUSE (scene) | new ch 1 scene 2; the prose of the roof is a strong base (no Eden-as-Vigil content) |
| 2 | first school day under Lysette | REUSE (beats) | new ch 2 |
| 3 | first Vigil job in Eden's view (exchange Veil) | RETIRE | breaks the reader secret; the exchange-line idea moves to new ch 1 and 6 from other viewpoints |
| 4-23 | lanterns, boat-store, statements, Ball preparation | REUSE (beats) | new ch 4-23 keep the backbone (call list, missing students, Ball); every Eden-view Vigil scene is cut or moved to another viewpoint |
| 24-26 | the Ball, the roof, "Were you up here the whole time?" "No." | REUSE (lines) | new ch 24-26 |
| 27-30 | finals; Silverfell with the Duke | REVISE / MOVE | Silverfell and the Duke move to arc 6 (Argentine identity is not shown to the reader in arc 1) |
| 31-50 | the Winter Rotation, the cistern Choir, the garrison Veil, the Mawgate Night | REUSE (beats) | new ch 31-44; the reader reveal happens at new ch 42 |
| 51-96 | arc 2 of the old plan (Lists, ledgers, Lanternhouse, warehouse raid) and arc 3 openings | RETIRE / MINE | material for new arc 2 (The Inheritance Docket); note the prose named the police commissioner "Elara Hollen", which is wrong (canon: Beatrix Hollen) |

## 2. Old outlines (input-outline/)
| File | Decision | Where its useful parts went |
|---|---|---|
| series.md (18 arcs, 835 chapters) | RETIRED | input/outline/series.md (16 arcs, no cap) |
| arc-1.md (old) | RETIRED | input/outline/arc-1.md (rebuilt) |
| arc-2.md to arc-18.md | RETIRED | input/outline/arc-2.md to arc-16.md (beat sheets); events mapped by content, not by number |
| reveals.md (by chapter) | RETIRED | input/outline/reveals.md (by arc) |
| pacing.md (old arc 1) | RETIRED | input/outline/pacing.md (new arc 1) |
| epigraphs.md (keyed to old chapter numbers) | REVISED | input/outline/epigraphs.md (only ch 1 keyed; the rest unplaced) |

## 3. Retired rules and facts (from input-snapshot/)
| Retired | Replaced by |
|---|---|
| 600-1000 chapters; 835 plan; arcs of 25-60 (novel.md N8, modules.json) | no fixed total (N8) |
| "Eden has no mechanical limits" (2026-12-02; systems.md 15k, kits.md, equipment.md, brief.md) | limits table in systems.md 15k |
| Unbind first-unlock chapters 201-350 | arc and trigger (kits.md) |
| Rowan's short sword and riot shield | long spear [Oris] and broad shield [Sunward] |
| Eden's public job "Black Lancer" | declared job "Lancer" with an academy lance (owner confirm pending) |
| "No ranks" read as "no public index" | World Warden Index (systems.md) |
| Aurelis "Sunward Guard" | Sanctuary Wardens (owner confirm pending) |
| world.md list of regions named as nations | groups.md "National forces" |
| Seraphine "at fifteen, Saltmoor, Ashen cell" (secrets.md) | timeline: PR 106, age 12, Frost Hand, Argentine lodge |
| world-lock 21d breach table for the old arc 1 | outline/arc-1.md section 6 |
| reveal ladders by chapter (secrets.md, reveals.md, systems.md, kits.md, creatures.md) | by arc (reveals.md) |
| style/techniques.md first-use ledgers for the old drafts | new arc 1 ledger |

## 4. Dependencies checked
Tools that read chapter numbers: reveal-guard.json (interim numbers kept; re-pin per arc, proposals R6), romance-pairs.json (arc 1 milestones re-pinned; later interim), canon-facts.json (pins updated), validate.py (arc size policy now open bounds), engine.json (arcs reset). No production script reads this archive.
