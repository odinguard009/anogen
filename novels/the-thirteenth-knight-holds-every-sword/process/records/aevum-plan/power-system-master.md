# Power System Master (Aevaseed-Centric, v4 Draft)
Kind: WORK | Owns: master power-system tables (Aevaseed poros utama) | Not here: active canon locks -> input/rules/world-lock.md; active bible -> input/bible/*; chapter prose -> output/chapters/
Status: DRAFT RECONSTRUCTION (detail-complete planning reference). Must be reviewed then locked into bible/world-lock before chapter retrofit.
Sources: aevum-plan/readme.md, input/bible/systems.md, input/bible/kits.md, input/bible/glossary.md, input/bible/combat.md, input/bible/equipment.md, input/rules/world-lock.md, owner direction (2026-12-26).

## 0) Core Principle (non-negotiable)

| ID | Principle | Rule |
|---|---|---|
| PSM-001 | Aevaseed is the main axis | Every active power (attack/defense/heal/sense/move/domain) comes from the character's Aevaseed. |
| PSM-002 | Gear is support only | Weapon/armor/spirit beast/item/Vault Card are conduits/support that stabilize, shape, aim, extend, store, or protect Aevaseed use. Gear has no independent power without the user. |
| PSM-003 | Name-call identity | Aevaseed is called by name when used seriously (Bleach-like call). The name focuses will/mana/aura into effect. |
| PSM-004 | ID + Infinity Dendrogram blend | Aevaseed gives named identity/manifestation (Bleach); jobs/classes/skills/tiers/gear loadout give role progression and tactical constraints (Infinity Dendrogram feel). |
| PSM-005 | Cost always exists | No permanent per-use price by default. Normal costs: mana, stamina, focus, heat/cold/Chill, recoil, exposure risk. |
| PSM-006 | No lore dump | Power is explained through action, consequence, and concrete limits. |

## 1) 3-Type Taxonomy (locked concept)

| ID | Type | Code | Essence | Primary effect | Typical use | Limits/costs | Strong against (situational) | Weak against (situational) |
|---|---|---:|---|---|---|---|---|---|
| TYPE-001 | Wrought | W | Manifest / forge / shape | Creates or shapes force/object/edge/construct | blade, strike, construct, weapon-form | high mana on large forms; focus to hold shape | raw form clash, direct break | drain, sustain battles |
| TYPE-002 | Convey | C | Flow / move / send / shift | Moves force/body/object/signal/trace | step, swap, route, projectile, trail, relay | mis-aim, overstep, disorientation | static defense, slow targets | bind/seal, sensory overload |
| TYPE-003 | Bastion | B | Hold / seal / steady / protect | Holds, shields, stabilizes, seals, rules space | wall, guard, heal-stabilize, ward, command hold | low mobility while sustaining; stamina drain | burst damage, collapse | bypass/misdirection |

Hybrid rule: 1 primary type + optional secondary. Primary always declared in inventory.

## 2) Power Layers (Call / Unbind / Overbloom)

| ID | Layer | Name format | When | Activation | Output | Cost | Visibility | Status |
|---|---|---|---|---|---|---|---|---|
| LYR-001 | L0 Dormant | Aevaseed exists unnamed in effect | before training/awakening | passive | minimal trait | none/small | hidden | baseline |
| LYR-002 | L1 Aevaseed Call (Base) | 1 unique word (`**[Aevaseed: Name]**` or call line) | Arc 1+ (after intro) | call name + aura sign + mana focus | base signature effect | mana/stamina/focus | can be shown naturally | DRAFT TO LOCK |
| LYR-003 | L2 Unbind (Peak) | 2 unique words (`**[Unbind: Name]**`) | arc-locked trigger only | real-stakes conviction + chant 1-3 lines + name | full release / big domain effect | heavy drain/fatigue/risk, no permanent per-use price | major scene only | LOCKED by arc |
| LYR-004 | L3 Overbloom (Over-limit) | 3 unique words (`**[Overbloom: Name]**`) | post-Unbind mastery, extreme condition | overdrive trigger + name | evolved/bloomed effect beyond safe limit | severe backlash (aura burn, Chill/bleed/faint, cooldown) no permanent per-use price default | forbidden early | **LOCKED: no on-page CH 1-100** |

Call format (scene): `Call -> aura sign -> effect -> limit/cost -> consequence`.

## 3) Gear Integration Matrix (support only)

| ID | Gear class | What it does for Aevaseed | Cannot do | Example |
|---|---|---|---|---|
| GIM-001 | Weapon | Channels shape/direction/range of Aevaseed | cannot generate Aevaseed by itself | [Exa] channels thrust/Shadow Reach; [Rill] channels shot bind |
| GIM-002 | Armor | Stabilizes body, protects during output, anchors aura | cannot replace Aevaseed source | [Umra] guards shadow output; [Crimson Bastion] anchors dawn line |
| GIM-003 | Spirit beast | Mobility/sense/partner relay/load sharing | cannot replace user will | [Corvine] route mobility; [Vesper] sense relay |
| GIM-004 | Item/tool | Storage, focus, utility, access | cannot create power alone | [Vault Card] stores/accesses; [Nyn] channels name read |
| GIM-005 | Vehicle/mount gear | Positioning and carry | not core damage source | Helio/Grisk/Brann role |
| GIM-006 | Vault/Divine interface | Access route/copy-manifest per rule | not public free power | [Vacuss Door], [Inead]-Sepiroth link (secret) |

## 4) Per-Character Master Table (main/major)

| ID | Character | Aevaseed (1) | Type | Call effect (base) | Signature move(s) | Weapon support | Armor support | Spirit/item support | Cost/limit | Unbind (2, arc) | Overbloom (3, locked draft) |
|---|---|---|---:|---|---|---|---|---|---|---|---|
| PSM-C-001 | Eden Aster Argentine (Eden Wren) | Evrin | W/C | shadow edge/route/seam read | [Shadow Reach], [Gold Bolt], Seam Cut, Wing Catch | [Exa] (thrust/route), [Inead] (cut/bolt/seam) | [Umra] (guard) | [Corvine], [Vacuss Door]/Vault (secret) | mana+Chill+focus; no-witness only; overuse faint/bleed risk | Evrin Veythrun (11) | Evrin Veythrun Dusk |
| PSM-C-002 | Lysette Maren Hollen | Auda | C/B | witness trace/replay/bind evidence | Recall Step, Pin, Citation, Witness | [Rill], [Tollis] | [Sablerune Coat] | [Vesper] | needs trace/condition; headache/mana drain | Auda Serenith (3) | Auda Serenith Witness |
| PSM-C-003 | Rowan Tallis | Tirra | B/W | dawn light barrier/push | First Light, Dawn Wall, Noonbringer | [Oris], [Sunward] | [Crimson Bastion] | [Helio] | weak when hungry/cold/exhausted; stamina drain | Tirra Eldrune (4) | Tirra Eldrune Dawn |
| PSM-C-004 | Clara Belmont | Ressa | B | stabilize/heal/green line | Stitchless Heal, Green Line, Wellspring | [Mora] | [Mirrorbloom Robe] | [Thistlehare] | cannot revive dead; pain echo/mana drain | Ressa Mirenne (4) | Ressa Mirenne Bloom |
| PSM-C-005 | Felix Ashgrove | Vant | C | path/trail/sense lock | Back-Trail, Snare Line, Osk, Long Trail | [Nera] | [Greenwild Hood] | [Murk] | needs fresh trace/condition; tunnel vision | Vant Oeluri (6) | Vant Oeluri Trail |
| PSM-C-006 | Seraphine Aurenmark | Vael | C | swap/decoy/attention split | Switcheroo, Curtain Call, Thread Tie | [Liss] | [Scarlet Mimic] | [Rusk] | disorient/mana drain; exposed by honest light | Vael Sarrowen (8) | Vael Sarrowen Mask |
| PSM-C-007 | Valerius Aurenmark | Esk | B/W | verdict/bind/command pressure | Injunction, Sentence of Silence, Writ of Binding | [Kest] | [Iron Edict Plate] | [Gallow] | must declare clearly; binds self too | Esk Thorvane (5) | Esk Thorvane Verdict |
| PSM-C-008 | Ishani of Saravant | Ilm | C/B | sleep/dream door/calm | Lullaby Line, Paper Door, Dream Ink | [Veth] | [Lullaby Shroud] | [Thalin] | sight/consent limits; mental drain | Ilm Soravine (10) | Ilm Soravine Dream |
| PSM-C-009 | Duke Aldous Argentine | Durn | W/B | iron sentence/command | Ninth Bell, Sevar's hush, warrior charge | [Garr] | [Sevar] | [Grisk] | must declare target/deadline; body strain | Durn Kessarin (6) | Durn Kessarin Iron |
| PSM-C-010 | King Theodric IV | Orrin | B | oath ward/lawful cut | Paladin ward, Tamu draw | [Tamu] | [Crown Stagplate] | [Eilen] | lawful condition required | Orrin Caldwyn (14) | Orrin Caldwyn Crown |
| PSM-C-011 | Ysolde Lisle | Cathra | C | read/seal/restore name | Card Line, Blank Card, name read | [Nyn] | [Starfall Cloak] | [Sensu] | consent/ethic boundary; fatigue | Cathra Ivenmere (7) | Cathra Ivenmere Name |
| PSM-C-012 | Tesfane Okoru | Hesk | W/B | pull/hold/rescue force | Iron Fist, Thread Line, Undercroft Pull | [Tuun] | [Undercroft Mail] | [Brann] | one-arm strain; load limit | Hesk Morgaun (9) | Hesk Morgaun Hold |
| PSM-C-013 | Hildegard Ostwald | Mirren | B | ward/rule/room hold | Ward, Dry Sentence, Orb Lamp | [Iri] | [Ward-Glass Robe] | [Nocte] | one-room scale limit; focus drain | Mirren Sallowine (9) | Mirren Sallowine Ward |
| PSM-C-014 | Hiraga Ren | Osen | W | honest cut on false thing | Kage cut, Still Line, Honest Cut | [Kagehira] | [Kagehira Lamellar] | [Karasu] | cannot cut people; moral load | Osen Aruvane (7) | Osen Aruvane Edge |
| PSM-C-015 | Irina Tovar | Ulva | C/B | ground/body trace read | Ground Read, Last Step | ward-tags/tools | [Ward-Tag Coat] | [Sten] | ground must retain trace; grief/fatigue | Ulva Dremmar (8) | Ulva Dremmar Ground |
| PSM-C-016 | Sigrun Vold | Frenna | B | winter wall/hold line | Winter Wall, Shield Hold | [Isen] | [Runeshield Plate] | [Rost] | low mobility while planted; stamina | Frenna Skorvald (9) | Frenna Skorvald Winter |

## 5) Squad/support draft table (needs owner lock)

| ID | Character | Aevaseed (1 draft) | Type | Base call effect (draft) | Gear support | Unbind | Overbloom | Status |
|---|---|---|---:|---|---|---|---|---|
| PSM-D-001 | Piers | Pip | C | signal/route ping, fast coordination mark | [Tollis], bell/tool | TBD | LOCKED | NEEDS OWNER LOCK |
| PSM-D-002 | Mira Vale | Myn | C/B | pattern lock, recall thread | ledger/pen/lens | TBD | LOCKED | NEEDS OWNER LOCK |
| PSM-D-003 | Tomas | Bram | B | brace/carry/hold line | pack/shield tool | TBD | LOCKED | NEEDS OWNER LOCK |
| PSM-D-004 | Sera | Lio | C | quick step/evac route | light gear/boots | TBD | LOCKED | NEEDS OWNER LOCK |
| PSM-D-005 | Oren | Joss | W/B | latch/pin/brace structure | tools/gauntlet | TBD | LOCKED | NEEDS OWNER LOCK |
| PSM-D-006 | Beatrix Hollen | Cuff | B | bind/writ pressure | mana-lock pistol | none | none | master draft |
| PSM-D-007 | Gideon Valdis | Wall | B | barrier line/hold | shield | none | none | master draft |
| PSM-D-008 | Rosalind Mereaux | Tide | C | current/sign/route | cutlass | none | none | master draft |
| PSM-D-009 | Fennick Ashgrove | Mark | C | wind-mark/track | bowgun | none | none | master draft |
| PSM-D-010 | Cyprian Vey | Glyph | W/B | ward glyph/contain | staff | none | none | master draft |
| PSM-D-011 | Agnete Rosk | Mercy | B | triage/stabilize field | halberd | none | none | master draft |
| PSM-D-012 | Matthias Kord | Gale | C | sky route/strike | spear | none | none | master draft |
| PSM-D-013 | Helene Varga | Load | B | supply route/hold | hammer | none | none | master draft |
| PSM-D-014 | Piet Okafor-Dunst | Forge | W | forge/earth lock | rifle/tool | none | none | master draft |

## 6) Combat disclosure / usage rule (Aevaseed-visible)

| ID | Rule | Requirement |
|---|---|---|
| PSM-R-001 | Show source | Name Aevaseed/call when power matters. |
| PSM-R-002 | Show sign | Aura/heat/cold/light/shadow/sound sign appears. |
| PSM-R-003 | Show effect | One concrete effect on target/space/body. |
| PSM-R-004 | Show cost | Mana/stamina/focus/Chill/injury risk shown. |
| PSM-R-005 | Show conduit | Gear/spirit used as conduit, not source. |
| PSM-R-006 | Keep secret constraints | Eden secret gear only no-witness/private/Vigil. |
| PSM-R-007 | No early Overbloom | Overbloom never shown before lock/window. |
| PSM-R-008 | No filler | No repeated callout without new consequence. |

## 7) Integration checklist (before chapter retrofit)

| ID | Check | Target |
|---|---|---|
| PSM-CHK-001 | Lock Aevaseed 1-word names for all appearing mains | kits/systems/glossary/world-lock |
| PSM-CHK-002 | Lock call format and bracket rule | style/techniques + rules |
| PSM-CHK-003 | Lock Overbloom definition but keep off-page | systems/world-lock |
| PSM-CHK-004 | Map every gear to Aevaseed conduit role | kits/equipment |
| PSM-CHK-005 | Pilot retrofit CH 1-20 | chapter text |
| PSM-CHK-006 | Gates green | format/validate/canon/calendar = 0 error 0 warning |
