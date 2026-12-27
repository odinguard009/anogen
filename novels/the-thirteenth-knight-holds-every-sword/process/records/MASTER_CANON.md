# MASTER_CANON — The Thirteenth Knight Holds Every Sword
Kind: WORK | Owns: single-source master canon (all domains) | Not here: chapter prose -> output/chapters/; drafts -> process/drafts/
Status: v0.1 DRAFT MASTER (owner review required). This file is intended to become the only final source after lock.
Last updated: 2026-12-26

## 0) USAGE RULES (MANDATORY)
| ID | Rule | Value |
|---|---|---|
| PROJ-001 | Single source | After LOCKED here, other files are archive/material, not final source. |
| PROJ-002 | ID | Format `PREFIX-###` unique, never reused. |
| PROJ-003 | Status | `LOCKED` / `DRAFT` / `OPEN` / `RETIRED`. |
| PROJ-004 | Konflik | `LOCKED` > `DRAFT` > `OPEN`. `RETIRED` forbidden to use. |
| PROJ-005 | Open rule | Undecided items go to `1.4 Open Decisions`, not active canon. |
| PROJ-006 | Evidence | Every important entry has short source/evidence. |
| PROJ-007 | No silent contradiction | Canon changes must be recorded in `1.4 Changelog`. |

---
# 1. PROJ — Project & Reference

## 1.1 Identity & Scope
| ID | Field | Value | Status | Source |
|---|---|---|---|---|
| PROJ-010 | Title | The Thirteenth Knight Holds Every Sword | LOCKED | input/modules.json |
| PROJ-011 | Author | Anogen | LOCKED | input/modules.json |
| PROJ-012 | Language | English (story); owner chat may be Indonesian | LOCKED | repo rules |
| PROJ-013 | Genre | Fantasy / academy / mystery / war / political / progression | DRAFT | bible/genres |
| PROJ-014 | Premise | Eden (Eden Wren / Eden Aster Argentine) carries 3 Aevaseeds (Noctyrr/Arkheva/Corvalis) and fights Hushborn/Hollowbrand while protecting names/truth. | LOCKED | input/brief.md, premise.md |
| PROJ-015 | Scope | Arc 0-20 (21 arcs), max 1000 chapters | LOCKED | systems/archive notes |
| PROJ-016 | Chapter range | Arc 0 001-010, Arc 1 011-060, Arc 2 061-100, Arc 3 101-150, Arc 4 151-200, Arc 5 201-250, Arc 6 251-300, Arc 7 301-350, Arc 8 351-400, Arc 9 401-450, Arc 10 451-500, Arc 11 501-550, Arc 12 551-600, Arc 13 601-650, Arc 14 651-700, Arc 15 701-750, Arc 16 751-800, Arc 17 801-850, Arc 18 851-900, Arc 19 901-950, Arc 20 951-1000 | DRAFT | file inventory / series plan |
| PROJ-017 | Current production | CH 1-100 on-page (Arc 0-2), gates green | LOCKED | validate/canon/calendar 2026-12-26 |

## 1.2 Rules
| ID | Rule | Status | Source |
|---|---|---|---|
| PROJ-020 | No harem / no explicit / consent clear | LOCKED | world-lock/active locks |
| PROJ-021 | No real person/place names on page | LOCKED | AGENTS/E11 |
| PROJ-022 | Bracket `**[Name]**` only for named weapon/item/armor/spirit-beast/technique/move/magic/Aevaseed/Unbind/Overbloom. Character/pillar/deity names NO brackets. | LOCKED | active-canon-locks |
| PROJ-023 | Gates before/after production: canon_check + calendar_check + validate = 0 error 0 warning | LOCKED | active-canon-locks |
| PROJ-024 | No filler for wordcount; add substance (action/consequence/canon/emotion/decision) | LOCKED | active-canon-locks |
| PROJ-025 | Eden secret gear (Exa/Inead/Umra/Corvine/Noctyrr Gate/Vault/true reading/Thirteenth Vigil) only private/Vigil/no-witness | LOCKED | active-canon-locks |
| PROJ-026 | No git push unless owner asks; never commit `.serena/` | LOCKED | owner instruction |
| PROJ-027 | Story decisions by planner logic/quality; log in decisions/records | LOCKED | AGENTS |
| PROJ-028 | Chapter format: `# Chapter N: Title`, scene break `* * *` | LOCKED | AGENTS |
| PROJ-029 | Name spelling rule | If owner misspells/forgets a canon name, assistant uses correct canon spelling automatically. | LOCKED | owner 2026-12-27 |

## 1.3 Terms & Glossary (key)
| ID | Term | Meaning | Status | Note |
|---|---|---|---|---|
| PROJ-030 | Aevaseed | Formless inner power anchor (1 unique word) | DRAFT(v5) | replaces active mixed type model |
| PROJ-031 | Aevaseed Call | Action calling Aevaseed name for serious use | DRAFT(v5) | action, not stage |
| PROJ-032 | Unbind | Peak release (2 unique words), arc-locked | LOCKED | existing kits |
| PROJ-033 | Overbloom | Over-limit evolution (3 unique words), locked no CH 1-100 | LOCKED | format from archive; use locked |
| PROJ-034 | Noctyrr Gate | Eden void-door access through Noctyrr (replaces Vacuss Door term) | DRAFT(locked by owner instruction 2026-12-26) | confirm final naming |
| PROJ-035 | Vacuss Door | RETIRED term | RETIRED | replaced by Noctyrr Gate |
| PROJ-036 | Zerphinia (mana-metal) | Conduit/ spirit-body metal that resonates with Aevaseed; Vault-compatible; earth-core/Aiwa origin is public knowledge | LOCKED(owner 2026-12-27, term spelling confirm) | owner decision |
| PROJ-037 | Aiwa-spark | Human spark required for Vault Card | LOCKED | systems/world-lock |

