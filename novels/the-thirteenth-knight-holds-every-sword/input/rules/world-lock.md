# World Lock (Aevum v4 rebuild)
Kind: RULE | Owns: world lock rules | Not here: story prose
> DERIVED/REFERENCE NOTE (2026-12-27): master-canon.md is the single canon source. This file is a human-readable mirror for tools/workflow; when conflict exists, master-canon wins and this file must be synced.
Code: RUL-001
Single world-rule source. Conflicts: this file wins for locks.

## 1) Structure
- Arc 0-20 (21 arcs total), max 1000 chapters; chapter count follows the arc (not fixed per arc).
- Final boss Arc 19: Ulmereth/Hollow Sovereign. Melsche is not a villain (Melsche bukan villain).
- War/war-scenes exist in Arc 0-4.
- Old pre-reset chapters are archived. Rebuild starts again from Arc 0.

## 2) Aevum Power System
- Use Aevum (TRM/SYS): Aevaseed, mana, aura, Unbind (2 words), Overbloom (3 words).
- "Tenet" is removed as a term; use Trait/Aevaseed manifestation.
- Public tiers: Common, Rare, Special, Relic, Legendary, Epic, Mythic, Divine.
- All armor is full-body plate (including cloak/hood/robe), 1-beat apply, ash-blight protection.
- Spirit remains: 1 person 1 spirit, base + max 2 modes.

## 2b) Tech Lock (Elysmar = 1980 + mana engineering)
- Technology equivalent to Earth 1980 + mana engineering: cars, buses, trucks, trams, veinline trains, limited planes/mana-aircraft, ships, telephones, radio, television, typewriters, elevators, concrete/steel, mana lamps, limited firearms.
- No microchip, no modern digital computer, no internet/mobile/smartphone, no satellite, no space rocket, no nuclear weapons, no space travel.
- Mana fields disturb gunpowder/fine circuits; firearms/cannons do not end wars because of aura/wards/Pale/Choir.

