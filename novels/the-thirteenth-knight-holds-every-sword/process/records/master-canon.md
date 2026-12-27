# master-canon.md — The Thirteenth Knight Holds Every Sword
Kind: WORK | Owns: single-source master canon (all domains) | Not here: chapter prose -> output/chapters/; drafts -> process/drafts/
Status: v1.1 MASTER (Fase 1-2 locked by owner 2026-12-27). CFX-001..011 resolved. OPN-010..013/017/018/019/020 locked. Fase 3 migration pending.
Last updated: 2026-12-27 (v1.1 locked)
Sources: ALL files under `novels/the-thirteenth-knight-holds-every-sword/input/` (70 files, see SRC inventory) + key process records.

## 0) USAGE RULES (MANDATORY)
| ID | Rule | Value | Status |
|---|---|---|---|
| PROJ-001 | Single source | After LOCKED here, other files are archive/material, not final source. | LOCKED |
| PROJ-002 | ID | Format `PREFIX-###` unique, never reused. | LOCKED |
| PROJ-003 | Status | `LOCKED` / `DRAFT` / `OPEN` / `RETIRED` / `CONFLICT`. | LOCKED |
| PROJ-004 | Konflik | `LOCKED` > `DRAFT` > `OPEN`. `RETIRED` forbidden to use. | LOCKED |
| PROJ-005 | Open rule | Undecided items go to Open Decisions/Conflicts, not active canon. | LOCKED |
| PROJ-006 | Evidence | Every important entry has short source/evidence. | LOCKED |
| PROJ-007 | No silent contradiction | Canon changes must be recorded in Changelog. | LOCKED |
| PROJ-008 | Table + ID rule | master-canon.md must be written in table form; every item must have an ID number. | LOCKED (owner 2026-12-27) |
| PROJ-009 | Gate | Before/after production: canon_check + calendar_check + validate = 0 error 0 warning. | LOCKED |
| PROJ-010 | No push/serena | No git push unless owner asks; never commit `.serena/`. | LOCKED |

---
# 1. PROJ — Project & Reference

## 1.1 Identity & Scope
| ID | Field | Value | Status | Source |
|---|---|---|---|---|
| PRJ-001 | Title | The Thirteenth Knight Holds Every Sword | LOCKED | input/modules.json, brief.md |
| PRJ-002 | Author | Anogen | LOCKED | input/modules.json |
| PRJ-003 | Language | English (story). Owner chat may be Indonesian. All repo files English except tool data patterns. | LOCKED | repo rules |
| PRJ-004 | Genre | Fantasy / academy / mystery / war / political / progression | DRAFT | bible/premise.md, genres |
| PRJ-005 | Premise | Eden (Eden Wren / Eden Aster Argentine) carries 3 Aevaseeds (Noctyrr/Arkheva/Corvalis) and fights Hushborn/Hollowbrand while protecting names/truth. | LOCKED | input/brief.md, premise.md, world-lock |
| PRJ-006 | Scope | Arc 0-20 (21 arcs), max 1000 chapters; working target ~810 (provisional). | LOCKED/DRAFT | series.md, world-lock |
| PRJ-007 | Current production | CH 1-100 on-page (Arc 0-2). Gates last verified green. | LOCKED | records |
| PRJ-008 | Branch/worktree | `D:\Dino Personal File\Anogen\.claude\worktrees\sync-github-local-repo-20dcab`, branch `prod/arc-1` | LOCKED | owner context |
| PRJ-009 | Release rule | GitHub cumulative release from CH-001 each 10 chapters (EPUB+DOCX, 2 assets), tag/title “By Opencode”, clobber/replace old assets. | LOCKED | owner instruction |
| PRJ-010 | No filler | Do not add filler for wordcount. Add action/consequence/canon fact/decision/concrete emotion/scene detail. | LOCKED | active-canon-locks |
| PRJ-011 | Format | Chapter `# Chapter N: Title`; scene break `* * *`; 2500-4000 words. | LOCKED | style-pack, AGENTS |

## 1.2 Rules
| ID | Rule | Status | Source |
|---|---|---|---|
| RUL-001 | No harem / no explicit / consent clear | LOCKED | world-lock/active locks |
| RUL-002 | No real person/place names on page | LOCKED | AGENTS/E11 |
| RUL-003 | Bracket `**[Name]**` only for named weapon/item/armor/spirit-beast/technique/move/magic/Aevaseed/Unbind/Overbloom. Character/pillar/deity names NO brackets. | LOCKED | active-canon-locks |
| RUL-004 | Vesk/Gorrath/Mirelle/Nihl = Pillar/character (no brackets). Corvine = Eden spirit beast (brackets when named spirit-gear). | LOCKED | owner instruction |
| RUL-005 | Eden secret gear (Exa/Inead/Umra/Corvine/Noctyrr Gate/Vault/true reading/Thirteenth Vigil) only private/Vigil/no-witness. | LOCKED | active-canon-locks |
| RUL-006 | Eden private combat clarity: use Inead often, [Gold Bolt] ranged when relevant, [Shadow Reach] when relevant; don't leave Exa unused too long. | LOCKED | owner instruction |
| RUL-007 | Characters who appear must have Aevaseed/weapon/armor/ability shown clearly and naturally; use ability in fight/mission. | LOCKED | active-canon-locks |
| RUL-008 | No Unbind before canon arc window. No Overbloom on-page CH 1-100. | LOCKED | systems/world-lock |
| RUL-009 | No Veil truth public leak. No reveal-locked secret before allowed chapter. | LOCKED | reveal-guard |
| RUL-010 | Name spelling rule: if owner misspells/forgets canon name, assistant uses correct canon spelling. | LOCKED | owner 2026-12-27 |
| RUL-011 | S-real/S-shown tracked in plot card/summary; not required to explain to reader every time. | LOCKED | owner 2026-12-27 |
| RUL-012 | Do not invent facts. Verify first. | LOCKED | AGENTS/active-canon-locks |

## 1.3 Terms & Glossary (key)
| ID | Term | Meaning | Status | Note |
|---|---|---|---|---|
| TRM-001 | Aevaseed | Formless inner power anchor (1 unique word). Main axis. | DRAFT(v5) | owner Aevum v5 direction |
| TRM-002 | Aevaseed Call | Action: call 1-word Aevaseed name for serious use. Not growth stage. | DRAFT(v5) | action layer |
| TRM-003 | Conduit | Weapon/armor/spirit/item/interface/body method giving Aevaseed form. | DRAFT(v5) | not power source |
| TRM-004 | Unbind | 2 unique words, arc-locked, chant+conviction, real stakes. | LOCKED | existing canon |
| TRM-005 | Overbloom | 3 unique words, post-Unbind maturity+crisis+mastery. No CH 1-100. | LOCKED | format/window |
| TRM-006 | Noctyrr | Eden's void Aevaseed name. | LOCKED | OPN-001 |
| TRM-007 | Noctyrr Gate | Eden void-door access through Noctyrr. Replaces Vacuss Door. | LOCKED(rename) | active-canon-locks |
| TRM-008 | Vacuss Door | Retired term. | RETIRED | replaced by Noctyrr Gate |
| TRM-009 | Zerphinia | Mana-metal; conduit/spirit-body metal; resonates with Aevaseed; Vault-compatible. Public knowledge. | LOCKED | owner + bible |
| TRM-010 | Vault Card | Aiwa-spark access card to Heaven Vault slot; summon/store by rules. Usable by all Aiwa-spark fighters (not Eden-only). | LOCKED (owner 2026-12-27) | world-lock/systems |
| TRM-011 | Aiwa-spark | Human spark required for Vault Card. | LOCKED | systems/world-lock |
| TRM-012 | Hollowbrand | Hushborn power system name (distinct from Aevaseed). | LOCKED-NAME | owner OPN-009 |
| TRM-013 | S-real | Actual real power level. | LOCKED | OPN-006 |
| TRM-014 | S-shown | Power level shown publicly/in scene. | LOCKED | OPN-006 |
| TRM-015 | Will-bearer | Mortal host/carrier of a Sovereign will (Throne-bearer context). | DRAFT | definition needs lock (CFX-009) |
| TRM-016 | Hushborn | Main name for creatures from the Hush. | LOCKED | creatures/world-lock |
| TRM-017 | Veil | Face-stealing Hushborn; public does not know. | LOCKED | creatures/world-lock |
| TRM-018 | Ash-blight | Ash/frost danger from Hush/Veil failure. | LOCKED | world-lock/systems |

## 1.4 Changelog
| ID | Date | Change | Old -> New | Status |
|---|---|---|---|---|
| CHG-001 | 2026-12-26 | Reveal locks moved | eden_hearth/aiwa_planet 755, melsche_nexus 800 -> 951 (Arc 20) | LOCKED |
| CHG-002 | 2026-12-26 | Vacuss Door term replaced in active files | Vacuss/Vaccus Door -> Noctyrr Gate | LOCKED(rename) |
| CHG-003 | 2026-12-26 | Aevum v5 draft created | type-mixed model -> formless Aevaseed + conduit | DRAFT |
| CHG-004 | 2026-12-27 | Owner locked OPN-001..005,007-009 | Noctyrr/Zerphinia/Vault rule/Overbloom format/gear format/dragon armor window/Hollowbrand | LOCKED |
| CHG-005 | 2026-12-27 | OPN-006 baseline locked | S-real/S-shown baseline accepted | LOCKED |
| CHG-006 | 2026-12-27 | Mana metal name corrected | Zirconia -> Zerphinia (canon) | LOCKED |
| CHG-007 | 2026-12-27 | master-canon.md v1.0 Fase 1 draft | full WRLD/CHAR/POWR/STRY tables expanded | DRAFT |
| CHG-008 | 2026-12-27 | Owner conflict resolutions applied | Tesk final; Vault hard Zerphinia-only A; Aevum v5 accepted; naming free/unique rule (OPN-002 overridden); Hollowbrand system yes; Noctyrr Gate cleanup yes; spirit body Zerphinia yes; all names unique/non-generic; dragon armor Arc 17+; evolution every 4 arcs | LOCKED |
| CHG-009 | 2026-12-27 | Dragon armor names de-genericized + Kaurveth redemption input | Armor names replaced with unique mythic names; redemption/host-transfer idea recorded as OPEN (CFX-010/OPN-017) | DRAFT |
| CHG-010 | 2026-12-27 | OPN-017 decided B + Eclipse Sovereign rename proposal | Kaurveth host/will moves to Felix after defeat; Eden combined armor rename proposed as [Asterion Xulvyr Nocthrone] | LOCKED/DRAFT |
| CHG-011 | 2026-12-27 | OPN-018 locked | Eden combined dragon armor renamed to [Asterion Xulvyr Nocthrone] | LOCKED |
| CHG-012 | 2026-12-27 | Owner review follow-up 3 applied | Removed GRR-005/006 rows; Vault Card universal for all Aiwa-spark fighters; Unbind/Overbloom must contain Aevaseed name (PWR-012/010/004/005 updated); first-appearance meaning rule added (PWR-017) with Aevaseed meanings; generic gear renamed to unique names; dragon manifestation 300s + pact+relic condition (PWR-018/019/020, DRA-004/005/006); relic distribution RLC table added; Exa=Relic Melsche, Inead=Relic Sepiroth (Eden unaware until awakening); Eden Unbind/Overbloom rename proposed (CFX-011/OPN-019) | DRAFT/LOCKED-mix |
| CHG-013 | 2026-12-27 | Owner review follow-up 4 applied | Diversified meanings (removed repeated Oath); relics can be weapon/armor/item not only core; relic has special power without host and stronger with rightful host (DRA-008/PWR-021); dragon armor names set to 3 words | DRAFT/LOCKED-mix |
| CHG-014 | 2026-12-27 | Owner approved all remaining OPEN proposals | OPN-010/011/012/013/019/020 + DRA-011/012 locked; CFX-011 resolved; OVR/GRR/DRA/RLC/HB statuses set LOCKED | LOCKED |

## 1.5 Open Decisions
| ID | Topic | Question | Default/proposal | Status |
|---|---|---|---|---|
| OPN-001 | Noctyrr spelling | Noctyrr or Noctryn? | Noctyrr | LOCKED |
| OPN-002 | Non-Eden Aevaseed 1-word name | Use unique (not position-bound) as Aevaseed name? | No (overridden) | OVERRIDDEN (owner 2026-12-27): Aevaseed/Unbind/Overbloom names free as long as unique per character; position does not matter. |
| OPN-003 | Overbloom 3 unique words | Final 3 unique words (no generic English tail)? | Yes | LOCKED-FORMAT |
| OPN-004 | Gear evolution 2/3 words | Final 2/3-word names? | Yes | LOCKED-FORMAT |
| OPN-005 | Vault Zerphinia-only | Only Zerphinia mana-metal items stored/summoned via Vault Card? | Yes, hard Zerphinia-only | LOCKED (owner 2026-12-27, option A) |
| OPN-006 | S-real/S-shown baseline | Baseline accepted? | Yes | LOCKED |
| OPN-007 | Zerphinia knowledge | Public or secret? | Public | LOCKED |
| OPN-008 | Mechanical dragon armor will-bearers | All will-bearers, Arc 17+? | Yes | LOCKED (owner 2026-12-27): manifest/use Arc 17+ |
| OPN-009 | Hushborn system name | Hollowbrand? | Yes | LOCKED-NAME |
| OPN-010 | Overbloom final names | Approve proposed 3-word unique names for all Unbind users? | See POWR-OVR table | LOCKED (owner 2026-12-27) |
| OPN-011 | Gear evolution final names | Approve proposed 2/3-word evolution names? | See POWR-GEAR table | LOCKED (owner 2026-12-27) |
| OPN-012 | Hollowbrand mechanics | Approve Hollowbrand tiers/cost/counter model? | See POWR-HB table | LOCKED (owner 2026-12-27) |
| OPN-013 | Will-bearer dragon armor names | Approve armor names/owners list? | See POWR-DRA table | LOCKED (owner 2026-12-27) |
| OPN-014 | Eden Aevaseed exception | Keep Eden seeds Noctyrr/Arkheva/Corvalis even though Unbind first words differ? | Yes (exception) | RESOLVED by PWR-012 (names free/unique; Unbind/Overbloom must contain Aevaseed name) |
| OPN-015 | Lysette pistol name | Tesk (kits) or Tesk (equipment)? | Tesk | LOCKED (owner 2026-12-27) |
| OPN-016 | Vault material scope | Hard Zerphinia-only or conduit-only? | A: hard Zerphinia-only | LOCKED (owner 2026-12-27) |

## 1.6 Canon Conflicts (owner decision needed)
| ID | Conflict | Current canon | Owner/new direction | Impact | Proposed resolution | Status |
|---|---|---|---|---|---|---|
| CFX-001 | Lysette right pistol name | kits.md `[Tesk]`; equipment.md `[Tesk]` | master draft used Tesk | gear/glossary/chapters | **Tesk** final. Align equipment/glossary on migration. | RESOLVED (owner 2026-12-27) |
| CFX-002 | Vault contents material rule | world-lock/systems: stores weapons/armor/tools/ammo/sealed supplies/inert mana items; no Zerphinia-only restriction; no living/perishable/person/beast/soul-bound. | OPN-005: only Zerphinia mana-metal items stored/summoned via Vault Card. | Vault behavior, supplies/ammo, migration | **A) hard Zerphinia-only** (owner 2026-12-27). Migration needed. | RESOLVED (owner 2026-12-27) |
| CFX-003 | Power model | bible/systems.md uses Aevum+Tenet/Class/Job/Mana/Aura stack. | v5: formless Aevaseed main axis, conduit support, Call action, no active B/W/C combat typing. | systems/kits/chapters | **Aevum v5 accepted** (owner 2026-12-27). Migrate in Fase 3. | RESOLVED-DIRECTION |
| CFX-004 | Naming rule conflict | OPN-002 forced Aevaseed=first Unbind word. | Owner override: names free, unique per character, position irrelevant. | naming system | OPN-002 overridden. New rule: Aevaseed/Unbind/Overbloom names free as long as unique and non-generic. | RESOLVED (owner 2026-12-27) |
| CFX-005 | Hollowbrand term overlap | no current canon use as system; WRLD-038 master said "Ashen Crowns / Hollowbrand". | Hollowbrand = Hushborn system name. | naming clarity | **Yes**. Hollowbrand = system only; Ashen Crowns = faction. | RESOLVED (owner 2026-12-27) |
| CFX-006 | Noctyrr Gate remnants | some active texts still contain `[Noctyrr Gate]`. | Noctyrr Gate locked. | migration cleanup | **Yes**, clean in Fase 3. | RESOLVED (owner 2026-12-27) |
| CFX-007 | Spirit body material | spirits described mechanical-mythic; Zerphinia not always explicit. | v5 draft: spirit bodies must be Zerphinia mana-metal. | all spirits | **Yes**. Spirit body must be Zerphinia mana-metal / Zerphinia-cored. | RESOLVED (owner 2026-12-27) |
| CFX-008 | Generic/non-unique names | draft names used generic tails. | All names must be unique and not generic. | all name tables | **Locked rule**: all Aevaseed/Unbind/Overbloom/gear-evolution names must be unique and non-generic. | RESOLVED (owner 2026-12-27) |
| CFX-009 | Dragon armor window/scope | term not formally defined; window Arc 17+ draft. | Manifest/use mechanical dragon armor Arc 17+. Will-bearers can manifest mechanical armor. | armor owner list/window | **Arc 17+** (owner 2026-12-27). Scope still needs host mapping confirmation. | RESOLVED-WINDOW (owner 2026-12-27) |

