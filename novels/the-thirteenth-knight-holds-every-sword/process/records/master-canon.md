# master-canon.md — The Thirteenth Knight Holds Every Sword
Kind: WORK | Owns: single-source master canon (all domains) | Not here: chapter prose -> output/chapters/; drafts -> process/drafts/
Status: v1.2 MASTER (Fase 1-2 locked 2026-12-27; Fase 4.0 world decisions LOCKED by owner 2026-12-30, A-all). Fase 3/F4P migration pending (execution only).
Last updated: 2026-12-30 (v1.3 A-all locked; table/inventory normalized; migration execution pending)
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
## 0.1 Table Index / Inventory (TBL)
| ID | Section | Isi | ID range utama | Status |
|---|---|---|---|---|
| TBL-001 | 0 | Usage rules | PROJ-001..010 | LOCKED |
| TBL-002 | 0.1 | Table index/inventory | TBL-001.. | LOCKED |
| TBL-003 | 1.1 | Project identity/scope | PRJ-001..011 | LOCKED/MIX |
| TBL-004 | 1.2 | Rules | RUL-001..019 | LOCKED |
| TBL-005 | 1.3 | Terms/glossary | TRM-001..021 | LOCKED/DRAFT |
| TBL-006 | 1.3A | Warden slot inventory | WRD-001..012 | LOCKED/TBD-LOCKED |
| TBL-007 | 1.3B | Warden rank roster draft | WRD-013..102 | DRAFT |
| TBL-008 | 1.4 | Changelog | CHG-001..024 | LOCKED |
| TBL-009 | 1.5 | Open decisions | OPN-001..020 | LOCKED/OVERRIDDEN/RESOLVED |
| TBL-010 | 1.6 | Conflicts | CFX-001..013 | RESOLVED |
| TBL-011 | 2.1 | Cosmology/lore | WRL/LOR | LOCKED/DRAFT |
| TBL-012 | 2.2 | Geography/places | GEO-001.. | LOCKED/DRAFT |
| TBL-013 | 2.3 | Timeline/history | HIS-001.. | LOCKED |
| TBL-014 | 2.4 | Factions/institutions | FAC-001.. | LOCKED/DRAFT |
| TBL-015 | 2.5 | World systems | WLS-001.. | LOCKED/DRAFT |
| TBL-016 | 2.6 | Secrets/reveal | SEC-001.. | LOCKED |
| TBL-017 | 2.6A | Lysette-Corentin tragedy beats | LCT-001..009 | LOCKED |
| TBL-045 | 2.6B | Black Reaper reveal clue/emo beats | BRV-001..014, CCT-001 | LOCKED (A2) |
| TBL-018 | 3.1 | Character index | CHR-001.. | LOCKED/DRAFT |
| TBL-019 | 3.2 | Appearance anchors | APR-001.. | LOCKED |
| TBL-020 | 3.3 | Relationships | REL-001.. | LOCKED/DRAFT |
| TBL-044 | 3.4 | Physical Design Bible | PHY-001..150 | LOCKED anchor+draft visual |
| TBL-021 | 4.1 | Aevum core | PWR-001.. | LOCKED/DRAFT |
| TBL-022 | 4.2 | S-real/S-shown | SLV-001.. | LOCKED baseline |
| TBL-023 | 4.3 | Eden 3 Aevaseeds | EDS-001..003 | LOCKED |
| TBL-024 | 4.4 | Aevaseed map | AEV-001.. | LOCKED |
| TBL-025 | 4.5 | Unbind/Overbloom | UBD/OVR | LOCKED |
| TBL-026 | 4.6 | Gear/conduits | GRR-001.. | LOCKED |
| TBL-027 | 4.7 | Zerphinia/Vault/Blacksmith | ZER-001.. | LOCKED |
| TBL-028 | 4.8 | Hollowbrand + horror form guide | HB/HBC/HFM/HFR/HPM-REF | LOCKED |
| TBL-029 | 4.9 | Dragon armor/relics | DRA/RLC | LOCKED |
| TBL-030 | 4.10 | Combat rules | CMB-001.. | LOCKED |
| TBL-031 | 5.1 | Arc plan | ARC-000..020 | LOCKED/DRAFT |
| TBL-032 | 5.2 | Beat/tracking | TRK-001.. | LOCKED |
| TBL-033 | 6 | Source inventory | SRC-001..071 | ARCHIVE-INDEX |
| TBL-034 | 7 | Fase status/notes | FAS/NTE | mixed |
| TBL-035 | 8.2-8.7 | Absorbed input indexes | STY/FMT/MOD/DEC/GLO/REF/VAL/RES | ABSORBED/LOCKED |
| TBL-036 | 8.8.1 | Fase 4.0 decisions | F4D-001..015 | LOCKED (A-all) |
| TBL-037 | 8.8.2 | Fase 4.0 world systems | F4W-001..008 | LOCKED (A-all) |
| TBL-038 | 8.8.4 | 24 polities | POLY-001..024 | LOCKED (A4/A5/A9) |
| TBL-039 | 8.8.5 | 8 Titan anchors | TIT-001..008 | LOCKED (A6) |
| TBL-040 | 8.8.6 | 8 Beast Kings | BSTK-001..008 | LOCKED (A7) |
| TBL-041 | 8.8.7 | Worldbuilding compendium (absorbed) | HDO/HDT/HDA/HSG/HPM/TV/PLR/TVR/VOP/RV/RG/TTB/BBK/TBI/FRT/FMN/SOL/ACA/SBC/SBA/PPM/RSG | LOCKED/LOCKED-FACT/TBD-LOCKED per ID |
| TBL-042 | 8.8.8 | Worldbuilding file inventory | WBI-001..012 | LOCKED policy |
| TBL-043 | 8.8.3 | Pending/execution | F4P-001..012 | LOCKED-DECISION/TBD-LOCKED/PENDING |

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
| PRJ-006 | Scope | Arc 0-20 (21 arcs), 13-year span (Eden 17-30), 001-1050 chapters (target ~1050; 900-1200 allowed), 3-4 phases per arc. | LOCKED (owner 2026-12-30, A1) | master-canon + owner 2026-12-30 |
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
| RUL-005 | Eden secret identity/gear rule (summary): see RUL-013..RUL-016. | LOCKED (owner 2026-12-30, F4D-008) | active-canon-locks + owner 2026-12-30 |
| RUL-013 | Eden secret items/methods (secret): [Exa], [Inead], [Umra], [Corvine], Noctyrr Gate, Vault, true reading, Thirteenth Vigil identity. | LOCKED | active-canon-locks |
| RUL-014 | Eden mission gear rule: Eden uses [Umra] at all misi Thirteenth Vigil (misi Vigil = no-witness). | LOCKED (owner 2026-12-30, A10) | F4D-008 |
| RUL-015 | Eden daily gear rule: sehari-day Eden uses armor plate massal buatan Wystan Wren (tampilan generik, fungsi secret). | LOCKED (owner 2026-12-30, A10) | F4D-008 |
| RUL-016 | Eden [Umra] public rule: [Umra] boleh dipakai terbuka only after identitas Black Reaper terungkap publik. | LOCKED (owner 2026-12-30, A10) | F4D-008 |
| RUL-017 | POV tag rule (story production): each chapter outline/produksi must tag POV `POV-Eden(hidden)` / `POV-Squad(surface)` / `POV-Dual`; mayoritas arc still hopeful surface, Eden hidden still road. | LOCKED (owner 2026-12-30) | owner decision |
| RUL-018 | Beat breath/slice-of-life rule: minimum 1-2 chapter breath per fase; tiap chapter breath must memajukan character/relasi/foreshadow/healing (without filler). | LOCKED (owner 2026-12-30) | owner decision |
| RUL-019 | Production baseline (post-lock): CH-001 is retained as draft-seed and only changed slightly during rebuild; CH-002..end full rebuild. | LOCKED (owner 2026-12-30) | owner decision |
| RUL-020 | Emotional drama rule: from start until end story must exists drama emotional which suffocating and touching (kehilangan, secret, pengorbanan, longing, guilt, hope), but not forced. emotion comes from action/konsekuensi/relasi, not monologue repeated. each arc has minimal 1 momen suffocating and 1 momen touching which mengubah decision/relasi character. | LOCKED (owner 2026-12-30) | owner direction |

| RUL-006 | Eden private combat clarity: use Inead often, [Gold Bolt] ranged when relevant, [Shadow Reach] when relevant; don't leave Exa unused too long. Applies when gear is used in allowed/private/no-witness context (and post-reveal as allowed by canon). | LOCKED | owner instruction |
| RUL-007 | Characters who appear must have Aevaseed/weapon/armor/ability shown clearly and naturally; use ability in fight/mission. | LOCKED | active-canon-locks |
| RUL-008 | No Unbind before canon arc window. No Overbloom before allowed arc window. Windows follow F4D-013 (LOCKED decision; remap execution pending F4P-002). | LOCKED (updated owner 2026-12-30, A1) | systems/world-lock + F4D-013 |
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
| TRM-019 | World Warden Index (100 Ranker) | Public service record (not power ranking). 100 ranker slots spread across Elysmar nations. Slot change = public recognition/service/record decision, not duel ranking. Slot detail: WRD table. | LOCKED (owner 2026-12-30, C01/A8) | canon-register/systems.md + owner 2026-12-30 |
| TRM-020 | Black Reaper | Eden's abroad alias / urban-legend name; Warden Index #7. Public knows name only, not that it is Eden. Also appears as rumor name "Golden Sword" in older records (confirm usage). | LOCKED | canon-register/world-lock/brief |
| TRM-021 | Void Knight | Nihl is Prime Void Knight (Pillar I, Eden mirror). Istilah Void Knight also dipakai for agen/knight void in below komando Eden which disebar for tracking/mengatasi/search info Veil in seluruh kerajaan; they section surgical secret Thirteenth Vigil, not order publik. | LOCKED (owner 2026-12-30, F4D-007/2A) | CHR-056 + owner 2026-12-30 |

### 1.3A Warden Index Slots (WRD) - one row per slot fact
| ID | Slot | Name | Affiliation | Public identity note | Status |
|---|---:|---|---|---|---|
| WRD-001 | #1 | Empress Dragomira | Volkhovar | public | LOCKED |
| WRD-002 | #2 | Raikouen | Akizane | public; storm-admiral/sea lord figure (draft) | LOCKED name (A8), DRAFT detail |
| WRD-003 | #3 | Duke Aldous Argentine | Verandel | public | LOCKED |
| WRD-004 | #4 | Samira Vahl | Ezharan | public; desert marshal/royal guard commander (draft) | LOCKED name (A8), DRAFT detail |
| WRD-005 | #5 | Gao Wen | Qianlu | public; frontier general/scholar-general (draft) | LOCKED name (A8), DRAFT detail |
| WRD-006 | #6 | Brannoc Vale | Brennoch | public; high clan warden/champion (draft) | LOCKED name (A8), DRAFT detail |
| WRD-007 | #7 | Black Reaper | Unaffiliated | public knows name only; identity = Eden (secret) | LOCKED |
| WRD-008 | #8 | Marshal Veyr Krov | Volkhovar | public | LOCKED |
| WRD-009 | #9 | Brynja Holt | Skarnheim | public; shield-jarl/icefront commander (draft) | LOCKED name (A8), DRAFT detail |
| WRD-010 | #10 | Cassiel | Aurelis See | public; sanctum knight-commander (draft, not leader order kerajaan biasa) | LOCKED name (A8), DRAFT detail |
| WRD-011 | #11-#100 | see tabel WRD-013..WRD-102 | Various (spread across Elysmar nations) | assigned by service record | DRAFT roster (owner 2026-12-30, A4) |
| WRD-012 | Rule | all pemimpin knight order in kingdom enter Rank 11-90 | all kingdom | public service record | LOCKED rule (owner 2026-12-30) |


#### 1.3B Warden Rank Roster Draft (WRD-013..WRD-102)
| ID | Rank | Name | Affiliation | Role/Narasi publik | Status |
|---|---:|---|---|---|---|
| WRD-013 | #11 | Ser Dorian Halvek | Verandel | Knight Order Leader (Royal Dawn Order) | DRAFT |
| WRD-014 | #12 | Yelena Svarnova | Volkhovar | Knight Order Leader (Iron Wolf Order) | DRAFT |
| WRD-015 | #13 | Lin Qiao | Qianlu | Knight Order Leader (Jade Banner Guard) | DRAFT |
| WRD-016 | #14 | Marta Voss | Vastlund Confederation | Knight Order Leader (Gearshield Order) | DRAFT |
| WRD-017 | #15 | Nadir al-Sahir | Saravant | Knight Order Leader (Sun Spear Order) | DRAFT |
| WRD-018 | #16 | Farid Khorram | Ezharan | Knight Order Leader (Sand Lion Order) | DRAFT |
| WRD-019 | #17 | Tsubasa Inari | Akizane | Knight Order Leader (Storm Crane Order) | DRAFT |
| WRD-020 | #18 | Batu Khur | Orduhan | Knight Order Leader (Sky Steppe Order) | DRAFT |
| WRD-021 | #19 | Maeve Corryn | Brennoch | Knight Order Leader (Moor Oath Order) | DRAFT |
| WRD-022 | #20 | Dimas Raka | Jayavara | Knight Order Leader (Tide Guard Order) | DRAFT |
| WRD-023 | #21 | Kjell Orn | Skarnheim | Knight Order Leader (Frost Hall Order) | DRAFT |
| WRD-024 | #22 | Sister Octavia | Aurelis See | Knight Order Leader (Sanctum Vigil Order) | DRAFT |
| WRD-025 | #23 | Sefu Kande | Mansakar | Knight Order Leader (Highrock Lion Order) | DRAFT |
| WRD-026 | #24 | Jorah Black-Silt | Nareth | Knight Order Leader (Marsh Fang Order) | DRAFT |
| WRD-027 | #25 | Nereo Vela | Caldris | Knight Order Leader (Helion Tide Order) | DRAFT |
| WRD-028 | #26 | Torvald Rune | Hrothgard | Knight Order Leader (Stone Moot Guard) | DRAFT |
| WRD-029 | #27 | Helga Ironvale | Varkhaz | Knight Order Leader (Anvil Oath Order) | DRAFT |
| WRD-030 | #28 | Rashid Samun | Saffryn | Knight Order Leader (Saffron Gate Order) | DRAFT |
| WRD-031 | #29 | Devran Kesh | Meruva | Knight Order Leader (River Crown Order) | DRAFT |
| WRD-032 | #30 | Odelia Maren | Lunevale | Knight Order Leader (Moonward Order) | DRAFT |
| WRD-033 | #31 | Kofi Mombar | Ashkara Coast | Knight Order Leader (Coast Pact Order) | DRAFT |
| WRD-034 | #32 | Selene Naxos | Korynth | Knight Order Leader (Starfall Order) | DRAFT |
| WRD-035 | #33 | Dain Stonehelm | Thar-Morin | Knight Order Leader (Deepdelve Gate Order) | DRAFT |
| WRD-036 | #34 | Illapa Suma | Tawanqar | Knight Order Leader (Sun Terrace Guard) | DRAFT |
| WRD-037 | #35 | Captain Elowen Pryce | Verandel | Border March Captain | DRAFT |
| WRD-038 | #36 | Sir Bram Toll | Verandel | City Watch Commander | DRAFT |
| WRD-039 | #37 | Nikolai Varg | Volkhovar | Winter Line Commander | DRAFT |
| WRD-040 | #38 | Wen Suyin | Qianlu | Sky-Bridge Commander | DRAFT |
| WRD-041 | #39 | Hektor Brand | Vastlund Confederation | Railguard Commander | DRAFT |
| WRD-042 | #40 | Zahra Nuriye | Saravant | Oasis Sentinel Commander | DRAFT |
| WRD-043 | #41 | Kian Daryush | Ezharan | Caravan Guard Commander | DRAFT |
| WRD-044 | #42 | Miyu Arashi | Akizane | Stormport Admiral-Captain | DRAFT |
| WRD-045 | #43 | Temur Baat | Orduhan | Steppe Vanguard Captain | DRAFT |
| WRD-046 | #44 | Rowan MacDhu | Brennoch | Moor Ranger Commander | DRAFT |
| WRD-047 | #45 | Putri Anom | Jayavara | Sea-Lantern Captain | DRAFT |
| WRD-048 | #46 | Astrid Kald | Skarnheim | Frostwatch Captain | DRAFT |
| WRD-049 | #47 | Brother Lucan | Aurelis See | Pilgrim Shield Captain | DRAFT |
| WRD-050 | #48 | Ayo Bamba | Mansakar | Highland Gate Captain | DRAFT |
| WRD-051 | #49 | Sarka Fen | Nareth | Black-Silt Ranger Captain | DRAFT |
| WRD-052 | #50 | Pilar Onda | Caldris | Port Helion Captain | DRAFT |
| WRD-053 | #51 | Signe Holt | Hrothgard | Pass Warden Captain | DRAFT |
| WRD-054 | #52 | Rurik Anvil | Varkhaz | Mineguard Captain | DRAFT |
| WRD-055 | #53 | Laleh Noor | Saffryn | Dune Scout Captain | DRAFT |
| WRD-056 | #54 | Ishan Vatra | Meruva | Riverchain Captain | DRAFT |
| WRD-057 | #55 | Cyrus Bell | Lunevale | Sanctuary Warden Captain | DRAFT |
| WRD-058 | #56 | Zahra Mombari | Ashkara Coast | Reef Warden Captain | DRAFT |
| WRD-059 | #57 | Theo Mare | Korynth | Starfall Navigator-Captain | DRAFT |
| WRD-060 | #58 | Hilda Deepdelve | Thar-Morin | Underway Shield Captain | DRAFT |
| WRD-061 | #59 | Qori Amaru | Tawanqar | Terrace Watch Captain | DRAFT |
| WRD-062 | #60 | Dame Ysoria Flint | Verandel | Vanguard Knight | DRAFT |
| WRD-063 | #61 | Oksana Moroz | Volkhovar | Ice-Spear Captain | DRAFT |
| WRD-064 | #62 | Shen Bao | Qianlu | Wall-Drake Captain | DRAFT |
| WRD-065 | #63 | Omar Khayr | Saravant | Mirrorblade Captain | DRAFT |
| WRD-066 | #64 | Parisa Vahn | Ezharan | Gate-Tower Captain | DRAFT |
| WRD-067 | #65 | Raiden Kuro | Akizane | Thunder Deck Captain | DRAFT |
| WRD-068 | #66 | Callum Fen | Brennoch | Sea-Mist Captain | DRAFT |
| WRD-069 | #67 | Gede Surya | Jayavara | Reefblade Captain | DRAFT |
| WRD-070 | #68 | Leif Boreal | Skarnheim | Snow-Hammer Captain | DRAFT |
| WRD-071 | #69 | Demba Sori | Mansakar | Ash-Drum Captain | DRAFT |
| WRD-072 | #70 | Sarnai Oyu | Orduhan | Horse-Arrow Captain | DRAFT |
| WRD-073 | #71 | Otto Krane | Vastlund Confederation | Siege-Engineer Captain | DRAFT |
| WRD-074 | #72 | Helene Vow | Aurelis See | Reliquary Guard Captain | DRAFT |
| WRD-075 | #73 | Marco Sel | Caldris | Corsair-Hunter Captain | DRAFT |
| WRD-076 | #74 | Edda Stone | Hrothgard | Ridge Runner Captain | DRAFT |
| WRD-077 | #75 | Garruk Tin | Varkhaz | Tunnel Watch Captain | DRAFT |
| WRD-078 | #76 | Nimah Saffron | Saffryn | Caravan Blade Captain | DRAFT |
| WRD-079 | #77 | Paru Nadi | Meruva | Floodgate Captain | DRAFT |
| WRD-080 | #78 | Mirael Dusk | Lunevale | Moonbridge Captain | DRAFT |
| WRD-081 | #79 | Badu Koro | Ashkara Coast | Tide-Spear Captain | DRAFT |
| WRD-082 | #80 | Iria Star | Korynth | Beacon Captain | DRAFT |
| WRD-083 | #81 | Borin Deepaxe | Thar-Morin | Stoneward Captain | DRAFT |
| WRD-084 | #82 | Nayra Qilla | Tawanqar | Condor Scout Captain | DRAFT |
| WRD-085 | #83 | Varek Mire | Nareth | Swamp Warden Captain | DRAFT |
| WRD-086 | #84 | Hugh Marlow | Verandel | Royal Scout Captain | DRAFT |
| WRD-087 | #85 | Pavel Rost | Volkhovar | Gun-Sledge Captain | DRAFT |
| WRD-088 | #86 | Mei Lian | Qianlu | River-Guard Captain | DRAFT |
| WRD-089 | #87 | Kenta Mori | Akizane | Wave-Cutter Captain | DRAFT |
| WRD-090 | #88 | Ragna Mirewood | Nareth | Marshline Commander (draft) | DRAFT |
| WRD-091 | #89 | Samir dune | Saravant | Sunshield Captain | DRAFT |
| WRD-092 | #90 | Iona Brine | Brennoch | Cliffwatch Captain | DRAFT |
| WRD-093 | #91 | Rhea March | Front F-02 | Field Medic Commander (draft) | DRAFT |
| WRD-094 | #92 | Tomasz Ice | Front F-03 | Supply Commander (draft) | DRAFT |
| WRD-095 | #93 | Nahla Reef | Front F-04 | Naval Scout Commander (draft) | DRAFT |
| WRD-096 | #94 | Yusuf Dune | Front F-05 | Relic Escort Commander (draft) | DRAFT |
| WRD-097 | #95 | Hana Gale | Front F-06 | Storm Signal Commander (draft) | DRAFT |
| WRD-098 | #96 | Dmitri Ash | Front F-07 | Siege-Line Commander (draft) | DRAFT |
| WRD-099 | #97 | Qorin Vale | Front F-08 | Coalition Logistics Commander (draft) | DRAFT |
| WRD-100 | #98 | Father Iven | Aurelis See | Relief Commander (draft) | DRAFT |
| WRD-101 | #99 | Inspector Nol | Verandel | Crown Police Field Commander (draft) | DRAFT |
| WRD-102 | #100 | TBD-LOCKED | Vacant/Rotating | Reserved rotating slot (draft) | DRAFT |