## 1.4 Changelog & Open Decisions

### OPN-006 explanation (S-real / S-shown)
- **S-real** = level kekuatan sebenarnya (kemampuan asli karakter saat itu).
- **S-shown** = level yang sengaja ditampilkan ke orang lain.
- Contoh: Eden S-real S4 tapi S-shown S2 (dia pura-pura masih lemah/normal). Year 5 normal S2.
- Gunanya: agar battle/power growth konsisten, tidak lompat-lompat, dan rahasia Eden tetap aman.
- Dicatat di plot card/summary per chapter/battle (bukan wajib ditulis eksplisit ke pembaca).

### Changelog
| ID | Date | Change | Old -> New | Status |
|---|---|---|---|---|
| PROJ-040 | 2026-12-26 | Reveal locks moved | eden_hearth/aiwa_planet 755, melsche_nexus 800 -> 951 (Arc 20) | LOCKED(owner) |
| PROJ-041 | 2026-12-26 | Vacuss Door term replaced in active files | Vacuss/Vaccus Door -> Noctyrr Gate | DRAFT(needs lore-text polish) |
| PROJ-042 | 2026-12-26 | Aevum v5 draft created | type-mixed model -> formless Aevaseed + conduit | DRAFT |
| PROJ-043 | 2026-12-27 | Owner locked OPN-001..005,007-009 | Noctyrr locked; Aevaseed=first Unbind word; Overbloom/gear names 3-word format locked; Vault Zerphinia-only locked; Zerphinia public; Dragon armor will-bearers canon for last 5 arcs; Hollowbrand named | LOCKED |
| PROJ-044 | 2026-12-27 | OPN-006 baseline locked | S-real/S-shown baseline accepted | LOCKED-BASELINE |
| PROJ-045 | 2026-12-27 | Mana metal name corrected | Zirconia (wrong draft name) -> Zerphinia (canon) | LOCKED |

### Open Decisions
| ID | Topic | Question | Default draft | Status |
|---|---|---|---|---|
| OPN-001 | Noctyrr spelling | Noctyrr (canon record) or Noctryn (owner message)? | Noctyrr | LOCKED (owner 2026-12-27). Rule: if owner misspells/forgets name, assistant uses correct canon spelling. |
| OPN-002 | Non-Eden Aevaseed 1-word name | Use first word of Unbind as Aevaseed name? | Yes | LOCKED (owner 2026-12-27) |
| OPN-003 | Non-Eden Overbloom names | Final 3 unique words (no generic English tail). | Yes, format locked; names TBD | LOCKED-FORMAT (owner 2026-12-27) |
| OPN-004 | Gear evolution names | Final 2/3-word names for evolved conduits. | Yes | LOCKED-FORMAT (owner 2026-12-27) |
| OPN-005 | Zerphinia vault migration | Migrate old "humans can store items" to "only Zerphinia mana-metal items can be stored/summoned". | Yes | LOCKED (owner 2026-12-27). Term spelling to confirm: "Zerphinia (mana-metal)". |
| OPN-006 | S-level baselines | Confirm real/shown S per character per arc. | Eden real S4 shown S2; Year5 S2/S2; Valerius/Tesfane/Hildegard S3; masters S4-S5 (draft by role) | LOCKED-BASELINE (owner 2026-12-27), per-arc detail DRAFT |
| OPN-007 | Zerphinia knowledge | Public knowledge or secret? | Public knowledge | LOCKED (owner 2026-12-27): Zerphinia origin is public knowledge. |
| OPN-008 | Mechanical dragon armor for will-bearers | Add canon? | Yes. Use for last 5 arcs. | LOCKED (owner 2026-12-27) — detail drafting needed. |
| OPN-009 | Hushborn power system | Create named system. | Hollowbrand | LOCKED-NAME (owner 2026-12-27) — system details to draft. |

---
# 2. WRLD — World

## 2.1 Cosmology & Lore

### Throne / Will-Bearer Dragon Armor (new canon)
| ID | Fact | Status |
|---|---|---|
| WRLD-013 | All Throne-bearers / will-bearers can manifest mechanical dragon armor (canon). | LOCKED (owner 2026-12-27) |
| WRLD-014 | Mechanical dragon armor use window: last 5 arcs (Arc 16-20 / confirm exact arc range). | DRAFT (owner said last 5 arcs) |
| WRLD-015 | Existing recorded examples: [Solacryn] (Sepiroth), [Umbraxis] (Melsche), [Eclipse Sovereign] (combined, Eden). Other bearers need named armor designs. | DRAFT |

| ID | Fact | Status | Evidence |
|---|---|---|---|
| WRLD-001 | Elysmar is the world; Aiwa is planet's mind/mother of all beings (registry). | LOCKED | systems.md/creatures.md |
| WRLD-002 | Ten Sovereigns (guardian gods) stood in Tenfold Covenant. | LOCKED | creatures.md |
| WRLD-003 | Melsche = Emperor of Void, soul of Void, not born on Elysmar; god of Nexus exiled into void before Elysmar named. | LOCKED(secret) | secrets.md/proposals X1 |
| WRLD-004 | Covenant Lid & Hearth (option 1): Melsche holds Void as lid over Hush source; Aiwa gives mortal hearth bloodline carrying Melsche's Nexus memory; Void takes only those who choose to stay; Eden is hearth/heir; inherits and passes to children. | LOCKED(secret) | secrets.md |
| WRLD-005 | Aiwa met Melsche in void; inspired human shape from Melsche; Aiwa still maker/mother, guardian bodies source of humanity. | LOCKED(secret) | secrets.md X3c1 |
| WRLD-006 | Melsche's true form human-shaped in Nexus; dragon mode only guise. | LOCKED(secret) | secrets.md X3c1 |
| WRLD-007 | Myrrhen dissolved body into Elysmar as mana (life-current); mana is her body. | LOCKED | creatures.md |
| WRLD-008 | Rejection: mana accepts what Myrrhen birthed; Valkyries/bound souls foreign; Eden lives because Void wraps him. | LOCKED | creatures.md |
| WRLD-009 | Kaurveth corrupted by Ulmereth; body sunk beneath Void as Hush core; will bound in mortal line. | LOCKED | creatures.md |
| WRLD-010 | Ulmereth is Origin Hushborn / Hollow Sovereign (final boss Arc 19). Melsche not villain. | LOCKED | systems/world-lock/timeline |
| WRLD-011 | Eden is reincarnation of Melsche / leader of Thirteenth Vigil; 12 Pillars obey Eden/Emperor. | LOCKED | kits/world-lock |
| WRLD-012 | Noctyrr/Arkheva/Corvalis are Eden's 3 Aevaseeds (B/C/W origin record; v5 treats as formless anchors). | LOCKED(record) | characters/world-lock/archive systems |