## 2c) Storage / Vault Lock
- Noctyrr Gate (Eden's Void Door) = Eden-exclusive power. Not a Vault Card.
- Sepiroth Gate (Eden's Heaven Vault Ark Gate) = Eden-exclusive power. Not a Vault Card.
- Exa, Inead, Corvine, Umra are stored in Eden-exclusive storage (Noctyrr Gate/Sepiroth Gate per function).
- Inead via Sepiroth Vault. Sepiroth Vault = Sepiroth-exclusive vault inside Ark Heaven Vault.
- Stillwater = spirit dimension. A spirit soul already contracted to a human may return to Stillwater, but the spirit's mechanical body must remain stored in Heaven Vault.
- Vault Card is used for Heaven Vault access. Vault Card categories: Item Vault Card, Weapon Vault Card, Armor Vault Card, Spirit Vault Card, etc. (by content/access type).
- Spirit Vault Card: summons the spirit soul from Stillwater + the spirit's mechanical body from Heaven Vault at the same time.
- Item/Weapon/Armor/Spirit must not be stored outside the valid storage system (Vault Card/Heaven Vault or recorded Eden-exclusive storage).

## 3) Eden
- 3 Aevaseeds: Noctyrr (B, Melsche legacy), Arkheva (C, Sepiroth), Corvalis (W, Eden).
- [Exa] Divine relic: Wing Guard block/hold only; cannot move freely while wings are out; fold to lance to move.
- [Inead] Divine relic Sepiroth conduit: copy an item that exists in Heaven Vault + manifest 1 copy + 1 effect; cannot copy living beings/souls; copy is temporary.
- Vault Card only for humans with Aiwa-spark; Veil/Hushborn fail -> ash-frost.
- Noctyrr radius starts at 1 km, can grow per arc (cap 30 km), needs shadow; clean light disrupts.

## 4) Battle/Chapter Rules
- Chapter min 2500 words, max 4000 (no padding).
- Battle scene min 400 words, no max.
- 1 chapter may contain multiple battles.
- Every card must include: plot, battle plan, ability activation, romance progress, comedy beat, horror/mystery beat, heart-touching moment, aftermath/cost, disclosure level, progression log (battle/character).
- Worldbuilding per chapter: 1 required World Slice (domain, slice, delivery, Known->New). 70/30 action vs world detail. Rotate domains; do not repeat already-paid facts. Staged reveal (show first, explain later).
- Clarity: each battle has active A moment, effect X, limit Y, enemy counters Z.
- Valid victory: kill/retreat/rescue/secure evidence/delay/seal.
- Progression log required: every battle scene records power level/state of involved characters (before->after), gain/improvement, and cost/limit. No battle with zero progress.

## 5) Story Rules
- Close 3rd past, one POV per scene.
- No harem, no explicit, consent clear.
- All main pairs have romance progress card.
- Comedy/horror/character development must stay balanced (not battle-only).
- Heart-touching moment required per arc.

## 6) Safety/Canon Locks
- Veil non-public; no Veil inside guarded school grounds (unless explicitly redefined later).
- Do not expose Thirteenth/identity secrets earlier than reveal ladder.
- Melsche is not a villain (Melsche bukan villain).
- Register ID required for new input/plan/canon (CR).

## 7) Migration
- Execute MIG-001..010 (see aevum-plan/story-arc-overhaul-v4-execution-prep.md) before drafting.
- Full details: process/records/aevum-plan/*.

## 24. Canon Status Register
- Canon status source: `process/records/canon-register.jsonl` (append-only CR) + `process/records/canon-register.md` (summary).
- Every new input/record must have a CR (`tools/register_input.py`).
- If status conflicts, the latest active CR note + active canon/bible/rules files win; archive records must not override active canon.
- A CR that is no longer valid must be marked superseded by a new CR (do not delete history).

## Dialogue formatting
- Every sentence/line that starts with dialogue (`"..."`) must be its own paragraph line.
- Do not mix narration and dialogue in the same paragraph when the dialogue starts a new sentence.
- Narration after dialogue goes on a new paragraph line.
- If two or more dialogue sentences/turns appear back-to-back in the same block (e.g. `"..." "..."` or `"..." "..." "..."`), split every dialogue sentence onto its own paragraph line. Three in a row = three separate lines.
- If a dialogue line ends with ellipsis and is immediately followed by another dialogue line, the next dialogue line must still be on its own paragraph line.
- Scene break symbol `* * *` must stand alone on its own line (centered in export/render; keep as `* * *` in markdown source).
- Applies to all chapters, including revised older chapters.

## Vault Card / weapon carry (no public idle carry)
- Weapons, shields, armor, and combat gear are stored in Heaven Vault via typed Vault Cards (Item/Weapon/Armor/Spirit). Do not mix card types (shield = Armor Vault Card, spear/rifle/pistol/knife = Weapon Vault Card, supplies/tools = Item Vault Card).
- Do not show characters carrying weapons/armor visibly in public or normal campus/city scenes when not in active use. They should summon via Vault Card (seal word + one free hand) when needed and return after use when appropriate.
- Never write physical storage language that conflicts with vault dimension (no locker/rack/case as storage source). A carried case/bag is only for mundane non-vault items.
- Exception only when canon states it explicitly (e.g. Felix carries [Nera] on his back on night watch). Do not generalize exceptions.

## Aevum v4 on-page clarity (Arc 0+)
- Use Aevum v4 terms on page: Aevaseed, mana, aura, Wrought, Convey, Bastion, Unbind (2 words), Overbloom (3 words). Do not use "Tenet" on page.
- Aevaseed = the inner seed/root in a person. Trait = how that Aevaseed manifests in behavior/use (not a decorative title). Mana = fuel projected outward. Aura = inward pressure/control.
- Before Arc 3, readers must understand this system from shown scenes (not lore dump): include clear Aevaseed+trait beats in early arcs and repeat naturally in action/training/medical/command scenes.
- Main-cast Year 5 characters may be skilled with mana/aura and their known trait basics, but Unbind/Overbloom remain rare earned breakthroughs (not default). Do not stage Unbind/Overbloom before canon window.
- When showing a trait use, make cause/effect visible (what the character does, what changes, what it costs). Name only canon-established trait labels; do not invent new trait names.


## Name formatting (weapons/items/armor/spirits/techniques/magic/Aevaseed/Unbind/Overbloom)
- Every named weapon, item, armor, spirit, technique/jurus, magic/Tenet power name, Aevaseed name, Unbind name, and Overbloom name MUST be written in square brackets and bold: **[Name]**.
- Apply to all on-page name uses (including Aevaseed names, spirit names, Unbind names, Overbloom names). Do not leave these names as plain text.
- Do not double-wrap names that already have brackets/bold.
- Common words used as ordinary text are not formatted unless they are the actual named technique/magic/Aevaseed/Unbind/Overbloom reference in context.

## Chanting formatting
- Every chanting line (magic chant, Unbind chant, or any chant/incantation) MUST be: one sentence per line, **_italic and bold_**.
- Do not put two chant sentences on the same line. Do not put chant inline with narration on the same paragraph line.
- Use markdown `**_..._**` (bold+italic) for chant lines.

## Academy teaching limit
- An academy teacher may teach at most 2 subjects, and those subjects must be related (same domain). No teacher teaches many unrelated subjects.

## Capitalization of special terms/glossary
- Capitalize special Anogen/world terms and glossary concepts when used as named terms: **Aevaseed**, **Trait** (when referring to Aevaseed Trait), **Aevum Doctrine**, **Field Law**, **Unbind**, **Overbloom**, **Wrought**, **Convey**, **Bastion**, **Vault Card**, **Item/Weapon/Armor/Spirit Vault Card**, **Vault Gate**, **Noctyrr Gate**, **Sepiroth Gate**. 
- Do not leave these as lowercase (`aevum doctrine`, `field law`, `vault card`) when they refer to the named concept.
- Keep ordinary common nouns lowercase unless they are a named term.