## 1.4 Changelog
| ID | Date | Change | Old -> New | Status |
|---|---|---|---|---|
| CHG-001 | 2026-12-26 | Reveal locks moved | eden_hearth/aiwa_planet 755, melsche_nexus 800 -> 951 (Arc 20) | LOCKED |
| CHG-002 | 2026-12-26 | Vacuss Door term replaced in active files | Vacuss/Vaccus Door -> Noctyrr Gate | LOCKED(rename) |
| CHG-003 | 2026-12-26 | Aevum v5 draft created | type-mixed model -> formless Aevaseed + conduit | DRAFT |
| CHG-004 | 2026-12-27 | Owner locked OPN-001..005,007-009 | Noctyrr/Zerphinia/Vault rule/Overbloom format/gear format/dragon armor window/Hollowbrand | LOCKED |
| CHG-005 | 2026-12-27 | OPN-006 baseline locked | S-real/S-shown baseline accepted | LOCKED |
| CHG-006 | 2026-12-27 | where metal name corrected | Zirconia -> Zerphinia (canon) | LOCKED |
| CHG-007 | 2026-12-27 | master-canon.md v1.0 Fase 1 draft | full WRLD/CHAR/POWR/STRY tables expanded | DRAFT |
| CHG-008 | 2026-12-27 | Owner conflict resolutions applied | Tesk final; Vault hard Zerphinia-only A; Aevum v5 accepted; naming free/unique rule (OPN-002 overridden); Hollowbrand system yes; Noctyrr Gate cleanup yes; spirit body Zerphinia yes; all names unique/non-generic; dragon armor Arc 17+; evolution every 4 arcs | LOCKED |
| CHG-009 | 2026-12-27 | Dragon armor names de-genericized + Kaurveth redemption input | Armor names replaced with unique mythic names; redemption/host-transfer idea recorded as OPEN (CFX-010/OPN-017) | DRAFT |
| CHG-010 | 2026-12-27 | OPN-017 decided B + Eclipse Sovereign rename proposal | Kaurveth host/will moves to Felix after defeat; Eden combined armor rename proposed as [Asterion Xulvyr Nocthrone] | LOCKED/DRAFT |
| CHG-011 | 2026-12-27 | OPN-018 locked | Eden combined dragon armor renamed to [Asterion Xulvyr Nocthrone] | LOCKED |
| CHG-012 | 2026-12-27 | Owner review follow-up 3 applied | Removed GRR-005/006 rows; Vault Card universal for all Aiwa-spark fighters; Unbind/Overbloom must contain Aevaseed name (PWR-012/010/004/005 updated); first-appearance meaning rule added (PWR-017) with Aevaseed meanings; generic gear renamed to unique names; dragon manifestation 300s + pact+relic condition (PWR-018/019/020, DRA-004/005/006); relic distribution RLC table added; Exa=Relic Melsche, Inead=Relic Sepiroth (Eden unaware until awakening); Eden Unbind/Overbloom rename proposed (CFX-011/OPN-019) | DRAFT/LOCKED-mix |
| CHG-013 | 2026-12-27 | Owner review follow-up 4 applied | Diversified meanings (removed repeated Oath); relics can be weapon/armor/item not only core; relic has special power without host and stronger with rightful host (DRA-008/PWR-021); dragon armor names set to 3 words | DRAFT/LOCKED-mix |
| CHG-014 | 2026-12-27 | Owner approved all remaining OPEN proposals | OPN-010/011/012/013/019/020 + DRA-011/012 locked; CFX-011 resolved; OVR/GRR/DRA/RLC/HB statuses set LOCKED | LOCKED |
| CHG-015 | 2026-12-30 | Fase 4.0 world draft decision A01/A02 lock (Cluster 1) | GEO-011 Hallowcrest relocated to Norhaven (Verandel), not above Solmarch; GEO-019 Norhaven set as city hosting Hallowcrest + North Lantern/Tallow Row; Solmarch remains capital (GEO-012). Vastlund nation naming: use Vastlund Confederation (draft name, avoid Norhaven Confederation). | LOCKED(owner 2026-12-30)/MIGRATION PENDING |
| CHG-016 | 2026-12-30 | Fase 4.0 Cluster 2 lock (B01/B05/C01/D01) | FAC-012 expanded to 24 polities (13 Crown Well seat states + Tawanqar observer + 10 non-Crown sovereign states). FAC-001 clarified as secret non-public shadow layer. TRM-019 clarified as public service record (not power ranking; no duel ranking). Vault Zerphinia-only reaffirmed (no rule change). | LOCKED(owner 2026-12-30)/MIGRATION PENDING |
| CHG-017 | 2026-12-30 | Fase 4.0 Cluster 3-8 world additions recorded | Added section 8.8: F4D/F4W/F4P (24 polity detail, where Beast 50/30/20, 8 Titan H7-titan anchors, 8 Beast Kings, leyline/Crown Well/Titan Domain, Void Knight 2A definition, Eden Umra/Wystan Wren gear rule, Everbless mapping, cadence/timeline decisions recorded as pending remap). | DRAFT-DECIDED/LOCKED-MIX (owner 2026-12-30) |
| CHG-018 | 2026-12-30 | F4P-003/004 resolved | TRM-021 added (Void Knight definition 2A). CHR-056 clarified Prime Void Knight. RUL-005/RUL-006 updated for Umra-on-Vigil-missions + Wystan Wren daily mass armor + post-reveal Umra public. | LOCKED (owner 2026-12-30) |
| CHG-019 | 2026-12-30 | Worldbuilding compendium absorbed + inventory lock | Section 8.8.7 absorbed compendium (HDO/HDT/HDA/TV/PLR/TVR/VOP/RV/RG/TTB/BBK/TBI/FRT/FMN/SOL/ACA/SBC/SBA/PPM/RSG IDs). Section 8.8.8 added WBI inventory. Policy NTE-010 set: master-canon only source. | LOCKED (owner 2026-12-30) |
| CHG-020 | 2026-12-30 | Owner A-all lock decisions | All A: (1) timeline/cadence/arc structure LOCKED decision (F4P-001/002, PRJ-006, F4D-013/014, PWR-014 superseded) execution pending; (2) Hallowcrest Norhaven LOCKED; (3) Void Knight 2A LOCKED; (4) 24 polities LOCKED; (5) Vastlund Confederation LOCKED; (6) 8 Titans LOCKED; (7) 8 Beast Kings LOCKED; (8) Warden #2/#4/#5/#6/#9/#10 names LOCKED draft (WRD); (9) 10 non-Crown leader names LOCKED; (10) Umra/Wystan daily rule LOCKED (RUL-013-016); (11) SBC spirit beast rules LOCKED; (12) TBD slots LOCKED as official TBD-LOCKED; (13) Lysette-Veil link LOCKED-FACT (name victim TBD-LOCKED); (14) Solmarch surface-safe/infiltration-only LOCKED. | LOCKED (owner 2026-12-30, A-all) |
| CHG-021 | 2026-12-30 | Follow-up decisions 1B-9A | 1B remap ditahan; 2B CH-001 seed minor-edit only, CH-002+ rebuild total (RUL-019); 3A WRD detail draft + rule WRD-012 (knight order leaders rank 11-90); 4A WRD-013..102 draft roster; 5A draft PPM Mira/Seraphine/Felix; 6A kandidat name victim Lysette-Veil = "kakak Corentin Hollen" (PENDING KONFIRMASI, bentrok relationship needs klarifikasi); 7B hold Arc 0-4 sheet; 8A POV tag rule (RUL-017); 9A breathing chapter quota (RUL-018). | LOCKED/DRAFT/PENDING mix |
| CHG-022 | 2026-12-30 | Lysette-Corentin-Veil truth locked | Corentin Hollen = kakak Lysette, victim Veil. PR 110: Veil berwajah Corentin dieksekusi Eden/Vigil (umur 12), Veil first Eden; clue to Hushborn pembunuh Liora tertinggal. truth diketahui segelintir; Lysette does not know. Updated HIS-015, RSG-007, F4P-011, REL-015, SEC-008, CHR-059. | LOCKED (owner 2026-12-30) |
| CHG-023 | 2026-12-30 | Vennaq signature + Eden Veil-hunt ritual | Vennaq diberi ciri khas: Hushborn bertanduk one. Motif Eden memburu Veil = search Vennaq pembunuh Liora. Eden always ask "Apakah kau know Hushborn bertanduk one?" before mengeksekusi Veil. Updated HDA-002, HIS-015, SEC-008, LCT-003..009. | LOCKED (owner 2026-12-30) |
| CHG-024 | 2026-12-30 | Pale Mark traits for high Hushborn | Added HPM-001..017: each Hushborn tingkat above has ciri physical khas (Pale Mark). Vennaq = one-horn still konsisten. | LOCKED (owner 2026-12-30) |
| CHG-025 | 2026-12-30 | Hushborn tier + horror form guide | Added HFM-001..006, HPM-REF rows, HFR-001..006 for clear production horror/tier forms. | LOCKED (owner 2026-12-30) |
| CHG-026 | 2026-12-30 | H1-H5 horror visual deepen | Deepened HFM-001..006 with scarier Hollow/GARO-tone inspired original forms (mask-hole void hunger + possessed grotesque body horror), production reference only. | LOCKED (owner 2026-12-30) |
| CHG-027 | 2026-12-30 | Physical Design Bible added | Added PHY-001..150 covering all named human chars/pillars, deities/sovereigns, spirits/companions, Beast Kings/mana beasts, Titans, high Hushborn, polity leaders. APR anchors preserved. | LOCKED/DRAFT mix (owner 2026-12-30) |
| CHG-028 | 2026-12-30 | Story beatsheets Arc 0-20 created | Added derived beatsheets fase-4-3 Arc 0-4 (001-210) and Arc 5-20 (211-1050), 1050 chapter rows total. POV tag rule applied; breath beats included; key owner beats placed (Arc0 intro, Arc4 reveal+dance, Arc11 Black Reaper reveal, Arc12 Vennaq revenge, Arc17 Everbless, Arc20 ending). Master-canon remains source. | DERIVED (plan) |
| CHG-029 | 2026-12-30 | Black Reaper reveal plot drafted | Added BRV-001..014 and CCT-001 (owner direction: A2 modified, clue trail before Arc 11, Lyss anger = trust/years of secrecy, Eden emotional). CCT decided A2. | LOCKED (owner 2026-12-30) |
| CHG-030 | 2026-12-30 | A2 reveal plot locked + PPM locked | CCT-001 A2 chosen: Lysette knows Corentin truth pre-Arc 11 but does not connect Black Reaper/13th Vigil leader to Eden; clues fail; all cards open at Arc 11. Lyss anger=secrecy/trust, Eden emotional crack. Updated HIS-015, SEC-008, RSG-007, REL-015, LCT-001..009, BRV-001..014. PPM-003/010/011 locked (Mira Bulwark line, Seraphine Vael Brightfang line, Felix Vant Nightmark line). | LOCKED (owner 2026-12-30) |
| CHG-031 | 2026-12-30 | Battle format rule/template added | Added RUL-021 (LOCKED) and WBI-015 (DERIVED template) for One Piece-inspired battle format (named moves at commit/finisher, 7-beat structure, Move Card/Battle Scene Sheet). CH-001 mana/where artifacts fixed (seed-faithful English polish). | LOCKED (rule) / DERIVED (template content evolves) |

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
| CFX-002 | Vault contents material rule | world-lock/systems: stores weapons/armor/tools/ammo/sealed supplies/inert where items; no Zerphinia-only restriction; no living/perishable/person/beast/soul-bound. | OPN-005: only Zerphinia mana-metal items stored/summoned via Vault Card. | Vault behavior, supplies/ammo, migration | **A) hard Zerphinia-only** (owner 2026-12-27). Migration needed. | RESOLVED (owner 2026-12-27) |
| CFX-003 | Power model | bible/systems.md uses Aevum+Tenet/Class/Job/Mana/Aura stack. | v5: formless Aevaseed main axis, conduit support, Call action, no active B/W/C combat typing. | systems/kits/chapters | **Aevum v5 accepted** (owner 2026-12-27). Migrate in Fase 3. | RESOLVED-DIRECTION |
| CFX-004 | Naming rule conflict | OPN-002 forced Aevaseed=first Unbind word. | Owner override: names free, unique per character, position irrelevant. | naming system | OPN-002 overridden. New rule: Aevaseed/Unbind/Overbloom names free as long as unique and non-generic. | RESOLVED (owner 2026-12-27) |
| CFX-005 | Hollowbrand term overlap | no current canon use as system; WRLD-038 master said "Ashen Crowns / Hollowbrand". | Hollowbrand = Hushborn system name. | naming clarity | **Yes**. Hollowbrand = system only; Ashen Crowns = faction. | RESOLVED (owner 2026-12-27) |
| CFX-006 | Noctyrr Gate remnants | some active texts still contain `[Noctyrr Gate]`. | Noctyrr Gate locked. | migration cleanup | **Yes**, clean in Fase 3. | RESOLVED (owner 2026-12-27) |
| CFX-007 | Spirit body material | spirits described mechanical-mythic; Zerphinia not always explicit. | v5 draft: spirit bodies must be Zerphinia mana-metal. | all spirits | **Yes**. Spirit body must be Zerphinia mana-metal / Zerphinia-cored. | RESOLVED (owner 2026-12-27) |
| CFX-008 | Generic/non-unique names | draft names used generic tails. | All names must be unique and not generic. | all name tables | **Locked rule**: all Aevaseed/Unbind/Overbloom/gear-evolution names must be unique and non-generic. | RESOLVED (owner 2026-12-27) |
| CFX-009 | Dragon armor window/scope | term not formally defined; window Arc 17+ draft. | Manifest/use mechanical dragon armor Arc 17+. Will-bearers can manifest mechanical armor. | armor owner list/window | **Arc 17+** (owner 2026-12-27). Scope still needs host mapping confirmation. | RESOLVED-WINDOW (owner 2026-12-27) |
| CFX-012 | Hallowcrest location | GEO-011: Hallowcrest terraced plateau above Solmarch. | Owner (2026-12-30, 1A): Hallowcrest in Norhaven (city akademi Verandel), not Solmarch. Solmarch still capital. | GEO-011/019, HIS-014, WLD-004, FAC-009, world-lock/timeline/arc loc refs | Relocate Hallowcrest to Norhaven; keep Solmarch capital. Migration pending. | RESOLVED (owner 2026-12-30) |
| CFX-013 | Vastlund nation naming | Archive refs use Norhaven Confederation; master-canon only has continent Vastlund. | Owner (2026-12-30, A02): use Vastlund Confederation (draft name) to avoid Norhaven conflict. | Nation naming/glossary/world docs | Record as draft naming direction until locked in world tables. | RESOLVED-DIRECTION (owner 2026-12-30) |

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
| WRL-007 | Myrrhen dissolved body into Elysmar as where (life-current); where is her body. | LOCKED | creatures.md |
| WRL-008 | Rejection: where accepts what Myrrhen birthed; Valkyries/bound souls foreign; Eden lives because Void wraps him. | LOCKED | creatures.md |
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
| GEO-011 | Hallowcrest | academy/city | academy city located in Norhaven (Verandel); main early setting. Solmarch remains capital (separate). | LOCKED (owner 2026-12-30, A01; supersedes above-Solmarch location) | owner decision 2026-12-30 + world.md (migration pending) |
| GEO-012 | Solmarch | capital | capital of Verandel, on slope to river. | LOCKED | world.md |
| GEO-013 | Silverfell | palace | Argentine palace, gray stone on lake 2 days north of Solmarch. | LOCKED | world.md |
| GEO-014 | Kettlewick / Gold Hearth | village/forge | Wystan Wren workshop; hour by car from Silverfell. | LOCKED | world.md/characters |
| GEO-015 | Southern Wall / Teeth | fortification | black stone wall on Teeth strait; holds front. | LOCKED | world.md |
| GEO-016 | Heaven Gate / Heaven Vault | divine realm | Sepiroth realm/Vault; outside Verandel's era. | LOCKED | world.md/systems |
| GEO-017 | The Void | boundary realm | Melsche boundary; Noctyrr Gate access. | LOCKED | world.md |
| GEO-018 | Maw | basin | sunken basin around Wound; no sea route in; land entry only. | DRAFT | glossary/world |
| GEO-019 | Norhaven | city (Verandel) | city hosting Hallowcrest academy; also contains North Lantern/Tallow Row urban districts. | LOCKED (owner 2026-12-30, A01) / DRAFT(local detail) | owner decision 2026-12-30 + arc-0/glossary |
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
| HIS-015 | PR 110 | Corentin Hollen (kakak Lysette Maren Hollen, family Hollen) becomes victim Veil; Veil take face/topeng Corentin. Veil-bertopeng-Corentin executed by Vigil (Eden, age 12) — Eden's first Veil kill Eden. truth (which dibunuh is Veil, not Corentin asli) only diketahui segelintir person; Lysette does not know. Veil that meninggalkan clue terkait Hushborn which kill Liora (ibu Eden). | LOCKED (owner 2026-12-30, clarified) | timeline + owner 2026-12-30 |
| HIS-016 | PR 112-10-31 to 11-09 | Arc 0 (CH 1-10). | LOCKED | arc-0/series |
| HIS-017 | PR 112-11-10 to 113-02-01 | Arc 1 (CH 11-54). | LOCKED | arc-1/series |
| HIS-018 | PR 112-12-27 to 113-02-09 | Arc 2 CH 55-100 window shown in outline. | DRAFT | arc-2 outline |
| HIS-019 | PR 114-06-26 | Graduation (end Arc 3). | LOCKED | timeline/series |
| HIS-020 | Arc 19 | Final boss: Ulmereth/Hollow Sovereign. | LOCKED | world-lock/series |
| HIS-021 | Arc 20 (ch 951+) | Reveal locks (eden_hearth/aiwa_planet/melsche_nexus) allowed. | LOCKED | reveal-guard |