## 2.2 History & Timeline (key)
| ID | Event | Status | Evidence |
|---|---|---|---|
| WRLD-020 | Before Elysmar named: Melsche exiled from Nexus into void. | LOCKED(secret) | timeline/secrets |
| WRLD-021 | Aiwa arrives in Elysmar fleeing Ulmereth, finds void, becomes planet mind, covenant with Melsche. | LOCKED | world-lock.json |
| WRLD-022 | Guardian dragons made; first war; Ulmereth sleeps. | DRAFT/record | timeline |
| WRLD-023 | Devouring: Kaurveth corrupted by Ulmereth eats south lands. | LOCKED | creatures |
| WRLD-024 | Binding of Thrones (~BR 4050 context): gods' wills sealed into mortal souls; exceptions Melsche/Sepiroth. | LOCKED | creatures |
| WRLD-025 | PR 93: Rite drags Melsche off throne; Melsche gives self to unborn Eden. | LOCKED | creatures/systems |
| WRLD-026 | PR 104: Liora killed by Vennaq at Saltmill bridge. | LOCKED | creatures |
| WRLD-027 | Arc 0-2 on-page: CH 1-100 complete. | LOCKED | production record |

## 2.3 Locations & Factions
| ID | Name | Type | Notes | Status |
|---|---|---|---|---|
| WRLD-030 | Hallowcrest | academy/city | main early setting | LOCKED |
| WRLD-031 | Solmarch | region | arc 1 context | LOCKED |
| WRLD-032 | Heaven Gate / Heaven Vault | divine/storage realm | Sepiroth/Vault access | LOCKED |
| WRLD-033 | The Void | Melsche boundary | Noctyrr Gate access | LOCKED |
| WRLD-034 | Pale | corrupted region | ash/hush affected | LOCKED |
| WRLD-035 | Wound (south pole) | world wound | Hush source/lid context | LOCKED |
| WRLD-036 | Thirteenth Vigil | faction | Eden + 12 Pillars | LOCKED |
| WRLD-037 | Squad 9 | squad | Eden/Lysette/Rowan/Clara/Felix/Piers/Mira/Tomas/Sera/Oren (+later) | LOCKED |
| WRLD-038 | Ashen Crowns / Hollowbrand | antagonist faction | Hushborn/Veil network | LOCKED |
| WRLD-039 | Vault Keepers / Registry House | institution | neutral custody/transfer; Vault Oath | LOCKED |

## 2.4 Secrets & Reveal Locks
| ID | Secret | First allowed | Status | Source |
|---|---|---:|---|---|
| WRLD-040 | eden_hearth (Hearth sleeps unread; awakens/used) | 951 (Arc 20) | LOCKED(owner 2026-12-26) | reveal-guard |
| WRLD-041 | aiwa_planet (planet alive: Aiwa) | 951 (Arc 20) | LOCKED(owner 2026-12-26) | reveal-guard |
| WRLD-042 | melsche_nexus (Melsche from Nexus/exiled) | 951 (Arc 20) | LOCKED(owner 2026-12-26) | reveal-guard |
| WRLD-043 | Eden secret gear true use | private/no-witness only | LOCKED | active-canon-locks |
| WRLD-044 | Zerphinia origin (earth core, part of Aiwa) | public knowledge | LOCKED (owner 2026-12-27) | owner decision |

---
# 3. CHAR — Characters