---
# 2. WRLD — World

## 2.1 Cosmology & Lore
| ID | Fact | Status | Evidence |
|---|---|---|---|
| WRL-001 | Elysmar is the world; Aiwa is planet's mind/mother of all beings (registry). | LOCKED | systems.md/creatures.md/world.md |
| WRL-002 | Ten Sovereigns (guardian gods) stood in Tenfold Covenant. | LOCKED | creatures.md |
| WRL-003 | Melsche = Emperor of Void, soul of Void, not born on Elysmar; god of Nexus exiled into void before Elysmar named. Not dragon. | LOCKED(secret) | secrets.md/proposals/timeline |
| WRL-004 | Covenant Lid & Hearth (option 1): Melsche holds Void as lid over Hush source; Aiwa gives mortal hearth bloodline carrying Melsche's Nexus memory; Void takes only those who choose to stay; Eden is hearth/heir; inherits and passes to children. | LOCKED(secret) | secrets.md |
| WRL-005 | Aiwa met Melsche in void; inspired human shape from Melsche; Aiwa still maker/mother, guardian bodies source of humanity. | LOCKED(secret) | secrets.md X3c1 |
| WRL-006 | Melsche's true form human-shaped in Nexus; dragon mode only guise. | LOCKED(secret) | secrets.md |
| WRL-007 | Myrrhen dissolved body into Elysmar as mana (life-current); mana is her body. | LOCKED | creatures.md |
| WRL-008 | Rejection: mana accepts what Myrrhen birthed; Valkyries/bound souls foreign; Eden lives because Void wraps him. | LOCKED | creatures.md |
| WRL-009 | Kaurveth corrupted by Ulmereth; body sunk beneath Void as Hush core; will bound in mortal line. | LOCKED | creatures.md |
| WRL-010 | Ulmereth is Origin Hushborn / Hollow Sovereign (final boss Arc 19). Melsche not villain. | LOCKED | world-lock/systems |
| WRL-011 | Eden is reincarnation of Melsche / leader of Thirteenth Vigil; 12 Pillars obey Eden/Emperor. | LOCKED | kits/world-lock |
| WRL-012 | Noctyrr/Arkheva/Corvalis are Eden's 3 Aevaseeds (formless anchors in v5). | LOCKED(record) | world-lock/characters |
| WRL-013 | Aiwa arrives in Elysmar fleeing Ulmereth; makes covenant with Melsche; becomes planet's mind. | LOCKED | world-lock.json |
| WRL-014 | Guardian dragons made from Aiwa's essence; only Melsche human-shaped among them. | LOCKED | world.md/creatures |
| WRL-015 | First war: dragons fight Ulmereth; win but drained; Ulmereth wounds south pole and sleeps (root of Wound). | LOCKED | world.md/timeline |
| WRL-016 | Second invasion era: Ulmereth stirs ~BR 1050, reopens wound; PR 93 summoning widens it. | LOCKED | timeline/world |
| WRL-017 | Solar system: 1 sun Solis; 2 moons Aurel/Nox; 7 planets incl Elysmar (Cinderis,Verran,Elysmar,Kharos,Thalme,Orvane,Yser). | DRAFT | world.md |
| WRL-018 | Lineday: 2x/year (spring+autumn) when Aurel/Nox/Solis align. | LOCKED | systems.md |

## 2.2 Geography & Places
| ID | Place | Type | Key detail | Status | Evidence |
|---|---|---|---|---|---|
| GEO-001 | Elysmar | planet | 3x Earth's surface; 7 continents mirrored E-W; pop ~80% Earth due invasion. | LOCKED | world.md |
| GEO-002 | Halveren | continent | north-center (Europe-analog note only). Verandel ~90%. | LOCKED | world.md |
| GEO-003 | Kesharra | continent | largest, west; ~8% invasion SW islands/coasts. | LOCKED | world.md |
| GEO-004 | Vastlund | continent | east across Gray Gulf; ~5% invasion southern isthmus. | LOCKED | world.md |
| GEO-005 | Okarune | continent | south of Halveren; ~97% gray. | LOCKED | world.md |
| GEO-006 | Selvara | continent | south-east; ~98% invasion. | LOCKED | world.md |
| GEO-007 | Ruhnmara | continent | south-west; 100% fallen. | LOCKED | world.md |
| GEO-008 | Glaceren | continent/pole | south pole; 100% since Breach. Wound site. | LOCKED | world.md |
| GEO-009 | The Wound | world wound | south pole; Ulmereth wound; beneath Void/Hush source context. | LOCKED | world.md/creatures |
| GEO-010 | The Pale | dead land | gray, silent, mana-eaten; 30% planet surface incl Pale seas. | LOCKED | world.md/creatures |
| GEO-011 | Hallowcrest | academy/city | terraced plateau above Solmarch; main early setting. | LOCKED | world.md |
| GEO-012 | Solmarch | capital | capital of Verandel, on slope to river. | LOCKED | world.md |
| GEO-013 | Silverfell | palace | Argentine palace, gray stone on lake 2 days north of Solmarch. | LOCKED | world.md |
| GEO-014 | Kettlewick / Gold Hearth | village/forge | Wystan Wren workshop; hour by car from Silverfell. | LOCKED | world.md/characters |
| GEO-015 | Southern Wall / Teeth | fortification | black stone wall on Teeth strait; holds front. | LOCKED | world.md |
| GEO-016 | Heaven Gate / Heaven Vault | divine realm | Sepiroth realm/Vault; outside Verandel's era. | LOCKED | world.md/systems |
| GEO-017 | The Void | boundary realm | Melsche boundary; Noctyrr Gate access. | LOCKED | world.md |
| GEO-018 | Maw | basin | sunken basin around Wound; no sea route in; land entry only. | DRAFT | glossary/world |
| GEO-019 | Norhaven | district/city ref | appears in Arc 0 Tallow Row/North Lantern context. | DRAFT | arc-0/glossary |
| GEO-020 | Tallow Row / North Lantern | city locations | Arc 0 opening/action locations. | LOCKED(arc0) | arc-0 |

## 2.3 Timeline & History (key anchors)
| ID | Date/Window | Event | Status | Evidence |
|---|---|---|---|---|
| HIS-001 | before Elysmar named | Melsche exiled from Nexus into void. | LOCKED(secret) | timeline/secrets |
| HIS-002 | before humans | Aiwa arrives fleeing Ulmereth; covenant with Melsche; dragons made; first war. | LOCKED | timeline |
| HIS-003 | BR 4050 context | Binding of Thrones: gods' wills sealed into mortal souls; exceptions Melsche/Sepiroth. | LOCKED | timeline/creatures |
| HIS-004 | long before BR 1050 | first humans from dragons' broken bodies. | LOCKED | timeline |
| HIS-005 | BR 1050 | Breach: Wound reopens. Night the Relics Vanished. | LOCKED | timeline |
| HIS-006 | PR 0 | Reckoning: Pale crosses onto human land. | LOCKED | timeline |
| HIS-007 | PR 53-68 | Iron King Gerulf conquers Halveren. | LOCKED | timeline |
| HIS-008 | PR 83 | Aldous meets Liora at Okarune front. | LOCKED | timeline |
| HIS-009 | PR 93 | Rite of Far Door drags Melsche off throne; Melsche gives self to unborn Eden; Iron King dies. | LOCKED | timeline |
| HIS-010 | PR 94-03-03 | Eden born. | LOCKED | timeline |
| HIS-011 | PR 104 | Liora killed by Vennaq at Saltmill bridge; Eden sealed. | LOCKED | timeline/creatures |
| HIS-012 | PR 106 | Seraphine kidnapped by Frost Hand; Eden saves her (age 12). | LOCKED | timeline |
| HIS-013 | PR 107 | Thirteenth Vigil created. | LOCKED | timeline |
| HIS-014 | PR 108 | Eden enters Hallowcrest as Eden Wren. | LOCKED | timeline |
| HIS-015 | PR 110 | Corentin Hollen executed (Veil) by Vigil. | LOCKED | timeline |
| HIS-016 | PR 112-10-31 to 11-09 | Arc 0 (CH 1-10). | LOCKED | arc-0/series |
| HIS-017 | PR 112-11-10 to 113-02-01 | Arc 1 (CH 11-54). | LOCKED | arc-1/series |
| HIS-018 | PR 112-12-27 to 113-02-09 | Arc 2 CH 55-100 window shown in outline. | DRAFT | arc-2 outline |
| HIS-019 | PR 114-06-26 | Graduation (end Arc 3). | LOCKED | timeline/series |
| HIS-020 | Arc 19 | Final boss: Ulmereth/Hollow Sovereign. | LOCKED | world-lock/series |
| HIS-021 | Arc 20 (ch 951+) | Reveal locks (eden_hearth/aiwa_planet/melsche_nexus) allowed. | LOCKED | reveal-guard |

## 2.4 Factions, Institutions, Law, Society
| ID | Name | Type | Key detail | Status | Evidence |
|---|---|---|---|---|---|
| FAC-001 | Thirteenth Vigil | secret faction | Eden + 12 Pillars. Hunt Veils. | LOCKED | groups |
| FAC-002 | Squad 9 | academy squad | Eden, Rowan, Clara, Piers, Mira, Tomas + Lysette attached supervisor. | LOCKED | world/groups/relationships |
| FAC-003 | Ashen Crowns | antagonist faction | heirs of 11 conquered kingdoms; terror network. | LOCKED | groups/creatures |
| FAC-004 | Hollowbrand | power system name (not faction) | Hushborn power system. | LOCKED-NAME | owner OPN-009 |
| FAC-005 | Vault Keepers / Registry House | institution | neutral custody/transfer; Vault Oath; oath breaker dies/soul returns to Aiwa. | LOCKED | systems/world-lock |
| FAC-006 | Crown Police / Order of Balance | state body/order | investigation/arrests/prosecution. | LOCKED | groups |
| FAC-007 | Royal Guard / Order of Throne | state body/order | king/palace/assembly guard. | LOCKED | groups |
| FAC-008 | Wall Army / Order of Tower | state body/order | Southern Wall. | LOCKED | groups |
| FAC-009 | Hallowcrest | academy | 6 years, entry 14, Ladder, Winter Ball, Twentieth Rule. | LOCKED | world.md |
| FAC-010 | Council of Masters | order council | masters under king. | LOCKED | groups |
| FAC-011 | Cabinet/Ministries | civil government | PM + 7 ministers; Household Office separate. | LOCKED | groups |
| FAC-012 | Assembly of Nations | inter-nation body | 13 nations with Crown Wells + Tawanqar observer. | LOCKED | world/groups |
| FAC-013 | Iron Faction | political antagonist | court nobles wanting war king/Void Host weapon. | LOCKED | groups |
| FAC-014 | Emberhouse Compact | cartel | mana-stone monopoly/claim market. | LOCKED | groups/world |
| FAC-015 | Frost Hand | Volkhovar covert unit | kidnapped Seraphine PR 106. | LOCKED | timeline/groups |

## 2.5 World Systems (non-combat)
| ID | Domain | Rule | Status | Evidence |
|---|---|---|---|---|
| WLD-001 | Era/tech | PR 112 = 1980s level + mana engineering. No microchip/digital computer/internet/mobile/satellite/rocket/nuke/space travel. | LOCKED | systems/world-lock |
| WLD-002 | Mana engineering | mana stone, veinline, mana lamp, ward glass, bellwire, mana engine, mana-lock guns. | LOCKED | systems/world |
| WLD-003 | Economy/trade | Zerphinia/vein mines/refineries/export routes strategic; crowns/charters/customs control. | LOCKED | world.md |
| WLD-004 | Education | Hallowcrest 6 years; Year 5 field/Wall; Year 6 command; Twentieth Rule. | LOCKED | world.md/timeline |
| WLD-005 | Faith | Lumen faith, old gods/tenets as faith/ritual/politics; not sermonized. Thirteenth/Veil truth secret. | LOCKED | world.md |
| WLD-006 | Law/identity | Vault Oath, custody record, missing custody, no identity theft; middle name soul-bound. | LOCKED | systems/world-lock |
| WLD-007 | Language | Common Tongue learned lingua franca; native languages distinct per nation/region. | LOCKED | world.md/glossary |
| WLD-008 | Transport/comm | cars/buses/trams/trains/telephones/radio/TV; no sat/phone apps. Bellwire/radio for messages. | LOCKED | systems/world |
| WLD-009 | Daily life | mana devices common; active spellcraft uncommon/trained. | LOCKED | systems.md |
| WLD-010 | Medicine | hospitals/X-ray/surgery/antibiotics; healers rare and tire. | LOCKED | systems.md |
| WLD-011 | Death/afterlife | death real; no revive dead. Soul/name rules strict. Hearth covenant may allow choice for soul in Void (secret). | LOCKED(secret/core) | secrets/systems |
| WLD-012 | War limits | no mana bomb by Vein Recoil; powder fails near mana. | LOCKED | systems.md |
| WLD-013 | Calendar | PR/BR, 12 months, 7-day week, bells (1st bell=06:00), Lineday 2x/year. | LOCKED | timeline/systems |
| WLD-014 | Reveal locks | eden_hearth/aiwa_planet/melsche_nexus first allowed 951 (Arc 20). | LOCKED | reveal-guard |

## 2.6 Secrets / Reveal Safety
| ID | Secret | Who knows (limited) | First allowed | Status |
|---|---|---|---:|---|
| SEC-001 | Eden is Melsche hearth/heir reincarnation context | Eden/very limited secret circle (per canon) | 951 for nexus/aiwa/hearth reveals | LOCKED |
| SEC-002 | Aiwa planet mind / covenant detail | very limited | 951 | LOCKED |
| SEC-003 | Melsche from Nexus/exiled | very limited | 951 | LOCKED |
| SEC-004 | Eden secret gear/Noctyrr Gate/Vault/true reading/Thirteenth Vigil | Eden + need-to-know secret keepers | private/no-witness | LOCKED |
| SEC-005 | Veil face-theft truth | public does not know | never public casually | LOCKED |
| SEC-006 | [Hearth] Tenet unread until arc 15 | secret | arc 15 | LOCKED |

---
# 3. CHAR — Characters