## 2.4 Factions, Institutions, Law, Society
| ID | Name | Type | Key detail | Status | Evidence |
|---|---|---|---|---|---|
| FAC-001 | Thirteenth Vigil | secret faction | Eden + 12 Pillars. Hunt Veils. Secret shadow layer (not a public royal body/order). | LOCKED | groups |
| FAC-002 | Squad 9 | academy squad | Eden, Rowan, Clara, Piers, Mira, Tomas, Felix, Lysette (squad leader). | LOCKED | world/groups/relationships |
| FAC-003 | Ashen Crowns | antagonist faction | heirs of 11 conquered kingdoms; terror network. | LOCKED | groups/creatures |
| FAC-004 | Hollowbrand | power system name (not faction) | Hushborn power system. | LOCKED-NAME | owner OPN-009 |
| FAC-005 | Vault Keepers / Registry House | institution | neutral custody/transfer; Vault Oath; oath breaker dies/soul returns to Aiwa. | LOCKED | systems/world-lock |
| FAC-006 | Crown Police / Order of Balance | state body/order | investigation/arrests/prosecution. | LOCKED | groups |
| FAC-007 | Royal Guard / Order of Throne | state body/order | king/palace/assembly guard. | LOCKED | groups |
| FAC-008 | Wall Army / Order of Tower | state body/order | Southern Wall. | LOCKED | groups |
| FAC-009 | Hallowcrest | academy | 6 years, entry 14, Ladder, Winter Ball, Twentieth Rule. | LOCKED | world.md |
| FAC-010 | Council of Masters | order council | masters under king. | LOCKED | groups |
| FAC-011 | Cabinet/Ministries | civil government | PM + 7 ministers; Household Office separate. | LOCKED | groups |
| FAC-012 | Assembly of Nations | inter-nation body | 13 nations with Crown Wells + Tawanqar observer (Crown Well seats). 10 additional non-Crown sovereign states exist outside seat structure but may join war council/coalition by pact (total 24 polities). | LOCKED (expanded owner 2026-12-30, POL-001/002) | world/groups + fase-4-0 draft |
| FAC-013 | Iron Faction | political antagonist | court nobles wanting war king/Void Host weapon. | LOCKED | groups |
| FAC-014 | Emberhouse Compact | cartel | mana-stone monopoly/claim market. | LOCKED | groups/world |
| FAC-015 | Frost Hand | Volkhovar covert unit | kidnapped Seraphine PR 106. | LOCKED | timeline/groups |

## 2.5 World Systems (non-combat)
| ID | Domain | Rule | Status | Evidence |
|---|---|---|---|---|
| WLD-001 | Era/tech | PR 112 = 1980s level + where engineering. No microchip/digital computer/internet/mobile/satellite/rocket/nuke/space travel. | LOCKED | systems/world-lock |
| WLD-002 | where engineering | where stone, veinline, where lamp, ward glass, bellwire, where engine, mana-lock guns. | LOCKED | systems/world |
| WLD-003 | Economy/trade | Zerphinia/vein mines/refineries/export routes strategic; crowns/charters/customs control. | LOCKED | world.md |
| WLD-004 | Education | Hallowcrest 6 years; Year 5 field/Wall; Year 6 command; Twentieth Rule. | LOCKED | world.md/timeline |
| WLD-005 | Faith | Lumen faith, old gods/tenets as faith/ritual/politics; not sermonized. Thirteenth/Veil truth secret. | LOCKED | world.md |
| WLD-006 | Law/identity | Vault Oath, custody record, missing custody, no identity theft; middle name soul-bound. | LOCKED | systems/world-lock |
| WLD-007 | Language | Common Tongue learned lingua franca; native languages distinct per nation/region. | LOCKED | world.md/glossary |
| WLD-008 | Transport/comm | cars/buses/trams/trains/telephones/radio/TV; no sat/phone apps. Bellwire/radio for messages. | LOCKED | systems/world |
| WLD-009 | Daily life | where devices common; active spellcraft uncommon/trained. | LOCKED | systems.md |
| WLD-010 | Medicine | hospitals/X-ray/surgery/antibiotics; healers rare and tire. | LOCKED | systems.md |
| WLD-011 | Death/afterlife | death real; no revive dead. Soul/name rules strict. Hearth covenant may allow choice for soul in Void (secret). | LOCKED(secret/core) | secrets/systems |
| WLD-012 | War limits | no where bomb by Vein Recoil; powder fails near where. | LOCKED | systems.md |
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
| CHR-002 | Lysette Maren Hollen | Protagonist | Squad 9 (leader) / Discipline Committee | Inquisitor | Auda | Rill,Tesk(or Tesk,CFX-001),Sabrivelle,Vesper | S2 | S2 | Auda Serenith (3) | Auda Serenith Quelloris (proposal) | LOCKED |
| CHR-003 | Rowan Tallis | Protagonist | Squad 9 | Vanguard | Tirra | Oris,Sunward,Cindralis,Helio | S2 | S2 | Tirra Eldrune (4) | Tirra Eldrune Solvaris (proposal) | LOCKED |
| CHR-004 | Clara Belmont | Protagonist | Squad 9 | Mender/Field Healer | Ressa | Mora,Renn,Myravelle,Thistlehare | S2 | S2 | Ressa Mirenne (4) | Ressa Mirenne Viridane (proposal) | LOCKED |
| CHR-005 | Felix Ashgrove | Protagonist | Squad 9 / Eden friend / Year 5 | Ranger/Marksman-Tracker | Vant | Nera,Sylvareen,Murk | S2 | S2 | Vant Oeluri (6) | Vant Oeluri Noctrail (proposal) | LOCKED |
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
| CHR-059 | Corentin Hollen | Support/Tragic | Hollen family (Verandel) | kakak Lysette; victim Veil | - | - | civilian | - | none | none | LOCKED (owner 2026-12-30) |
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
| CHR-056 | Nihl | Pillar I | Thirteenth Vigil (rival->joins) | Void Knight / Prime Void Knight (Eden mirror) | Nihil(draft) | Nihra, Void blade | S5 | S4 | n/a | n/a | LOCKED (F4D-007 clarified 2026-12-30) |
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
| REL-015 | Lysette | Corentin Hollen | family | older brother-younger sister | Corentin was a Veil victim; Lysette learns the case truth pre-Arc 11; she does not know Eden is the Black Reaper/Vigil leader connected to that execution until Arc 11. | LOCKED (owner 2026-12-30, A2 revised) |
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
| PWR-007 | Costs | where, stamina, focus, heat/cold/Chill, ash exposure, collateral, cooldown, radius. | LOCKED(core) |
| PWR-008 | Formula | Aevaseed (source) + Call (control) + Conduit (form) + Cost/Limit | DRAFT(v5 target) |
| PWR-009 | B/W/C | Old W/C/B = archive note only; not active combat typing. | DRAFT(v5 target, CFX-003) |
| PWR-010 | Naming format | Aevaseed 1 word; Unbind 2 words and must include Aevaseed name; Overbloom 3 words and must include Aevaseed name. Gear evolution name up to 3 words. Dragon armor name 3 words. All names unique, non-generic. | LOCKED (owner 2026-12-27) |
| PWR-011 | Anti-filler | show call/conduit/effect/cost through action. | LOCKED |
| PWR-012 | Name freedom rule | Aevaseed/Unbind/Overbloom names are free as long as unique per character and non-generic. Unbind/Overbloom must contain Aevaseed name; position free. (overrides OPN-002) | LOCKED (owner 2026-12-27) |
| PWR-013 | Clarity rule | Each major action: "A activates (Aevaseed call), conduit X, effect Y, limit/cost Z, enemy responds W". | LOCKED |
| PWR-014 | Main-character evolution cadence | SUPERSEDED by F4D-013 (owner 2026-12-30, A1): Arc 0-3 Aevaseed, 4-6 Unbind Awakened, 7-10 Unbind Mastered, 11-13 Overbloom Awakened, 14-16 Overbloom Mastered, 17-20 Everbless Awakened (Everbless = not power new). Applies to Eden and main characters; Eden may Unbind earlier as secret trump card (no public leak). Execution remap pending F4P-002. | LOCKED (owner 2026-12-30, A1; supersedes old cadence) |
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
| EAS-002 | Arkheva | Heavens Gate | Sepiroth | vault/record/access/copy-route | Inead (Relic of Sepiroth), Vault Card access | Arkheva; [Gold Bolt] | where; Aiwa-spark/Veil rule; no living/soul copy; temp copy; relic may refuse | Arkheva Seraphar (Heavens Gate Unsealed) | Arkheva Seraphar Caelvoss (Heavens Gate Sovereign Record) | LOCKED(seed)/PROPOSAL(unbind names) |
| EAS-003 | Corvalis | Heart Lock | Eden | key/sync/seal/authorize (protect by understanding) | Exa, Inead (sync Noctyrr+Arkheva) | Corvalis; [Seam Cut] | focus/correct condition; where | Corvalis Asterlock (Heart Lock Unbound) | Corvalis Asterlock Latchyr (Heart Lock Sovereign Signet) | LOCKED(seed)/PROPOSAL(unbind names) |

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
| HB-003 | Fuel | consumes where, sound, names, memory, warmth, living matter, or identity traces depending on class. | LOCKED (owner 2026-12-27) |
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

### 4.8A Hushborn Horror Form Guide (production reference)
> Tujuan: bentuk clear horror-physical guidance so production stays unambiguous. One row = one tier/class. Pale Mark (HPM) is signature tambahan for tingkat above.
> Tone reference production (not canon in-world): rasa "Hollow" (Bleach) = lubang kekosongan/masker/topeng cracked + lapar jiwa; rasa "Horror" (GARO) = body terdistorsi, rasa like benda/memori human dirasuki kutukan, bentuk indah which rusak so menjijikkan.

| ID | tier | class | Ukuran/siluet | Bentuk physical horror | movement/suara | Perilaku khas | Tanda lemah/lawan |
|---|---|---|---|---|---|---|---|
| HFM-001 | H0 | Ashmark (trail) | noda/awan small | jelaga black basah clings in dinding/tanah; kadang membentuk sidik hands/arms terbalik, trail kaki without tumit, or lingkaran like mouth which gagal terbentuk. | merayap pelan; bunyi gesek pasir subtle. | menandai lokasi, mengaburkan name/arah. | air mengalir, salt/sigils, light stabil. |
| HFM-002 | H1 | Huskbrand / Ashen Beast | animal small s/d human bungkuk | mayat-lapar which visible "less so": bone back mencuat exit like paku, kulit abu-abu split and mengelupas memperlihatkan rongga black berasap (not organ normal); exists lubang kosong in chest/perut like wound which continuously menarik breath; wajahnya separuh topeng bone cracked, separuh daging mentah; rahang terbelah too lebar until pipi robek; hands/arms berlebih jumlah jari/not simetris, kuku black long like paku makam. | lari merangkak patah-patah; kepala tersentak to angle which impossible; voice isak+tawa dry+batuk ash. | attack warm/blood/name scent when called; swarm and memakan sesama which jatuh. | baja, light, formasi, api terkontrol, hancurkan rongga inti. |
| HFM-003 | H2 | Stalkbrand | human thin elongated (2-3m) | predator sunyi bertulang long: neck and tungkai elongated like shadow human which ditarik paksa; joints double menekuk to back; kulit thin transparan menunjukkan shadow black moves in bawahnya; face like topeng putih cracked without hidung, mouth penuh jarum bone; eyes many small memenuhi dahi/leher; back dipenuhi duri ash like robe duri. | still sempurna then muncul in titik buta; moves like broken frame; bunyi klik bone, gesekan kuku in batu, breath thin in telinga victim. | membuntuti target sendirian berjam-jam, meniru voice person terdekat, attack when victim menyebut name. | light mendadak, formasi rapat, bunyi perangkap, jangan sendirian. |
| HFM-004 | H3 | Choirbrand | gabungan 2-6 body fused | paduan daging and rongga voice: some torso human/beast fused so menara daging; chest terbuka becomes corong bergigi; leher-leher menjulur like pipa organ; wajah-wajah setengah meleleh menyanyi with mouth which tak in sync; in in rongga visible gigi berputar and mist black; hands/arms thin menjuntai like lonceng broken. | melayang rendah; area surroundings so sunyi then dipenuhi nyanyian sumbang; getaran make/create hidung/mata berdarah. | steal spoken voice/name, force victim answer, memecah formasi with ilusi voice family. | isyarat hands/arms, serangan jarak jauh, hancurkan corong chest/pipa neck, penutup telinga ritual. |
| HFM-005 | H4 | Veilbrand (Veil) | menyerupai human which dicuri | horror "almost human": from jauh normal, from dekat all detail salah. wax-perfect skin; veins do not move; smile delayed by one beat; eyes blinks not in sync; shadow moves late; when terdesak, face cracked like porselen and in baliknya visible lapisan daging black, eyes ganda, and mouth kedua in tenggorokan. smell abu-dingin exit when they angry. | meniru movement human but ritme breath/nafas not cocok; voice mirip but emotion kosong; when berburu moves cepat with patahan joints. | steals face/name, infiltrates family/institution, kills from dekat, mengganti victim. | Vault/ash-frost reaction, saksi, evidence, gagal ucap true middle name, ritual name family. |
| HFM-006 | H5 | Marshalbrand | big (2-4m), like jenderal neraka | monster komando berwujud "corpse bangsawan war" which tumbuh so senjata: body jangkung dibalut pelat bone black like armor fused with daging; helm/topeng bone fused to tengkorak; chest terbuka memperlihatkan inti bara-hitam berbentuk jantung which berdetak; jarum-kabel daging menjulur from back to tanah/child buah; lengan asimetris (one pedang bone, one capit/cambuk daging); robe ash moves alone like smoke life; face human old still visible faint in balik lapisan horn/retakan. | langkah heavy but pasti; each langkah meninggalkan cap ash; voice komando rendah menggema in bone and make/create H1-H3 moves serempak. | memimpin pack, membentuk formasi, mengorbankan child buah, menekan mental victim with voice kenangan. | putus relay/nest, isolasi from swarm, hancurkan inti chest, serangan tim terkoordinasi. |
| HPM-REF | H6 | Hierarchbrand | manusia-monster big | bentuk setengah human setengah domain (ice, pasir, rawa, besi, dll.); Pale Mark unik (see HPM). face still "nyaris" human but proportions salah. | bicara jernih; moves like pemimpin war. | plan berlapis, komando front, ritual. | counter spesifik + tim + objective. |
| HPM-REF2 | H7 | Sovereignbrand (Ulmereth) | kolosal/berubah | form melampaui anatomi: shadow bermahkota, empat eyes cekung vertikal, body like pintu/palung which uses bentuk human. | kehadiran menekan voice; gravitasi emotion. | overwrite/consume/dominion. | Triad-level resolution (Arc final). |
| HPM-REF3 | H7-titan | Titan anchor | raksasa domain | makhluk raksasa terikat leyline; body campur elemen domain + bone black + organ pintu. Pale Mark unik (HPM-010..017). | gemuruh tanah/laut/badai; very lambat but bencana. | korupsi domain, jangkar Pale. | putus anchor + stabilkan leyline. |

### 4.8B rule production Horror Hushborn
| ID | rule | Status |
|---|---|---|
| HFR-001 | Gunakan tier H0-H7/H7-titan when menulis encounter. | LOCKED |
| HFR-002 | Hushborn tingkat above must tampilkan Pale Mark (HPM) when relevan. | LOCKED |
| HFR-003 | Veil still tampak human normal sebagian big time; horror muncul in detail small + retakan ash when stres. | LOCKED |
| HFR-004 | Do not make Hushborn funny/cartoonish; horror is physical, sunyi, salah secara anatomi. | LOCKED |
| HFR-005 | victim human must has name/reaksi/biaya; not dekorasi. | LOCKED |
| HFR-006 | Bedakan where beast terkorupsi vs Hushborn asli (F4W-005). | LOCKED |


## 4.9 Will-Bearer Mechanical Dragon Armor (LOCKED, details DRAFT)
| ID | Rule | Value | Status |
|---|---|---|---|
| DRA-001 | All will-bearers can manifest mechanical dragon armor. | Canon. | LOCKED(owner 2026-12-27) |
| DRA-002 | Use window | Arc 17+ only. | LOCKED(owner 2026-12-27) |
| DRA-003 | Material/form | Mechanical dragon armor (Zerphinia-cored / divine-mechanical form). Name = 3 words (highest-tier indicator). | LOCKED (owner 2026-12-27) |
| DRA-004 | Activation conditions | Dragon can manifest only after (1) pact/agreement with host and (2) host has recovered that Sovereign's relic. Both required. | LOCKED(owner 2026-12-27) |
| DRA-005 | Limit/cost | Max duration **300 seconds** per manifestation/armor use. Heavy where/stamina/focus; cooldown; no free win; cannot bypass reveal locks. | LOCKED(owner 2026-12-27) |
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
> SUPERSEDED (structure remap LOCKED by F4D-013/PRJ-006, A1): Arc 0-20 / 001-1050 / 13 year Eden 17-30 / cadence new. Gunakan `fase-4-1-arc-master-plan.md` + `fase-4-3-story-beatsheet-arc-0-4.md` + `fase-4-3-story-beatsheet-arc-5-20.md` as derived working plan. Tabel in below = baseline old (arsip), jangan dipakai for production new.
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
| ID | Fase | result | Status |
|---|---|---|---|
| FAS-001 | Fase 0 Kunci input | OPN-001..009,011,012 locked; Zerphinia canon name fixed; Arc 17+ locked. | DONE |
| FAS-002 | Fase 1 master-canon.md WRLD | Cosmology, geography, timeline, factions, law/society, world systems, secrets/reveal locks ditabelkan. | DONE (v1 draft) |
| FAS-003 | Fase 1 master-canon.md CHAR | 58 character utama/pilar/dewa/antagonis + 50 appearance anchors + relationship kunci. | DONE (v1 draft) |
| FAS-004 | Fase 1 master-canon.md POWR | Aevum v5 target, S-real/S-shown baseline, Eden 3 seeds, Aevaseed map, Unbind/Overbloom proposal, conduit/gear, Zerphinia/Vault, Hollowbrand, Dragon Armor. | DONE (v1 draft) |
| FAS-005 | Fase 1 master-canon.md STRY | Arc plan 0-20, tracking fields, POWER TRACK template. | DONE (v1 draft) |
| FAS-006 | Fase 1 master-canon.md SRC | all 68 file input terinventarisasi. | DONE |
| FAS-007 | Fase 2 Lock drafts | all konflik/OPN which dibahas (CFX-001..011, OPN-010..013/017/018/019/020) terkunci. | DONE (owner approved 2026-12-27) |
| FAS-008 | Fase 3 Migrasi to bible/world-lock | not yet dilakukan (menunggu lock konflik). | PENDING |
| FAS-009 | Fase 4 Retrofit chapter | not yet dilakukan. | PENDING |
| FAS-010 | Fase 5 QA/Release | not yet dilakukan. | PENDING |