## 3.1 Character Index (all named key characters)
| ID | Name | Category | Affiliation | Role/Class | Aevaseed (1) | Main conduits | S-real | S-shown | Unbind (2, arc) | Overbloom (3) | Status |
|---|---|---|---|---|---|---|---:|---:|---|---|---|
| CHR-001 | Eden Aster Argentine (Eden Wren) | Protagonist | Thirteenth Vigil/Squad 9 | Knight-Lancer | Noctyrr/Arkheva/Corvalis | Exa,Inead,Umra,Corvine,Vault Card | S4 | S2 | Evrin Veythrun / Seraphar Vaultwind / Corven Asterlock (11 window) | Veythrun Noctyra Solveth / Seraphar Caelvoss Arkmir / Corven Latchyr Aevrone | LOCKED(names) DRAFT(S) |
| CHR-002 | Lysette Maren Hollen | Protagonist | Squad 9 | Inspector | Auda | Rill,Tollis,Sablerune Coat,Vesper | S2 | S2 | Auda Serenith (3) | Auda Serenith Vowtrace (draft) | LOCKED |
| CHR-003 | Rowan Tallis | Protagonist | Squad 9 | Shield | Tirra | Oris,Sunward,Crimson Bastion,Helio | S2 | S2 | Tirra Eldrune (4) | Tirra Eldrune Solmarch (draft) | LOCKED |
| CHR-004 | Clara Belmont | Protagonist | Squad 9 | Medic | Ressa | Mora,Mirrorbloom Robe,Thistlehare | S2 | S2 | Ressa Mirenne (4) | Ressa Mirenne Lifebloom (draft) | LOCKED |
| CHR-005 | Felix Ashgrove | Protagonist | Squad 9 | Scout/Ranger | Vant | Nera,Greenwild Hood,Murk | S2 | S2 | Vant Oeluri (6) | Vant Oeluri Pathweave (draft) | LOCKED |
| CHR-006 | Seraphine Aurenmark | Protagonist | Squad 9/circle | Trapper-Scout | Vael | Liss,Scarlet Mimic,Rusk | S2 | S2 | Vael Sarrowen (8) | Vael Sarrowen Veilshift (draft) | LOCKED |
| CHR-007 | Valerius Aurenmark | Major | Discipline Committee | Enforcer | Esk | Kest,Iron Edict Plate,Gallow | S3 | S3 | Esk Thorvane (5) | Esk Thorvane Lawbrand (draft) | LOCKED |
| CHR-008 | Ishani of Saravant | Major | Hallowcrest | Mage | Ilm | Veth,Lullaby Shroud,Thalin | S2 | S2 | Ilm Soravine (10) | Ilm Soravine Dreamveil (draft) | LOCKED |
| CHR-009 | Duke Aldous Argentine | Major/Master | Argentine | Judge | Durn | Garr,Sevar,Grisk | S5 | S4 | Durn Kessarin (6) | Durn Kessarin Ironcrown (draft) | LOCKED |
| CHR-010 | King Theodric IV | Major/Master | Crown | Paladin | Orrin | Tamu,Crown Stagplate,Eilen | S5 | S4 | Orrin Caldwyn (14) | Orrin Caldwyn Oathcrown (draft) | LOCKED |
| CHR-011 | Ysolde Lisle | Major | Crown | Occultist | Cathra | Nyn,Starfall Cloak,Sensu | S4 | S3 | Cathra Ivenmere (7) | Cathra Ivenmere Nameseal (draft) | LOCKED |
| CHR-012 | Tesfane Okoru | Major | Warden | Warden | Hesk | Tuun,Undercroft Mail,Brann | S3 | S3 | Hesk Morgaun (9) | Hesk Morgaun Graspforge (draft) | LOCKED |
| CHR-013 | Hildegard Ostwald | Major | Warden | Warden | Mirren | Iri,Ward-Glass Robe,Nocte | S3 | S3 | Mirren Sallowine (9) | Mirren Sallowine Wardveil (draft) | LOCKED |
| CHR-014 | Hiraga Ren | Major | Akizane/newcomer | Swordsman | Osen | Kagehira,Kagehira Lamellar,Karasu | S2 | S2 | Osen Aruvane (7) | Osen Aruvane Truecut (draft) | LOCKED |
| CHR-015 | Irina Tovar | Major | newcomer | Archivist | Ulva | Ward-Tag Coat,Sten | S2 | S2 | Ulva Dremmar (8) | Ulva Dremmar Gravemark (draft) | LOCKED |
| CHR-016 | Sigrun Vold | Major | newcomer | Shield | Frenna | Isen,Runeshield Plate,Rost | S2 | S2 | Frenna Skorvald (9) | Frenna Skorvald Winterwall (draft) | LOCKED |
| CHR-017 | Piers | Support | Squad 9 | Support | Pip (draft) | Tollis/bell | S2 | S2 | TBD | TBD | DRAFT |
| CHR-018 | Mira Vale | Support | Squad 9 | Analyst | Myn (draft) | ledger/pen | S2 | S2 | TBD | TBD | DRAFT |
| CHR-019 | Tomas | Support | Squad 9 | Support | Bram (draft) | pack/shield | S2 | S2 | TBD | TBD | DRAFT |
| CHR-020 | Sera | Support | Squad 9 | Support | Lio (draft) | light gear | S2 | S2 | TBD | TBD | DRAFT |
| CHR-021 | Oren | Support | Squad 9 | Support | Joss (draft) | tools | S2 | S2 | TBD | TBD | DRAFT |
| CHR-022 | Beatrix Hollen | Master/Support | Crown Police | Inspector | Cuff (draft) | pistol | S4 | S3 | none | none | DRAFT |
| CHR-023 | Gideon Valdis | Master | Wall Army | Lord Marshal | Wall (draft) | shield | S4 | S4 | none | none | DRAFT |
| CHR-024 | Rosalind Mereaux | Master | Navy | Admiral | Tide (draft) | cutlass | S4 | S3 | none | none | DRAFT |
| CHR-025 | Fennick Ashgrove | Master | Warden | Warden | Mark (draft) | bowgun | S4 | S3 | none | none | DRAFT |
| CHR-026 | Cyprian Vey | Master | Mage Corps | Archmage | Glyph (draft) | staff | S5 | S4 | none | none | DRAFT |
| CHR-027 | Agnete Rosk | Master | Medical Corps | Mother Superior | Mercy (draft) | halberd | S4 | S3 | none | none | DRAFT |
| CHR-028 | Matthias Kord | Master | Air Cavalry | Commander | Gale (draft) | spear | S4 | S3 | none | none | DRAFT |
| CHR-029 | Helene Varga | Master | Supply Corps | Commander | Load (draft) | hammer | S3 | S3 | none | none | DRAFT |
| CHR-030 | Piet Okafor-Dunst | Master | Engineer Corps | Commander | Forge (draft) | rifle/tool | S4 | S3 | none | none | DRAFT |
| CHR-031 | Bertram Quell | Support | Argentine | Household | Shade (draft) | Bren | S3 | S2 | none | none | DRAFT |
| CHR-032 | Greta Vos | Support | Argentine | Household | Key (draft) | Sera | S3 | S2 | none | none | DRAFT |
| CHR-033 | Ilse Brandmeier | Support | Hallowcrest | Teacher | none | none | S1 | S1 | none | none | LOCKED |
| CHR-034 | Halvard Strent | Support | Hallowcrest | Vice-headmaster | none | none | S0 | S0 | none | none | LOCKED |
| CHR-035 | Liora (dead) | Past | Argentine/Valkyrie line | engineer/enchanter | - | Aster/Tamu/Inead legacy | - | - | none | none | LOCKED |
| CHR-036 | Varin Corvine / House Corvine | Antagonist (human) | House Corvine | noble line | TBD | TBD | TBD | TBD | none | none | DRAFT |
| CHR-037 | Ilsabet Rorke | Antagonist->ally | - | fighter | Gryle (draft) | Gryle | S4 | S3 | none | none | DRAFT |