## 3.1 Character Index (all named key characters)
| ID | Name | Category | Affiliation | Role/Class | Aevaseed (1) | Main conduits | S-real | S-shown | Unbind (2, arc) | Overbloom (3, proposal) | Status |
|---|---|---|---|---|---|---|---:|---:|---|---|---|
| CHR-001 | Eden Aster Argentine (Eden Wren) | Protagonist | Thirteenth Vigil/Squad 9 | Lancer (public) / Void Heir | Noctyrr/Arkheva/Corvalis | Exa (Melsche relic), Inead (Sepiroth relic), Umra, Corvine | S4 | S2 | Noctyrr Veythrun / Arkheva Seraphar / Corvalis Asterlock (11, proposal) | Noctyrr Veythrun Solveth / Arkheva Seraphar Caelvoss / Corvalis Asterlock Latchyr (proposal) | LOCKED (owner 2026-12-27) |
| CHR-002 | Lysette Maren Hollen | Protagonist | Squad 9/Discipline Committee | Inquisitor | Auda | Rill,Tesk(or Tesk,CFX-001),Sabrivelle,Vesper | S2 | S2 | Auda Serenith (3) | Auda Serenith Quelloris (proposal) | LOCKED |
| CHR-003 | Rowan Tallis | Protagonist | Squad 9 | Vanguard | Tirra | Oris,Sunward,Cindralis,Helio | S2 | S2 | Tirra Eldrune (4) | Tirra Eldrune Solvaris (proposal) | LOCKED |
| CHR-004 | Clara Belmont | Protagonist | Squad 9 | Mender/Field Healer | Ressa | Mora,Renn,Myravelle,Thistlehare | S2 | S2 | Ressa Mirenne (4) | Ressa Mirenne Viridane (proposal) | LOCKED |
| CHR-005 | Felix Ashgrove | Protagonist | Eden friend / Year 5 | Ranger/Marksman-Tracker | Vant | Nera,Sylvareen,Murk | S2 | S2 | Vant Oeluri (6) | Vant Oeluri Noctrail (proposal) | LOCKED |
| CHR-006 | Seraphine Aurenmark | Protagonist | circle | Red Blade/Trickster | Vael | Liss,Rubevane,Rusk | S2 | S2 | Vael Sarrowen (8) | Vael Sarrowen Mirravel (proposal) | LOCKED |
| CHR-007 | Valerius Aurenmark | Major | Discipline Committee | Duelist/Commander | Esk | Kest,Ferridane,Gallow | S3 | S3 | Esk Thorvane (5) | Esk Thorvane Judicar (proposal) | LOCKED |
| CHR-008 | Ishani of Saravant | Major | Hallowcrest (Year 6 context) | Niveth host / dream mage | Ilm | Veth,Somnivelle,Thalin | S2 | S2 | Ilm Soravine (10) | Ilm Soravine Somnurel (proposal) | LOCKED |
| CHR-009 | Duke Aldous Argentine | Major/Master | Argentine/Royal Guard | Knight-Duke | Durn | Garr,Sevar,Grisk | S5 | S4 | Durn Kessarin (6) | Durn Kessarin Ferrumarch (proposal) | LOCKED |
| CHR-010 | King Theodric IV | Major/Master | Crown | King/Paladin | Orrin | Tamu,Oru,Cervanyx,Eilen | S5 | S4 | Orrin Caldwyn (14) | Orrin Caldwyn Regnivar (proposal) | LOCKED |
| CHR-011 | Ysolde Lisle | Major | Crown/Intelligence | Occultist | Cathra | Nyn,Astravelle,Sensu | S4 | S3 | Cathra Ivenmere (7) | Cathra Ivenmere Scriptel (proposal) | LOCKED |
| CHR-012 | Tesfane Okoru | Major | Training Command/Hallowcrest | Warden | Hesk | Tuun,Durnelith,Brann | S3 | S3 | Hesk Morgaun (9) | Hesk Morgaun Gravhold (proposal) | LOCKED |
| CHR-013 | Hildegard Ostwald | Major | Hallowcrest | Headmistress/Bell Warden | Mirren | Iri,Vitravelle,Nocte | S3 | S3 | Mirren Sallowine (9) | Mirren Sallowine Custodra (proposal) | LOCKED |
| CHR-014 | Hiraga Ren | Major | newcomer (Akizane) | Duelist/Blade of School | Osen | Kagehira,Kagetsura,Kiyosuru | S2 | S2 | Osen Aruvane (7) | Osen Aruvane Kireth (proposal) | LOCKED |
| CHR-015 | Irina Tovar | Major | newcomer (Kelderan/Okarune) | Sentinel/Ground-Warden | Ulva | hook-staff,Tegmire,Wickhound | S2 | S2 | Ulva Dremmar (8) | Ulva Dremmar Telluris (proposal) | LOCKED |
| CHR-016 | Sigrun Vold | Major | newcomer (Skarnheim) | Warden/Shield of North | Frenna | short axe,Runaskeld,Rimebear | S2 | S2 | Frenna Skorvald (9) | Frenna Skorvald Borealis (proposal) | LOCKED |
| CHR-017 | Piers Lund | Support | Squad 9 | support spear | Pip (draft) | kit TBD | S2 | S2 | TBD | TBD | DRAFT |
| CHR-018 | Mira Dosh | Support | Squad 9 | shield bearer | Myn (draft) | kit TBD | S2 | S2 | TBD | TBD | DRAFT |
| CHR-019 | Tomas Hine | Support | Squad 9 | scout/runner | Bram (draft) | kit TBD | S2 | S2 | TBD | TBD | DRAFT |
| CHR-020 | Sera | Support | Arc 0 context / open | support | Lio (draft) | TBD | S2 | S2 | TBD | TBD | DRAFT |
| CHR-021 | Oren | Support | Arc 0 context / open | support | Joss (draft) | TBD | S2 | S2 | TBD | TBD | DRAFT |
| CHR-022 | Beatrix Hollen | Master/Support | Crown Police | Commissioner | Cuff (draft) | pistol | S4 | S3 | none | none | DRAFT |
| CHR-023 | Gideon Valdis | Master | Wall Army | Lord Marshal | Wall (draft) | shield | S4 | S4 | none | none | DRAFT |
| CHR-024 | Rosalind Mereaux | Master | Navy | Admiral | Tide (draft) | cutlass | S4 | S3 | none | none | DRAFT |
| CHR-025 | Fennick Ashgrove | Master | Rangers/Warden | Warden | Mark (draft) | bowgun | S4 | S3 | none | none | DRAFT |
| CHR-026 | Cyprian Vey | Master | Mage Corps | Archmage | Glyph (draft) | staff | S5 | S4 | none | none | DRAFT |
| CHR-027 | Agnete Rosk | Master | Medical Corps | Mother Superior | Mercy (draft) | halberd | S4 | S3 | none | none | DRAFT |
| CHR-028 | Matthias Kord | Master | Air Cavalry | Captain-General | Gale (draft) | spear | S4 | S3 | none | none | DRAFT |
| CHR-029 | Helene Varga | Master | Supply Corps | Steward | Load (draft) | hammer | S3 | S3 | none | none | DRAFT |
| CHR-030 | Piet Okafor-Dunst | Master | Engineer Corps | Forgemaster | Forge (draft) | rifle/tool | S4 | S3 | none | none | DRAFT |
| CHR-031 | Bertram Quell | Support | Argentine | butler/aide | Shade (draft) | Bren (kit) | S3 | S2 | none | none | DRAFT |
| CHR-032 | Greta Vos | Support | Argentine | head maid | Key (draft) | Sera (kit) | S3 | S2 | none | none | DRAFT |
| CHR-033 | Ilse Brandmeier | Support | Hallowcrest | Spell Grammar professor | none | book | S1 | S1 | none | none | LOCKED |
| CHR-034 | Halvard Strent | Support | Hallowcrest | Vice-headmaster | none | none | S0 | S0 | none | none | LOCKED |
| CHR-035 | Liora | Past/dead | Argentine/Valkyrie line | smith/enchanter mother | - | Aster/Tamu/Oru legacy | - | - | none | none | LOCKED |
| CHR-036 | Varin Corvine / House Corvine | Antagonist (human) | House Corvine | noble line (name collision watch) | TBD | TBD | TBD | TBD | none | none | DRAFT |
| CHR-037 | Ilsabet Rorke | Antagonist->ally | Ashen Crowns remnant | Crown of Kaldmark | Gryle (draft link) | Gryle | S4 | S3 | none | none | DRAFT |
| CHR-038 | Wystan Wren | Support | Kettlewick/Gold Hearth | Golden Hammer smith | - | forge | S3 | S2 | none | none | LOCKED |
| CHR-039 | Count Lucan Merrow | Antagonist | Intelligence Service/Ashen Crowns | Regent/master | - | stiletto | S3 | S2 | none | none | LOCKED |
| CHR-040 | Archduke Halberg | Antagonist | Iron Faction | court noble | - | none | S2 | S2 | none | none | LOCKED |
| CHR-041 | Ambrose Kell | Antagonist | Emberhouse Compact | cartel front; Kaurveth host | - | none | S2 | S2 | none | none | LOCKED |
| CHR-042 | Empress Dragomira | Antagonist/host | Volkhovar | empress; Vehra host | Throne(draft) | crown/axe forms | S5 | S4 | none (god-power) | none | LOCKED |
| CHR-043 | Sepiroth | Sovereign god | Heaven Vault | Dragon of Heaven's Vault | n/a | vault/realm | S6+ | myth | n/a | n/a | LOCKED |
| CHR-044 | Melsche | Sovereign god | Void/Nexus | Emperor of Void | n/a | void/Noctyrr origin | S6+ | myth | n/a | n/a | LOCKED(secret) |
| CHR-045 | Aiwa | Planet mind/goddess | Elysmar | planet mind/mother | n/a | world body | S6+ | myth | n/a | n/a | LOCKED(secret) |
| CHR-046 | Ulmereth | Final boss | Hush/Wound | Hollow Sovereign/Origin Hushborn | Hollow(draft) | domain/body | S6+ | S5 | n/a | n/a | LOCKED |
| CHR-047 | Vesk | Pillar X | Thirteenth Vigil | Scout/Infiltrator | Ember (draft) | Nightcloak Shade, knife | S4 | S3 | n/a | n/a | LOCKED |
| CHR-048 | Gorrath | Pillar IX | Thirteenth Vigil | Warden/Bulwark | Gorr (draft,collision) | Gatewall Plate, great shield | S4 | S3 | n/a | n/a | LOCKED |
| CHR-049 | Mirelle | Pillar VIII | Thirteenth Vigil | Duelist/Silent Blade | Hush (draft) | Hushless Plate, thin blade | S4 | S3 | n/a | n/a | LOCKED |
| CHR-050 | Hald | Pillar VII | Thirteenth Vigil | Ranger/Archer | Longshot(draft) | Longshade Plate,long rifle | S4 | S4 | n/a | n/a | LOCKED |
| CHR-051 | Sefa | Pillar VI | Thirteenth Vigil | Pathfinder/Doorwright | Gatepath(draft) | Gateweave Shroud,door-map | S5 | S4 | n/a | n/a | LOCKED |
| CHR-052 | Lysandre | Pillar V | Thirteenth Vigil | Mender/Chill-healer | Mend(draft) | Frostbloom Mail | S5 | S4 | n/a | n/a | LOCKED |
| CHR-053 | Kaedros | Pillar IV | Thirteenth Vigil | Knight/Breaker | Break(draft) | Breakwall Plate,hammer | S5 | S4 | n/a | n/a | LOCKED |
| CHR-054 | Ombrevar | Pillar III | Thirteenth Vigil | Commander/General | Deep(draft) | Tidecore Plate,greatsword | S5 | S4 | n/a | n/a | LOCKED |
| CHR-055 | Oriane | Pillar II | Thirteenth Vigil | Commander/Herald | Herald(draft) | Herald Umbra,banner staff | S5 | S4 | n/a | n/a | LOCKED |
| CHR-056 | Nihl | Pillar I | Thirteenth Vigil (rival->joins) | Void Knight (Eden mirror) | Nihil(draft) | Nihra, Void blade | S5 | S4 | n/a | n/a | LOCKED |
| CHR-057 | Oreth | Pillar XI | Thirteenth Vigil | Gatewarden | Bar(draft) | Gatewarden Plate,gate-bar | S4 | S3 | n/a | n/a | LOCKED |
| CHR-058 | Idrun | Pillar XII | Thirteenth Vigil | Bell-keeper/Last Ending | Bell(draft) | Bellknell Shroud,bell-staff/blade | S4 | S3 | n/a | n/a | LOCKED |

## 3.2 Appearance Anchors (all 50 from appearance.md)
| ID | Name | Anchor summary (first mention only) | Distinct trait | Status |
|---|---|---|---|---|
| APR-001 | Eden | dark black-brown hair, gold eyes (hidden), sharp-jawed calm, tall compact-muscular, old scars | one glove off only when angry | LOCKED |
| APR-002 | Lysette | long silver hair braid, deep blue-violet eyes, pale, slim upright | small gold hoop left ear; notebook | LOCKED |
| APR-003 | Rowan | messy light-brown hair, warm brown eyes, sun-browned grin, tall broad | long spear+broad shield | LOCKED |
| APR-004 | Clara | dark-brown low braid, hazel-brown eyes, warm round features, small slight | healer satchel/staff | LOCKED |
| APR-005 | Felix | dark messy hair, gray-green eyes, fair narrow dry | rifle case/marksman kit | LOCKED |
| APR-006 | Valerius | pale-gold neat hair, blue eyes, sharp jaw, tall athletic | polished uniform/greatsword | LOCKED |
| APR-007 | Seraphine | pale-gold hair with red ribbon, bright blue eyes, lively | red ribbon | LOCKED |
| APR-008 | Tesfane Okoru | cropped black hair, dark brown eyes, dark skin scarred, one-armed | missing one arm | LOCKED |
| APR-009 | Ysolde Lisle | dark pinned hair, gray eyes, pale tired composed | neat plain coat/papers | LOCKED |
| APR-010 | Hildegard Ostwald | iron-gray hair, one clouded eye, lined dry | cane/old academy coat | LOCKED |
| APR-011 | Duke Aldous | dark brown with gray temples, gold eyes, massive booming | noble coat/armor traces | LOCKED |
| APR-012 | Bertram Quell | silver-gray combed, pale gray eyes, immaculate butler | spotless gloves/teaspoon | LOCKED |
| APR-013 | Greta Vos | gray-brown bun, brown eyes, round strong forearms | ladle/apron/flour | LOCKED |
| APR-014 | Pim | light brown short hair twin-maid, bright brown eyes, small wiry | maid uniform | LOCKED |
| APR-015 | Odessa | light brown short hair twin-maid, bright brown eyes, small wiry | maid uniform | LOCKED |
| APR-016 | Old Hammond | white wisps, watery blue eyes, stooped | stable coat | LOCKED |
| APR-017 | Liora | long silver-gold hair, gold eyes, fierce-gentle, tall warrior-smith | feather motif | LOCKED |
| APR-018 | King Theodric IV | dark with gray hair, tired blue eyes, broad | crown/ring | LOCKED |
| APR-019 | Archduke Halberg | brushed-back gray, cold pale eyes, smooth political smile | expensive dark coat | LOCKED |
| APR-020 | Minister Pell | thinning brown, nervous dark eyes, pinched | ink-stained fingers | LOCKED |
| APR-021 | Halvard Strent | neat gray-brown, mild brown eyes, pleasant teacher mask | clean teacher coat | LOCKED |
| APR-022 | Count Merrow | gray hair, pale calculating eyes, kind mask thin lips | cane/polished court clothes | LOCKED |
| APR-023 | Ambrose Kell | dark slicked hair, sharp brown eyes, practiced smile | good coat/clean shoes/card case | LOCKED |
| APR-024 | Desmond Harrow | dark unkempt, hard gray eyes, gaunt scarred | ash/field grime | LOCKED |
| APR-025 | Ilsabet Rorke | dark red-brown tied back, hard green eyes, lean tough | practical field clothes | LOCKED |
| APR-026 | Brenner | brown cropped, bruised cheek cocky grin, bigger than Eden | taped knuckles | LOCKED |
| APR-027 | Pellan | sandy brown, light brown eyes, taller long reach | practice spear | LOCKED |
| APR-028 | Vesk | no hair visible, ember-lit eyes, shadowed inhuman | void/shadow form | LOCKED |
| APR-029 | Mirelle | long black low tie, dark eyes, pale still | dark coat | LOCKED |
| APR-030 | Gorrath | dark cropped, iron gray eyes, huge broad | shield armor | LOCKED |
| APR-031 | Corentin Hollen | silver hair, blue-violet family eyes, young once-kind | Hollen family look | LOCKED |
| APR-032 | Ishani | dark purple-black hair, violet eyes, sharp playful | Saravant style | LOCKED |
| APR-033 | The Tutor | dark neat hair, deep tired eyes, stern familiar | dream-court presence | LOCKED |
| APR-034 | Sepiroth | vast gold eyes, immense dragon | vault scales | LOCKED |
| APR-035 | Kaurveth | void-dark eyes, massive ruined divine | hunger/void | LOCKED |
| APR-036 | Nihl | dark hair, cold eyes, tall still | first-pillar severity | LOCKED |
| APR-037 | Academy assessor | gray at temples, sharp gray eyes, ink-stained fingers | clean office coat/record book | LOCKED |
| APR-038 | Dock clerk | combed flat, dull brown eyes, pale tired | ink fingers/short sleeves | LOCKED |
| APR-039 | Emberhouse show clerk | brown pinned hair, sales-bright eyes, fixed smile | white coat | LOCKED |
| APR-040 | Dock worker (grafted) | dark under cap, wary eyes, wind-worn | metal graft lines under wrist | LOCKED |
| APR-041 | Gate/yard captain | gray stubble, hard eyes, scarred | guard cloak/whistle | LOCKED |
| APR-042 | Rowan's dorm medic | brown tied back, tired kind eyes, sturdy | rolled sleeves | LOCKED |
| APR-043 | Senior records clerk | dark bun, narrow eyes, stern | ledger keys | LOCKED |
| APR-044 | Lamp-house night watchman | thinning hair, sleepy eyes, stocky | lamp hook | LOCKED |
| APR-045 | Arena judge | short gray, sharp eyes, sun-lined | judge flag | LOCKED |
| APR-046 | Hallowcrest healer | light brown bun, kind eyes, brisk | clean apron | LOCKED |
| APR-047 | City police officer (Hollen unit) | silver-flecked hair (some), gray eyes, hard | Crown Police coat | LOCKED |
| APR-048 | Lysette's mother | silver hair, blue-violet eyes, stern tired | police coat | LOCKED |
| APR-049 | Emberhouse guard | dark hair, flat eyes, broad | company badge | LOCKED |
| APR-050 | Ember terrorist (dock cell) | dark rough cut, restless eyes, wiry | dark coat/knife | LOCKED |

