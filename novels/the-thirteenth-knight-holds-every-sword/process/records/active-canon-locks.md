# Active Canon Locks (READ BEFORE WRITING)
Kind: RECORD | Owns: active lock summary (derived pointer) | Not here: full canon -> process/records/master-canon.md
Status: DERIVED from master-canon.md v1.1 (2026-12-27). Do not hand-edit canon facts; update master-canon.md then sync.

## How to use (required)
- Before drafting a chapter: read this file + `process/records/master-canon.md` relevant sections + derived rules in `input/rules/`.
- If a rule is used in a chapter: show it naturally in prose (not lore dump).
- If a rule cannot be shown yet: record it in `locked-rule-trace.md` as a gap; do not pretend it appeared.
- Do not guess facts. Verify first.

## Character (do not invent)
- Eden Wystan Wren = Eden Wren, 18, Year 5, Hallowcrest, relative of Great Family Wren, not the main heir.
- Lysette Hollen, 18, Year 5 (discipline committee leader / prefect).
- Rowan Tallis, Clara Belmont, Felix Ashgrove, Piers Lund, Mira Dosh, Tomas Hine: 18, Year 5 (check master-canon.md / archived bible for role/detail).
- Do not renumber age/year/rank/family name.
- Eden and Lysette first meet/converse on the rooftop in CH1. No pre-CH1 meeting, no pre-CH1 handkerchief-memory flashback. (CR-7375)

## Naming / Brackets (LOCKED)
- `**[Name]**` only for named weapon/item/armor/spirit-beast/technique/move/magic/Aevaseed/Unbind/Overbloom.
- Character/pillar/deity names NO brackets. Vesk/Gorrath/Mirelle/Nihl = Pillar/character (no brackets). Corvine = Eden's spirit beast (brackets when named).
- Aevaseed/Unbind/Overbloom first appearance: `[Name]` (Meaning). Aevaseed 1 word; Unbind 2 words contains Aevaseed name; Overbloom 3 words contains Aevaseed name; all unique/non-generic.

## Power System (LOCKED)
- Aevum v5 direction: Aevaseed = formless inner anchor (main axis). Call = action. Conduit = weapon/armor/spirit/item/interface/body method.
- Eden 3 Aevaseeds: [Noctyrr] (Void Door), [Arkheva] (Heavens Gate), [Corvalis] (Heart Lock).
- Eden Unbind/Overbloom (locked): Noctyrr Veythrun / Noctyrr Veythrun Solveth; Arkheva Seraphar / Arkheva Seraphar Caelvoss; Corvalis Asterlock / Corvalis Asterlock Latchyr.
- No permanent per-use price. Cost = mana/stamina/focus/Chill/collateral/cooldown/radius etc.
- Power evolution every 4 arcs for all main characters.
- Hushborn power system = Hollowbrand.

## Storage / Vault (LOCKED)
- Vault Card = Aiwa-spark access to Heaven Vault. Usable by all Aiwa-spark fighters (not Eden-only).
- Hard Zerphinia-only: only Zerphinia mana-metal items can be stored/summoned via Vault Card/Heaven Vault.
- No living/perishable/soul-bound/person/beast.
- Eden (secret): can store living body in Vault Card; human/spirit beast; functionally unlimited, but use sparingly to avoid repetition.
- Noctyrr Gate = Eden's void-door access through Noctyrr. Sepiroth Gate = gate to Sepiroth. Only Eden. Not a Vault Card category.
- Exa, Inead, Corvine, Umra have Eden-only storage access (do not blur with other characters' access).
- In Arc 0/1, show Vault Card use naturally at least once when relevant (without lore dump).

## Gear / Scene (LOCKED)
- Eden lance [Exa]: Relic of Melsche (Eden unaware until awakening). No built-in shield mode. Exa can form wing/guard (defense) but wings are not for flying; wings fold to the back when moving.
- Eden sword [Inead]: Relic of Sepiroth (Eden unaware until awakening). Copies item that exists in Heaven Vault and manifests 1 copy + 1 effect (law/ability/buff) per manifest; not living/soul. Summon via Noctyrr Gate/Heaven Vault context, not generic Vault Card.
- Lysette dual handguns [Rill] + [Tesk].
- Armor = full body armor (metal/plate) that covers the body (not a modern vest).

## Dragon Armor / Relic (LOCKED)
- Mechanical dragon armor: Arc 17+ only. Max 300 seconds. Requires pact/agreement with host AND recovered Sovereign relic.
- Relic can be weapon/armor/item (not core-only). Relic has special power without host; far stronger with rightful host.
- OPN-017: Kaurveth redemption path -> host/will moves to Felix after defeat (details drafted in master-canon.md).

## World / Tech
- Aevum + 1980+ mana engineering. No microchip, no digital computer, no internet, no mobile phone, no satellite, no rocket, no nuke, no space travel.
- Do not make other characters a Vessel/other Aevaseed (locked: Eden only).

## Gates / Release (LOCKED)
- Before/after production: run `python tools/canon_check.py`, `python tools/calendar_check.py`, and `python tools/validate.py <range>`.
- canon_check/calendar_check must be 0 errors AND 0 warnings.
- validate must be 0 errors AND 0 warnings.
- No warning in release files.

## Style/Story locks
- "Subtle power in daily life" (ch01): power/gear shown through small action, not declaration.
- "Character cost" (ch01): every important action has a small cost/risk.
- "No harem / No explicit / Consent clear".
- Arc 1: Eden carries out 13th Vigil missions (hunt Veil/impersonators); show mission method and fights with Void Pillar/Void Knight team.
- 11 wars/war-scenes spread across Arc 0-20 (total 21 arcs); WAR-001 S (Arc 0, CH-004), WAR-002 S (Arc 1, CH-011).
- Final boss Arc 19 = Ulmereth/Hollow Sovereign. Melsche is not a villain.

## Anti-Filler / Clarity (LOCKED)
- No filler to chase wordcount. Add substance (action, consequence, canon fact, decision, concrete emotion, scene detail).
- Characters who appear must have Aevaseed/weapon/armor/ability shown clearly and naturally. During fight/mission, show real moves/abilities.
- Eden (private/vigil/no-witness only): do not leave Exa unused for too long; use Inead more often; use [Gold Bolt] as ranged attack when relevant; use [Shadow Reach] when relevant. Secret gear must never be used in front of public witnesses.

## Quick reference
- `process/records/master-canon.md` (SOURCE OF TRUTH)
- `process/records/master-plan.md`
- `input/rules/world-lock.json` (derived)
- `input/rules/reveal-guard.json` (derived)