## 3.2 Character Profiles (core, fill progressively)
| ID | Name | Appearance cue | Personality/voice | Want/Fear | Notes | Status |
|---|---|---|---|---|---|---|
| CHR-P-001 | Eden | gray eyes, dark hair; plain cadet look in public | calm, observant, protective, carries burden quietly | protect without being owned by war; fear becoming tool | secret Thirteenth/3 Aevaseeds | LOCKED(core) |
| CHR-P-002 | Lysette | copper-red hair, blue eyes | precise, lawful, evidence-first | truth by evidence; fear wrong accusation | Crown Police family | LOCKED(core) |
| CHR-P-003 | Rowan | large, shield-bearing | kind, stands line | protect people behind him | dawn/light theme | LOCKED(core) |
| CHR-P-004 | Clara | healer | gentle, stubborn care | save living; fear leaving wounded | cannot revive dead | LOCKED(core) |
| CHR-P-005 | Felix | scout | quiet, practical pathfinder | go where needed and say so | trail/path sense | LOCKED(core) |
| CHR-P-006 | Seraphine | red-glint theatrical | witty mask, hidden honesty | be seen as whole self | swap/misdirection | LOCKED(core) |

## 3.3 Relationships (key)
| ID | A | B | Type | Public | Secret/Note | Status |
|---|---|---|---|---|---|---|
| REL-001 | Eden | Lysette | partner/trust | squadmates | Eden secret identity hidden | LOCKED |
| REL-002 | Eden | Squad 9 | leader/member trust | squad | secret gear hidden | LOCKED |
| REL-003 | Lysette | Beatrix Hollen | family | mother-daughter | - | LOCKED |
| REL-004 | Felix | Fennick Ashgrove | family | father-son | - | LOCKED |
| REL-005 | Eden | Aldous Argentine | family/public mask | adoptive/public noble context | deeper blood/secret context per canon | DRAFT |
| REL-006 | Eden | Liora | family (dead) | mother figure legacy | Vault/Noctyrr/Arkheva lineage secrets | LOCKED |
| REL-007 | Melsche | Eden | god-reincarnation/hearth covenant | unknown public | secret until Arc 20 locks | LOCKED(secret) |
| REL-008 | Sepiroth | Eden | divine link/Vault | unknown public | reveal-locked | LOCKED(secret) |

---
# 4. POWR — Power & Conduits

## 4.1 Aevum Core (v5 draft)
| ID | Rule | Value | Status |
|---|---|---|---|
| POWR-001 | Power source | Aevaseed is formless inner anchor (name+trait+will+resonance+limit). Main axis. | DRAFT(v5) |
| POWR-002 | Conduit role | Weapon/armor/spirit/item/interface/body-technique gives form; no independent power. | DRAFT(v5) |
| POWR-003 | Call | Aevaseed Call = action (say 1-word name) for serious use. | DRAFT(v5) |
| POWR-004 | Unbind | 2 unique words, arc-locked, chant+conviction, real stakes. No permanent per-use price. | LOCKED |
| POWR-005 | Overbloom | 3 unique words, post-Unbind maturity+crisis+mastery. No CH 1-100. | LOCKED(format/window) |
| POWR-006 | Growth stages | S0 Stillseed, S1 First Stir, S2 Formwake, S3 Growmark, S4 Bloomrise, S5 Unbind, S6 Overbloom | LOCKED(names) |
| POWR-007 | Costs | mana, stamina, focus, heat/cold/Chill, ash exposure, collateral, cooldown, radius | LOCKED(core) |
| POWR-008 | Formula | Aevaseed (source) + Call (control) + Conduit (form) + Cost/Limit | DRAFT(v5) |
| POWR-009 | B/W/C | Old W/C/B = archive note only; not active combat typing. | DRAFT(v5, owner chose option 1) |
| POWR-010 | Naming | Aevaseed 1 word; Unbind 2; Overbloom 3. Gear evolution name up to 3 words. | LOCKED(format) |
| POWR-011 | Anti-filler | show call/conduit/effect/cost through action. | LOCKED |

### Eden 3 Aevaseeds (special case)
| ID | Aevaseed | Origin | Formless trait/domain | Main conduits | Unbind | Overbloom | Status |
|---|---|---|---|---|---|---|---|
| POWR-020 | Noctyrr | Melsche legacy | void territory/shadow door/bound summon-route/conceal-hold | Exa,Umra,Corvine,Noctyrr Gate | Evrin Veythrun | Veythrun Noctyra Solveth | LOCKED |
| POWR-021 | Arkheva | Sepiroth | vault/record/access/copy-route | Inead,Vault Card,Heaven Vault | Seraphar Vaultwind | Seraphar Caelvoss Arkmir | LOCKED |
| POWR-022 | Corvalis | Eden | key/sync/seal/authorize (protect by understanding) | Exa,Inead,sync Noctyrr+Arkheva | Corven Asterlock | Corven Latchyr Aevrone | LOCKED |