## 3.3 Relationships (key)
| ID | A | B | Type | Public | Secret/Note | Status |
|---|---|---|---|---|---|---|
| REL-001 | Eden | Lysette | partner/trust slow-burn | squadmates | first meeting CH1 rooftop; secret identity hidden | LOCKED |
| REL-002 | Eden | Squad 9 | leader/member trust | squad | secret gear hidden | LOCKED |
| REL-003 | Lysette | Beatrix Hollen | family | mother-daughter | - | LOCKED |
| REL-004 | Felix | Fennick Ashgrove | family | father-son | - | LOCKED |
| REL-005 | Eden | Wystan Wren | grandfather-like | hidden meetings | Argentine hidden at Hallowcrest | LOCKED |
| REL-006 | Eden | Liora | mother (dead) | legacy | bridge truth/Seal secrets | LOCKED |
| REL-007 | Eden | Aldous Argentine | adoptive/public noble context | Duke/ward context | deeper secret context | DRAFT |
| REL-008 | Eden | Melsche | god-reincarnation/hearth covenant | unknown public | secret until Arc 20 locks | LOCKED(secret) |
| REL-009 | Eden | Sepiroth | divine link/Vault | unknown public | reveal-locked | LOCKED(secret) |
| REL-010 | Rowan | Clara | romance slow-burn | squadmates | invitation arc 1 | LOCKED |
| REL-011 | Felix | Seraphine | romance slow-burn | friends/circle | later confession | LOCKED |
| REL-012 | Valerius | Ishani | rivals->partners | later | arc 3 meet | LOCKED |
| REL-013 | Seraphine | Eden | crush/one-sided past | royal/circle | saved at 12; not harem | LOCKED |
| REL-014 | Lysette | Rowan | first love outgrown | past | outgrown by arc 2 | LOCKED |

---
# 4. POWR — Power & Conduits

## 4.1 Aevum Core (v5 TARGET)
| ID | Rule | Value | Status |
|---|---|---|---|
| PWR-001 | Power source | Aevaseed is formless inner anchor (name+trait+will+resonance+limit). Main axis. | DRAFT(v5 target) |
| PWR-002 | Conduit role | Weapon/armor/spirit/item/interface/body-technique gives form; no independent power. | DRAFT(v5 target) |
| PWR-003 | Call | Aevaseed Call = action (say 1-word name) for serious use. Not a growth stage. | DRAFT(v5 target) |
| PWR-004 | Unbind | 2 unique words, arc-locked, chant+conviction, real stakes. Must contain the Aevaseed name (extension of Aevaseed). No permanent per-use price. | LOCKED |
| PWR-005 | Overbloom | 3 unique words, post-Unbind maturity+crisis+mastery. Must contain the Aevaseed name (evolution of Aevaseed). No CH 1-100. | LOCKED(format/window) |
| PWR-006 | Growth stages | S0 Stillseed, S1 First Stir, S2 Formwake, S3 Growmark, S4 Bloomrise, S5 Unbind, S6 Overbloom | LOCKED(names) |
| PWR-007 | Costs | mana, stamina, focus, heat/cold/Chill, ash exposure, collateral, cooldown, radius. | LOCKED(core) |
| PWR-008 | Formula | Aevaseed (source) + Call (control) + Conduit (form) + Cost/Limit | DRAFT(v5 target) |
| PWR-009 | B/W/C | Old W/C/B = archive note only; not active combat typing. | DRAFT(v5 target, CFX-003) |
| PWR-010 | Naming format | Aevaseed 1 word; Unbind 2 words and must include Aevaseed name; Overbloom 3 words and must include Aevaseed name. Gear evolution name up to 3 words. Dragon armor name 3 words. All names unique, non-generic. | LOCKED (owner 2026-12-27) |
| PWR-011 | Anti-filler | show call/conduit/effect/cost through action. | LOCKED |
| PWR-012 | Name freedom rule | Aevaseed/Unbind/Overbloom names are free as long as unique per character and non-generic. Unbind/Overbloom must contain Aevaseed name; position free. (overrides OPN-002) | LOCKED (owner 2026-12-27) |
| PWR-013 | Clarity rule | Each major action: "A activates (Aevaseed call), conduit X, effect Y, limit/cost Z, enemy responds W". | LOCKED |
| PWR-014 | Main-character evolution cadence | Power evolution every 4 arcs for all main characters. | LOCKED (owner 2026-12-27) |
| PWR-015 | Dragon armor cadence | Manifest/use mechanical dragon armor Arc 17+. | LOCKED (owner 2026-12-27) |
| PWR-017 | First-appearance meaning rule | On first appearance of Aevaseed/Unbind/Overbloom, show meaning in text after name: `[Name]` (Meaning). Example: `[Noctyrr]` (Void Door), `[Arkheva]` (Heavens Gate). Meaning must be short, unique-feeling, cool. | LOCKED (owner 2026-12-27) |
| PWR-018 | Dragon manifestation limit | Dragon manifestation and dragon armor max duration 300 seconds. | LOCKED (owner 2026-12-27) |
| PWR-019 | Dragon manifestation conditions | Dragon can manifest only after pact/agreement with host AND host has recovered that Sovereign's relic. Without both, no manifestation. | LOCKED (owner 2026-12-27) |
| PWR-020 | Relic distribution rule | Sovereign relics are distributed across arcs (found/transferred) until they reach rightful hosts. Relic form can be weapon/armor/item (not only core). Exa = Relic of Melsche; Inead = Relic of Sepiroth. Eden initially does not know; truth revealed at awakening. | LOCKED (owner 2026-12-27) |
| PWR-021 | Relic power rule | Relic has special power even without rightful host; with rightful host, power is much stronger and fully resonant. | LOCKED (owner 2026-12-27) |

## 4.2 S-Real / S-Shown Tracker
| ID | Character | S-real baseline | S-shown baseline | Notes | Status |
|---|---|---:|---:|---|---|
| SLV-001 | Eden | S4 | S2 | secret; may show higher in no-witness Vigil. | LOCKED-BASELINE |
| SLV-002 | Lysette | S2 | S2 | Year 5 baseline. | LOCKED-BASELINE |
| SLV-003 | Rowan | S2 | S2 | Year 5 baseline. | LOCKED-BASELINE |
| SLV-004 | Clara | S2 | S2 | Year 5 baseline. | LOCKED-BASELINE |
| SLV-005 | Felix | S2 | S2 | Year 5 baseline. | LOCKED-BASELINE |
| SLV-006 | Piers | S2 | S2 | Squad 9 baseline. | LOCKED-BASELINE |
| SLV-007 | Mira Dosh | S2 | S2 | Squad 9 baseline. | LOCKED-BASELINE |
| SLV-008 | Tomas Hine | S2 | S2 | Squad 9 baseline. | LOCKED-BASELINE |
| SLV-009 | Sera | S2 | S2 | support baseline. | DRAFT |
| SLV-010 | Oren | S2 | S2 | support baseline. | DRAFT |
| SLV-011 | Seraphine | S2 | S2 | early circle. | LOCKED-BASELINE |
| SLV-012 | Valerius | S3 | S3 | above Year 5 peers. | LOCKED-BASELINE |
| SLV-013 | Tesfane Okoru | S3 | S3 | instructor/warden. | LOCKED-BASELINE |
| SLV-014 | Hildegard Ostwald | S3 | S3 | headmistress/warden. | LOCKED-BASELINE |
| SLV-015 | Duke Aldous | S5 | S4 | master; may hide full. | DRAFT |
| SLV-016 | King Theodric IV | S5 | S4 | master. | DRAFT |
| SLV-017 | Ysolde Lisle | S4 | S3 | covert. | DRAFT |
| SLV-018 | Masters (general) | S4-S5 | varies | by role. | LOCKED-BASELINE |
| SLV-019 | Pillars opened early (Vesk/Gorrath/Mirelle) | S4 | S3 | commanders. | DRAFT |
| SLV-020 | Pillars senior (Sefa/Lysandre/Kaedros/Ombrevar/Oriane/Nihl) | S5 | S4 | general-class. | DRAFT |

## 4.3 Eden 3 Aevaseeds (special)
| ID | Aevaseed | Meaning (first appearance) | Origin | Formless trait/domain | Main conduits / relic link | Call examples | Cost/limit | Unbind (proposal, contains Aevaseed) | Overbloom (proposal, contains Aevaseed) | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| EAS-001 | Noctyrr | Void Door | Melsche legacy | void territory/shadow door/bound summon-route/conceal-hold | Exa (Relic of Melsche), Umra, Corvine; Noctyrr Gate interface | Noctyrr; [Shadow Reach] | Chill/focus/radius; secret/no-witness; overuse faint/bleed | Noctyrr Veythrun (Void Door Unshackled) | Noctyrr Veythrun Solveth (Void Door Sovereign Night) | LOCKED(seed)/PROPOSAL(unbind names) |
| EAS-002 | Arkheva | Heavens Gate | Sepiroth | vault/record/access/copy-route | Inead (Relic of Sepiroth), Vault Card access | Arkheva; [Gold Bolt] | mana; Aiwa-spark/Veil rule; no living/soul copy; temp copy; relic may refuse | Arkheva Seraphar (Heavens Gate Unsealed) | Arkheva Seraphar Caelvoss (Heavens Gate Sovereign Record) | LOCKED(seed)/PROPOSAL(unbind names) |
| EAS-003 | Corvalis | Heart Lock | Eden | key/sync/seal/authorize (protect by understanding) | Exa, Inead (sync Noctyrr+Arkheva) | Corvalis; [Seam Cut] | focus/correct condition; mana | Corvalis Asterlock (Heart Lock Unbound) | Corvalis Asterlock Latchyr (Heart Lock Sovereign Signet) | LOCKED(seed)/PROPOSAL(unbind names) |

## 4.4 Aevaseed Map (all main/support named chars)
| ID | Character | Aevaseed (1) | First-appearance meaning (PROPOSAL) | Core trait (formless) | Status |
|---|---|---|---|---|---|
| ASM-001 | Eden | Noctyrr | Void Door | void territory/shadow door/bound summon-route/conceal-hold | LOCKED |
| ASM-002 | Eden | Arkheva | Heavens Gate | vault/record/access/copy-route | LOCKED |
| ASM-003 | Eden | Corvalis | Heart Lock | key/sync/seal/authorize (protect by understanding) | LOCKED |
| ASM-004 | Lysette Maren Hollen | Auda | Truth Ear | witness/trace/truth-bind | DRAFT |
| ASM-005 | Rowan Tallis | Tirra | Dawn Wall | dawn barrier/push/hold | DRAFT |
| ASM-006 | Clara Belmont | Ressa | Living Thread | heal/stabilize/living line | DRAFT |
| ASM-007 | Felix Ashgrove | Vant | Trail Eye | path/trail/sense lock | DRAFT |
| ASM-008 | Seraphine Aurenmark | Vael | Mirror Wink | swap/decoy/attention split | DRAFT |
| ASM-009 | Valerius Aurenmark | Esk | Iron Verdict | verdict/bind/command pressure | DRAFT |
| ASM-010 | Ishani of Saravant | Ilm | Dream Veil | dream/sleep/calm/door | DRAFT |
| ASM-011 | Duke Aldous Argentine | Durn | Iron Decree | iron sentence/command | DRAFT |
| ASM-012 | King Theodric IV | Orrin | Crown Mandate | oath ward/lawful cut | DRAFT |
| ASM-013 | Ysolde Lisle | Cathra | Name Ledger | read/seal/restore name | DRAFT |
| ASM-014 | Tesfane Okoru | Hesk | Grave Pull | pull/hold/rescue force | DRAFT |
| ASM-015 | Hildegard Ostwald | Mirren | Ward Bell | ward/rule/room hold | DRAFT |
| ASM-016 | Hiraga Ren | Osen | True Edge | honest cut on false thing | DRAFT |
| ASM-017 | Irina Tovar | Ulva | Deep Trace | ground/body trace read | DRAFT |
| ASM-018 | Sigrun Vold | Frenna | Frost Keep | winter wall/hold line | DRAFT |
| ASM-019 | Piers | Pip | Route Ping | signal/route ping | DRAFT |
| ASM-020 | Mira Dosh | Myn | Pattern Hold | pattern lock/recall | DRAFT |
| ASM-021 | Tomas Hine | Bram | Iron Brace | brace/carry/hold | DRAFT |
| ASM-022 | Sera | Lio | Swift Step | quick step/evac | DRAFT |
| ASM-023 | Oren | Joss | Latch Pin | latch/pin/brace | DRAFT |

## 4.5 Unbind / Overbloom (LOCKED - must include Aevaseed name)
> Rule (PWR-012/PWR-017): Unbind/Overbloom must contain Aevaseed name. First appearance shows meaning: `[Name]` (Meaning).

| ID | Character | Aevaseed | Unbind (2, contains Aevaseed) | Unbind meaning (proposal) | Arc | Overbloom (3, contains Aevaseed) | Overbloom meaning (proposal) | Status |
|---|---|---|---|---|---:|---|---|---|
| OVR-001 | Eden | Noctyrr | Noctyrr Veythrun | Void Door Unshackled | 11 | Noctyrr Veythrun Solveth | Void Door Sovereign Night | LOCKED (owner 2026-12-27) |
| OVR-002 | Eden | Arkheva | Arkheva Seraphar | Heavens Gate Unsealed | 11 | Arkheva Seraphar Caelvoss | Heavens Gate Sovereign Record | LOCKED (owner 2026-12-27) |
| OVR-003 | Eden | Corvalis | Corvalis Asterlock | Heart Lock Unbound | 11 | Corvalis Asterlock Latchyr | Heart Lock Sovereign Signet | LOCKED (owner 2026-12-27) |
| OVR-004 | Lysette | Auda | Auda Serenith | Truth Ear Hushed Verdict | 3 | Auda Serenith Quelloris | Truth Ear Hushed Verdict Absolute | LOCKED (owner 2026-12-27) |
| OVR-005 | Rowan | Tirra | Tirra Eldrune | Dawn Wall Unbroken | 4 | Tirra Eldrune Solvaris | Dawn Wall Unbroken Sunrise | LOCKED (owner 2026-12-27) |
| OVR-006 | Clara | Ressa | Ressa Mirenne | Living Thread Gentle Bloom | 4 | Ressa Mirenne Viridane | Living Thread Gentle Bloom Everlife | LOCKED (owner 2026-12-27) |
| OVR-007 | Valerius | Esk | Esk Thorvane | Iron Verdict Storm Edict | 5 | Esk Thorvane Judicar | Iron Verdict Storm Edict Lawfall | LOCKED (owner 2026-12-27) |
| OVR-008 | Felix | Vant | Vant Oeluri | Trail Eye Shadow Path | 6 | Vant Oeluri Noctrail | Trail Eye Shadow Path Nightmark | LOCKED (owner 2026-12-27) |
| OVR-009 | Seraphine | Vael | Vael Sarrowen | Mirror Wink Scarlet Veil | 8 | Vael Sarrowen Mirravel | Mirror Wink Scarlet Veil Thousandfold | LOCKED (owner 2026-12-27) |
| OVR-010 | Ishani | Ilm | Ilm Soravine | Dream Veil Silent Garden | 10 | Ilm Soravine Somnurel | Dream Veil Silent Garden Slumber | LOCKED (owner 2026-12-27) |
| OVR-011 | Duke Aldous | Durn | Durn Kessarin | Iron Decree Stone March | 6 | Durn Kessarin Ferrumarch | Iron Decree Stone March Unbroken | LOCKED (owner 2026-12-27) |
| OVR-012 | King Theodric | Orrin | Orrin Caldwyn | Crown Mandate Royal Line | 14 | Orrin Caldwyn Regnivar | Crown Mandate Royal Line Sovereign | LOCKED (owner 2026-12-27) |
| OVR-013 | Ysolde | Cathra | Cathra Ivenmere | Name Ledger Hidden Script | 7 | Cathra Ivenmere Scriptel | Name Ledger Hidden Script Archive | LOCKED (owner 2026-12-27) |
| OVR-014 | Tesfane | Hesk | Hesk Morgaun | Grave Pull Deep Hold | 9 | Hesk Morgaun Gravhold | Grave Pull Deep Hold Undying | LOCKED (owner 2026-12-27) |
| OVR-015 | Hildegard | Mirren | Mirren Sallowine | Ward Bell Old Watch | 9 | Mirren Sallowine Custodra | Ward Bell Old Watch Keeper | LOCKED (owner 2026-12-27) |
| OVR-016 | Hiraga Ren | Osen | Osen Aruvane | True Edge Clear Dawn | 7 | Osen Aruvane Kireth | True Edge Clear Dawn Severance | LOCKED (owner 2026-12-27) |
| OVR-017 | Irina Tovar | Ulva | Ulva Dremmar | Deep Trace Earth March | 8 | Ulva Dremmar Telluris | Deep Trace Earth March Worldstep | LOCKED (owner 2026-12-27) |
| OVR-018 | Sigrun Vold | Frenna | Frenna Skorvald | Frost Keep North Vigil | 9 | Frenna Skorvald Borealis | Frost Keep North Vigil Wintercrown | LOCKED (owner 2026-12-27) |