## 7.2 decision owner (resolved 2026-12-27)
| ID | decision | result |
|---|---|---|
| DEC-001 | CFX-001 pistol kanan Lysette | **Tesk** (final) |
| DEC-002 | CFX-002 Vault rule | **A — hard Zerphinia-only** (all isi Vault Card/Heaven Vault) |
| DEC-003 | CFX-003 power model | **Aevum v5 accepted** |
| DEC-004 | CFX-004 / OPN-002 | **OVERRIDDEN**: name Aevaseed/Unbind/Overbloom bebas, asal unik & non-generic; posisi kata not must |
| DEC-005 | CFX-005 Hollowbrand | **Ya** (name sistem power Hushborn) |
| DEC-006 | CFX-006 Noctyrr Gate remnants | **Ya**, bersihkan when Fase 3 |
| DEC-007 | CFX-007 spirit body material | **Ya**, Zerphinia mana-metal / Zerphinia-cored |
| DEC-008 | CFX-008 naming quality | **all name unik and not generik** |
| DEC-009 | CFX-009 dragon armor window | **Arc 17+** (manifest/use). Will-bearer mapping still needs konfirmasi detail. |
| DEC-010 | New rule | **Evolusi power each 4 arc very for all character utama** |

## 7.3 Konflik / decision (resolved)
| ID | Item | Status |
|---|---|---|
| CFX-009M | Mapping Sovereign->will-bearer host | RESOLVED (SOV-001..010) |
| CFX-010 | Kaurveth ending vs redemption | RESOLVED (OPN-017 B: host/will to Felix after defeat) |
| CFX-011 | Eden Unbind/Overbloom old not memuat name Aevaseed | RESOLVED (OPN-019 locked) |
| CFX-012 | Hallowcrest location (A01) | RESOLVED (owner 2026-12-30) |
| CFX-013 | Vastlund Confederation naming (A02) | RESOLVED-DIRECTION (owner 2026-12-30) |
| OPN-010 | Finalisasi Overbloom/Unbind names (+ meaning) | LOCKED (owner 2026-12-27) |
| OPN-011 | Finalisasi gear evolution names | LOCKED (owner 2026-12-27) |
| OPN-012 | Finalisasi mekanik Hollowbrand | LOCKED (owner 2026-12-27) |
| OPN-013 | Finalisasi name dragon armor per will-bearer | LOCKED (owner 2026-12-27) |
| OPN-019 | Rename Unbind/Overbloom Eden sesuai rule PWR-012 | LOCKED (owner 2026-12-27) |
| OPN-020 | Relic names + distribusi arc (RLC-001..010) | LOCKED (owner 2026-12-27) |

## 7.4 note penting
| ID | note | Status |
|---|---|---|
| NTE-001 | master-canon.md this already tabel+ID for all item (PROJ-008). | DONE |
| NTE-002 | all 68 file input already diinventarisasi (SRC-001..SRC-068). | DONE |
| NTE-003 | not yet available migrasi to bible/world-lock/chapters so that not retcon without lock. | SAFE |
| NTE-004 | CFX-002 (Vault Zerphinia-only A) already diputuskan; migrasi canon aktif still must in Fase 3 before retrofit chapter. | RESOLVED (decision locked, migration pending) |
| NTE-005 | Cek active-canon-locks when Fase 3: selaraskan Vault Card universal + Zerphinia-only + istilah Noctyrr Gate. | TODO (Fase 3) |
| NTE-006 | Fase 4.0 Cluster 1 (A01/A02) dipatch to master-canon 2026-12-30: GEO-011/019/CFX-012/013/CHG-015. Migration world-lock/timeline/chapter refs still pending. | TODO (migration) |
| NTE-007 | Fase 4.0 Cluster 2 (B01/B05/C01/D01) dipatch 2026-12-30: FAC-012 expanded to 24 polities (13 Crown Well seats + Tawanqar observer + 10 non-Crown); FAC-001 clarified secret non-public; TRM-019 clarified service-record/no duel ranking; Vault hard Zerphinia-only reaffirmed (no change). | TODO (migration) |
| NTE-008 | Fase 4.0 section 8.8 added (F4D/F4W/F4P + 8.8.4-8.8.6). Additive record; not menggantikan timeline/arc old. F4P-001/002/007 still pending (story paused/breaking/migration). | TODO (remap/migration) |
| NTE-009 | Fase 4.2 World Canon Compendium dibuat: `process/records/fase-4-2-world-canon-compendium.md` (Hushborn doctrine, Vigil/Pillars/Void Knight, Titan/Beast King bible, fronts, academy/spirit beast, power matrix, reveal/secret guard). | DRAFT reference |
| NTE-010 | Policy (owner 2026-12-30): master-canon.md is SATU-SATUNYA sumber canon/worldbuilding. File worldbuilding other (draft/compendium/matrix/arc-plan/bible legacy/world-lock) is DERIVED/ARCHIVE/EVIDENCE and must not be used as source. all file worldbuilding must be inventoriedasi in WBI table. | LOCKED (policy) |
| NTE-011 | Master-canon table normalization (2026-12-30): 8.8.7 headings renumbered to 8.8.7.x to avoid collision; TRM-019 split to WRD slot table (one row per slot); RUL-005 split into RUL-013..016 atomic rules; F4P block updated to decision/execution status. One-row-one-fact principle applied where mixed. | LOCKED (policy) |

*End of master-canon.md v1.0 draft (Fase 1 complete).*

## 5.4 Arc Baseline (absorbed from outline files; FINAL REPLAN = Fase 4.0)
> SUPERSEDED (A1 remap locked): baseline old this kept as archive reference. Struktur production aktif = Arc 0-20 / 001-1050 (F4D-013/PRJ-006/RUL-017..019). Jangan use window/chapter range old for chapter new.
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
| MOD-G-003 | Genre: fantasy | Proxy terms: where, Veil, Ember, Hush, Husk, Vault, Gate, Dragon... | modules/genres/genres.json | ABSORBED-BASELINE |
| MOD-G-004 | Genre: horror | Proxy terms: gray\ dust, grafted, graft, stitch, seam, drowned, breathing, whisper... | modules/genres/genres.json | ABSORBED-BASELINE |
| MOD-G-005 | Genre: shounen | Proxy terms: training, drill, practise, practice, exhibition, rival, tournament, rank... | modules/genres/genres.json | ABSORBED-BASELINE |
| MOD-G-006 | Genre: comedy | Proxy terms: comedy:, laugh, joke, grin, snort, teas, wordplay\b, giggle | modules/genres/genres.json | ABSORBED-BASELINE |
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
| GLO-011 | Glossary term | North Lantern  /  arc 0-1  /  Norhaven district/location name (shop/route/patrol desk) in Norhaven city (Hallowcrest host city) | input/bible/glossary.md | ABSORBED-INDEX |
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

## 8.8 Fase 4.0 World Additions (owner decisions 2026-12-30, LOCKED by A-all unless noted)
> Source: `process/records/fase-4-0-world-systems-draft.md` (WORLD v1 BASELINE FROZEN) + `process/records/fase-4-0-canon-impact-matrix.md`. Story PAUSED. No chapter retrofit yet.

### 8.8.1 Decisions / Resolutions (2026-12-30)
| ID | Decision | Status |
|---|---|---|
| F4D-001 | Hollowcrest in Norhaven (city akademi Verandel), not in above Solmarch. Solmarch still capital. | LOCKED (A01, CFX-012) |
| F4D-002 | Vastlund nation name: Vastlund Confederation (hindari Norhaven Confederation). | LOCKED (owner 2026-12-30, A2/A5) |
| F4D-003 | 24 polities total: 13 Crown Well seat states + Tawanqar observer + 10 non-Crown sovereign states (without Crown Well seat, can war council/coalition). | LOCKED (owner 2026-12-30, A4) |
| F4D-004 | Warden Index = public service record, not power ranking; no duel ranking. | LOCKED clarification (C01) |
| F4D-005 | Vault hard Zerphinia-only reaffirmed. | LOCKED reaffirmation (D01) |
| F4D-006 | Thirteenth Vigil still secret faction (Eden + 12 Pillars), not order publik kerajaan. | LOCKED canon-safe (B05/2A) |
| F4D-007 | Void Knight definition (2A): Nihl = Prime Void Knight (Pillar I, CHR-056). Void Knight also sebutan agen/knight void in below komando Eden for tracking/mengatasi/search info Veil in seluruh kerajaan. | LOCKED (owner 2026-12-30, 2A) |
| F4D-008 | Eden always use [Umra] when misi any Thirteenth Vigil mission; day-to-day uses mass-produced plate armor madean Wystan Wren (tampilan generik, fungsi secret). [Umra] publik bebas after identitas Black Reaper terungkap. | LOCKED (owner 2026-12-30, 5A/6) |
| F4D-009 | where Beast = faksi/pihak dunia ketiga (wild nature/mana ecosystem), not human/Hushborn. Wilayah 50/30/20 (human/Hushborn/Mana Beast). | LOCKED (owner 2026-12-30, A4/A7 context) |
| F4D-010 | 8 Titan Hushborn anchor = H7-titan anchor-class unik in below Ulmereth (not Sovereign). name LOCKED: Ferrugor, Thalassar, Rootwither, Skaraxis, Glassvoid, Hrimscar, Venmire, Cindraloth. | LOCKED (owner 2026-12-30, A6) |
| F4D-011 | 8 Beast Kings: Gorvakka, Leviamere, Sylvaroth, Azhurak, Dunemaw, Frostmaw, Mirequeen, Cinderlion. | LOCKED (owner 2026-12-30, A7) |
| F4D-012 | Everbless = label puncak Aeva/berkah Aiwa (not power new) which memungkinkan manifest mechanical dragon armor (Arc 17+, 300s, pact+recovered relic; selaras PWR-015/018/019/DRA). | LOCKED (owner 2026-12-30, A1/A6 context) |
| F4D-013 | Cadence (LOCKED decision): Arc 0-3 Aevaseed, 4-6 Unbind Awakened, 7-10 Unbind Mastered, 11-13 Overbloom Awakened, 14-16 Overbloom Mastered, 17-20 Everbless Awakened. Applies to Eden and main characters; Eden can Unbind earlier as secret trump card (no public leak). Supersedes old PWR-014 cadence. Execution/remap pending F4P-002. | LOCKED (owner 2026-12-30, A1) |
| F4D-014 | Eden absen Year 1-4 because misi Veil. Timeline remap pending (F4P-001), decision locked. | LOCKED (owner 2026-12-30, A1) |
| F4D-015 | Thar-Morin = human under-mountain hold (arsitektur dwarf-fantasy), not spesies dwarf. | LOCKED (owner 2026-12-30, A4 context) |

### 8.8.2 World Systems (additive, DRAFT-DECIDED)
| ID | Sistem | Ringkasan | Status |
|---|---|---|---|
| F4W-001 | where/leyline/Crown Well | where flows through leylines; Crown Well = major leyline node/seat (13 Crown Well states). Titan corruption disrupts leylines. | LOCKED (owner 2026-12-30, A4/A6) |
| F4W-002 | Titan Domain | H7-titan anchor corrupts leyline node; domain spreads ash blight/Pale effects; purification: defeat titan -> sever anchor -> stabilize -> cleanse blight -> ecosystem recovery (4-5 long). | LOCKED (owner 2026-12-30, A6) |
| F4W-003 | where Beast ecology | Wildlands 20%; neutral-territorial; hostile when nature damaged. 8 Beast Kings anchor ecosystems. | LOCKED (owner 2026-12-30, A7) |
| F4W-004 | Beast contract/bred | Year 5 academy introduction/cadet contract; consent/resonance; no forced contract; no King contract; bred species limited legal. | LOCKED (owner 2026-12-30, A11; timing follows F4P-001 remap) |
| F4W-005 | Ash blight on beasts | Light agitated/migrate; medium habitat sick; heavy dead/corrupted; King-hit ecosystem collapse. Corrupted beast != natural where beast. | LOCKED (owner 2026-12-30, A7) |
| F4W-006 | 10 Guardian Deities + Aiwa source | Melsche, Sepiroth, Myrrhen, Kaelthos, Vehra, Ashkar, Niveth, Thalos, Aurelune, Kaurveth. Aiwa source, not anggota 10. | LOCKED (owner 2026-12-30; selaras SOV) |
| F4W-007 | Front world layer | F-01..F-08 major fronts + FM minor zones; F-01 public bodies separated from secret Thirteenth Vigil shadow layer. Solmarch: no big open assault, infiltration only (SOL-001..004). | LOCKED (owner 2026-12-30, A14) |
| F4W-008 | Non-Crown polities | Nareth, Caldris, Hrothgard, Varkhaz, Saffryn, Meruva, Lunevale, Ashkara Coast, Korynth, Thar-Morin. | LOCKED (owner 2026-12-30, A4) |


### 8.8.4 24 Polities (LOCKED, owner 2026-12-30, A4/A5/A9)
> Seat rule: 13 Crown Well states + Tawanqar observer = Assembly seats (FAC-012). 10 non-Crown = outside seat, may join war council/coalition. Detail profil still can diperdalam, but identity/name/role lock.