## 4.2 Conduits (core set)
| ID | Name | Type | Owner | Zerphinia | Function | Evo 1 | Evo 2 (draft) | Evo 3 (draft) | Status |
|---|---|---|---|---|---|---|---|---|---|
| GRR-001 | Exa | weapon | Eden | yes | lance/thrust/wing guard(block/hold)/Pillar Call locked | Exa | Exa Rend | Exa Rend Halcyon | LOCKED base |
| GRR-002 | Inead | weapon | Eden | yes | vault copy/recall/cut conduit; no living/soul copy | Inead | Inead Recall | Inead Recall Arkdecree | LOCKED base |
| GRR-003 | Umra | armor | Eden | yes | full-body shadow guard | Umra | Umra Duskwreath | Umra Duskwreath Aegis | LOCKED base |
| GRR-004 | Corvine | spirit beast | Eden | yes (required) | mount/ram/route | Corvine | Corvine Dreadram | Corvine Dreadram Nightmarch | LOCKED base |
| GRR-005 | Noctyrr Gate | divine interface | Eden | n/a | void-door access (replaces Vacuss Door) | Noctyrr Gate | - | - | DRAFT(rename) |
| GRR-006 | Vault Card | item | Aiwa-spark humans | yes/compatible rule | store/summon Zerphinia items | Vault Card | Vault Card Sigil | Vault Card Sigil Aevum | DRAFT |
| GRR-007 | Rill | weapon | Lysette | yes | trace/bind shot | Rill | Rill Trace | Rill Trace Verdict | LOCKED base |
| GRR-008 | Tollis | weapon | Lysette | yes | support bind shot | Tollis | Tollis Mark | Tollis Mark Verdict | LOCKED base |
| GRR-009 | Sablerune Coat | armor | Lysette | yes | stabilizer full-body | Sablerune Coat | Sablerune Wardcoat | Sablerune Wardcoat Aegis | LOCKED base |
| GRR-010 | Vesper | spirit | Lysette | yes | sense relay | Vesper | Vesper Relay | Vesper Relay Witness | LOCKED base |
| GRR-011 | Oris | weapon | Rowan | yes | dawn thrust | Oris | Oris Dawn | Oris Dawn Piercer | LOCKED base |
| GRR-012 | Sunward | shield | Rowan | yes | shield/line | Sunward | Sunward Bastion | Sunward Bastion Aegis | LOCKED base |
| GRR-013 | Crimson Bastion | armor | Rowan | yes | anchor | Crimson Bastion | Crimson Bastion Wall | Crimson Bastion Wall Aegis | LOCKED base |
| GRR-014 | Helio | spirit | Rowan | yes | mount/carry | Helio | Helio Stride | Helio Stride Dawn | LOCKED base |
| GRR-015 | Mora | weapon/tool | Clara | yes | heal focus | Mora | Mora Bloom | Mora Bloom Wellspring | LOCKED base |
| GRR-016 | Mirrorbloom Robe | armor | Clara | yes | vital stabilizer | Mirrorbloom Robe | Mirrorbloom Wardrobe | Mirrorbloom Wardrobe Aegis | LOCKED base |
| GRR-017 | Thistlehare | spirit | Clara | yes | carry/support | Thistlehare | Thistlehare Bloom | Thistlehare Bloom Keeper | LOCKED base |
| GRR-018 | Nera | weapon | Felix | yes | path shot | Nera | Nera Trail | Nera Trail Seeker | LOCKED base |
| GRR-019 | Greenwild Hood | armor | Felix | yes | stealth/stabilize | Greenwild Hood | Greenwild Veilhood | Greenwild Veilhood Aegis | LOCKED base |
| GRR-020 | Murk | spirit | Felix | yes | stealth mobility | Murk | Murk Stalk | Murk Stalk Shadow | LOCKED base |
| GRR-021 | Liss | weapon | Seraphine | yes | swap shot | Liss | Liss Wink | Liss Wink Curtain | LOCKED base |
| GRR-022 | Scarlet Mimic | armor | Seraphine | yes | misdirection | Scarlet Mimic | Scarlet Mimic Veil | Scarlet Mimic Veil Aegis | LOCKED base |
| GRR-023 | Rusk | spirit | Seraphine | yes | swap aid | Rusk | Rusk Flip | Rusk Flip Double | LOCKED base |

## 4.3 Zerphinia, Blacksmith & Vault
| ID | Rule | Status |
|---|---|---|
| POWR-030 | Zerphinia mana-metal reacts with Aevaseed resonance; can grow/evolve with user. | DRAFT(owner) |
| POWR-031 | Spirit body must be Zerphinia mana-metal for co-evolution. | DRAFT(owner) |
| POWR-032 | Only Zerphinia mana-metal items can be stored in Heaven Vault and summoned via Vault Card. | DRAFT(owner, migration needed) |
| POWR-033 | Zerphinia comes from earth core and is part of Aiwa. Public knowledge. | LOCKED (owner 2026-12-27) |
| POWR-034 | Blacksmiths are vital; only they can reforge/repair/retemper Zerphinia conduits/spirit bodies. | DRAFT(owner) |
| POWR-035 | Damaged conduit may lose resonance until reforged. | DRAFT |
| POWR-036 | Vault Card only for humans with Aiwa-spark; Veil/Hushborn fail -> ash-frost. | LOCKED |