## 4.6 Conduits / Gear (LOCKED)
> Note: Vault Card is universal (all Aiwa-spark fighters), not a personal Eden-only conduit row. Noctyrr Gate is a canon interface term (TRM-007), not listed as personal gear conduit row.
| ID | Owner | Conduit | Type | Zerphinia | Aevaseed link | Function | Evo 2 (proposal) | Evo 3 (proposal) | Status |
|---|---|---|---|---|---|---|---|---|---|
| GRR-001 | Eden | Exa | weapon/relic | yes | Corvalis/Noctyrr | Relic of Melsche (Eden unaware until awakening); lance/thrust/wing guard(block/hold)/Pillar Call locked | Exa Rend | Exa Rend Halcyon | LOCKED (owner 2026-12-27) |
| GRR-002 | Eden | Inead | weapon/relic | yes | Arkheva/Corvalis | Relic of Sepiroth (Eden unaware until awakening); vault copy/recall/cut conduit; no living/soul copy | Inead Recall | Inead Recall Arkdecree | LOCKED (owner 2026-12-27) |
| GRR-003 | Eden | Umra | armor | yes | Noctyrr/Corvalis | full-body shadow guard | Umra Duskwreath | Umra Duskwreath Aegis | LOCKED (owner 2026-12-27) |
| GRR-004 | Eden | Corvine | spirit beast | yes(required) | Noctyrr | mount/ram/route | Corvine Dreadram | Corvine Dreadram Nightmarch | LOCKED (owner 2026-12-27) |
| GRR-007 | Lysette | Rill | weapon | yes | Auda | trace/bind shot | Rill Trace | Rill Trace Quelloris | LOCKED (owner 2026-12-27) |
| GRR-008 | Lysette | Tesk | weapon | yes | Auda | second bind/support shot | Tesk Mark | Tesk Mark Quelloris | LOCKED (owner 2026-12-27) |
| GRR-009 | Lysette | Sabrivelle | armor | yes | Auda | stabilizer full-body | Sabrivelle Wardcoat | Sabrivelle Wardcoat Aegis | LOCKED (owner 2026-12-27) |
| GRR-010 | Lysette | Vesper | spirit | yes | Auda | sense relay | Vesper Relay | Vesper Relay Witnessmark | LOCKED (owner 2026-12-27) |
| GRR-011 | Rowan | Oris | weapon | yes | Tirra | dawn thrust | Oris Dawn | Oris Dawn Solvaris | LOCKED (owner 2026-12-27) |
| GRR-012 | Rowan | Sunward | shield | yes | Tirra | shield/line | Sunward Bastion | Sunward Bastion Aegis | LOCKED (owner 2026-12-27) |
| GRR-013 | Rowan | Cindralis | armor | yes | Tirra | anchor | Cindralis Rampart | Cindralis Rampart Aegis | LOCKED (owner 2026-12-27) |
| GRR-014 | Rowan | Helio | spirit | yes | Tirra | mount/carry | Helio Stride | Helio Stride Dawnrun | LOCKED (owner 2026-12-27) |
| GRR-015 | Clara | Mora | weapon/tool | yes | Ressa | heal focus | Mora Bloomrest | Mora Bloomrest Viridane | LOCKED (owner 2026-12-27) |
| GRR-016 | Clara | Myravelle | armor | yes | Ressa | vital stabilizer | Mirrorbloom Wardrobe | Mirrorbloom Wardrobe Aegis | LOCKED (owner 2026-12-27) |
| GRR-017 | Clara | Thistlehare | spirit | yes | Ressa | carry/support | Thistlehare Bloom | Thistlehare Bloom Viridane | LOCKED (owner 2026-12-27) |
| GRR-018 | Felix | Nera | weapon | yes | Vant | path shot | Nera Trail | Nera Trail Noctrail | LOCKED (owner 2026-12-27) |
| GRR-019 | Felix | Sylvareen | armor | yes | Vant | stealth/stabilize | Greenwild Veilhood | Greenwild Veilhood Aegis | LOCKED (owner 2026-12-27) |
| GRR-020 | Felix | Murk | spirit | yes | Vant | stealth mobility | Murk Stalk | Murk Stalk Noctrail | LOCKED (owner 2026-12-27) |
| GRR-021 | Seraphine | Liss | weapon | yes | Vael | swap shot | Liss Wink | Liss Wink Mirravel | LOCKED (owner 2026-12-27) |
| GRR-022 | Seraphine | Rubevane | armor | yes | Vael | misdirection | Rubevane Shroudstep | Rubevane Shroudstep Aegis | LOCKED (owner 2026-12-27) |
| GRR-023 | Seraphine | Rusk | spirit | yes | Vael | swap aid | Rusk Flip | Rusk Flip Mirravel | LOCKED (owner 2026-12-27) |
| GRR-024 | Valerius | Kest | weapon | yes | Esk | verdict edge | Kest Edict | Kest Edict Judicar | LOCKED (owner 2026-12-27) |
| GRR-025 | Valerius | Ferridane | armor | yes | Esk | anchor | Iron Edict Aegis | Iron Edict Aegis Judicar | LOCKED (owner 2026-12-27) |
| GRR-026 | Valerius | Gallow | spirit | yes | Esk | pressure/mount | Gallow March | Gallow March Judicar | LOCKED (owner 2026-12-27) |
| GRR-027 | Ishani | Veth | weapon | yes | Ilm | dream needle | Veth Lull | Veth Lull Somnurel | LOCKED (owner 2026-12-27) |
| GRR-028 | Ishani | Somnivelle | armor | yes | Ilm | focus | Lullaby Veilshroud | Lullaby Veilshroud Aegis | LOCKED (owner 2026-12-27) |
| GRR-029 | Ishani | Thalin | spirit | yes | Ilm | circle/layer | Thalin Drift | Thalin Drift Somnurel | LOCKED (owner 2026-12-27) |
| GRR-030 | Tesfane | Tuun | weapon | yes | Hesk | pull/hold | Tuun Grip | Tuun Grip Gravhold | LOCKED (owner 2026-12-27) |
| GRR-031 | Tesfane | Durnelith | armor | yes | Hesk | anchor | Undercroft Ironmail | Undercroft Ironmail Aegis | LOCKED (owner 2026-12-27) |
| GRR-032 | Tesfane | Brann | spirit | yes | Hesk | haul | Brann Haul | Brann Haul Gravhold | LOCKED (owner 2026-12-27) |
| GRR-033 | Hildegard | Iri | weapon/tool | yes | Mirren | ward node | Iri Ward | Iri Ward Custodra | LOCKED (owner 2026-12-27) |
| GRR-034 | Hildegard | Vitravelle | armor | yes | Mirren | focus | Ward-Glass Wardrobe | Ward-Glass Wardrobe Aegis | LOCKED (owner 2026-12-27) |
| GRR-035 | Hildegard | Nocte | spirit | yes | Mirren | relay/lamp | Nocte Lamp | Nocte Lamp Custodra | LOCKED (owner 2026-12-27) |
| GRR-036 | Ren | Kagehira | weapon | yes | Osen | honest cut | Kagehira Still | Kagehira Still Kireth | LOCKED (owner 2026-12-27) |
| GRR-037 | Ren | Kagetsura | armor | yes | Osen | support | Kagetsura Moonweave | Kagetsura Moonweave Aegis | LOCKED (owner 2026-12-27) |
| GRR-038 | Ren | Kiyosuru | spirit | yes | Osen | scout/flag | Kiyosuru Wing | Kiyosuru Wing Kireth | LOCKED (owner 2026-12-27) |
| GRR-039 | Irina | Tegmire | armor | yes | Ulva | sensor anchor | Ward-Tag Wardcoat | Ward-Tag Wardcoat Aegis | LOCKED (owner 2026-12-27) |
| GRR-040 | Irina | Wickhound | spirit | yes | Ulva | ground sense | Wickhound Root | Wickhound Root Telluris | LOCKED (owner 2026-12-27) |
| GRR-041 | Sigrun | Runaskeld | armor | yes | Frenna | anchor | Runeshield Aegis | Runeshield Aegis Borealis | LOCKED (owner 2026-12-27) |
| GRR-042 | Sigrun | Rimebear | spirit | yes | Frenna | bearer | Rimebear March | Rimebear March Borealis | LOCKED (owner 2026-12-27) |
| GRR-043 | Aldous | Garr | weapon | yes | Durn | sentence strike | Garr Sentence | Garr Sentence Ferrumarch | LOCKED (owner 2026-12-27) |
| GRR-044 | Aldous | Sevar | armor | yes | Durn | domain amplifier | Sevar Bastion | Sevar Bastion Aegis | LOCKED (owner 2026-12-27) |
| GRR-045 | Aldous | Grisk | spirit | yes | Durn | charge | Grisk Charge | Grisk Charge Ferrumarch | LOCKED (owner 2026-12-27) |
| GRR-046 | King Theodric | Tamu | weapon | yes | Orrin | oath cut | Tamu Oath | Tamu Oath Regnivar | LOCKED (owner 2026-12-27) |
| GRR-047 | King Theodric | Cervanyx | armor | yes | Orrin | anchor | Cervanyx Crownward | Cervanyx Crownward Regnivar | LOCKED (owner 2026-12-27) |
| GRR-048 | King Theodric | Eilen | spirit | yes | Orrin | ward/mount | Eilen Ward | Eilen Ward Regnivar | LOCKED (owner 2026-12-27) |
| GRR-049 | Ysolde | Nyn | weapon/item | yes | Cathra | name read/seal | Nyn Card | Nyn Card Scriptel | LOCKED (owner 2026-12-27) |
| GRR-050 | Ysolde | Astravelle | armor | yes | Cathra | focus | Starfall Wardcloak | Starfall Wardcloak Aegis | LOCKED (owner 2026-12-27) |
| GRR-051 | Ysolde | Sensu | spirit | yes | Cathra | carrier | Sensu Fold | Sensu Fold Scriptel | LOCKED (owner 2026-12-27) |
| GRR-052 | Irina | Kethra | weapon | yes | Ulva | ground-read hook-staff | Kethra Trench | Kethra Trench Telluris | LOCKED (owner 2026-12-27) |
| GRR-053 | Sigrun | Brynja | weapon | yes | Frenna | frost-line short axe | Brynja Rimecut | Brynja Rimecut Borealis | LOCKED (owner 2026-12-27) |

## 4.7 Zerphinia / Vault / Blacksmith
| ID | Rule | Status | Evidence |
|---|---|---|---|
| ZRP-001 | Zerphinia is mana-metal (canon spelling). Refined from mana-vein ore/crystal deposits. | LOCKED | world.md/equipment/glossary |
| ZRP-002 | Zerphinia reacts with Aevaseed resonance; can grow/evolve with user. | DRAFT(v5) | owner |
| ZRP-003 | Spirit bodies must be Zerphinia mana-metal (or Zerphinia-cored) for co-evolution. | LOCKED (owner 2026-12-27) | owner |
| ZRP-004 | Only Zerphinia mana-metal items can be stored in Heaven Vault and summoned via Vault Card. | LOCKED (owner 2026-12-27, option A) | owner OPN-005 |
| ZRP-005 | Zerphinia comes from earth core and is part of Aiwa. Public knowledge. | LOCKED | owner OPN-007 |
| ZRP-006 | Blacksmiths are vital; only they can reforge/repair/retemper Zerphinia conduits/spirit bodies. | DRAFT(v5) | owner |
| ZRP-007 | Damaged conduit may lose resonance until reforged. | DRAFT | aevum-plan |
| ZRP-008 | Vault Card only for humans with Aiwa-spark (all fighters who qualify), not Eden-only; Veil/Hushborn fail -> ash-frost. | LOCKED | systems/world-lock |
| ZRP-009 | Vault house/keepers/oath/custody records remain canon unless migrated by CFX-002. | LOCKED | systems |
| ZRP-010 | Non-Zerphinia items cannot be stored in Heaven Vault/Vault Card (CFX-002=A, hard). | LOCKED (owner 2026-12-27) | owner |

## 4.8 Hollowbrand — Hushborn Power System (DRAFT, CFX/OPN-012)
| ID | Rule | Value | Status |
|---|---|---|---|
| HB-001 | System name | Hollowbrand | LOCKED-NAME |
| HB-002 | Source | Ash/Hush corruption + hollow core. Not Aevaseed, not mana-aura call, no Aiwa-spark. | LOCKED (owner 2026-12-27) |
| HB-003 | Fuel | consumes mana, sound, names, memory, warmth, living matter, or identity traces depending on class. | LOCKED (owner 2026-12-27) |
| HB-004 | Manifestation | body mutates into ash-vein, mask, chitin, echo, frost, or hollow geometry. | LOCKED (owner 2026-12-27) |
| HB-005 | Growth | by corruption depth + core density + consumption + nest/gate support. No S0-S6 human stages. | LOCKED (owner 2026-12-27) |
| HB-006 | Ranks (Hollowbrand) | H0 Ashmark, H1 Huskbrand, H2 Stalkbrand, H3 Choirbrand, H4 Veilbrand, H5 Marshalbrand, H6 Hierarchbrand, H7 Sovereignbrand. | LOCKED (owner 2026-12-27) |
| HB-007 | Cost/limit | needs feeding/source; bright light/true name/evidence disrupts Veilbrand; holy/light/Zerphinia resonance harms; overfeed destabilizes core; separated from nest/relay weakens command. | LOCKED (owner 2026-12-27) |
| HB-008 | Counter | Aevaseed/conduit attacks, light, evidence, Aiwa-spark reactions, seal/containment, dry ground, fire (contextual), true middle-name check, cut relay/nest. | LOCKED (owner 2026-12-27) |
| HB-009 | No human rights claim | Veil identity theft is not human life-right extension; evidence/witness still required. | LOCKED(core) |
| HB-010 | Relation to Hushborn classes | Hollowbrand is the power system; Husk/Stalker/Choir/Veil/Hierarch/Hollow Marshal/Hollow Sovereign/Gate are classes/titles. | LOCKED (owner 2026-12-27) |

### Hollowbrand Class Table
| ID | Class | Hollowbrand tier | Signature ability | Limit/cost | Counter | Status |
|---|---|---|---|---|---|---|
| HBC-001 | Ashen Beast (low) | H1 | claw/rush/swarm instinct | low mind, needs ash feed | steel/light/conduit | LOCKED (owner 2026-12-27) |
| HBC-002 | Stalker | H2 | ambush, still-hide, leap | poor sustained fight | light/formation | LOCKED (owner 2026-12-27) |
| HBC-003 | Choir | H3 | silence field, sound-eat | sound-dependent; brittle body | hand signs, ranged pressure | LOCKED (owner 2026-12-27) |
| HBC-004 | Veil (Hushborn mimic) | H4 | face/name theft, social infiltration | cannot say true middle name; ash-frost on Vault touch | Aiwa-spark/Vault Card reaction, evidence, witness | LOCKED(core) |
| HBC-005 | Hollow Marshal | H5 | local command, relay pulse, cluster tactics | needs relay/nest/material | cut relay/nest, mislead | LOCKED (owner 2026-12-27) |
| HBC-006 | Hierarch | H6 | theme domain, human-level planning, legion command | theme-bound; needs anchor/prep | specific counter per seat + team objective | LOCKED(base) |
| HBC-007 | Hollow Sovereign (Ulmereth) | H7 | consume/overwrite, void-hush dominion | late-arc only; contested by Triad/lid laws | Triad-level covenant/choice/last-door resolution | LOCKED(role) |
| HBC-008 | Hollow Gate (Titan) | H7-titan | living wound-mouth/gate pressure | fixed/anchor-bound | seal/close route/campaign objective | LOCKED |

