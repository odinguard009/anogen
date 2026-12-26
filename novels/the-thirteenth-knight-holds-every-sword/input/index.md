# Index (Aevum v4 Rebuild)
Kind: CONFIG | Owns: index input novel aktif | Not here: canon detail (lihat bible/rules/outline)
Code: INP-003

## Status
- RESET rebuild 2026-12-19. Chapter 1-100 old diarsipkan.
- Mulai ulang from Arc 0 (A0-P1).

## Kode Input (mudah dilacak)
| Kode | File | Isi |
|---|---|---|
| INP-001 | `input/novel.md` | Identitas novel |
| INP-002 | `input/brief.md` | Premis + fokus |
| INP-003 | `input/index.md` | Index this |
| INP-004 | `input/inbox.md` | Input new (required register CR) |
| INP-005 | `input/modules.json` | Module index |
| BIB-001..014 | `input/bible/*` | Premise, characters, systems, equipment, combat, world, timeline, groups, relationships, secrets, creatures, appearance, glossary, kits |
| OUT-001 | `input/outline/series.md` | Arc 0-20 map |
| RUL-001..007 | `input/rules/*` | World lock, guards, canon facts |
| STY-001..006 | `input/style/*` | Style pack, profile, audience, banned, capitalization, techniques |
| TPL-001..003 | `process/templates/*` | Chapter/battle/romance card |
| IDX-001..012 | `process/records/aevum-plan/*` | Aevum + Arc v4 plan |

## Aturan Produksi (jelas)
- Chapter min **2500 kata**, max 4000, no padding.
- Battle scene min **400 kata**. 1 chapter boleh multi-battle.
- Required in card: plot, battle plan, ability activation, romance progress, comedy beat, horror/mystery beat, heart-touching moment, aftermath/cost, disclosure level.
- No harem. No explicit. Consent clear.
- Final boss Arc 19 = Ulmereth. Melsche bukan villain.
- Every input new must punya CR ID: `python tools/register_input.py ...`

## Next
Beat sheet Arc 0 (A0-P1..P4) -> chapter cards -> drafting Arc 0.