## 4.4 Hushborn Power (different system)
| ID | Class | Source | Behavior | Counter/limit | Status |
|---|---|---|---|---|---|
| HSB-001 | Ashen Beast | ash/hush corruption | instinct/swarm | steel/mana/light/conduit; ash-blight risk | DRAFT |
| HSB-002 | Ashen Elite | denser ash core | tactic/ambush | coordinated team | DRAFT |
| HSB-003 | Veil/Hushborn mimic | ash+mimic trait | impersonate/steal identity | Aiwa-spark/Vault Card reaction, evidence, witness | LOCKED(core) |
| HSB-004 | Hollowbrand commander | hollow core/domain | command field | seal/retreat/kill objective | DRAFT |
| HSB-005 | Hollow Sovereign (Ulmereth) | sovereign hollow core | consume/overwrite | Triad-level late arc | LOCKED(name/role) |
| HSB-006 | Hollow Gate | living Wound-mouth (Titan) | gate/wound threat | arc 15 event | LOCKED |
| HSB-007 | Hollow Marshals | field title below Hierarch | lead 2+ seat legions | cut off/misled | LOCKED |

### Hollowbrand (Hushborn Power System) — DRAFT v0.1
| ID | Rule | Status |
|---|---|---|
| HSB-030 | System name | Hollowbrand (Hushborn power system, distinct from human Aevaseed). | LOCKED-NAME |
| HSB-031 | Source | Ash/Hush corruption + hollow core (not Aevaseed, not mana-aura call). | DRAFT |
| HSB-032 | Use | Hushborn manifest by corruption class/core; no Aevaseed Call/Unbind/Overbloom. | DRAFT |
| HSB-033 | Growth | by corruption depth/core size/consumption (to be fully designed). | OPEN |
| HSB-034 | Counter | Aevaseed/conduit attacks, light, evidence, Aiwa-spark reactions, seal/containment. | DRAFT |


### 12 Hierarch Seats (Hushborn top generals)
| ID | Seat | Name | Legion/domain | Limit | Counter | First arc | Status |
|---|---:|---|---|---|---|---:|---|
| HSB-010 | I | Tharn, the Nest-Keeper | Mawgate nests | needs nest in reach | close nest | 1 | LOCKED |
| HSB-011 | II | Vennaq (killed Liora, PR 104) | flood-born Veils of marshes | needs water to move | drain marsh | 11 | LOCKED |
| HSB-012 | III | Sorrow-of-Tides | tide-Veils | slow on dry land | dry ground | 3 | LOCKED |
| HSB-013 | IV | Oss, the Faceless Hand | Veils copy loved face | one face at a time | middle name | 4 | LOCKED |
| HSB-014 | V | Choir-Commander Ivrann | Choirs (silence) | sound only | hand signs | 6 | LOCKED |
| HSB-015 | VI | Graft-Lord Dreme | grafts turn people | needs living host | cut graft | 7 | LOCKED |
| HSB-016 | VII | Winter Scold | frost fields | fire burns frost | fire | 8 | LOCKED |
| HSB-017 | VIII | The Sleepless Tithe | dream-harvesting | needs sleeper in sight | wake sleepers | 9 | LOCKED |
| HSB-018 | IX | Stonehollow Maw | walls and bridges | cannot climb | ladders | 10 | LOCKED |
| HSB-019 | X | Debt-Warden Lusk | signed words into debts | needs signed word | unsigned word | 12 | LOCKED |
| HSB-020 | XI | Shade-Gerent Vasq | shadows carry Veils | fails in full lamps | full lamp | 13 | LOCKED |
| HSB-021 | XII | Nightwake Orm (reserve) | takes field when line falls | sleeps at dawn | dawn | 14 | LOCKED |

---
# 2B. WRLD Appendix (locked lists)

## Ten Sovereigns (guardian gods)
| ID | Name | Domain | Body/Will (key) | Status |
|---|---|---|---|---|
| SOV-001 | Melsche, the Emperor of Void | Ending | Void+Throne of Nothing; will never bound; gave self to unborn Eden. Not dragon (soul of Void, black armor). | LOCKED |
| SOV-002 | Sepiroth, the Dragon of Heaven's Vault | Keeping | memory/Heaven Gate/Vault; will bound to Vault gate (Liora->Eden). Dragon. | LOCKED |
| SOV-003 | Myrrhen, the Wellmother | Flow | body dissolved into Elysmar as mana; will bound in mortal line (Clara Belmont). | LOCKED |
| SOV-004 | Kaelthos, the Forgefather | Form | body Halveren Crownspine (secret); will Han Shuzhen of Qianlu. | LOCKED |
| SOV-005 | Vehra, the Weaver | Order | law/time/fate-threads; will Empress Dragomira; jumps to Valerius arc 13. | LOCKED |
| SOV-006 | Ashkar, the First Flame | Light | will Rowan Tallis (Lirenne line). | LOCKED |
| SOV-007 | Niveth, the Dreamer | Mind | dream/thought; will Ishani of Saravant. | LOCKED |
| SOV-008 | Thalos, the Tide | Sea/weather | will Admiral Kirana of Jayavara. | LOCKED |
| SOV-009 | Aurelune, the Gardener | Beginning | left seed; will Lysette Hollen (dormant). | LOCKED |
| SOV-010 | Kaurveth, the Starving King | Want (corrupted) | guardian dragon corrupted by Ulmereth; body sunk as Hush core; will Ambrose Kell. | LOCKED |