## 4.9 Will-Bearer Mechanical Dragon Armor (LOCKED, details DRAFT)
| ID | Rule | Value | Status |
|---|---|---|---|
| DRA-001 | All will-bearers can manifest mechanical dragon armor. | Canon. | LOCKED(owner 2026-12-27) |
| DRA-002 | Use window | Arc 17+ only. | LOCKED(owner 2026-12-27) |
| DRA-003 | Material/form | Mechanical dragon armor (Zerphinia-cored / divine-mechanical form). Name = 3 words (highest-tier indicator). | LOCKED (owner 2026-12-27) |
| DRA-004 | Activation conditions | Dragon can manifest only after (1) pact/agreement with host and (2) host has recovered that Sovereign's relic. Both required. | LOCKED(owner 2026-12-27) |
| DRA-005 | Limit/cost | Max duration **300 seconds** per manifestation/armor use. Heavy mana/stamina/focus; cooldown; no free win; cannot bypass reveal locks. | LOCKED(owner 2026-12-27) |
| DRA-006 | Relic rule | Each Sovereign relic is scattered/found/transferred across arcs until it reaches rightful host. Relic recovery is required before manifestation. Relic form is not limited to core (can be weapon/armor/item). | LOCKED(owner 2026-12-27) |
| DRA-007 | Eden relics | Exa = Relic of Melsche. Inead = Relic of Sepiroth. Eden initially does not know their relic nature; truth revealed at awakening. | LOCKED(owner 2026-12-27) |
| DRA-008 | Relic power rule | Relic has special power even when not used by its host. When used by rightful host, power becomes far stronger/resonant. | LOCKED(owner 2026-12-27) |

### Sovereign Host Mapping (canon, from creatures.md)
| ID | Sovereign | Mortal host / will-bearer | Notes | Status |
|---|---|---|---|---|
| SOV-001 | Melsche | Eden Aster Argentine (gift/reincarnation; special) | Melsche free/stayed as lid; essence given to unborn Eden. | LOCKED |
| SOV-002 | Sepiroth | Eden Aster Argentine (Gate passed from Liora at death) | Sepiroth bound to gate, not person; Eden holds Gate. | LOCKED |
| SOV-003 | Myrrhen | Clara Belmont | Dormant -> Wellspring arc 12. | LOCKED |
| SOV-004 | Kaelthos | Han Shuzhen | Jade General. | LOCKED |
| SOV-005 | Vehra | Empress Dragomira (then Valerius Aurenmark from arc 13) | host jumps arc 13. | LOCKED |
| SOV-006 | Ashkar | Rowan Tallis | Dormant Dawnbreak. | LOCKED |
| SOV-007 | Niveth | Ishani of Saravant | secret host. | LOCKED |
| SOV-008 | Thalos | Admiral Kirana | known. | LOCKED |
| SOV-009 | Aurelune | Lysette Maren Hollen | dormant Witness/Seedtime arc 14. | LOCKED |
| SOV-010 | Kaurveth | Ambrose Kell (initial) -> Felix (post-defeat redemption transfer, OPN-017) | will bound in mortal line; transfer event DRAFT. | LOCKED(base)/DRAFT(transfer) |

### Sovereign Relic Distribution (LOCKED - spread across arcs)
| ID | Sovereign | Relic name (PROPOSAL) | Relic form | Arc found / transfer path | Reaches host / pact | Awakening reveal | Status |
|---|---|---|---|---|---|---|---|
| RLC-001 | Melsche | Exa (locked) | halberd-lance weapon/relic | Pre-story in Eden/Aster line; carried by Eden unknowingly | Eden (already bearer) | Arc 17 awakening reveals Exa is Melsche relic | LOCKED (owner 2026-12-27) |
| RLC-002 | Sepiroth | Inead (locked) | longsword weapon/relic | Pre-story in Aster line; passed through Liora line; carried by Eden unknowingly | Eden (Gate bearer) | Arc 17 awakening reveals Inead is Sepiroth relic | LOCKED (owner 2026-12-27) |
| RLC-003 | Myrrhen | [Myrvael] | living-seed relic (can manifest as weapon/item) | Arc 4 found in ruined sanctum -> Arc 8 transferred under Vigil escort -> Arc 12 reaches Clara at Wellspring | Clara (pact Arc 12) | Arc 17 | LOCKED (owner 2026-12-27) |
| RLC-004 | Kaelthos | [Kaelith Spire] | stone-spire relic weapon | Arc 3 appears in Qianlu envoy relic -> Arc 6 contested/returned -> Arc 10 reaches Han Shuzhen | Han Shuzhen | Arc 17 | LOCKED (owner 2026-12-27) |
| RLC-005 | Vehra | [Vehryn Spindle] | fate-spindle relic | Arc 5 found in Volkhovar archive -> Arc 9 stolen/recovered -> Arc 13 reaches Valerius after host jump | Dragomira/Valerius (per jump) | Arc 17 | LOCKED (owner 2026-12-27) |
| RLC-006 | Ashkar | [Ashrune Brand] | sun-ember relic weapon | Arc 2 trace in old forge record -> Arc 7 unearthed -> Arc 11 reaches Rowan | Rowan | Arc 17 | LOCKED (owner 2026-12-27) |
| RLC-007 | Niveth | [Nivrel Mirror] | dream-mirror relic | Arc 6 dream ruin clue -> Arc 10 recovered in Saravant -> Arc 14 reaches Ishani | Ishani | Arc 17 | LOCKED (owner 2026-12-27) |
| RLC-008 | Thalos | [Thalor Trident] | tide-trident relic weapon | Arc 4 sea ruin -> Arc 9 pirate transfer -> Arc 15 reaches Kirana | Kirana | Arc 17 | LOCKED (owner 2026-12-27) |
| RLC-009 | Aurelune | [Aureth Sigil] | seed-sigil relic | Arc 1/3 docket traces -> Arc 8 recovered -> Arc 14 reaches Lysette (Seedtime) | Lysette | Arc 17 | LOCKED (owner 2026-12-27) |
| RLC-010 | Kaurveth | [Kaurgol Maw] | hunger-maw relic (weapon/chain form) | Arc 5 black-market trace -> Arc 13 seized in conflict -> Arc 16/17 bound then transferred after defeat | Ambrose Kell -> Felix (OPN-017 B) | Arc 17 | LOCKED (owner 2026-12-27) |

### Will-Bearer / Mechanical Dragon Armor (Arc 17+, 3-word names, LOCKED)
| ID | Will-bearer / Host | Sovereign will | Mechanical Dragon Armor name (PROPOSAL, unique/non-generic) | Arc 17+ use note | Status |
|---|---|---|---|---|---|
| DRA-010 | Eden Aster Argentine | Melsche (special) + Sepiroth Gate bearer | [Asterion Xulvyr Nocthrone] | Arc 17+ key battles | LOCKED(name existing) |
| DRA-011 | Sepiroth (god-form) | Sepiroth (own) | [Solacryn Aurvault Aegyros] (existing) | Arc 17+ divine scenes | LOCKED(name) |
| DRA-012 | Melsche (god-form) | Melsche (own) | [Umbraxis Noxvow Sovereyn] (existing) | Arc 17+ divine scenes | LOCKED(name) |
| DRA-013 | Clara Belmont | Myrrhen | [Sylvaen Marrowgale Verdaxis] | Arc 17+ | LOCKED (owner 2026-12-27) |
| DRA-014 | Rowan Tallis | Ashkar | [Solbrand Aurix Pyrelion] | Arc 17+ | LOCKED (owner 2026-12-27) |
| DRA-015 | Ishani of Saravant | Niveth | [Oneirath Noctil Somnareth] | Arc 17+ | LOCKED (owner 2026-12-27) |
| DRA-016 | Han Shuzhen | Kaelthos | [Ferrakos Lithrend Gravemant] | Arc 17+ | LOCKED (owner 2026-12-27) |
| DRA-017 | Empress Dragomira | Vehra (pre-jump) | [Ordivael Threnyx Fatelace] | Arc 17+ (before/if present) | LOCKED (owner 2026-12-27) |
| DRA-018 | Valerius Aurenmark | Vehra (post-jump arc 13) | [Dictarion Vhalos Edictrex] | Arc 17+ | LOCKED (owner 2026-12-27) |
| DRA-019 | Admiral Kirana | Thalos | [Thalrion Abyssare Maelvow] | Arc 17+ | LOCKED (owner 2026-12-27) |
| DRA-020 | Lysette Maren Hollen | Aurelune | [Aurevyn Primora Lumenwyr] | Arc 17+ | LOCKED (owner 2026-12-27) |
| DRA-021 | Felix Ashgrove (post-transfer) / Ambrose Kell (pre-transfer) | Kaurveth | [Voragor Nethrul Mawreign] | Arc 17+ redemption context (OPN-017=B, Felix) | LOCKED (owner 2026-12-27) |

> Note: Sovereign-to-host mapping resolved from `bible/creatures.md` (SOV-001..010, CFX-009M). OPN-017=B sets Kaurveth post-defeat transfer to Felix (timing DRAFT).

## 4.10 Combat Rules (canonical summary)
| ID | Rule | Status | Evidence |
|---|---|---|---|
| CMB-001 | Battle clarity: A activates (Aevaseed call), conduit X, effect Y, limit/cost Z, enemy responds W. | LOCKED | active-canon-locks |
| CMB-002 | Min 400 words per battle, no max; 1 chapter may have multiple battles. | DRAFT(active plan) | aevum-plan |
| CMB-003 | Victory types: kill/retreat/rescue/secure evidence/delay/seal. | LOCKED | systems/plan |
| CMB-004 | Eden fights as commander first; cordon/Pillar/clock/order words. | DRAFT | combat.md |
| CMB-005 | Eden no hide in shadow during front fights; Umra in one beat; short orders. | DRAFT | combat.md |
| CMB-006 | Secret gear only no-witness/private/Vigil. | LOCKED | active-canon-locks |
| CMB-007 | No Overbloom before lock/window. | LOCKED | systems/world-lock |

---
# 5. STRY — Story & Progress

## 5.1 Arc Plan
| ID | Arc | Range | Window (PR) | Status | Main note |
|---|---:|---:|---|---|---|
| ARC-000 | 0 | 001-010 | 31 Oct-9 Nov 112 | DONE | Rooftop before case |
| ARC-001 | 1 | 011-054 | 10 Nov 112-1 Feb 113 | DONE | The Rooftop / missing students |
| ARC-002 | 2 | 055-100 (plan slice) | 9 Feb-14 Aug 113 | DRAFT(plan) | Inheritance docket |
| ARC-003 | 3 | 101-152 | Sep 113-Jun 114 | PLANNED | Thirteen Votes, One Name |
| ARC-004 | 4 | 153-200 | Jul 114-Jun 115 | PLANNED | Order of Empty Arms |
| ARC-005 | 5 | 201-250 | Jul 115-Jun 116 | PLANNED | Eight Banners |
| ARC-006 | 6 | 251-300 | Jul 116-Jun 117 | PLANNED | Aster in Exile |
| ARC-007 | 7 | 301-344 | Jul 117-Dec 118 | PLANNED | Quiet Season |
| ARC-008 | 8 | 345-394 | 119 | PLANNED | Borrowed Face Season |
| ARC-009 | 9 | 395-448 | 120 | PLANNED | Severed Lines |
| ARC-010 | 10 | 449-500 | 121 | PLANNED | Twelve Seats |
| ARC-011 | 11 | 501-548 | 122 | PLANNED | Vault That Remembers |
| ARC-012 | 12 | 549-600 | Jan 123-Mar 124 | PLANNED | Name We Choose |
| ARC-013 | 13 | 601-650 | Apr 124-Mar 125 | PLANNED | Living Accord |
| ARC-014 | 14 | 651-708 | Apr 125-Mar 126 | PLANNED | Long Siege |
| ARC-015 | 15 | 709-768 | Apr 126-Mar 127 | PLANNED | Last Door |
| ARC-016 | 16 | 769-810 | Apr 127-Apr 128 | PLANNED | Names Returned |
| ARC-017 | 17 | TBD | TBD | PLANNED | series reserve |
| ARC-018 | 18 | TBD | TBD | PLANNED | series reserve |
| ARC-019 | 19 | TBD | TBD | PLANNED | Final boss: Ulmereth/Hollow Sovereign |
| ARC-020 | 20 | 951-1000 target | 121+ endgame reserve | PLANNED | hearth after names; reveal locks allowed |

## 5.2 Beat / Tracking
| ID | Field | Required | Note |
|---|---|---|---|
| TRK-001 | Chapter ID/range | yes | |
| TRK-002 | Characters present | yes | |
| TRK-003 | Aevaseed/Call/Technique/Unbind/Overbloom used | yes when power appears | |
| TRK-004 | Conduit used | yes | |
| TRK-005 | Cost/limit shown | yes | |
| TRK-006 | S-real/S-shown note | yes for main fights | |
| TRK-007 | Evolution/reforge event | when happens | blacksmith |
| TRK-008 | Secret/no-witness check | yes | Eden |
| TRK-009 | Continuity hook/debt | yes | |
| TRK-010 | Reveal/secret safety check | yes | |

## 5.3 POWER TRACK template
| ID | Template |
|---|---|
| TPL-001 | `POWER TRACK: Characters=...; Aevaseed call(s)=...; Conduit(s)=...; Effect+cost/limit=...; S-real/S-shown=...; Evolution/reforge=...; Secret/no-witness=yes/no` |