| ID | Polity | Status politik | Lokasi | Ibu city/pusat | Pemimpin | Peran/front | Status |
|---|---|---|---|---|---|---|---|
| POLY-001 | Verandel | Crown Well | Halveren | Solmarch (capital, LOCKED); Norhaven (Hallowcrest host city) | King Theodric IV, Duke Aldous Argentine (#3) | F-01 publik + shadow F-01; F-02 | LOCKED |
| POLY-002 | Volkhovar | Crown Well | Kesharra utara | Kremhold | Empress Dragomira (#1), Marshal Veyr Krov (#8) | F-07 | LOCKED |
| POLY-003 | Qianlu | Crown Well | Kesharra barat | Jadecourt | Han Shuzhen | F-08 support command | LOCKED |
| POLY-004 | Vastlund Confederation | Crown Well | Vastlund | Gearhaven | Grady Owen Corrow | F-08 logistics | LOCKED (A5 name) |
| POLY-005 | Saravant | Crown Well | Kesharra selatan | Sunspire | Ishani (anchor) | F-05 | LOCKED |
| POLY-006 | Ezharan | Crown Well | Sandneck | Khorsabad | Shah Kaveh | Gate suplai F-05/F-08 | LOCKED |
| POLY-007 | Akizane | Crown Well | Isles barat | Stormwake | Hiraga Ren (anchor) | F-06 | LOCKED |
| POLY-008 | Orduhan | Crown Well | Steppe Kesharra | Great Gathering (mobile) | Khagan | Mobile support | LOCKED |
| POLY-009 | Brennoch | Crown Well | Isles timur Halveren | Highmoor Moot | Moot leadership | F-04 co-lead | LOCKED |
| POLY-010 | Jayavara | Crown Well | Kepulauan selatan | Nusa Ratu | Ratu bergilir / Admiral Kirana | Naval support F-04/F-06 | LOCKED |
| POLY-011 | Skarnheim | Crown Well | Halveren utara | Frosthall | Sigrun Vold (anchor) | F-03 | LOCKED |
| POLY-012 | Aurelis See | Crown Well | Halveren selatan | Aurelis | Luminarch Severus | Sanctuary support | LOCKED |
| POLY-013 | Mansakar | Crown Well | Okarune highlands | Highrock | Mansa + griot council | Defense near Pale | LOCKED |
| POLY-014 | Tawanqar | Observer (no Crown Well) | Selvara | Sun Terrace | Sapa elder | Observer/support | LOCKED |
| POLY-015 | Nareth | Non-Crown | Okarune selatan | Black-Silt Citadel | High Chieftain Rukhan | Pale border | LOCKED |
| POLY-016 | Caldris | Non-Crown | Laut selatan Halveren | Port Helion | Sea-Queen Thalassa Mere | Naval support F-04 | LOCKED |
| POLY-017 | Hrothgard | Non-Crown | Halveren utara liar | Stone-Moot | Jarl Eirik Stone-Moot | F-03 support | LOCKED |
| POLY-018 | Varkhaz | Non-Crown | Pegunungan perbatasan Vastlund-Kesharra | Ironvale | Iron Syndic Durgan | Supply/mercenary | LOCKED |
| POLY-019 | Saffryn | Non-Crown | Sandneck barat | Saffron Gate | Princess Samah | F-05 support | LOCKED |
| POLY-020 | Meruva | Non-Crown | Kesharra selatan sungai | River Crown | River King Aru | Logistics/supply | LOCKED |
| POLY-021 | Lunevale | Non-Crown | Halveren barat | Lunevale City | Council Speaker Mirel | Sanctuary/supply | LOCKED |
| POLY-022 | Ashkara Coast | Non-Crown | Pesisir Okarune | Mombar Port | Pact Warden Zuberi | F-08 support | LOCKED |
| POLY-023 | Korynth | Non-Crown | Pulau between Akizane-Jayavara | Starfall Isle | Duchess Lani | F-06 naval support | LOCKED |
| POLY-024 | Thar-Morin | Non-Crown | Crownspine below tanah | Deepdelve | Stone Thane Borin | F-03/Mana Beast border | LOCKED |

### 8.8.5 8 Titan Hushborn Anchors (LOCKED, owner 2026-12-30, A6)
> Class: H7-titan anchor-class unik, in below Ulmereth (H7 Sovereign). not Sovereign, not Hierarch biasa. Selaras HBC-008/HB-006.

| ID | Titan | Domain | Front/dekat | Lawan Beast King | Fungsi | Status |
|---|---|---|---|---|---|---|
| TIT-001 | Ferrugor | Crownspine utara / jalur besi Halveren | F-03 | Gorvakka | Korosi besi, longsor ash, anchor leyline gunung | LOCKED |
| TIT-002 | Thalassar | Gray Gulf / palung laut | F-04 | Leviamere | Pusaran rotten, tekanan laut, anchor palung | LOCKED |
| TIT-003 | Rootwither | Hutan purba wildlands Halveren | F-04 | Sylvaroth | Akar rotten, spora, anchor jantung hutan | LOCKED |
| TIT-004 | Skaraxis | Sabuk badai Akizane-Jayavara | F-06 | Azhurak | Petir black, sonic, anchor pylon badai | LOCKED |
| TIT-005 | Glassvoid | Gurun Saravant-Ezharan | F-05 | Dunemaw | Pasir glass, sinkhole, anchor silika gurun | LOCKED |
| TIT-006 | Hrimscar | Jalur ice utara liar | F-03 | Frostmaw | ice rotten, blizzard, anchor gletser | LOCKED |
| TIT-007 | Venmire | Rawa Okarune tepi Pale | F-03/F-08 | Mirequeen | Racun, rawa naik, anchor rawa | LOCKED |
| TIT-008 | Cindraloth | Selvara selatan dekat Wound | F-08 | Cinderlion | Lava ash, letusan, anchor kaldera dekat Wound | LOCKED |

### 8.8.6 8 Beast Kings (LOCKED, owner 2026-12-30, A7)
> where Beast puncak ekosistem (not Hushborn). Hostile when alam dirusak; can netral/menolak campur; cannot dikontrak.

| ID | King | Habitat | Front/dekat | Lawan Titan | Peran ekologi | Status |
|---|---|---|---|---|---|---|
| BSTK-001 | Gorvakka | Crownspine utara, Halveren | F-03 | Ferrugor | King of Iron Mountains; stabilkan veins ore | LOCKED |
| BSTK-002 | Leviamere | Gray Gulf | F-04 | Thalassar | King of Abyssal Sea; puncak rantai abyss | LOCKED |
| BSTK-003 | Sylvaroth | Hutan purba wildlands Halveren | F-04 | Rootwither | King of Primeval Forest; regenerasi hutan | LOCKED |
| BSTK-004 | Azhurak | Sabuk badai Akizane-Jayavara | F-06 | Skaraxis | King of Storm Skies; keseimbangan arus badai | LOCKED |
| BSTK-005 | Dunemaw | Gurun where Saravant-Ezharan | F-05 | Glassvoid | King of Sunless Desert; jalur migrasi gurun | LOCKED |
| BSTK-006 | Frostmaw | Jalur ice utara liar | F-03 | Hrimscar | King of Polar Howl; predator puncak ice | LOCKED |
| BSTK-007 | Mirequeen | Rawa Okarune tepi Pale | F-03/F-08 | Venmire | King of Venom Marsh; batas rawa life | LOCKED |
| BSTK-008 | Cinderlion | Selvara selatan dekat Wound | F-08 | Cindraloth | King of Volcanic Reign; penjaga cincin vulkanik | LOCKED |

### 8.8.7 Worldbuilding Compendium Absorbed (LOCKED inventory, content LOCKED/DRAFT per ID)
> Source absorbed: `process/records/fase-4-2-world-canon-compendium.md` (Fase 4.2). This section makes master-canon the only source; compendium becomes derived snapshot.

### 8.8.7.1 Hushborn Ideology & Doctrine (World Canon)

#### 8.8.7.1A Prinsip Umum
| ID | Prinsip | Detail |
|---|---|---|
| HDO-001 | Aiwa is pusat konflik | all motivasi Hushborn terkait Aiwa: menolak, merebut, membongkar, mengganti, or menghukum tatanan Aiwa. |
| HDO-002 | Anti-hearth philosophy | Hushborn memandang "name, home, ikatan, memori" as weak chains created by Aiwa that make humans defend. |
| HDO-003 | not administrasi | Hushborn not beroperasi lewat tema arsip/ledger/dokumen birokrasi. surgical they ritual, invasi, infiltrasi, korupsi, teror, war. |
| HDO-004 | Eden not diketahui | Hushborn does not know Eden exists. they only merasakan anomali Void/door/kematian sel which tak wajar. |
| HDO-005 | Hierarki not kesetaraan | Hushborn kuat memandang rendah human and also memakan sesamanya if needs. |
| HDO-006 | Tujuan end | open/meluaskan Wound-Pale until tatanan Aiwa collapses or terbalik. |

#### 8.8.7.1B Doktrin Ideologis per Tipe
| ID | Tipe | Doktrin terkait Aiwa | Metode | Batas |
|---|---|---|---|---|
| HDT-001 | Ulmereth (H7 Sovereign) | Aiwa is penjara kosmik; human is wound which dipelihara. | dominion, overwrite, gate/wound | Arc final only |
| HDT-002 | Titan Anchor (H7-titan) | Tanah Aiwa must changed so tanah Pale. | berakar in leyline, korupsi domain | anchor-bound |
| HDT-003 | Hierarch/High Hushborn | each berkah Aiwa has titik balik; keindahan must dipatahkan. | komando front, ritual, strategi war | butuh front/anchor/prep |
| HDT-004 | Veil | name pemberian Aiwa is topeng; identitas can dicuri. | infiltrasi, pembunuhan, penggantian face | tak can ucap true middle name; gagal Vault/ash-frost |
| HDT-005 | Choir/Marshal/Stalker/Husk | Aiwa give bentuk; Pale take bentuk. | teror, massa, pengejaran, konsumsi | makin rendah makin liar |

#### 8.8.7.1C High Antagonist Doctrine (plan berlapis)
| ID | name | Motif terkait Aiwa | layers 1 | layers 2 | layers 3 | Worst-case | Counter Eden/sekutu |
|---|---|---|---|---|---|---|---|
| HDA-001 | Ulmereth | Aiwa menolak truth Void/Hush; must dibongkar | tekan Wound | use Titan anchors | overwrite dunia when lelah | Aiwa-tatanan collapses | Everbless + koalisi + sekutu alami |
| HDA-002 | Vennaq | garis Aster/Argentine is evidence Aiwa still protect human; ciri khas: Hushborn bertanduk one (one-horn) | bunuh Liora | target Aldous/Wystan/Eden | patahkan moral Verandel | warisan Argentine hancur | duel Arc 12; Eden memburu jejaknya sejak umur 12 |
| HDA-003 | Malgros | hope publik is ilusi Aiwa | propaganda teror | adu human vs "shadow" | pembantaian when chaos | Verandel split | reveal terkontrol Arc 11 |
| HDA-004 | Khaedren | perbatasan human is garis palsu | serang suplai | isolasi Argenthold | runtuhkan barat | front barat kolaps | Aldous/Eden/F-02 |
| HDA-005 | Veythra | musim cold membuktikan Aiwa not hangat | siege | hunger | paksakan kanibalisme moral | utara collapses | Sigrun/koalisi/Irina |
| HDA-006 | Rakuzen | laut badai milik Pale, not berkah | storm belt | broken armada | isolasi pulau | koalisi laut hancur | Akizane/Jayavara/Eden |
| HDA-007 | Nhalvre | oasis is promise Aiwa that can diracun | racun oasis | adu manusia-beast | war gurun | Saravant/Ezharan collapses | Ishani/Saravant/Eden |
| HDA-008 | Dravik | besi and industri human can diputar melawan alam | sabotase tambang | adu human vs beast | Titan domain new | Crownspine korup | Sigrun/Irina/Eden |
| HDA-009 | Ossuary | laut is kuburan, not road kehidupan | blokade bangkai | infeksi pelabuhan | supply chain death | coast collapses | Brennoch/Jayavara |
| HDA-010 | Veil cells | name is lie lembut Aiwa | curi face | ganti pejabat | kudeta/infiltrasi | Solmarch split from in | Vigil/Void Knight/Varrick |

#### 8.8.7.1D Tanda Hushborn (world signal)
| ID | Sinyal | Arti |
|---|---|---|
| HSG-001 | ash blight / ash cold | korupsi Pale aktif |
| HSG-002 | smell ozon-besi cold | surgical Void/Black Reaper or Veil residue (must dibedakan konteks) |
| HSG-003 | animal liar restless | leyline/domain terganggu |
| HSG-004 | person lupa name/ritual gagal | Veil/hollow influence |
| HSG-005 | logam/air/akar berubah | Titan anchor aktif |

#### 8.8.7.1E Pale Mark - Ciri physical Khas Hushborn Tingkat above (LOCKED)
> Rule: each Hushborn tingkat above (Sovereign/Hierarch/Titan-anchor) memiliki one **Pale Mark** (ciri physical anomali khas) that does not dimiliki human/mana beast. Mark this so petunjuk identifikasi bagi pemburu berpengalaman (Eden/Vigil), but not make/create Hushborn saling kenal lewat arsip.

| ID | name | class | Pale Mark (ciri physical khas) | note |
|---|---|---|---|---|
| HPM-001 | Ulmereth | H7 Sovereign | Empat eyes cekung vertikal in face (four hollow eyes) | eyes 3/4 open during overwrite |
| HPM-002 | Vennaq | High/Hierarch | one horn black in sisi kiri kepala (one-horn) | signature which diburu Eden sejak PR 110 |
| HPM-003 | Malgros | High/Hierarch | mouth ganda in rahang (split-jaw) | voice can exit from dua rahang |
| HPM-004 | Khaedren | High/Hierarch | Enam jari bercakar at hands/arms kanan (six-claw hand) | marks cakar khas in medan |
| HPM-005 | Veythra | High/Hierarch | Dua face saling memunggungi in one kepala (twin-face) | one face bisu, one bicara |
| HPM-006 | Rakuzen | High/Hierarch | Insang-vent petir in neck (storm-gill vents) | memancar ozon when angry |
| HPM-007 | Nhalvre | High/Hierarch | bone rusuk outside tembus kulit (outer-rib cage) | rusuk shimmers when racun aktif |
| HPM-008 | Dravik | High/Hierarch | Sepasang lengan tambahan small in back (four-armed) | lengan tambahan for ritual/senjata |
| HPM-009 | Ossuary | High/Hierarch | face without rahang below, only topeng bone (jawless bone-mask) | voice from rongga chest |
| HPM-010 | Ferrugor | H7-titan anchor | back paku besi tumbuh asimetris (iron-spike spine) | mark korosi |
| HPM-011 | Thalassar | H7-titan anchor | Tiga eyes side like ikan abyss (three side-eyes) | mark palung |
| HPM-012 | Rootwither | H7-titan anchor | horn akar bercabang (antler-root) | mark hutan rotten |
| HPM-013 | Skaraxis | H7-titan anchor | wings petir torn one sisi (one-torn storm wing) | mark badai |
| HPM-014 | Glassvoid | H7-titan anchor | Ekor crystals split (shattered-glass tail) | mark gurun glass |
| HPM-015 | Hrimscar | H7-titan anchor | horn ice cracked one (one-cracked ice horn) | mark beku |
| HPM-016 | Venmire | H7-titan anchor | eyes beracun ganda in bahu (shoulder-eyes) | mark rawa |
| HPM-017 | Cindraloth | H7-titan anchor | crown kawah glowing in kepala (caldera crown) | mark vulkanik/Wound |


---

### 8.8.7.2 Thirteenth Vigil / 12 Pillars / Void Knight (Canon Org)

#### 8.8.7.2A Struktur Komando
| ID | Unit | Status | Komando | Fungsi | rule |
|---|---|---|---|---|---|
| TV-001 | Thirteenth Vigil | secret faction | Eden (leader) | war secret anti-Veil/Hushborn | no-witness, deniable, not badan publik |
| TV-002 | 12 Pillars | secret elite | Eden | surgical tempur/komando khusus | only loyal to Eden/Thirteenth Vigil; identitas publik disembunyikan |
| TV-003 | Void Knight (Prime) | secret title | Eden | komandan shadow lapangan, mirror Eden | Nihl (Pillar I) |
| TV-004 | Void Knight (agen) | secret network | Eden/Nihl | tracking, interogasi trail, selamatkan target, bunuh sel Veil level rendah | no middle-name trust test, no public emblem, sel dorman |
| TV-005 | Void channel Ysolde | secret diplomacy | Eden | koordinasi outside kerajaan | deniable, [Umra] only no-witness |

#### 8.8.7.2B 12 Pillars Roster (canon anchor + fungsi surgical)
| ID | Pillar | name | Peran | Aevaseed/Gear anchor | surgical khas | Risiko pribadi |
|---|---|---|---|---|---|---|
| PLR-001 | I | Nihl | Prime Void Knight | Nihil(draft)/[Nihra] | duel anti-elite, mirror command | shadow Eden |
| PLR-002 | II | Oriane | Herald/Commander | Herald(draft) | koordinasi multi-cell | beban komando |
| PLR-003 | III | Ombrevar | General/Breaker | Deep(draft) | front big secret | too keras |
| PLR-004 | IV | Kaedros | Knight/Breaker | Break(draft) | breach/hammer | wound frontal |
| PLR-005 | V | Lysandre | Mender/Chill-healer | Mend(draft) | evakuasi medis secret | kelelahan |
| PLR-006 | VI | Sefa | Doorwright/Pathfinder | Gatepath(draft) | peta pintu/jalur | tersesat void |
| PLR-007 | VII | Hald | Ranger/Archer | Longshot(draft) | overwatch | isolasi |
| PLR-008 | VIII | Mirelle | Silent Blade | Hush(draft) | assassin anti-Veil | blur moral |
| PLR-009 | IX | Gorrath | Bulwark | Gorr(draft) | shield extraction | hancur demi tim |
| PLR-010 | X | Vesk | Scout/Infiltrator | Ember(draft) | enter sel Veil | ketahuan |
| PLR-011 | XI | Oreth | Gatewarden | Bar(draft) | seal/lock route | terperangkap |
| PLR-012 | XII | Idrun | Bell-keeper/Last Ending | Bell(draft) | konfirmasi kematian Veil, end surgical | beban end |

#### 8.8.7.2C rule surgical Vigil
| ID | rule | Detail |
|---|---|---|
| TVR-001 | No-witness | misi Vigil must not meninggalkan saksi that can menghubungkan Eden. |
| TVR-002 | Umra rule | Eden always use [Umra] when misi any Thirteenth Vigil mission. |
| TVR-003 | Public mask | Sehari-day Eden use armor plate massal Wystan Wren (generik, fungsi secret). |
| TVR-004 | Civilian priority | Selamatkan warga/target before, buru Hushborn kedua, kecuali worst-case. |
| TVR-005 | Evidence minimal | evidence cukup for tindakan, not arsip birokrasi. |
| TVR-006 | Deniable diplomacy | outside kerajaan lewat Ysolde/cutout, not pengakuan publik. |
| TVR-007 | Escalation | Void Knight handle low/mid Veil; Pillar handle high; Eden turun when anomali/high-risk. |
| TVR-008 | Naming taboo | jangan sebut "Thirteenth Vigil" in jalur publik; use sandi surgical. |

#### 8.8.7.2D Jenis surgical Void Knight
| ID | Jenis | Trigger | Tim | Output |
|---|---|---|---|---|
| VOP-001 | Trace | rumor hilang/ash blight | 2-3 Void Knight | lokasi sel |
| VOP-002 | Snatch-save | warga diculik Veil | Void Knight + Pillar | target selamat |
| VOP-003 | Quiet kill | Veil terkonfirmasi | Nihl/Mirelle/Vesk | sel putus |
| VOP-004 | Gate seal | ritual Noctyrr/Pale | Oreth/Sefa/Eden | route tertutup |
| VOP-005 | Counter-infiltration | pejabat dicurigai | Varrick (deniable) + Vigil | pergantian face gagal |
| VOP-006 | Black Reaper rumor | needs fear effect | Eden solo | enemy mundur |

---
### 8.8.7.3 Reveal / Secret Guard Ledger (Canon Guard)

#### 8.8.7.3A Matriks Pengetahuan
| ID | secret | Eden | Pillars/Void Knight | Squad 9 | Lysette | Raja/Aldous | Publik | Hushborn |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| RV-001 | Eden = Eden Aster Argentine | know | know | know after Arc 4 | know Arc 4 | know | know Arc 4 | Not relevan/does not know makna |
| RV-002 | Eden = Black Reaper | know | know | know Arc 11 | know Arc 11 | know terbatas | know Arc 11 | does not know (anomali only) |
| RV-003 | Thirteenth Vigil exists | know | know | Not penuh | Not penuh | Terbatas | Not | does not know struktur |
| RV-004 | Void Knight jaringan | know | know | Not | Not | Not | Not | does not know |
| RV-005 | Eden use [Umra] in misi Vigil | know | know | Not | Not | Not | Not | Not |
| RV-006 | Exa=Relic Melsche, Inead=Relic Sepiroth | Not sadar start -> sadar Arc 17 | Sebagian know trail | Not | Not | Not | Not | Not |
| RV-007 | Everbless | Not start | know when terjadi | know when terjadi | know when terjadi | know when terjadi | bertahap Arc 17+ | rasakan ancaman |
| RV-008 | Hushborn does not know Eden | meta benar | meta benar | not sadar | not sadar | not sadar | not sadar | benar |

#### 8.8.7.3B Guard Rules
| ID | Rule |
|---|---|
| RG-001 | Jangan bocorkan RV-002 before Arc 11. |
| RG-002 | Jangan bocorkan RV-001 before Arc 4. |
| RG-003 | Jangan tampilkan gear secret Eden in front saksi publik before reveal rule mengizinkan. |
| RG-004 | Hushborn boleh merasakan anomali, but must not menyebut/mengetahui identitas Eden. |
| RG-005 | Umra publik only after Black Reaper reveal. |
| RG-006 | Relic truth Exa/Inead still "Eden unaware until awakening". |


---
### 8.8.7.4 Titan & Beast King Bible (World)

#### 8.8.7.4A Titan Anchor Bible
| ID | Titan | Class | Domain/leyline node | Tanda | Kemampuan | Fase | Cara putus anchor | Efek after lose |
|---|---|---|---|---|---|---|---|---|
| TTB-001 | Ferrugor | H7-titan anchor | Crownspine north iron vein | dust besi, karat hujan | korosi, magnetik, longsor | pelat->magma->core | hancurkan core in veins besi + stabilkan where | tambang collapses, ore rapuh |
| TTB-002 | Thalassar | H7-titan anchor | Gray Gulf trench | pusaran sunyi, kapal karam | maw, pressure, drowned legion | dive->storm->pressure maw | putus node palung with beacon leyline | laut berbahaya old |
| TTB-003 | Rootwither | H7-titan anchor | Halveren primeval forest heart | akar black, mist spora | akar rotten, kanopi racun | root->canopy->heart rot | purifikasi heartwood node | hutan butuh dekade |
| TTB-004 | Skaraxis | H7-titan anchor | Akizane-Jayavara storm pylon | petir black, ozon | rail lightning, sonic | glide->dive->storm eye | hancurkan pylon petir | badai liar berminggu-minggu |
| TTB-005 | Glassvoid | H7-titan anchor | Saravant-Ezharan silica basin | glass pasir, sinkhole | devour sand, glass storm | dune->glass->maw | pecahkan node silika | oasis collapses/berubah |
| TTB-006 | Hrimscar | H7-titan anchor | northern ice vein | ice black, lolongan mist | frost rot, blizzard | frost->blizzard->glacier core | retakkan inti gletser | banjir beku |
| TTB-007 | Venmire | H7-titan anchor | Okarune mire near Pale | smell manis rotten, air hijau | venom flood, spora | mire->bloom->sink core | kuras/segel node rawa | wabah remnants |
| TTB-008 | Cindraloth | H7-titan anchor | Selvara caldera near Wound | ash heat, gemuruh | lava ash, eruption | caldera->eruption->wound gate | putus anchor kaldera | gerbang Wound terbuka, tanah hangus |

#### 8.8.7.4B Beast King Bible
| ID | King | Habitat | Peran ekologi | Tanda | Pemicu amarah | Fase | can diajak work same? | note |
|---|---|---|---|---|---|---|---|---|
| BBK-001 | Gorvakka | Crownspine north | stabilkan veins besi | gempa small, dust ore | tambang/ledakan | roll->magma->quake | paralel, not tunduk | benci Ferrugor |
| BBK-002 | Leviamere | Gray Gulf deep | puncak rantai laut | pusaran senyap | armada/sonar/pencemaran | dive->vortex->pressure | paralel | not dewa laut |
| BBK-003 | Sylvaroth | Halveren primeval forest | regenerasi hutan | daun sunyi, akar moves | api/penebangan | root->canopy->bloom | paralel | lindungi hutan |
| BBK-004 | Azhurak | storm belt | keseimbangan badai | ozon, petir dry | senjata langit | glide->dive->storm eye | paralel | bahaya langit |
| BBK-005 | Dunemaw | sunless desert | jalur migrasi pasir | dune shimmers | konvoi big | sinkhole->glass->devour | paralel | hormati oasis |
| BBK-006 | Frostmaw | polar ice route | predator puncak ice | lolongan | api/war sarang | howl->charge->blizzard | paralel | hindari pemukiman small |
| BBK-007 | Mirequeen | venom marsh | batas rawa life | katak still, mist hijau | drainase/racun | spore->flood->crown | very sulit | wilayah mematikan |
| BBK-008 | Cinderlion | volcanic ring near Wound | penjaga kaldera | ash heat | ritual Pale/pengeboran | ember->eruption->roar | paralel when krisis | terdekat Wound |

#### 8.8.7.4C rule Interaksi Titan/Beast/Manusia
| ID | rule |
|---|---|
| TBI-001 | Titan = sumber korupsi leyline; Beast King = puncak ekosistem alami. |
| TBI-002 | Mengalahkan Titan butuh memutus anchor, not only melukai body. |
| TBI-003 | Beast King cannot diperintah human; work same only paralel/situasional. |
| TBI-004 | Wilayah which Beast King lindungi can rusak if human panik attack King. |
| TBI-005 | Korupsi Titan can make/create beast alami so korup; that not evidence beast jahat. |

---
### 8.8.7.5 Front World Layer (F-01..F-08 + minor)

#### 8.8.7.5A Major Fronts
| ID | Front | Jenis | Leader/ranker | High Hushborn | Sekutu | Tujuan human | Risiko |
|---|---|---|---|---|---|---|---|
| FRT-001 | F-01 Kingdom Shadow Front | secret (kingdom-wide) | Thirteenth Vigil + jalur resmi deniable | Malgros | Aurelis support terbatas | cegah infiltrasi/kudeta/pembantaian | leaks identitas |
| FRT-002 | F-02 Argenthold March | darat barat | Aldous (#3) | Khaedren/Vennaq | Orduhan | lindungi Verandel barat | Argenthold jatuh |
| FRT-003 | F-03 Northwind | cold/pass | Skarnheim+Mansakar+Orduhan | Veythra | Hrothgard/Thar-Morin | tahan jalur utara | hunger beku |
| FRT-004 | F-04 Sable Coast | laut/ampibi | Brennoch + Verandel coast | Ossuary | Jayavara/Caldris | jaga supply laut | blokade |
| FRT-005 | F-05 Sunfall Desert | gurun/relik | Saravant | Nhalvre | Ezharan/Saffryn | lindungi oasis/relik | racun oasis |
| FRT-006 | F-06 Akizane Storm | laut badai | Akizane | Rakuzen | Jayavara/Korynth | jaga rantai pulau | armada hancur |
| FRT-007 | F-07 Volkhovar Iron | besi/legiun | Dragomira/Veyr Krov | Dravik | Qianlu/Orduhan | tahan ekspansi timur-barat | war manusia-beast |
| FRT-008 | F-08 Pale Ash | final coalition | Qianlu+Vastlund+all | Vennaq remnant/Cindraloth/Ulmereth | all | buka road to Wound | kehancuran total |

#### 8.8.7.5B Minor Fronts
| ID | Front minor | Lokasi | Pihak | Fungsi story dunia |
|---|---|---|---|---|
| FMN-001 | Saltwind Relay | Caldris | Caldris+Brennoch vs Veil laut | sabotage pelabuhan |
| FMN-002 | Saffron Dunes | Saffryn | kafilah vs raider/Hushborn | oasis route |
| FMN-003 | Ironvale Mines | Varkhaz | penambang vs beast | pemicu Gorvakka |
| FMN-004 | River Crown Delta | Meruva | milisi vs ash blight | banjir korup |
| FMN-005 | Stone-Moot Pass | Hrothgard | clan hold vs infiltrator | celah utara |
| FMN-006 | Mombar Reef | Ashkara Coast | pact fleet vs Pale tide | pendaratan korup |
| FMN-007 | Starfall Channel | Korynth | navigator vs storm brood | jalur pulau |
| FMN-008 | Deepdelve Underway | Thar-Morin | under-mountain vs korupsi batu | leyline below |
| FMN-009 | Greenward March | Lunevale | city guard vs Veil sel | smuggling intel |
| FMN-010 | Black-Silt Border | Nareth | penjaga rawa vs Pale creep | pertahanan Pale |

#### 8.8.7.5C Solmarch Rule (canon-safe)
| ID | Rule |
|---|---|
| SOL-001 | Solmarch still capital and aman in surface. | LOCKED (A14) |
| SOL-002 | none big open Ashfall/war assault to Solmarch. | LOCKED (A14) |
| SOL-003 | Ancaman Solmarch berbentuk infiltrasi Veil, kudeta politik, pembunuhan, panic ops, sabotase secret. | LOCKED (A14) |
| SOL-004 | all surgical anti-Veil in Solmarch enter F-01 shadow front. | LOCKED (A14) |


---
### 8.8.7.6 Akademi Hallowcrest (Norhaven) & Spirit Beast Rules

#### 8.8.7.6A Akademi (world rule)
| ID | rule | Detail |
|---|---|---|
| ACA-001 | Lokasi | Hallowcrest berada in Norhaven, Verandel (GEO-011/CFX-012). |
| ACA-002 | Struktur | 6 year (canon old) / fase implementasi story mengikuti remap F4P-001. |
| ACA-003 | Fokus Year 5 | field readiness, spirit beast theory, wild edge drills, convoy support. |
| ACA-004 | Fokus Year 6 | command, ethics, inter-front coordination, graduation exam. |
| ACA-005 | Disiplin | Valerius/Discipline Committee enforces rules; Hilda as Headmistress. |
| ACA-006 | Absensi Eden | alibi publik lemah; alasan sebenarnya misi Veil (F4D-014, remap pending). |

#### 8.8.7.6B Spirit Beast Contract Rules
| ID | rule | Detail |
|---|---|---|
| SBC-001 | time | Diperkenalkan Year 5; cadet boleh coba kontrak Year 5. | LOCKED (A11) |
| SBC-002 | Syarat cadet | lulus teori, stabil where, izin instruktur, kesiapan mental. | LOCKED (A11) |
| SBC-003 | Syarat beast | consent/resonance; beast can menolak. | LOCKED (A11) |
| SBC-004 | Kontrak | ikatan dua arah (where/stamina/emosi). | LOCKED (A11) |
| SBC-005 | Gagal | demam where, pingsan, wound jiwa; cooldown pemulihan. | LOCKED (A11) |
| SBC-006 | Larangan | dilarang paksa, dilarang kontrak Beast King, dilarang jual beast kontrak. | LOCKED (A11) |
| SBC-007 | Kematian | putus kontrak menyebabkan trauma; cannot ganti instan. | LOCKED (A11) |
| SBC-008 | class risiko | T1 jinak (latihan), T2 wild (izin), T3 apex (dilarang cadet), T4 King (terlarang). | LOCKED (A11) |
| SBC-009 | Budidaya legal | Cliffstrider, Riverback Kodo, Ashen Hound, Windglide Hawk, Lantern Beetle, Frost Elk terbatas, Thunder Ram terbatas, Snow Owl Sentinel terbatas. | LOCKED (A11) |

#### 8.8.7.6C Contoh Spirit Beast Akademi
| ID | Beast | class | use | Risiko |
|---|---|---:|---|---|
| SBA-001 | Lantern Beetle | T1 | lampu/tenang | rendah |
| SBA-002 | Windglide Hawk | T1 | message | panik badai |
| SBA-003 | Ashen Hound | T2 | pelacak | sensitif ash blight |
| SBA-004 | Cliffstrider | T2 | mobilitas | lompat liar |
| SBA-005 | Riverback Kodo | T2 | logistik | lambat |

---
### 8.8.7.7 Power Progression Canon Matrix (world/canon layer)

> note: cadence F4D-013 dipilih owner but eksekusi timeline remap pending (F4P-002). Matrix this memetakan status/rule, not mengganti window arc old.

#### 8.8.7.7A Eden (locked anchors)
| ID | Aspek | Nilai |
|---|---|---|
| PPM-E01 | Aevaseeds | Noctyrr, Arkheva, Corvalis |
| PPM-E02 | Gear utama | [Exa], [Inead], [Umra], [Corvine], Noctyrr Gate/Vault access (rules apply) |
| PPM-E03 | Misi Vigil | always [Umra] |
| PPM-E04 | Harian | armor plate massal Wystan Wren |
| PPM-E05 | Public Umra | after Black Reaper reveal |
| PPM-E06 | Secret Unbind trump card | exists (owner), window remap pending |
| PPM-E07 | Overbloom/Everbless | Overbloom names locked OPN-019; Everbless = puncak Aeva/Aiwa, not power new; dragon armor 300s Arc 17+ pact+relic |

#### 8.8.7.7B Main Cast Matrix (ringkas)
| ID | character | Aevaseed/Path | Unbind/Overbloom anchor | Relic/Host anchor | note canon |
|---|---|---|---|---|---|
| PPM-001 | Rowan | Ashkar path | OVR-004 | SOV-006, RLC-006 | Ashrune Brand |
| PPM-002 | Clara | Myrrhen path | OVR-002 | SOV-003, RLC-003 | Myrvael |
| PPM-003 | Mira | Bulwark | Bulwark Standfast | Bulwark Standfast Aegis | shield/guardian: barrier, hold line, protect retreat | LOCKED (owner 2026-12-30, PPM ok) |
| PPM-004 | Lysette | Aurelune path | OVR-010 | SOV-009, RLC-009 | Aureth Sigil |
| PPM-005 | Ren | storm/wind path | OVR-006 | - | Akizane front |
| PPM-006 | Sigrun | frost path | OVR-005 | - | Skarnheim front |
| PPM-007 | Irina | ash-step path | OVR-013 | - | Okarune/Pale |
| PPM-008 | Ishani | Ilm/Niveth | OVR-008 | SOV-007, RLC-007 | Nivrel Mirror |
| PPM-009 | Valerius | Esk/Vehra | OVR-007 | SOV-005, RLC-005, DRA-018 | host jump arc 13 |
| PPM-010 | Seraphine | Vael (AEV-010) | Vael Brightfang | Vael Brightfang Reclaim | red-blade/trickster recovery: speed cut, feint, anti-fear | LOCKED (owner 2026-12-30, PPM ok) |
| PPM-011 | Felix | Vant (AEV-005) | Vant Nightmark | Vant Nightmark Huntfall | ranger/marksman-tracker: mark target, silent pursuit, kill-shot window; Kaurveth transfer context OPN-017/RLC-010 | LOCKED (owner 2026-12-30, PPM ok) |
| PPM-012 | Aldous | command/iron | non-standard | - | Warden #3 |

---
### 8.8.7.8 Reveal/Secret Guard Ledger (operasional)

| ID | Item | who boleh know | who must not | Trigger aman |
|---|---|---|---|---|
| RSG-001 | Eden = Argentine | Eden/family/need-to-know | publik before Arc 4 | Arc 4 bela Rowan |
| RSG-002 | Eden = Black Reaper | Eden/Pillars | publik before Arc 11 | Arc 11 pengorbanan publik |
| RSG-003 | Thirteenth Vigil | Eden/Pillars/Void Knight | publik/Hushborn | never full public |
| RSG-004 | Eden misi Vigil use [Umra] | Eden/Pillars | all saksi | no-witness only |
| RSG-005 | Exa/Inead relic truth | none start | Eden alone start | awakening Arc 17 |
| RSG-006 | Hushborn know Eden | none | Hushborn | never (anomali only) |
| RSG-007 | Lysette-Veil link: Corentin Hollen (Lysette's older brother) was killed/replaced by a Veil; Eden/Vigil executed the Veil wearing Corentin (PR 110, Eden age 12, first Veil kill). Clue to Liora's killer (Vennaq/one-horn) remained. Lysette learns Corentin truth and why 13th Vigil had to kill him before Arc 11, but does not connect Black Reaper/13th Vigil leader to Eden until Arc 11 reveal. | Eden knows (executor/secret); few Vigil need-to-know | Lysette knows Corentin case truth pre-Arc 11; Lysette does NOT know Eden = Black Reaper/Vigil leader until Arc 11 | Arc 11 reveal + emotional aftermath | LOCKED (owner 2026-12-30, A2 revised) |

### 8.8.7.9 Absorption Checklist
- [x] Hushborn doctrine
- [x] Thirteenth Vigil/Pillars/Void Knight
- [x] Reveal/secret guard
- [x] Titan/Beast King bible
- [x] Front world layer
- [x] Academy/spirit beast rules
- [x] Power matrix
- [x] Konsisten with decision owner terbaru


### 8.8.8 Worldbuilding File Inventory (master-canon only source)
| ID | File | Role | Use rule | Status |
|---|---|---|---|---|
| WBI-001 | process/records/master-canon.md | SINGLE SOURCE canon/world | USE THIS | LOCKED |
| WBI-002 | process/records/fase-4-0-world-systems-draft.md | derived snapshot (frozen v1) | do not use as source; archive/reference only | DERIVED-FROZEN |
| WBI-003 | process/records/fase-4-0-canon-impact-matrix.md | derived planning matrix | do not use as canon source | DERIVED |
| WBI-004 | process/records/fase-4-1-arc-master-plan.md | derived story plan | do not use as canon source; story paused | DERIVED |
| WBI-005 | process/records/fase-4-2-world-canon-compendium.md | derived snapshot absorbed into 8.8.7 | do not use as source; master-canon only | DERIVED-ABSORBED |
| WBI-006 | process/records/fase-4-readiness-packet.md | process state | reference only | DERIVED |
| WBI-007 | process/records/owner-input-2026-12-27-power-system.md | owner decision record | evidence only | EVIDENCE |
| WBI-008 | process/records/active-canon-locks.md | legacy lock list | must be synced from master-canon; not source | DERIVED-LEGACY |
| WBI-009 | process/records/canon-register.md/jsonl | legacy register | derived from master-canon after migration | DERIVED-LEGACY |
| WBI-010 | process/records/world-ledger.json / world-clock.md / world-reveal-ledger.md | runtime ledgers | derived/operational; must not contradict master-canon | DERIVED-OPERATIONAL |
| WBI-011 | input/world-lock.json / input/world-lock.md | machine/world lock | derived from master-canon after migration | DERIVED-TARGET |
| WBI-012 | input/bible/world.md / systems.md / characters.md / etc. | legacy bible | archive/derived after migration; not source | DERIVED-LEGACY |
| WBI-013 | process/records/fase-4-3-story-beatsheet-arc-0-4.md | derived story beatsheet (001-210) | do not use as canon source; execution plan only | DERIVED |
| WBI-014 | process/records/fase-4-3-story-beatsheet-arc-5-20.md | derived story beatsheet (211-1050) | do not use as canon source; execution plan only | DERIVED |
| WBI-015 | process/records/battle-format-move-card-template.md | derived battle format + move card template | do not use as canon source; planning template only | DERIVED |

### 8.8.3 Pending / Execution (A-all lock 2026-12-30)
| ID | Item | Status |
|---|---|---|
| F4P-001 | K-TL-001/002 timeline + arc/chapter remap (Arc 0-20, 001-1050, 13 year Eden 17-30, academy Year 5-6 map) | LOCKED-DECISION (A1); EXECUTION PENDING (migration) |
| F4P-002 | Cadence remap execution (F4D-013) across master-canon/timeline/world-lock/outline | LOCKED-DECISION (A1); EXECUTION PENDING (migration) |
| F4P-003 | F4D-007 Void Knight dual definition final canon wording | RESOLVED/LOCKED (A3) |
| F4P-004 | F4D-008 Umra-always-on-mission rule vs RUL-005 wording | RESOLVED/LOCKED (A10) |
| F4P-005 | 24-polity identities locked in master-canon | RESOLVED/LOCKED (A4/A5/A9) |
| F4P-006 | 8 Titan/8 Beast King locked in master-canon | RESOLVED/LOCKED (A6/A7) |
| F4P-007 | World-lock/timeline/outline/chapter/derived-file migration + gate rerun | PENDING (execution only; master-canon remains source) |
| F4P-008 | Warden 6 empty slots (#2,#4,#5,#6,#9,#10) draft names | LOCKED (A8): Raikouen (#2), Samira Vahl (#4), Gao Wen (#5), Brannoc Vale (#6), Brynja Holt (#9), Cassiel (#10) |
| F4P-009 | Solmarch surface-safe/infiltration-only rule | LOCKED (A14) |
| F4P-010 | Spirit beast contract rules (SBC/ACA) | LOCKED (A11) |
| F4P-011 | Lysette-Veil link: Corentin Hollen (kakak Lysette) victim Veil; Veil-bertopeng-Corentin dibunuh Eden umur 12 (PR 110, Veil first). | LOCKED (owner 2026-12-30) |
| F4P-012 | Character power slots TBD (Seraphine/Mira/Piers/Tomas/dll. support) | TBD-LOCKED SLOTS (A12; isi later without ganti ID) |


## 3.4 Physical Design Bible (all tokoh/entitas, production reference)
> Rule: APR (3.2) still anchor locked. Tabel this melengkapi detail visual penuh (face, rambut, eyes, kulit, body, posture, voice, pakaian/armor, wound/ciri khas, aura). if exists konflik, APR/CHR/locked canon win. one row = one entitas.

### 3.4A human (character utama/pendukung/antagonis)
| ID | name | Ras/jenis | Usia/tampilan | Tinggi/bentuk body | Rambut | eyes | Kulit/wajah | Ciri physical khas | voice/gerak | Busana/gear visual | Status |
|---|---|---|---|---:|---|---|---|---|---|---|---|
| PHY-001 | Eden Aster Argentine (Eden Wren) | human | 17-30 (tampak more dewasa from usia) | 178 cm, compact-muscular, bahu lebar proporsional | hitam-cokelat gelap, agak berantakan, jatuh in dahi | emas (disembunyikan kontak/lensa/kerudung situasional), tatapan calm tajam | putih hangat, rahang tajam, marks wound thin in lengan/punggung | one sarung hands/arms dilepas only when angry; marks latihan pedang in telapak; posture always siap moves | voice rendah calm, economical kata; moves efficient without movement buang | when publik: seragam/coat akademi or armor plate massal Wystan (generik); when Vigil: [Umra]; senjata secret [Exa]/[Inead] | LOCKED anchor+draft detail |
| PHY-002 | Lysette Maren Hollen | human | 17-20s | 168 cm, ramping tegak, atletis ringan | perak long dikepang neatly | biru-violet tua | pucat clean, fitur tegas elegant | anting emas small in telinga kiri; hands/arms tinta-tipis; marks gores latihan in jari | voice jernih tegas, nada penyelidik; road tegap | seragam akademi/Discipline Committee, coat inkuisitor, sarung pistol Rill/Tesk, notebook | LOCKED anchor+draft detail |
| PHY-003 | Rowan Tallis | human | 17-20s | 185 cm, broad-shouldered, kuat | cokelat muda berantakan | cokelat hangat | sawo matang, smile mudah, rahang lebar | marks memar latihan in bahu; hands/arms big kapalan | voice hangat lantang; tawa cepat; langkah heavy mantap | armor vanguard, spear+shield, motif matahari | LOCKED anchor+draft detail |
| PHY-004 | Clara Belmont | human | 17-20s | 158 cm, small ramping | cokelat tua dikepang rendah | hazel-cokelat | hangat, face bulat lembut | noda ramuan in lengan, pita small in tas healer | voice lembut cepat when panik but clear; movement small sigap | robe mender, satchel healer, staff Mora | LOCKED anchor+draft detail |
| PHY-005 | Felix Ashgrove | human | 17-20s | 176 cm, thin wiry | black gelap berantakan | abu-hijau | pucat, face sempit | marks bubuk mesiu in jari, eyes sering menyipit | voice dry, sarkastik pendek; moves senyap | ranger coat, rifle case/marksman kit, sarung pisau | LOCKED anchor+draft detail |
| PHY-006 | Seraphine Aurenmark | human | 16-20s | 165 cm, atletis lincah | emas pucat with pita merah | biru terang | cerah, ekspresif | pita merah khas; marks lecet small in lutut | voice life/cepat; movement melompat-lincah | duelist light gear, rapier Liss, pita merah | LOCKED anchor+draft detail |
| PHY-007 | Valerius Aurenmark | human | 18-22 | 183 cm, atletis tegap | emas pucat neatly | biru | pucat, rahang tajam | marks sparring in dagu; posture sempurna | voice cold terkontrol; movement presisi | seragam Discipline Committee, greatsword Kest, armor duelist neatly | LOCKED anchor+draft detail |
| PHY-008 | Ishani of Saravant | human | 18-22 | 167 cm, ramping anggun | ungu-hitam gelap | violet | cokelat hangat keemasan, fitur tajam playful | tato subtle gaya Saravant in pergelangan (opsional), gelang bel small | voice merdu setengah menggoda; movement subtle like penari | busana Saravant modern-arcane, veil thin, staff Veth | LOCKED anchor+draft detail |
| PHY-009 | Duke Aldous Argentine | human | 40s-50s | 198 cm, very big/massif | cokelat tua with uban in pelipis | emas | kulit keras cuaca, marks war | marks wound melintang in bahu; hands/arms like palu | voice menggelegar; langkah heavy menggetar floor | coat bangsawan layers baja, armor Argenthold, cloak gelap | LOCKED anchor+draft detail |
| PHY-010 | King Theodric IV | human | 50s | 182 cm, broad but lelah | gelap beruban | biru lelah | pucat kelelahan, garis face in | cincin raja, marks tekanan politik in eyes | voice heavy lelah but wibawa; movement lambat hati-hati | robe kerajaan, crown when resmi, armor paladin upacara | LOCKED anchor+draft detail |
| PHY-011 | Ysolde Lisle | human | 30s | 170 cm, thin tinggi | gelap disanggul neatly | abu-abu | pucat lelah, raut calm | noda tinta in jari, kantung eyes thin | voice pelan datar; movement minimal, eyes mengamati | coat intelijen neatly, kertas/sigil kit | LOCKED anchor+draft detail |
| PHY-012 | Tesfane Okoru | human | 40s | 190 cm, kekar, one lengan | black cepak | cokelat tua | kulit gelap, many marks wound | lengan kiri hilang; prostetik/tempur sesuai konteks; marks cambuk old | voice keras pelatih; movement langsung | coat instruktur, armor lapangan, alat latihan | LOCKED anchor+draft detail |
| PHY-013 | Hildegard Ostwald | human | 60s+ | 165 cm, thin stiff | abu-besi | one eyes normal, one eyes keruh | keriput keras | tongkat, eyes keruh, back slightly bungkuk but tegak | voice dry tajam; ketukan tongkat so tanda hadir | coat akademi tua, bell/warden insignia | LOCKED anchor+draft detail |
| PHY-014 | Hiraga Ren | human | 18-22 | 177 cm, ramping cepat | black lurus diikat sebagian | cokelat gelap | terang hangat | marks wound small in pipi, sikap tenang-duelis | voice singkat sopan; movement cepat like tarik pedang | busana Akizane, katana Kagehira | LOCKED anchor+draft detail |
| PHY-015 | Irina Tovar | human | 18-22 | 172 cm, kuat praktis | cokelat gelap dikuncir | abu-hijau | sawo pucat, marks cuaca | marks tanah/kapalan work lapangan | voice rendah stabil; movement economical | armor warden ringan, hook-staff | LOCKED anchor+draft detail |
| PHY-016 | Sigrun Vold | human | 18-22 | 180 cm, kuat like soldier utara | pirang pucat dikepang | biru ice | pucat cold, pipi kemerahan | marks wound thin in alis, otot bahu clear | voice tegas; tawa keras; movement frontal | bulu/pelat utara, short axe, shield | LOCKED anchor+draft detail |
| PHY-017 | Piers Lund | human | 17-20 | 181 cm, kurus-tinggi | cokelat pasir | hijau muda | pucat | hidung slightly bent marks latihan | voice santai; movement long | spear support kit | DRAFT |
| PHY-018 | Mira Dosh | human | 17-20 | 170 cm, kokoh | black pendek | cokelat tua | cokelat hangat | bahu kuat, marks tameng in lengan | voice tegas pelindung; berdiri like pagar | shield bearer armor, tower/buckler | DRAFT |
| PHY-019 | Tomas Hine | human | 17-20 | 169 cm, small cepat | cokelat kemerahan | cokelat | freckles | lutut lecet, always membawa tali/pisau small | voice cepat; lari ringan | scout gear, runner belt | DRAFT |
| PHY-020 | Sera | human | 17-20 | 164 cm, ramping | cokelat | abu-cokelat | netral | expression waspada | voice pelan | support kit sederhana | DRAFT |
| PHY-021 | Oren | human | 17-20 | 175 cm, sedang | black | cokelat | tan | marks work lapangan | voice datar | support kit sederhana | DRAFT |
| PHY-022 | Beatrix Hollen | human | 40s | 173 cm, tegap | perak dikepang ketat | biru-violet | pucat tegas | garis face keras, wound old in rahang | voice komando polisi; tatapan menusuk | Crown Police coat, pistol dinas | DRAFT |
| PHY-023 | Gideon Valdis | human | 50s | 188 cm, kekar tua | abu-abu besi | abu-abu | kasar berbekas | marks wound war big in chest | voice bariton militer | armor marshal, shield big | DRAFT |
| PHY-024 | Rosalind Mereaux | human | 40s | 175 cm, atletis | cokelat tua dikuncir | biru laut | tan angin laut | marks salt/wound small in hands/arms | voice tajam pelaut | coat navy, cutlass | DRAFT |
| PHY-025 | Fennick Ashgrove | human | 40s | 176 cm, thin kuat | cokelat gelap | abu-hijau | pucat lapangan | marks gores panah, jari kapalan | voice pelan | ranger cloak, bowgun | DRAFT |
| PHY-026 | Cyprian Vey | human | 50s | 172 cm, thin | putih-abu | abu-ungu | pucat | noda where in kuku, eyes letih | voice pelan intelektual | robe mage corps, staff | DRAFT |
| PHY-027 | Agnete Rosk | human | 50s | 170 cm, kokoh | ash muda | cokelat | hangat tegas | hands/arms penyembuh kapalan | voice ibu-ibu komando | habit medis+armor ringan, halberd | DRAFT |
| PHY-028 | Matthias Kord | human | 40s | 184 cm, ramping kuat | pirang gelap | biru | tan | marks tali harness in bahu | voice cepat | air cavalry coat, spear | DRAFT |
| PHY-029 | Helene Varga | human | 40s | 168 cm, kekar pekerja | cokelat | cokelat | tan | bahu kuat, marks angkat beban | voice praktis | supply coat, hammer | DRAFT |
| PHY-030 | Piet Okafor-Dunst | human | 40s | 186 cm, big | black pendek | cokelat tua | gelap | marks bakar tempa | voice heavy | apron forge, rifle/tool | DRAFT |
| PHY-031 | Bertram Quell | human | 60s | 178 cm, thin neatly | perak-abu tersisir | ash pucat | pucat clean | sarung hands/arms always clean, back lurus | voice pelan sopan menusuk | butler suit, gloves, Bren kit | LOCKED anchor+draft detail |
| PHY-032 | Greta Vos | human | 50s | 160 cm, bulat kuat | abu-cokelat sanggul | cokelat | hangat kemerahan | lengan kuat, noda tepung | voice galak hangat | apron, ladle, Sera kit | LOCKED anchor+draft detail |
| PHY-033 | Pim | human | 20s | 155 cm, small wiry | cokelat muda pendek | cokelat terang | cerah | kembar Odessa, movement kompak | voice cepat | maid uniform | LOCKED anchor+draft detail |
| PHY-034 | Odessa | human | 20s | 155 cm, small wiry | cokelat muda pendek | cokelat terang | cerah | kembar Pim, marks wound small in hands/arms | voice cepat | maid uniform | LOCKED anchor+draft detail |
| PHY-035 | Old Hammond | human | 70s | 165 cm, bungkuk | putih remnants | biru berair | keriput | hands/arms tremor ringan | voice serak | stable coat | LOCKED anchor+draft detail |
| PHY-036 | Ilse Brandmeier | human | 30s | 164 cm, ramping | cokelat neatly | hijau | pucat | kacamata tinta | voice guru tegas | robe pengajar | LOCKED anchor+draft detail |
| PHY-037 | Halvard Strent | human | 50s | 176 cm, sedang | abu-cokelat neatly | cokelat lembut | clean | smile guru which too friendly | voice subtle | clean teacher coat | LOCKED anchor+draft detail |
| PHY-038 | Liora | human | 30s (when wafat) | 175 cm, warrior-smith kuat | perak-emas long | emas | hangat tegas | marks tempa, motif bulu, hands/arms kuat | voice tegas hangat | apron smith + armor ringan, Aster/Tamu/Oru legacy | LOCKED anchor+draft detail |
| PHY-039 | Archduke Halberg | human | 50s | 180 cm, tegap neatly | ash disisir to back | pucat cold | subtle politis | smile thin kalkulatif | voice subtle berbahaya | expensive dark coat | LOCKED anchor+draft detail |
| PHY-040 | Minister Pell | human | 40s | 172 cm, thin | cokelat menipis | cokelat gelap restless | pucat | jari bernoda tinta | voice gugup cepat | coat birokrat | LOCKED anchor+draft detail |
| PHY-041 | Count Lucan Merrow | human | 60s | 176 cm, thin elegant | abu-abu | pucat kalkulatif | pucat subtle | bibir thin, smile "good" palsu | voice lembut beracun | cane, polished court clothes | LOCKED anchor+draft detail |
| PHY-042 | Ambrose Kell | human | 30s | 179 cm, neatly | black disisir licin | cokelat tajam | cerah terawat | smile dagang terlatih | voice friendly palsu | good coat, clean shoes, card case | LOCKED anchor+draft detail |
| PHY-043 | Desmond Harrow | human | 40s | 181 cm, gaunt keras | black awut | abu-abu keras | kusam berbekas wound | marks wound sayat in neck | voice serak | field grime coat | LOCKED anchor+draft detail |
| PHY-044 | Ilsabet Rorke | human | 30s | 173 cm, lean tough | merah-cokelat diikat | hijau keras | tan | marks wound thin in bibir | voice keras | practical field clothes | LOCKED anchor+draft detail |
| PHY-045 | Brenner | human | 18 | 182 cm, big | cokelat cepak | cokelat | memar pipi | buku jari dibalut | voice mengejek | seragam latihan | LOCKED anchor+draft detail |
| PHY-046 | Pellan | human | 18 | 184 cm, jangkung | cokelat pasir | cokelat muda | pucat | lengan long | voice sombong | practice spear gear | LOCKED anchor+draft detail |
| PHY-047 | Wystan Wren | human | 50s | 182 cm, kekar pandai besi | cokelat kelabu kasar | cokelat | gelap bakar matahari | lengan kapalan, marks bakar tempa, marks duka in eyes | voice heavy hangat | apron smith, palu, kacamata tempa | LOCKED anchor+draft detail |
| PHY-048 | Varin Corvine / House Corvine rep | human | 40s | 180 cm, aristocratic keras | black | abu-abu | pucat | sigil House Corvine | voice cold | noble dark coat | DRAFT |
| PHY-049 | Corentin Hollen | human | 20s when victim | 176 cm, ramping | perak | biru-violet | pucat | kemiripan family Hollen, before tampak good | voice friendly (before Veil) | pakaian pemuda Hollen | LOCKED anchor+draft detail |
| PHY-050 | Empress Dragomira | human/host | 40s | 185 cm, kuat berwibawa | black long dikepang war | abu-baja | pucat cold | marks crown/ritual Vehra, posture penguasa | voice rendah menggetar | armor-crown Volkhovar, axe/crown forms | LOCKED anchor+draft detail |
| PHY-051 | Han Shuzhen | human/host | 30s | 168 cm, ramping kokoh | black lurus | cokelat gelap | hangat | tanda host Kaelthos subtle | voice calm | armor jenderal Qianlu | DRAFT |
| PHY-052 | Admiral Kirana | human/host | 30s | 172 cm, atletis pelaut | black bergelombang | cokelat laut | tan | marks angin laut | voice tegas | coat admiral Jayavara | DRAFT |

### 3.4A2 human (Pillar Vigil / tokoh penting other)
| ID | name | Ras/jenis | Usia/tampilan | Tinggi/bentuk body | Rambut | eyes | Kulit/wajah | Ciri physical khas | voice/gerak | Busana/gear visual | Status |
|---|---|---|---|---:|---|---|---|---|---|---|---|
| PHY-053 | Vesk (Pillar X) | human (trail ink-void) | 20s | 175 cm, ramping gesit | not visible / tertutup hood | ember-lit (glowing dim) | gelap shadow, fitur sulit ditangkap | body like menyerap light surroundings | voice pelan mendesis; moves without voice | Nightcloak Shade, knife, gear infiltrasi black | LOCKED anchor+draft detail |
| PHY-054 | Gorrath (Pillar IX) | human | 30s | 200 cm, very broad | black cepak | abu-besi | kulit tebal berbekas | bahu like tembok, parut in pelipis | voice heavy pendek; moves like benteng | Gatewall Plate, great shield | LOCKED anchor+draft detail |
| PHY-055 | Mirelle (Pillar VIII) | human | 20s-30s | 172 cm, ramping still | black long diikat rendah | gelap | pucat calm | expression almost tak berubah, eyes mengukur jarak | voice nyaris bisikan; movement subtle mematikan | Hushless Plate, thin blade | LOCKED anchor+draft detail |
| PHY-056 | Hald (Pillar VII) | human | 30s | 183 cm, thin long | cokelat ash long | ash tajam | tan dry | jari penembak kapalan, marks tali busur | voice seperlunya; breath long | Longshade Plate, long rifle | DRAFT |
| PHY-057 | Sefa (Pillar VI) | human | 20s-30s | 168 cm, lincah | cokelat gelap acak | hijau-abu | netral | many saku peta, jari penuh tinta jalur | bicara cepat when menjelaskan peta | Gateweave Shroud, door-map tools | DRAFT |
| PHY-058 | Lysandre (Pillar V) | human | 30s | 176 cm, ramping lembut | pirang pucat | biru muda cold | very pucat | hands/arms hangat-dingin (chill healer), aroma herbal | voice lembut | Frostbloom Mail, healer kit | DRAFT |
| PHY-059 | Kaedros (Pillar IV) | human | 30s | 192 cm, berotot | cokelat gelap | cokelat besi | tan kasar | marks hantam in buku jari | voice lantang | Breakwall Plate, hammer | DRAFT |
| PHY-060 | Ombrevar (Pillar III) | human | 40s | 190 cm, big komando | black beruban | ash gelap | gelap berbekas | marks wound komando in neck | voice komando rendah | Tidecore Plate, greatsword | DRAFT |
| PHY-061 | Oriane (Pillar II) | human | 30s | 178 cm, tegap elegant | pirang gelap | emas-abu | pucat | sikap herald, tatapan memimpin | voice clear membawa command | Herald Umbra, banner staff | DRAFT |
| PHY-062 | Nihl (Pillar I / Prime Void Knight) | human (mirror Eden) | tampak 17-20s | 178 cm, compact-muscular | black gelap | emas dim | pucat clean | kemiripan silhouette with Eden but aura kosong; marks void in neck | voice calm without emotion | Nihra / void blade, dark gear | LOCKED anchor+draft detail |
| PHY-063 | Oreth (Pillar XI) | human | 30s | 187 cm, kokoh | cokelat | ash | tan | hands/arms big penjaga gerbang | voice singkat | Gatewarden Plate, gate-bar | DRAFT |
| PHY-064 | Idrun (Pillar XII) | human | 30s | 174 cm, thin tegap | abu-hitam | cokelat gelap | pucat | face "pengakhir", eyes lelah | voice pelan final | Bellknell Shroud, bell-staff/blade | DRAFT |
| PHY-065 | The Tutor | entitas mimpi/manifestasi | tak still (dewasa calm) | 180 cm | black neatly | in lelah | pucat calm | hadir in dream-court, tepi body slightly blur | voice familiar tegas | robe sederhana pengajar | LOCKED anchor+draft detail |
| PHY-066 | Academy assessor | human | 40s | 170 cm, thin | ash in pelipis | ash tajam | pucat | jari tinta | voice birokratis | office coat, record book | LOCKED anchor+draft detail |
| PHY-067 | Dock clerk | human | 30s | 168 cm, lelah | cokelat disisir datar | cokelat kusam | pucat lelah | jari tinta | voice cepat capek | lengan pendek work | LOCKED anchor+draft detail |
| PHY-068 | Emberhouse show clerk | human | 20s | 165 cm, neatly | cokelat disanggul | cerah jualan | riasan neatly | smile still | voice manis palsu | white coat | LOCKED anchor+draft detail |
| PHY-069 | Dock worker (grafted) | human | 30s | 178 cm, pekerja | gelap in below topi | waspada | wind-worn | garis graft logam in below pergelangan | voice rendah | coat pekerja | LOCKED anchor+draft detail |
| PHY-070 | Gate/yard captain | human | 40s | 182 cm, scarred | abu-abu pendek | keras | kasar | marks wound pipi | voice bentak | guard cloak, whistle | LOCKED anchor+draft detail |
| PHY-071 | Rowan's dorm medic | human | 30s | 168 cm, sturdy | cokelat diikat | cokelat hangat | sehat lelah | lengan digulung, noda obat | voice menenangkan | apron medis | LOCKED anchor+draft detail |
| PHY-072 | Senior records clerk | human | 40s | 162 cm, stiff | sanggul gelap | sempit | pucat | kunci ledger in sabuk | voice ketus | coat arsip | LOCKED anchor+draft detail |
| PHY-073 | Lamp-house night watchman | human | 50s | 170 cm, stocky | menipis | mengantuk | kusam | kait lampu | voice serak | coat night | LOCKED anchor+draft detail |
| PHY-074 | Arena judge | human | 50s | 176 cm, tegap | ash pendek | tajam | sun-lined | bendera judge | voice lantang | judge coat/flag | LOCKED anchor+draft detail |
| PHY-075 | Hallowcrest healer | human | 30s | 165 cm, brisk | cokelat muda sanggul | friendly | clean | celemek clean | voice cepat | healer apron | LOCKED anchor+draft detail |
| PHY-076 | City police officer (Hollen unit) | human | 30s | 178 cm, tegap | abu-abu bercampur | ash | keras | lambang Crown Police | voice formal | Crown Police coat | LOCKED anchor+draft detail |
| PHY-077 | Lysette's mother | human | 40s | 170 cm, thin tegas | perak | biru-violet | pucat lelah | mirip Lysette versi keras lelah | voice tegas lelah | police coat | LOCKED anchor+draft detail |
| PHY-078 | Emberhouse guard | human | 30s | 185 cm, broad | gelap | datar | kasar | lencana company | voice stiff | company badge gear | LOCKED anchor+draft detail |
| PHY-079 | Ember terrorist (dock cell) | human | 20s | 174 cm, wiry | gelap kasar | restless | kotor | marks wound small | voice cepat angry | dark coat, knife | LOCKED anchor+draft detail |

### 3.4B Dewa / Sovereign / Entitas kosmik
| ID | name | Jenis | form utama | Ukuran | Fitur physical | eyes/mark | voice/aura | note | Status |
|---|---|---|---|---|---:|---|---|---|---|
| PHY-080 | Aiwa | planet-mind / dewi dunia | form konsep: perempuan-bumi raksasa tidur in nadi dunia; manifestasi lokal berupa silhouette light hijau-emas from akar, tanah, and mist | planet-scale | rambut like akar/river veins, kulit like peta daratan life, jantung in Wound | eyes light hijau lembut | aura hangat heavy, make/create name feels "diingat" | not muncul physical biasa; manifestasi jarang | LOCKED konsep+draft visual |
| PHY-081 | Melsche | Sovereign dewa (Void Empress) | form dewi war-void: perempuan jangkung berarmor gelap-emas, wings shadow torn subtle, crown cracked | 3-5m when manifest | rambut hitam-emas mengalir like smoke bintang, kulit pucat bercahaya dim, marks rantai in pergelangan | eyes emas-void; Pale/void mark subtle | voice calm memotong, aura silent | linked to Exa/Eden line | LOCKED konsep+draft visual |
| PHY-082 | Sepiroth | Sovereign dewa (Dragon of Heaven's Vault) | naga surgawi raksasa | kolosal (gunung-small) | sisik emas-perak berlapis rune, horn crown, wings like pintu vault bercahaya | eyes emas big bijak | voice menggema like lonceng logam big | Gate bound to gate/lid | LOCKED anchor+draft detail |
| PHY-083 | Ulmereth | Hollow Sovereign | form palung/mahkota shadow; can uses bentuk human raksasa salah | kolosal/variabel | body shadow berlapis bone black, mouth palung, horn crown broken | empat eyes cekung vertikal (HPM-001) | voice menekan chest; keheningan heavy | final boss | LOCKED |
| PHY-084 | Myrrhen | Guardian deity (Mother of green) | perempuan alam-raksasa, kulit kayu-hijau, rambut daun/ranting berbunga | 3m | hands/arms berakar, gaun lumut | eyes hijau muda | voice like hutan hujan | linked Clara | DRAFT visual |
| PHY-085 | Kaelthos | Guardian deity (stone/spire) | laki-laki berarmor batu giok, janggut cracked batu | 3m | body like patung life, back pilar | eyes amber batu | voice gemuruh | linked Han Shuzhen | DRAFT visual |
| PHY-086 | Vehra | Guardian deity (fate spindle) | perempuan bertopeng tenun, many benang light in jari | 3m | hands/arms enam-jari light (simbolik), cloth orbit | eyes perak | voice berlapis | host Dragomira/Valerius | DRAFT visual |
| PHY-087 | Ashkar | Guardian deity (sun-ember) | laki-laki bermahkota bara, kulit perunggu hangat | 3m | rambut api small, marks arang | eyes oranye-emas | voice hangat keras | linked Rowan | DRAFT visual |
| PHY-088 | Niveth | Guardian deity (dream mirror) | androgini berwajah cermin, rambut ungu mist | 3m | pecahan cermin mengorbit | eyes violet kosong | voice bergema mimpi | linked Ishani | DRAFT visual |
| PHY-089 | Thalos | Guardian deity (tide) | laki-laki naga-laut humanoid, sisik biru | 3m | rambut air, janggut ombak, trisula karang | eyes biru laut | voice ombak | linked Kirana | DRAFT visual |
| PHY-090 | Aurelune | Guardian deity (witness/seedtime) | perempuan berjubah putih-emas, lingkaran sigil in back | 3m | kulit pucat bercahaya, hands/arms bertinta light | eyes biru-violet | voice lonceng lembut | linked Lysette | DRAFT visual |
| PHY-091 | Kaurveth | Guardian deity (hunger maw) | makhluk berlapis rantai and mouth, bentuk humanoid predator | 3m | mouth tambahan in torso, rantai bone | eyes merah kelam | voice hunger | linked Ambrose/Felix transfer | DRAFT visual |

### 3.4C Spirit / Spirit Beast / Companion
| ID | name | Jenis | Pemilik/kaitan | Ukuran | Bentuk physical | Warna/mata | Ciri khas | Perilaku | Status |
|---|---|---|---|---:|---|---|---|---|---|
| PHY-092 | Corvine | spirit beast (raven) | Eden (Aster/Argentine line) | gagak big (wings 1.2m) | gagak gagah with bulu berlapis like logam subtle, paruh black, cakar tajam | bulu hitam-biru; eyes emas gelap | bulu chest exists pola V faint; can muncul/hilang when dipanggil | cerdas, pendiam, setia; suka hinggap in bahu Eden | DRAFT visual (name/role LOCKED) |
| PHY-093 | Vesper | spirit | Lysette (Auda) | small (kucing) | spirit kucing-owl small, telinga runcing, bulu subtle | abu-perak; eyes violet | ekor smoke thin when aktif | peka lie/getaran | DRAFT |
| PHY-094 | Helio | spirit | Rowan (Ashkar/Tirra line) | sedang (anjing-singae small) | beast light berbulu emas pendek, surai small | emas; eyes amber | hangat when touching | pelindung, berani | DRAFT |
| PHY-095 | Thistlehare | spirit | Clara (Ressa/Myrrhen line) | small | kelinci bertanduk ranting small, telinga long | hijau-cokelat; eyes hijau | daun small tumbuh in back | pemalu, penyembuh | DRAFT |
| PHY-096 | Murk | spirit | Felix (Vant) | small-sedang | anjing bayang black, body semi-asap | black; eyes abu-hijau | kaki without voice | pelacak | DRAFT |
| PHY-097 | Rusk | spirit | Seraphine (Vael) | small | rubah merah small with ekor dua ujung | merah-emas; eyes biru | movement cepat | usil, setia | DRAFT |
| PHY-098 | Gallow | spirit | Valerius (Esk) | sedang | elang besi-hitam | black logam; eyes kuning | wings tajam | disiplin, pengawas | DRAFT |
| PHY-099 | Nocte | spirit | Hildegard (Mirren) | small | burung hantu lonceng | ash; eyes pucat | lonceng neck small | penjaga night | DRAFT |
| PHY-100 | Brann | spirit | Tesfane (Hesk) | sedang | badger/bear small berbaja | cokelat besi; eyes gelap | cakar tebal | tahan banting | DRAFT |
| PHY-101 | Cervanyx | spirit | King Theodric (Orrin) | big | rusa jantan berlapis light emas | emas-putih; eyes biru | horn bercabang rune | grand | DRAFT |
| PHY-102 | Sensu | spirit | Ysolde (Cathra) | small | ular tinta/kipas kertas life | black tinta; eyes ash | body can so pita sigil | intelijen | DRAFT |
| PHY-103 | Grisk | spirit | Aldous (Durn) | big | serigala besi abu-abu | ash logam; eyes emas | bulu like kawat | penjaga tempur | DRAFT |
| PHY-104 | Thalin | spirit | Ishani (Ilm) | small | ngengat mimpi ungu | ungu; eyes violet | wings dust mimpi | penunjuk mimpi | DRAFT |
| PHY-105 | Kiyosuru | spirit | Ren (Osen) | small | burung bangau petir small | putih-biru; eyes black | bulu berkilat statis | cepat | DRAFT |
| PHY-106 | Wickhound | spirit | Irina (Ulva) | sedang | anjing rawa tanah liat | cokelat lumpur; eyes kuning | kaki meninggalkan trail tanah | pelacak ground | DRAFT |
| PHY-107 | Rimebear | spirit | Sigrun (Frenna) | big | beruang ice muda | putih-biru; eyes biru | breath cold | tank/pelindung | DRAFT |

### 3.4D where Beast / Beast King / contoh akademi
| ID | name | Jenis | Ukuran | Bentuk physical | Tanda/ciri | Perilaku | Status |
|---|---|---|---:|---|---|---|---|
| PHY-108 | Gorvakka | Beast King (gunung besi) | kolosal (bangunan small) | banteng-badak batu with back crystals ore, kuku logam, horn like pilar tambang | dust ore jatuh when breath; eyes oranye magma | teritorial, benci tambang rakus; still until diganggu | LOCKED name/role+draft visual |
| PHY-109 | Leviamere | Beast King (abyssal sea) | kolosal (kapal big) | leviathan ular-paus with rahang berlapis karang black, sirip long like layar torn | eyes biru abyss; pusaran muncul in sekitarnya | penjaga rantai laut in | LOCKED name/role+draft visual |
| PHY-110 | Sylvaroth | Beast King (primeval forest) | kolosal | rusa-naga kayu: horn pohon life, body akar and lumut, bunga tumbuh then layu in back | eyes hijau pucat; mist spora hijau | pelindung hutan purba | LOCKED name/role+draft visual |
| PHY-111 | Azhurak | Beast King (storm skies) | kolosal | rajawali-naga badai, wings awan petir, bulu crystals listrik | eyes putih kilat; ozon kuat | penguasa arus badai | LOCKED name/role+draft visual |
| PHY-112 | Dunemaw | Beast King (sunless desert) | kolosal | cacing-paus gurun with mouth cincin gigi crystals glass, back dune berlapis plat pasir | getaran pasir before muncul | migrasi below gurun | LOCKED name/role+draft visual |
| PHY-113 | Frostmaw | Beast King (polar howl) | kolosal | serigala beruang ice with bulu crystals salju, rahang uap beku | eyes biru pucat; lolongan memicu badai | predator puncak ice | LOCKED name/role+draft visual |
| PHY-114 | Mirequeen | Beast King (venom marsh) | kolosal | katak-ular-ratu rawa, crown bone, kulit beracun berlendir hijau-hitam | telur/spora racun; mist hijau | penguasa rawa | LOCKED name/role+draft visual |
| PHY-115 | Cinderlion | Beast King (volcanic reign) | kolosal | singa magma with surai api-abu, cakar obsidian, back cracked lava | ash heat jatuh when berjalan | penjaga kaldera | LOCKED name/role+draft visual |
| PHY-116 | Lantern Beetle | where beast T1 | small | kumbang lampu cangkang tembus | light hangat kuning | jinak | DRAFT |
| PHY-117 | Windglide Hawk | where beast T1 | small-sedang | elang angin ramping | bulu putih-abu | pembawa message | DRAFT |
| PHY-118 | Ashen Hound | where beast T2 | sedang | anjing ash hidung tajam | abu-abu; eyes merah dim | pelacak | DRAFT |
| PHY-119 | Cliffstrider | where beast T2 | sedang-big | kambing gunung bertanduk long | bulu cokelat tebal | lincah tebing | DRAFT |
| PHY-120 | Riverback Kodo | where beast T2 | big | reptil-mamalia back datar | hijau lumpur | logistik | DRAFT |

### 3.4E Titan Hushborn (bentuk physical)
| ID | name | Ukuran | Bentuk physical horror | Pale Mark | Domain visual | Status |
|---|---|---:|---|---|---|---|
| PHY-121 | Ferrugor | kolosal | titan besi karat: body like gunung broken berlapis pelat ore, mouth tungku, lengan pilar tambang | back paku besi asimetris (HPM-010) | hujan karat, magnetik | LOCKED name/role+draft visual |
| PHY-122 | Thalassar | kolosal | leviathan palung: rahang kapal karam, bone ikan raksasa, lampu abyss in sisi body | tiga eyes side (HPM-011) | pusaran black, tekanan air | LOCKED name/role+draft visual |
| PHY-123 | Rootwither | kolosal | titan hutan rotten: torso kayu black, akar like usus, face kayu cracked menangis spora | horn akar bercabang (HPM-012) | mist spora, akar menjalar | LOCKED name/role+draft visual |
| PHY-124 | Skaraxis | kolosal | naga-burung petir: wings bone logam, kabel petir menggantung, paruh cracked | wings petir torn one sisi (HPM-013) | badai, ozon, rail lightning | LOCKED name/role+draft visual |
| PHY-125 | Glassvoid | kolosal | cacing gurun glass: body cincin crystals transparan, isi gelap visible, mouth gergaji glass | ekor crystals split (HPM-014) | pasir glass, sinkhole | LOCKED name/role+draft visual |
| PHY-126 | Hrimscar | kolosal | titan ice: beruang-rusa ice cracked, mist beku exit from wound, horn gletser | horn ice cracked one (HPM-015) | blizzard, ice black | LOCKED name/role+draft visual |
| PHY-127 | Venmire | kolosal | titan rawa: katak-ular with kantung racun transparan, many lengan lumpur | eyes beracun ganda in bahu (HPM-016) | rawa hijau, spora | LOCKED name/role+draft visual |
| PHY-128 | Cindraloth | kolosal | titan kaldera: singa-kadal magma, back gunung berapi, lava mengalir in celah bone | crown kawah glowing (HPM-017) | ash heat, letusan | LOCKED name/role+draft visual |

### 3.4F Hushborn tingkat above (bentuk humanoid/manifestasi)
| ID | name | Bentuk physical | Pale Mark | voice/aura | Status |
|---|---|---|---|---|---|
| PHY-129 | Vennaq | humanoid ramping tinggi, armor bone black asimetris, movement pemburu | one horn black in sisi kiri kepala (HPM-002) | voice serak calm; aura predator | LOCKED trait+draft visual |
| PHY-130 | Malgros | humanoid thin propaganda, robe ash, smile robek | mouth ganda in rahang (HPM-003) | dua voice tumpang tindih | LOCKED trait+draft visual |
| PHY-131 | Khaedren | soldier pengepung big, pelat karat, hands/arms kanan monster | enam jari bercakar (HPM-004) | voice logam digesek | LOCKED trait+draft visual |
| PHY-132 | Veythra | figur tinggi thin like pendeta musim cold | dua face saling memunggungi (HPM-005) | one voice merintih, one memerintah | LOCKED trait+draft visual |
| PHY-133 | Rakuzen | humanoid ramping pelaut badai, kulit abu-biru, sisik thin | insang-vent petir in neck (HPM-006) | voice gemuruh rendah | LOCKED trait+draft visual |
| PHY-134 | Nhalvre | humanoid thin gurun, cloth ritual robek, body dry | bone rusuk outside tembus kulit (HPM-007) | voice dry berpasir | LOCKED trait+draft visual |
| PHY-135 | Dravik | masif like mandor war, body ditempa logam black | empat lengan (HPM-008) | voice palu menghantam | LOCKED trait+draft visual |
| PHY-136 | Ossuary | tinggi thin berbau laut rotten, robe ganggang bone | face without rahang below/topeng bone (HPM-009) | voice from rongga chest | LOCKED trait+draft visual |

### 3.4G Pemimpin polity / tokoh politik other (draft visual)
| ID | name | Afiliasi | Bentuk physical ringkas | Status |
|---|---|---|---|---|
| PHY-137 | Grady Owen Corrow | Vastlund Confederation | pria paruh baya, rambut cokelat beruban neatly, eyes cokelat, body tegap birokrat-insinyur, coat union | DRAFT |
| PHY-138 | Shah Kaveh | Ezharan | pria dewasa, janggut black neatly, eyes gelap tajam, kulit tan gurun, robe istana pasir | DRAFT |
| PHY-139 | Khagan (Orduhan) | Orduhan | pria big stepa, rambut black long dikepang, eyes cokelat, marks cuaca, mantel bulu | DRAFT |
| PHY-140 | Luminarch Severus | Aurelis See | pria tua thin, rambut putih, eyes ash pucat, robe putih-emas religius | DRAFT |
| PHY-141 | High Chieftain Rukhan | Nareth | pria big rawa, kulit gelap, rambut gimbal pendek, marks cat war, armor kulit/tulang | DRAFT |
| PHY-142 | Sea-Queen Thalassa Mere | Caldris | perempuan tangguh, rambut black asin laut, eyes biru-hijau, marks wound lengan, coat pelaut | DRAFT |
| PHY-143 | Jarl Eirik Stone-Moot | Hrothgard | pria utara big, janggut merah, eyes biru, bulu and kulit tebal | DRAFT |
| PHY-144 | Iron Syndic Durgan | Varkhaz | pria kekar pendek, janggut cokelat, eyes ash, hands/arms tambang | DRAFT |
| PHY-145 | Princess Samah | Saffryn | perempuan muda gurun, rambut black long, eyes cokelat keemasan, perhiasan cloth subtle | DRAFT |
| PHY-146 | River King Aru | Meruva | pria dewasa, kulit cokelat, rambut black ikal, robe sungai hijau | DRAFT |
| PHY-147 | Council Speaker Mirel | Lunevale | perempuan paruh baya, rambut abu-cokelat, eyes hijau, robe city sipil | DRAFT |
| PHY-148 | Pact Warden Zuberi | Ashkara Coast | pria pantai, kulit gelap, rambut cepak, marks salt, armor ringan | DRAFT |
| PHY-149 | Duchess Lani | Korynth | perempuan muda bangsawan pulau, rambut black long, eyes cokelat, busana bahari elegant | DRAFT |
| PHY-150 | Stone Thane Borin | Thar-Morin | pria under-mountain, very kekar, janggut braided cokelat, eyes ash, armor batu-logam | DRAFT |

### 2.6B Black Reaper Reveal Plot (Arc 11) - sharpened main-plot clue trail (LOCKED A2)
> Owner direction (2026-12-30): A2 modified. Spread clues before Arc 11. Lyss already knows Corentin truth and why 13th Vigil had to kill him before Arc 11, but does NOT connect 13th Vigil leader/Black Reaper to Eden. She finds clues pointing to Eden but always fails to prove it. At Arc 11 reveal all cards open. Lyss angry because Eden kept secrets for years, not because of Corentin. Eden emotional/desperate/conflicted.

| ID | Phase | Beat | Concrete detail | Status |
|---|---|---|---|---|
| BRV-001 | Arc 0-1 | Wound pattern | Eden returns with small wounds, cold ozone-iron smell, exhaustion. Alibi: family/training. Felix notices first; Lysette records patterns. | LOCKED |
| BRV-002 | Arc 1-2 | Impossible outcomes | Local threats are sometimes solved before Squad arrives. Witnesses mention shadow/dark blade. Lysette calls it coincidence; Felix suspects. | LOCKED |
| BRV-003 | Arc 2-3 | Skill mismatch | Eden reacts like a war veteran, not rank 88. Lysette sees his danger reading and restraint. Eden gives half-truth answers. | LOCKED |
| BRV-004 | Arc 3 | Corentin truth reaches Lysette | Lysette obtains the Corentin case truth (Veil replacement, Vigil necessity). It hurts, but gives her closure on the monster. She does NOT learn Eden's role. | LOCKED |
| BRV-005 | Arc 3-4 | Near-miss clue | Lysette finds a report detail (timing/location/method) that matches Eden's absence. Before she can prove it, evidence is sealed, moved, or explained by another event. Eden quietly redirects. | LOCKED |
| BRV-006 | Arc 4 | Argentine reveal false relief | After Eden reveals Argentine identity, Lysette hopes there are no more major secrets. Eden stays silent about Vigil/Black Reaper. This silence becomes the future wound. | LOCKED |
| BRV-007 | Arc 5-7 | Night operations | Eden disappears during calm fronts; "luck" keeps saving convoys/cities. Aldous suspects, Lysette feels the pattern repeat. | LOCKED |
| BRV-008 | Arc 7-9 | Lysette's proof attempts fail | Lysette tries to prove Eden is connected to the shadow: stakeout fails (Eden called away), witness dies/vanishes, timeline almost matches but one alibi remains, Felix refuses to expose without proof, Aldous blocks access "for safety". Each failure makes her doubt herself, not Eden's strangeness. | LOCKED |
| BRV-009 | Arc 9-10 | Emotional near-confession | Lysette corners Eden with a soft question, not accusation. Eden almost confesses; he imagines her pain and freezes. He chooses distance. Lysette feels rejected from the truth. | LOCKED |
| BRV-010 | Arc 11 pre-reveal | Malgros pressure | Malgros' layered plan forces public chaos. Lysette is in danger; Eden sees the cost of silence become blood. | LOCKED |
| BRV-011 | Arc 11 reveal | All cards open | Eden reveals himself as Black Reaper to stop the massacre. All cards open: Black Reaper identity, 13th Vigil leadership, years of secret missions, absences, hidden scars, and the link to the Corentin execution chain. | LOCKED |
| BRV-012 | Arc 11 aftermath | Lysette's anger (trust, not Corentin) | Lysette is angry because Eden hid this for years and never gave her the choice to stand with him. Her anger is controlled, sharp, adult: "I could have carried it with you. You just didn't trust me." | LOCKED |
| BRV-013 | Arc 11 aftermath | Eden breaks | Eden is desperate/conflicted, not defensive. He admits he feared hurting Lysette. He does not know why seeing Lysette hurt makes something crack inside him. He can only say he was wrong to decide alone. | LOCKED |
| BRV-014 | Arc 11 aftermath | No clean fix | Lysette does not forgive instantly. She still does her duty and protects people. The distance hurts both. Trust rebuild starts through actions in later arcs. | LOCKED |

### 2.6C Corentin at Reveal (DECIDED A2)
| ID | Decision | Detail | Status |
|---|---|---|---|
| CCT-001 | A2 chosen (modified) | Before Arc 11 Lysette knows Corentin truth and why 13th Vigil had to kill him. She does NOT connect Black Reaper/13th Vigil leader to Eden. Clues point to Eden but fail to prove. At Arc 11 reveal all cards open. Lysette's anger = secrecy/trust, not Corentin. | LOCKED (owner 2026-12-30) |