## Twelve Pillars of Void (Thirteenth Vigil)
| ID | No. | Name | Role | Armor | Weapon | Opened arc | Subordinates | Status |
|---|---:|---|---|---|---|---:|---:|---|
| PIL-001 | X | Vesk, the Ember-Eyed | Scout/Infiltrator | [Nightcloak Shade] | knife | start | 1200 | LOCKED |
| PIL-002 | IX | Gorrath, the Bastion | Warden/Bulwark | [Gatewall Plate] | great shield | start | 3000 | LOCKED |
| PIL-003 | VIII | Mirelle, the Quiet Blade | Duelist/Silent Blade | [Hushless Plate] | thin blade | start | 800 | LOCKED |
| PIL-004 | VII | Hald, the Last Archer | Ranger/Archer | [Longshade Plate] | long rifle (bow) | 2 | 1000 | LOCKED |
| PIL-005 | VI | Sefa, Cartographer of Doors | Pathfinder/Doorwright | [Gateweave Shroud] | door-map | 4 | 900 | LOCKED |
| PIL-006 | V | Lysandre, the Mender | Mender/Chill-healer | [Frostbloom Mail] | none | 5 | 600 | LOCKED |
| PIL-007 | IV | Kaedros, the Siegebreaker | Knight/Breaker | [Breakwall Plate] | hammer | 6 | 2500 | LOCKED |
| PIL-008 | III | Ombrevar, Warden of the Deep Ranks | Commander/General | [Tidecore Plate] | greatsword | 8 | 4000 | LOCKED |
| PIL-009 | II | Oriane, the Herald | Commander/Herald | [Herald Umbra] | banner staff | 10 | 1500 | LOCKED |
| PIL-010 | I | Nihl, the First | Void Knight (Eden mirror) | [Nihra] | Void blade | rival 9/join 12 | 3000 | LOCKED |
| PIL-011 | XI | Oreth, the Gatewarden | Warden/Gatewarden | [Gatewarden Plate] | gate-bar | 13 | 1200 | LOCKED |
| PIL-012 | XII | Idrun, the Bell-keeper/Last Ending | Mender/Commander | [Bellknell Shroud] | bell-staff/long black blade | 14 | 2700 | LOCKED |

---
# 5. STRY — Story & Progress

## 5.1 Arc Plan
| ID | Arc | Range | Status | Main note |
|---|---|---:|---|---|
| ARC-000 | 0 | 001-010 | DONE | Setup |
| ARC-001 | 1 | 011-060 | DONE | First Case / identity / 13th Vigil missions |
| ARC-002 | 2 | 061-100 | DONE | Pressure |
| ARC-003 | 3 | 101-150 | PLANNED | next |
| ARC-004 | 4 | 151-200 | PLANNED | - |
| ARC-005 | 5 | 201-250 | PLANNED | - |
| ARC-006 | 6 | 251-300 | PLANNED | - |
| ARC-007 | 7 | 301-350 | PLANNED | - |
| ARC-008 | 8 | 351-400 | PLANNED | - |
| ARC-009 | 9 | 401-450 | PLANNED | - |
| ARC-010 | 10 | 451-500 | PLANNED | - |
| ARC-011 | 11 | 501-550 | PLANNED | Eden Unbind window (canon) |
| ARC-012 | 12 | 551-600 | PLANNED | - |
| ARC-013 | 13 | 601-650 | PLANNED | - |
| ARC-014 | 14 | 651-700 | PLANNED | - |
| ARC-015 | 15 | 701-750 | PLANNED | - |
| ARC-016 | 16 | 751-800 | PLANNED | - |
| ARC-017 | 17 | 801-850 | PLANNED | - |
| ARC-018 | 18 | 851-900 | PLANNED | - |
| ARC-019 | 19 | 901-950 | PLANNED | Final boss: Ulmereth/Hollow Sovereign |
| ARC-020 | 20 | 951-1000 | PLANNED | reveal locks moved here (owner 2026-12-26) |

## 5.2 Tracking Templates
### POWER TRACK (plot card / summary)
```text
POWER TRACK
- Characters:
- Aevaseed call(s):
- Conduit(s):
- Effect + cost/limit:
- S-level (real/shown):
- Evolution/reforge:
- Secret/no-witness: yes/no
```

### Chapter tracker minimum
| Field | Required |
|---|---|
| Chapter ID / range | yes |
| Characters present | yes |
| Aevaseed/Call/Technique/Unbind/Overbloom used | yes when power appears |
| Conduit used | yes |
| Cost/limit shown | yes |
| S-real/S-shown note | yes for main fights |
| Continuity hook/debt | yes |
| Reveal/secret safety check | yes |

---
# 6. Subcomponent Checklist (must be covered)
| ID | Subcomponent | Covered in | Status |
|---|---|---|---|
| CHK-001 | Law/justice/custody/oath | WRLD 2.3/2.4, POWR 4.3 | INCLUDED |
| CHK-002 | Time/units/calendar | WRLD 2.2 (expand as needed) | PARTIAL |
| CHK-003 | Transport/communication | WRLD 2.3, POWR 4.2 | PARTIAL |
| CHK-004 | Education/training | WRLD 2.3, STRY | INCLUDED |
| CHK-005 | Religion/faith | WRLD 2.1/2.4 | PARTIAL |
| CHK-006 | Economy/ownership | WRLD 2.3, POWR 4.3 | PARTIAL |
| CHK-007 | Ecology/creatures non-Hushborn | WRLD, POWR 4.2 | PARTIAL |
| CHK-008 | Ethics/taboos | POWR 4.1, PROJ 1.2 | INCLUDED |

## 7. Migration Map (old -> master)
| Old source | New home in MASTER_CANON |
|---|---|
| input/bible/characters.md + kits.md | CHAR 3.1/3.2 |
| input/bible/systems.md + aevum-plan/* | POWR 4.1-4.4 |
| input/bible/equipment.md | POWR 4.2/4.3 |
| input/bible/creatures.md | POWR 4.4 + WRLD 2.1 |
| input/bible/world.md + geography/history/timeline | WRLD 2.1-2.3 |
| input/rules/* | PROJ 1.2 + WRLD 2.4 |
| process/records/* tracking | STRY 5.2 + PROJ 1.4 |
| input/outline/* | STRY 5.1/5.2 |

---
*End of MASTER_CANON v0.1 (draft). Next: lock OPEN items, then migrate/replace old scattered canon references.*
