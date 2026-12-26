# Active Canon Locks (READ BEFORE WRITING)
Kind: RECORD | Owns: active lock summary | Not here: canon facts -> input/bible/; chapter prose -> output/chapters/

Kind: RULE
Status: active
Purpose: Short list of locks that must be followed so nothing is missed or contradicted. This is not a replacement for bible/world-lock; it is the mandatory entry point.

## How to use (required)
- Before drafting a chapter: read this file + the relevant bible/world-lock sections.
- If a rule is used in a chapter: show it naturally in prose (not only in documents).
- If a rule cannot be shown yet: record it in `locked-rule-trace.md` as a gap; do not pretend it appeared.
- Do not guess facts. Verify first.

## Character (do not invent)
- Eden Wystan Wren = Eden Wren, 18, Year 5, Hallowcrest, relative of Great Family Wren, not the main heir.
- Lysette Hollen, 18, Year 5 (discipline committee leader / prefect).
- Rowan Tallis, Clara Belmont, Felix Ashford, Piers Lund, Mira Dosh, Tomas Hine: 18, Year 5 (check `input/bible/characters.md` for role/detail).
- Do not renumber age/year/rank/family name.
- Eden and Lysette first meet/converse on the rooftop in CH1. No pre-CH1 meeting, no pre-CH1 handkerchief-memory flashback. (CR-7375)

## Storage / Vault (LOCKED)
- Vault Card = wide storage system; only Aiwa-spark users. Categories: Item / Weapon / Armor / Spirit / etc. Call by category.
- Spirit Vault Card: can store spirit/soul/body (Eden's case: unique, can be released again). Usually spirit beast cannot be stored in normal vault card.
- Eden (secret): can store living body in Vault Card; human/spirit beast; functionally unlimited, but use sparingly to avoid repetition.
- Vacuss Door / Sepiroth Gate = Eden's access to Heaven Vault (Liora built from Sepiroth technology) and the Gate to Sepiroth. Only Eden. Not a Vault Card category.
- Exa, Inead, Corvine, Umra have Eden-only storage access (do not blur with other characters' access).
- In Arc 0/1, show Vault Card use naturally at least once when relevant (without lore dump).
- Name collision note: Eden's spirit beast is [Corvine] (Door-bound, secret). House Corvine / Varin Corvine is a separate antagonist noble line in Arc 1. Keep context explicit in prose to avoid confusion.

## Gear / Scene (LOCKED)
- Naming format (LOCKED): nama pillar/karakter/dewa JANGAN pakai bracket `**[Name]**`. Bracket `**[Name]**` hanya untuk named weapon/item/armor/spirit-beast/technique/jurus/magic/Aevaseed/Unbind/Overbloom. Vesk/Gorrath/Mirelle/Nihl = Pillar/karakter (bukan spirit beast), jadi tanpa bracket. Corvine = spirit beast Eden (pakai bracket saat dipanggil/nama gear-spirit).
- Eden lance [Exa]: no built-in shield mode. Exa can form wing/guard (defense) but wings are not for flying; wings fold to the back when moving.
- Eden sword [Inead]: Divine Sepiroth. Main function: copy item that exists in Heaven Vault and manifest 1 copy + 1 effect (law/ability/buff) per manifest; not living/soul. Summon via Vacuss Door/Heaven Vault context, not generic Vault Card.
- Lysette dual handguns [Rill] + [Tollis].
- Armor = full body armor (metal/plate) that covers the body (not a modern vest).

## World / Tech
- Aevum + 1980+ mana engineering. No microchip, no digital computer, no internet, no mobile phone, no satellite, no rocket, no nuke, no space travel.
- Do not make other characters a Vessel/other Aevaseed (locked: Eden only).

## Gates / Release (LOCKED)
- Before production (drafting/preflight) and after production (QA/release): run `python tools/canon_check.py`, `python tools/calendar_check.py`, and `python tools/validate.py <range>`.
- `canon_check` and `calendar_check` must be 0 errors AND 0 warnings/other.
- `validate` must be 0 errors AND 0 warnings. If any warning/error remains, fix it immediately before continuing.
- No warning is allowed in release files. Before export/upload release, ensure all gates above are green (0 warning).

## Style/Story locks
- "Subtle power in daily life" (ch01): power/gear shown through small action, not declaration.
- "Character cost" (ch01): every important action has a small cost/risk.
- "No harem / No explicit / Consent clear".
- Arc 1: Eden carries out 13th Vigil missions (hunt Veil/impersonators); show mission method and fights with Void Pillar/Void Knight team.
- 11 wars/war-scenes spread across Arc 0-20 (total 21 arcs); WAR-001 S (Arc 0, CH-004), WAR-002 S (Arc 1, CH-011).
- Final boss Arc 19 = Ulmereth/Hollow Sovereign. Melsche is not a villain.

## Quick reference
- `novels/the-thirteenth-knight-holds-every-sword/input/rules/world-lock.md`
- `novels/the-thirteenth-knight-holds-every-sword/input/bible/characters.md`
- `novels/the-thirteenth-knight-holds-every-sword/input/bible/equipment.md`

## Writing quality / anti-filler (LOCKED)
- Dilarang filler untuk mengejar wordcount. Jika kurang kata, tambah substansi: aksi, konsekuensi, fakta kanon, keputusan, emosi konkret, atau detail scene yang matter.
- Karakter yang muncul harus punya Aevaseed/weapon/armor/ability yang jelas secara natural (tanpa lore dump). Saat fight/mission, tunjukkan jurus/ability nyata.
- Eden (private/vigil/no-witness only): jangan jeda Exa terlalu jauh; pakai Inead lebih sering; gunakan [Gold Bolt] sebagai serangan jarak jauh saat relevan; gunakan [Shadow Reach] saat relevan. Gear secret tetap tidak dipakai di depan saksi publik.