---
# 6. SRC — Source Inventory (ALL input files)
| ID | Input file | Size (bytes) | Domain | Status |
|---|---|---:|---|---|
| SRC-001 | novels/the-thirteenth-knight-holds-every-sword/input/bible/appearance.md | 10543 | bible | READ/INVENTORIED |
| SRC-002 | novels/the-thirteenth-knight-holds-every-sword/input/bible/characters.md | 33766 | bible | READ/INVENTORIED |
| SRC-003 | novels/the-thirteenth-knight-holds-every-sword/input/bible/combat.md | 17812 | bible | READ/INVENTORIED |
| SRC-004 | novels/the-thirteenth-knight-holds-every-sword/input/bible/creatures.md | 60152 | bible | READ/INVENTORIED |
| SRC-005 | novels/the-thirteenth-knight-holds-every-sword/input/bible/equipment.md | 28201 | bible | READ/INVENTORIED |
| SRC-006 | novels/the-thirteenth-knight-holds-every-sword/input/bible/glossary.md | 54387 | bible | READ/INVENTORIED |
| SRC-007 | novels/the-thirteenth-knight-holds-every-sword/input/bible/groups.md | 35456 | bible | READ/INVENTORIED |
| SRC-008 | novels/the-thirteenth-knight-holds-every-sword/input/bible/kits.md | 76905 | bible | READ/INVENTORIED |
| SRC-009 | novels/the-thirteenth-knight-holds-every-sword/input/bible/premise.md | 971 | bible | READ/INVENTORIED |
| SRC-010 | novels/the-thirteenth-knight-holds-every-sword/input/bible/relationships.md | 5635 | bible | READ/INVENTORIED |
| SRC-011 | novels/the-thirteenth-knight-holds-every-sword/input/bible/secrets.md | 9014 | bible | READ/INVENTORIED |
| SRC-012 | novels/the-thirteenth-knight-holds-every-sword/input/bible/systems.md | 132156 | bible | READ/INVENTORIED |
| SRC-013 | novels/the-thirteenth-knight-holds-every-sword/input/bible/timeline.md | 19083 | bible | READ/INVENTORIED |
| SRC-014 | novels/the-thirteenth-knight-holds-every-sword/input/bible/world.md | 52021 | bible | READ/INVENTORIED |
| SRC-015 | novels/the-thirteenth-knight-holds-every-sword/input/brief.md | 1029 | misc | READ/INVENTORIED |
| SRC-016 | novels/the-thirteenth-knight-holds-every-sword/input/inbox.md | 2937 | misc | READ/INVENTORIED |
| SRC-017 | novels/the-thirteenth-knight-holds-every-sword/input/index.md | 1661 | misc | READ/INVENTORIED |
| SRC-018 | novels/the-thirteenth-knight-holds-every-sword/input/modules.json | 553 | misc | READ/INVENTORIED |
| SRC-019 | novels/the-thirteenth-knight-holds-every-sword/input/modules/.gitkeep | 2 | modules | READ/INVENTORIED |
| SRC-020 | novels/the-thirteenth-knight-holds-every-sword/input/modules/genres/comedy-voices.json | 891 | modules | READ/INVENTORIED |
| SRC-021 | novels/the-thirteenth-knight-holds-every-sword/input/modules/genres/genre-guard.json | 3276 | modules | READ/INVENTORIED |
| SRC-022 | novels/the-thirteenth-knight-holds-every-sword/input/modules/genres/genres.json | 2216 | modules | READ/INVENTORIED |
| SRC-023 | novels/the-thirteenth-knight-holds-every-sword/input/modules/genres/genres.md | 2957 | modules | READ/INVENTORIED |
| SRC-024 | novels/the-thirteenth-knight-holds-every-sword/input/modules/romance/romance-pairs.json | 3886 | modules | READ/INVENTORIED |
| SRC-025 | novels/the-thirteenth-knight-holds-every-sword/input/modules/romance/romance-plan.md | 4826 | modules | READ/INVENTORIED |
| SRC-026 | novels/the-thirteenth-knight-holds-every-sword/input/novel.md | 830 | misc | READ/INVENTORIED |
| SRC-027 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-0.md | 6755 | outline | READ/INVENTORIED |
| SRC-028 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-1.md | 23651 | outline | READ/INVENTORIED |
| SRC-029 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-10.md | 368 | outline | READ/INVENTORIED |
| SRC-030 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-11.md | 348 | outline | READ/INVENTORIED |
| SRC-031 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-12.md | 362 | outline | READ/INVENTORIED |
| SRC-032 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-13.md | 352 | outline | READ/INVENTORIED |
| SRC-033 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-14.md | 369 | outline | READ/INVENTORIED |
| SRC-034 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-15.md | 357 | outline | READ/INVENTORIED |
| SRC-035 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-16.md | 366 | outline | READ/INVENTORIED |
| SRC-036 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-17.md | 360 | outline | READ/INVENTORIED |
| SRC-037 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-18.md | 353 | outline | READ/INVENTORIED |
| SRC-038 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-19.md | 379 | outline | READ/INVENTORIED |
| SRC-039 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-2.md | 9453 | outline | READ/INVENTORIED |
| SRC-040 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-20.md | 363 | outline | READ/INVENTORIED |
| SRC-041 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-3.md | 359 | outline | READ/INVENTORIED |
| SRC-042 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-4.md | 366 | outline | READ/INVENTORIED |
| SRC-043 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-5.md | 365 | outline | READ/INVENTORIED |
| SRC-044 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-6.md | 367 | outline | READ/INVENTORIED |
| SRC-045 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-7.md | 358 | outline | READ/INVENTORIED |
| SRC-046 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-8.md | 344 | outline | READ/INVENTORIED |
| SRC-047 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-9.md | 375 | outline | READ/INVENTORIED |
| SRC-048 | novels/the-thirteenth-knight-holds-every-sword/input/outline/epigraphs.md | 234 | outline | READ/INVENTORIED |
| SRC-049 | novels/the-thirteenth-knight-holds-every-sword/input/outline/pacing.md | 247 | outline | READ/INVENTORIED |
| SRC-050 | novels/the-thirteenth-knight-holds-every-sword/input/outline/reveals.md | 396 | outline | READ/INVENTORIED |
| SRC-051 | novels/the-thirteenth-knight-holds-every-sword/input/outline/series.md | 8430 | outline | READ/INVENTORIED |
| SRC-052 | novels/the-thirteenth-knight-holds-every-sword/input/proposals.md | 75085 | misc | READ/INVENTORIED |
| SRC-053 | novels/the-thirteenth-knight-holds-every-sword/input/proposals-audit.md | 1869 | misc | READ/INVENTORIED |
| SRC-054 | novels/the-thirteenth-knight-holds-every-sword/input/research/.gitkeep | 2 | research | READ/INVENTORIED |
| SRC-055 | novels/the-thirteenth-knight-holds-every-sword/input/research/reference-patterns-2026-12-10.md | 4855 | research | READ/INVENTORIED |
| SRC-056 | novels/the-thirteenth-knight-holds-every-sword/input/rules/appearance-guard.json | 3913 | rules | READ/INVENTORIED |
| SRC-057 | novels/the-thirteenth-knight-holds-every-sword/input/rules/canon-facts.json | 1806 | rules | READ/INVENTORIED |
| SRC-058 | novels/the-thirteenth-knight-holds-every-sword/input/rules/lang-exceptions.json | 87 | rules | READ/INVENTORIED |
| SRC-059 | novels/the-thirteenth-knight-holds-every-sword/input/rules/reveal-guard.json | 13184 | rules | READ/INVENTORIED |
| SRC-060 | novels/the-thirteenth-knight-holds-every-sword/input/rules/text-guard.json | 9369 | rules | READ/INVENTORIED |
| SRC-061 | novels/the-thirteenth-knight-holds-every-sword/input/rules/world-lock.json | 10163 | rules | READ/INVENTORIED |
| SRC-062 | novels/the-thirteenth-knight-holds-every-sword/input/rules/world-lock.md | 9473 | rules | READ/INVENTORIED |
| SRC-063 | novels/the-thirteenth-knight-holds-every-sword/input/style/audience.md | 3020 | style | READ/INVENTORIED |
| SRC-064 | novels/the-thirteenth-knight-holds-every-sword/input/style/banned.md | 1772 | style | READ/INVENTORIED |
| SRC-065 | novels/the-thirteenth-knight-holds-every-sword/input/style/capitalization.md | 5989 | style | READ/INVENTORIED |
| SRC-066 | novels/the-thirteenth-knight-holds-every-sword/input/style/profile.md | 15925 | style | READ/INVENTORIED |
| SRC-067 | novels/the-thirteenth-knight-holds-every-sword/input/style/style-pack.md | 16284 | style | READ/INVENTORIED |
| SRC-068 | novels/the-thirteenth-knight-holds-every-sword/input/style/techniques.md | 17680 | style | READ/INVENTORIED |

Total input files: 68 (all inventoried).

---
# 7. STATUS — Fase Pengerjaan Master Canon

## 7.1 Status Fase
| ID | Fase | Hasil | Status |
|---|---|---|---|
| FAS-001 | Fase 0 Kunci input | OPN-001..009,011,012 locked; Zerphinia canon name fixed; Arc 17+ locked. | DONE |
| FAS-002 | Fase 1 master-canon.md WRLD | Cosmology, geography, timeline, factions, law/society, world systems, secrets/reveal locks ditabelkan. | DONE (v1 draft) |
| FAS-003 | Fase 1 master-canon.md CHAR | 58 karakter utama/pilar/dewa/antagonis + 50 appearance anchors + relasi kunci. | DONE (v1 draft) |
| FAS-004 | Fase 1 master-canon.md POWR | Aevum v5 target, S-real/S-shown baseline, Eden 3 seeds, Aevaseed map, Unbind/Overbloom proposal, conduit/gear, Zerphinia/Vault, Hollowbrand, Dragon Armor. | DONE (v1 draft) |
| FAS-005 | Fase 1 master-canon.md STRY | Arc plan 0-20, tracking fields, POWER TRACK template. | DONE (v1 draft) |
| FAS-006 | Fase 1 master-canon.md SRC | Semua 68 file input terinventarisasi. | DONE |
| FAS-007 | Fase 2 Lock drafts | Semua konflik/OPN yang dibahas (CFX-001..011, OPN-010..013/017/018/019/020) terkunci. | DONE (owner approved 2026-12-27) |
| FAS-008 | Fase 3 Migrasi ke bible/world-lock | Belum dilakukan (menunggu lock konflik). | PENDING |
| FAS-009 | Fase 4 Retrofit chapter | Belum dilakukan. | PENDING |
| FAS-010 | Fase 5 QA/Release | Belum dilakukan. | PENDING |

## 7.2 Keputusan owner (resolved 2026-12-27)
| ID | Keputusan | Hasil |
|---|---|---|
| DEC-001 | CFX-001 pistol kanan Lysette | **Tesk** (final) |
| DEC-002 | CFX-002 Vault rule | **A — hard Zerphinia-only** (semua isi Vault Card/Heaven Vault) |
| DEC-003 | CFX-003 power model | **Aevum v5 accepted** |
| DEC-004 | CFX-004 / OPN-002 | **OVERRIDDEN**: nama Aevaseed/Unbind/Overbloom bebas, asal unik & non-generic; posisi kata tidak wajib |
| DEC-005 | CFX-005 Hollowbrand | **Ya** (nama sistem power Hushborn) |
| DEC-006 | CFX-006 Noctyrr Gate remnants | **Ya**, bersihkan saat Fase 3 |
| DEC-007 | CFX-007 spirit body material | **Ya**, Zerphinia mana-metal / Zerphinia-cored |
| DEC-008 | CFX-008 naming quality | **Semua nama unik dan tidak generik** |
| DEC-009 | CFX-009 dragon armor window | **Arc 17+** (manifest/use). Will-bearer mapping masih perlu konfirmasi detail. |
| DEC-010 | New rule | **Evolusi power setiap 4 arc sekali untuk semua karakter utama** |

## 7.3 Konflik / Keputusan (resolved)
| ID | Item | Status |
|---|---|---|
| CFX-009M | Mapping Sovereign->will-bearer host | RESOLVED (SOV-001..010) |
| CFX-010 | Kaurveth ending vs redemption | RESOLVED (OPN-017 B: host/will ke Felix setelah defeat) |
| CFX-011 | Eden Unbind/Overbloom lama tidak memuat nama Aevaseed | RESOLVED (OPN-019 locked) |
| OPN-010 | Finalisasi Overbloom/Unbind names (+ meaning) | LOCKED (owner 2026-12-27) |
| OPN-011 | Finalisasi gear evolution names | LOCKED (owner 2026-12-27) |
| OPN-012 | Finalisasi mekanik Hollowbrand | LOCKED (owner 2026-12-27) |
| OPN-013 | Finalisasi nama dragon armor per will-bearer | LOCKED (owner 2026-12-27) |
| OPN-019 | Rename Unbind/Overbloom Eden sesuai rule PWR-012 | LOCKED (owner 2026-12-27) |
| OPN-020 | Relic names + distribusi arc (RLC-001..010) | LOCKED (owner 2026-12-27) |

## 7.4 Catatan penting
| ID | Catatan | Status |
|---|---|---|
| NTE-001 | master-canon.md ini sudah tabel+ID untuk semua item (PROJ-008). | DONE |
| NTE-002 | Semua 68 file input sudah diinventarisasi (SRC-001..SRC-068). | DONE |
| NTE-003 | Belum ada migrasi ke bible/world-lock/chapters agar tidak retcon tanpa lock. | SAFE |
| NTE-004 | CFX-002 (Vault Zerphinia-only A) sudah diputuskan; migrasi canon aktif tetap wajib di Fase 3 sebelum retrofit chapter. | RESOLVED (keputusan locked, migration pending) |
| NTE-005 | Cek active-canon-locks saat Fase 3: selaraskan Vault Card universal + Zerphinia-only + istilah Noctyrr Gate. | TODO (Fase 3) |

*End of master-canon.md v1.0 draft (Fase 1 complete).*

## 5.4 Arc Baseline (absorbed from outline files; FINAL REPLAN = Fase 4.0)
| ID | Arc | Title/Label | Chapters | Period | Target | Location | Central theme (baseline) | Status |
|---|---|---|---|---|---|---|---|---|
| ARCB-001 | 0 | Arc 0 — Rooftop Before the Case |  |  |  |  | Trust is built in small routines before the dark asks for a bigger price. | BASELINE (superseded by 4.0 draft when approved) |
| ARCB-002 | 1 | Arc 1 - Mawgate Night |  |  |  |  | Keeping names and people alive when the system would rather forget them. | BASELINE (superseded by 4.0 draft when approved) |
| ARCB-003 | 2 | Arc 2 — The Inheritance Docket |  |  |  |  | A name can protect or trap the living, and Eden must keep people safe without letting paper, family, or fear own him. | BASELINE (superseded by 4.0 draft when approved) |
| ARCB-004 | 3 | Arc 3 — Red Road War |  |  |  |  |  | BASELINE (superseded by 4.0 draft when approved) |
| ARCB-005 | 4 | Arc 4 — The Empty Arsenal |  |  |  |  |  | BASELINE (superseded by 4.0 draft when approved) |
| ARCB-006 | 5 | Arc 5 — Banners of False Dawn |  |  |  |  |  | BASELINE (superseded by 4.0 draft when approved) |
| ARCB-007 | 6 | Arc 6 — The Black Ledger Sea |  |  |  |  |  | BASELINE (superseded by 4.0 draft when approved) |
| ARCB-008 | 7 | Arc 7 — Aster in Exile |  |  |  |  |  | BASELINE (superseded by 4.0 draft when approved) |
| ARCB-009 | 8 | Arc 8 — The Quiet Season |  |  |  |  |  | BASELINE (superseded by 4.0 draft when approved) |
| ARCB-010 | 9 | Arc 9 — The Borrowed Face War |  |  |  |  |  | BASELINE (superseded by 4.0 draft when approved) |
| ARCB-011 | 10 | Arc 10 — The Severed Lines |  |  |  |  |  | BASELINE (superseded by 4.0 draft when approved) |
| ARCB-012 | 11 | Arc 11 — The Twelve Seats |  |  |  |  |  | BASELINE (superseded by 4.0 draft when approved) |
| ARCB-013 | 12 | Arc 12 — A Vault That Remembers |  |  |  |  |  | BASELINE (superseded by 4.0 draft when approved) |
| ARCB-014 | 13 | Arc 13 — The Name We Choose |  |  |  |  |  | BASELINE (superseded by 4.0 draft when approved) |
| ARCB-015 | 14 | Arc 14 — The Living Accord |  |  |  |  |  | BASELINE (superseded by 4.0 draft when approved) |
| ARCB-016 | 15 | Arc 15 — The Night Queen's Wake |  |  |  |  |  | BASELINE (superseded by 4.0 draft when approved) |
| ARCB-017 | 16 | Arc 16 — The Long Siege of Dawn |  |  |  |  |  | BASELINE (superseded by 4.0 draft when approved) |
| ARCB-018 | 17 | Arc 17 — The Door of Black Sun |  |  |  |  |  | BASELINE (superseded by 4.0 draft when approved) |
| ARCB-019 | 18 | Arc 18 — The Ark of Last Names |  |  |  |  |  | BASELINE (superseded by 4.0 draft when approved) |
| ARCB-020 | 19 | Arc 19 — The Hollow Sovereign |  |  |  |  |  | BASELINE (superseded by 4.0 draft when approved) |
| ARCB-021 | 20 | Arc 20 — The Hearth After Names |  |  |  |  |  | BASELINE (superseded by 4.0 draft when approved) |

Total: 21 arcs (0-20). Source: `input/outline/arc-*.md`. Final 20-arc draft to be created in Fase 4.0 after owner review.

---
# 8. ABSORBED INPUT (Fase 3.1 - source absorbed into master-canon)
> These sections absorb remaining canon-relevant input so master-canon becomes single source. Original files remain until Fase 3.3 archive (after gates green).

## 8.2 Style / Format / Writing Rules (absorbed)
| ID | Rule | Value | Source | Status |
|---|---|---|---|---|
| STY-001 | Language | English prose; Indonesian only when owner asks. All repo files English except tool data patterns. | AGENTS/style | LOCKED |
| STY-002 | Chapter format | `# Chapter N: Title` ; scene break `* * *` ; 2500-4000 words. | style-pack/AGENTS | LOCKED |
| STY-003 | POV/tense | Close third person, past tense (per style pack). | style-pack.md | ABSORBED-BASELINE |
| STY-004 | Anti-filler | No filler for wordcount. Every paragraph advances plot/character/decision/consequence/concrete detail/tension/payoff. | owner + MASTER_PLAN WQ-001..008 | LOCKED |
| STY-005 | Power clarity | On power use: Aevaseed Call + conduit + effect + cost/limit + enemy response + state change. | active-canon-locks/PWR-013 | LOCKED |
| STY-006 | Meaning on first appearance | Aevaseed/Unbind/Overbloom first appearance: `[Name]` (Meaning). | PWR-017 | LOCKED |
| STY-007 | Bracket naming | Only named weapon/item/armor/spirit-beast/technique/move/magic/Aevaseed/Unbind/Overbloom use `**[Name]**`. No brackets for character/pillar/deity names. | RUL-003 | LOCKED |
| STY-008 | No recap/filler loops | No repeated emotion/observation, no empty atmosphere loop, no synonym-padding. | WQ-003/004 | LOCKED |
| STY-009 | Dialogue | Dialogue carries intent/subtext/consequence; no filler chatter. | style-pack | ABSORBED-BASELINE |
| STY-010 | Forbidden real refs | No real person/place names on page. | RUL-002 | LOCKED |
| STY-011 | Violence/content | No explicit sexual content; consent clear; no harem. | RUL-001 | LOCKED |
| STY-012 | Show rules naturally | Show canon rules through action/scene, not lore dump. | active-canon-locks | LOCKED |
| STY-013 | Relationship logging | Meaningful relationship change logged as REL delta in summary/plot card; score in records not dumped to reader. | RELS-007 | LOCKED |
| STY-014 | Capitalization | Follow `input/style/capitalization.md` and canon names in master-canon.md. | style/capitalization.md | ABSORBED-BASELINE |
| STY-015 | Techniques | Follow `input/style/techniques.md` as craft guidance unless conflicts with master-canon.md locks. | style/techniques.md | ABSORBED-BASELINE |
| STY-016 | Audience/profile/banned | Follow `input/style/audience.md`, `profile.md`, `banned.md` for tone/voice constraints. | style/* | ABSORBED-BASELINE |

## 8.3 Modules / Genre / Romance (absorbed)
| ID | Item | Value | Source | Status |
|---|---|---|---|---|
| MOD-G-001 | Genre: action | Proxy terms: blade, lance, rifle, shot, fired, struck, lunged, parried... | modules/genres/genres.json | ABSORBED-BASELINE |
| MOD-G-002 | Genre: adventure | Proxy terms: road, train, truck, bus, tunnel, bridge, quay, tram... | modules/genres/genres.json | ABSORBED-BASELINE |
| MOD-G-003 | Genre: fantasy | Proxy terms: mana, Veil, Ember, Hush, Husk, Vault, Gate, Dragon... | modules/genres/genres.json | ABSORBED-BASELINE |
| MOD-G-004 | Genre: horror | Proxy terms: gray\ dust, grafted, graft, stitch, seam, drowned, breathing, whisper... | modules/genres/genres.json | ABSORBED-BASELINE |
| MOD-G-005 | Genre: shounen | Proxy terms: training, drill, practise, practice, exhibition, rival, tournament, rank... | modules/genres/genres.json | ABSORBED-BASELINE |
| MOD-G-006 | Genre: comedy | Proxy terms: comedy:, laugh, joke, grin, snort, teas, pun\b, giggle | modules/genres/genres.json | ABSORBED-BASELINE |
| MOD-G-007 | Genre: romance | Proxy terms: romance:, blush, kiss, crush, love, confess, hand in | modules/genres/genres.json | ABSORBED-BASELINE |
| MOD-G-008 | Genre: mystery | Proxy terms: secret, clue, hidden, mystery, unknown, question, reveal, twist | modules/genres/genres.json | ABSORBED-BASELINE |
| MOD-R-099 | Romance global | No harem. Consent clear. Relationship changes event-based and logged. | world-lock/MASTER_PLAN | LOCKED |

## 8.4 Proposals / Decision History (absorbed index)
| ID | Item | Value | Source | Status |
|---|---|---|---|---|
| PRP-H-001 | Proposal section | Audit 2026-12-01: decisions only the owner can make (each has a recommendation; nothing here is canon) | input/proposals.md | ARCHIVE-INDEX |
| PRP-H-002 | Proposal section | DECIDED AND APPLIED (2026-12-01, under the owner's order to finish the plan to arc 9 and fix everything automatically; the owner may veto any item) | input/proposals.md | ARCHIVE-INDEX |
| PRP-H-003 | Proposal section | NEW ORDER 2026-12-01 (second): state structure and 1980s logic. DECIDED AND APPLIED by the assistant; the owner may veto any item | input/proposals.md | ARCHIVE-INDEX |
| PRP-H-004 | Proposal section | OWNER APPROVAL (2026-12-01): "I setujui all proposal" - P1-P17 are approved. They are canon now; no veto is pending. Any later change needs a new owner order. | input/proposals.md | ARCHIVE-INDEX |
| PRP-H-005 | Proposal section | NEW ORDER 2026-12-01 (third): culture and politics of the nations follow the 1980 world. APPLIED by the assistant; the owner may veto | input/proposals.md | ARCHIVE-INDEX |
| PRP-H-006 | Proposal section | Proposals from the plot audit (2026-12-08; owner decides, nothing here is applied) | input/proposals.md | ARCHIVE-INDEX |
| PRP-H-007 | Proposal section | Proposals from the arc 4 audit (2026-12-08; owner decides) | input/proposals.md | ARCHIVE-INDEX |
| PRP-H-008 | Proposal section | Proposals from the arc 5 audit (2026-12-08; owner decides) | input/proposals.md | ARCHIVE-INDEX |
| PRP-H-009 | Proposal section | Decisions (2026-12-08, the owner gave the AI full story authority; each decision logged here) | input/proposals.md | ARCHIVE-INDEX |
| PRP-H-010 | Proposal section | Readability study and repair plan (2026-12-10, polished after reading 55 reference chapters) | input/proposals.md | ARCHIVE-INDEX |
| PRP-H-011 | Proposal section | R. Rebuild v5 (owner order 2026-12-13): items that need the owner, and items kept PROPOSED | input/proposals.md | ARCHIVE-INDEX |
| PRP-H-012 | Proposal section | S. World reset decision (2026-12-14, PROPOSED, owner decides; nothing here is canon) | input/proposals.md | ARCHIVE-INDEX |
| PRP-H-013 | Proposal section | T. Owner answers to the audit items R1-R21 (2026-12-14). Decided; these are canon defaults for the arc 1 re-card | input/proposals.md | ARCHIVE-INDEX |
| PRP-H-014 | Proposal section | U. Owner design round (2026-12-14). PROPOSED unless marked; the owner confirms each item | input/proposals.md | ARCHIVE-INDEX |
| PRP-H-015 | Proposal section | V. Evolution as a theme (owner idea 2026-12-14; PROPOSED; nothing here is canon until the owner confirms) | input/proposals.md | ARCHIVE-INDEX |
| PRP-H-016 | Proposal section | W. Owner decisions 2026-12-14 (round 3). DECIDED items are applied; PROPOSED items need the owner's confirmation first. | input/proposals.md | ARCHIVE-INDEX |
| PRP-H-017 | Proposal section | X. Cosmology (owner order 2026-12-14, round 4). PROPOSED; three questions to the owner before the migration | input/proposals.md | ARCHIVE-INDEX |
| PRP-H-018 | Proposal section | Y. Drafts for the owner's round 5 (2026-12-14). DRAFT, reviewed by the advisor (fixes applied, not re-consulted). Nothing applied; the owner says yes first. | input/proposals.md | ARCHIVE-INDEX |
| PRP-H-019 | Proposal section | Z. Round 7 drafts (2026-12-14). DRAFT, nothing applied. Reviews: advisor reviewed the drafts once (round 7, first consult); a second consult is due after CI. Ow | input/proposals.md | ARCHIVE-INDEX |
| PRP-H-020 | Proposal section | AA. Owner's answers round 7 (2026-12-14). Labels are DECIDED unless marked APPLIED. | input/proposals.md | ARCHIVE-INDEX |
| PRP-H-021 | Proposal section | AB. Owner's main request: the arc-by-arc plot table (round 7, PROPOSED, nothing applied) | input/proposals.md | ARCHIVE-INDEX |
| PRP-H-022 | Proposal section | AC. Open items from the audit (2026-12-14). RESOLVED by the Planner under the owner's story delegation: O1 keep Okarune and the family-first custom; O2 the Maw  | input/proposals.md | ARCHIVE-INDEX |
| PRP-H-023 | Proposal section | AD. Tenet and Unbind origin (2026-12-14, awaiting the owner) | input/proposals.md | ARCHIVE-INDEX |
| PRP-H-024 | Proposal section | AE. The forge-people and academy tracks (2026-12-14; owner delegated the decision to the Planner: ADOPTED in the bible, see decisions.md) | input/proposals.md | ARCHIVE-INDEX |
| PRP-REF-001 | Full proposals source | `input/proposals.md` (full history) + `input/proposals-audit.md` (audit) | input/proposals*.md | ARCHIVE-INDEX |
| PRP-REF-002 | Owner decisions 2026-12-27 | All conflicts/OPN decisions recorded in master-canon sections 1.5/1.6/7.2 and owner-input record. | process/records/owner-input-2026-12-27-power-system.md | LOCKED |

## 8.5 Glossary / Reference Index (absorbed)
| ID | Item | Value | Source | Status |
|---|---|---|---|---|
| GLO-001 | Glossary term | Brenner  /  arc 2  /  upper-year challenger (appearance.md 26) | input/bible/glossary.md | ABSORBED-INDEX |
| GLO-002 | Glossary term | Bren  /  arc 2  /  a teacher who wears a tall gray hat in the comic beat | input/bible/glossary.md | ABSORBED-INDEX |
| GLO-003 | Glossary term | Dorn  /  arc 1 card  /  Sergeant Dorn, heavy gray-bearded wall sergeant, twenty years on the wall | input/bible/glossary.md | ABSORBED-INDEX |
| GLO-004 | Glossary term | Halvek  /  arc 2  /  match judge (pair with Mern), gray wig, black coat | input/bible/glossary.md | ABSORBED-INDEX |
| GLO-005 | Glossary term | Marta  /  arc 1  /  cooking club president | input/bible/glossary.md | ABSORBED-INDEX |
| GLO-006 | Glossary term | Mern  /  arc 2  /  match judge (pair with Halvek), gray wig, black coat | input/bible/glossary.md | ABSORBED-INDEX |
| GLO-007 | Glossary term | Pellan  /  arc 2  /  Year Six spear student (appearance.md 27) | input/bible/glossary.md | ABSORBED-INDEX |
| GLO-008 | Glossary term | Voss  /  arc 1 card  /  Master Voss, a teacher officially dead a year; his signature turns up fresh (not Greta Vos) | input/bible/glossary.md | ABSORBED-INDEX |
| GLO-009 | Glossary term | Mira Dosh  /  characters.md  /  Year 5 Squad Nine member, shield bearer (Arc 0-1) | input/bible/glossary.md | ABSORBED-INDEX |
| GLO-010 | Glossary term | Sera Iven  /  arc 1  /  lantern shop worker, North Lantern; missing-person case trigger | input/bible/glossary.md | ABSORBED-INDEX |
| GLO-011 | Glossary term | North Lantern  /  arc 0-1  /  Norhaven district/location name (shop/route/patrol desk) | input/bible/glossary.md | ABSORBED-INDEX |
| GLO-012 | Glossary term | Lantern  /  arc 0-1  /  location token in North Lantern place names | input/bible/glossary.md | ABSORBED-INDEX |
| GLO-013 | Glossary term | Bran  /  arc 1  /  Mawgate survivor (child) | input/bible/glossary.md | ABSORBED-INDEX |
| GLO-014 | Glossary term | Lila  /  arc 1  /  Mawgate survivor (child) | input/bible/glossary.md | ABSORBED-INDEX |
| GLO-015 | Glossary term | Iven  /  arc 1  /  surname in Sera Iven | input/bible/glossary.md | ABSORBED-INDEX |
| GLO-016 | Glossary term | Weir  /  arc 1  /  South Weir gate/location name | input/bible/glossary.md | ABSORBED-INDEX |
| GLO-017 | Glossary term | Varin  /  arc 1  /  Varin Corvine; Mawgate handler/family name in case | input/bible/glossary.md | ABSORBED-INDEX |
| GLO-018 | Glossary term | Nerrin  /  arc 1  /  winter market witness (Arc 1 early) | input/bible/glossary.md | ABSORBED-INDEX |
| GLO-019 | Glossary term | Kellan  /  arc 1  /  Kellan Ro; Mawgate survivor | input/bible/glossary.md | ABSORBED-INDEX |
| GLO-020 | Glossary term | Nia  /  arc 1  /  Mawgate survivor | input/bible/glossary.md | ABSORBED-INDEX |
| GLO-021 | Glossary term | Jori  /  arc 1  /  Jori Pell; Mawgate survivor | input/bible/glossary.md | ABSORBED-INDEX |
| GLO-022 | Glossary term | Dalen  /  arc 1  /  Mawgate survivor | input/bible/glossary.md | ABSORBED-INDEX |
| GLO-023 | Glossary term | Ruo  /  arc 1  /  Mawgate survivor | input/bible/glossary.md | ABSORBED-INDEX |
| GLO-024 | Glossary term | Oren  /  arc 1  /  missing Mawgate victim (named but not found) | input/bible/glossary.md | ABSORBED-INDEX |
| GLO-025 | Glossary term | Leni  /  arc 1  /  survivor/child name in Arc 1 records | input/bible/glossary.md | ABSORBED-INDEX |
| GLO-026 | Glossary term | Vespera  /  characters/world  /  Vespera Vane; Vane family member | input/bible/glossary.md | ABSORBED-INDEX |
| GLO-027 | Glossary term | Rhea  /  arc 1  /  survivor/character name in Arc 1 | input/bible/glossary.md | ABSORBED-INDEX |
| GLO-028 | Glossary term | Pia  /  arc 1  /  Mawgate survivor | input/bible/glossary.md | ABSORBED-INDEX |
| GLO-029 | Glossary term | Corvine  /  characters/creatures  /  Corvine (Okarune Raven), black mechanical horse spirit, Door-bound Eden | input/bible/glossary.md | ABSORBED-INDEX |
| GLO-030 | Glossary term | Aevaseed  /  systems.md  /  core Aevum power seed/term (v4) | input/bible/glossary.md | ABSORBED-INDEX |
| GLO-031 | Glossary term | Wess  /  arc 1  /  minor character name in Arc 1 | input/bible/glossary.md | ABSORBED-INDEX |
| GLO-032 | Glossary term | Aevum  /  systems.md  /  power system name (v4) | input/bible/glossary.md | ABSORBED-INDEX |
| GLO-033 | Glossary term | Hine  /  characters.md  /  surname of Tomas Hine | input/bible/glossary.md | ABSORBED-INDEX |

## 8.6 Validation / Tool Rule Index (absorbed)
| ID | Tool/Rule | What it checks | Status |
|---|---|---|---|
| VAL-001 | validate.py A-B | integrity, structure, summaries, outline promises, debts, reveal_guard, feel_check, setting audit etc. ERROR blocks. | KEEP |
| VAL-002 | canon_check.py | canon contradictions / retired names / forbidden terms per world-lock rules. 0 errors 0 warnings required. | KEEP |
| VAL-003 | calendar_check.py | calendar/timeline consistency. 0 errors 0 warnings required. | KEEP |
| VAL-004 | format_check.py | format issues (scene breaks, cut sentences, etc.). | KEEP |
| VAL-005 | gate.py N | chapter promotion gate: canon fix+check, strict chapter, rewrite guard, romance, world/lang/ai/intro/epigraph/format/battle/cast/appearance/rhythm/calendar/scene_logic/reveal/validate. | KEEP/EXTEND |
| VAL-006 | scene_logic_check.py | scene logic card/causality checks. | KEEP |
| VAL-007 | battle_check.py | battle/action clarity heuristics. | KEEP/EXTEND |
| VAL-008 | release_gate.py (planned) | orchestrator: sync --check + canon + calendar + validate + format + build/export checks. | PLANNED 3.6 |
| VAL-009 | sync_master_canon.py (planned) | derive/check machine JSON from master-canon. | PLANNED 3.5 |
| VAL-010 | ci.py | repo-level CI checks (validate, reveal, layout, policy, setting audit, docs, context pack). | KEEP/EXTEND |

## 8.7 Research Index (reference-only)
| ID | File | Note | Status |
|---|---|---|---|
| RES-001 | input/research/.gitkeep | Reference material; not canon unless promoted into master-canon. | ARCHIVE-INDEX |
| RES-002 | input/_archive/2026-12-27/reference-patterns-2026-12-10.md | Reference material; not canon unless promoted into master-canon. | ARCHIVED |
