# Locked Rule Trace
Kind: RECORD | Owns: locked-rule trace evidence | Not here: canon facts

Kind: RULE
Status: active
Purpose: Track locked canon rules so they appear in cards/records/prose. Prevents "exists in docs but missing in story".

## Status values
- `locked` = active rule, not scheduled to appear yet
- `planned` = scheduled in a specific chapter/scene
- `shown` = already appears naturally in prose
- `gap` = should have appeared / opportunity missed (needs fix)

## Trace

| Rule ID | Rule (summary) | Source | Target/Scope | Status | Evidence / Note |
|---|---|---|---|---|---|
| LR-001 | Vault Card categories (Item/Weapon/Armor/Spirit) + Aiwa-spark only; call by category | world-lock/systems (CR-7343/7344) | Arc 0+ (when taking/storing gear/item) | shown (Arc 0) | CH-002: Armor/Item/Weapon Vault Card + Aiwa-spark/category explanation. CH-003: Item Vault Card. CH-004: Armor+Item. CH-005: personal Item Vault Card vs evidence locker. CH-006: Item Vault Card. CH-008: Armor/Item/Weapon. CH-009: mana/aura cost (use context). Reader-clarity pass 2026-12-22. |
| LR-002 | Noctyrr Gate / Sepiroth Gate are Eden-exclusive; not Vault Card; Exa/Inead/Corvine/Umra are Eden-exclusive storage | world-lock/systems (CR-7343/7344) | When Eden uses exclusive storage (Arc 1+ / when relevant) | planned | Do not show before natural moment; never mislabel as Vault Card. |
| LR-003 | Stillwater (soul) + Heaven Vault mechanical body; Spirit Vault Card summons soul+body | world-lock/systems (CR-7343/7344) | When spirit is summoned/stored (Corvine/Eden relevant arc) | planned | Not yet in Arc 0. |
| LR-004 | No-guess fakta karakter (umur/year/rank/nama/relasi) | CR-7351/CR-7359 | All chapters/record | shown (rule) / past gap fixed | Insiden: Eden sempat ditulis 17/Year 5 and Lysette 16/Year 4 di record (salah). Already diperbaiki ke 18/Year 5 per bible. Insiden: CH-002..04 sempat pakai surname salah (Piers Lowen/Mira Solenne/Tomas Varr/Felix Ardent) -> diperbaiki ke Lund/Dosh/Hine/Ashford (2026-12-22). Required verifikasi before tulis. |
| LR-005 | Tech 1980+mana; no microchip/PC modern/internet/HP/satelit/roket/nuklir | world-lock (CR-7314/7336) | All chapters | shown (ongoing) | Cek when QA; canon_check/era guard membantu. |
| LR-006 | World Slice required + ditulis di summary/plotline/beat sheet | CR-7346/7347/7360 | All chapters | shown | CH-001..CH-010 punya `world:` di summary/outline and index beat sheet. |
| LR-007 | Progression log required per battle | CR-7338/7339/7340 | All battle chapter | shown (Arc 0) | Ledger Arc 0 diisi. |
| LR-008 | canon_check ERROR => fix immediately | CR-7358 | All kerja | shown (rule) | Required before lanjut. |
| LR-009 | Terminologi mana/aura (bukan istilah old) | CR-7366 | All teks aktif | shown (Arc 0) | Global rename + CH-002/4/8/9 diperjelas; not exists sisa istilah old. |
| LR-010 | Unbind/Overbloom do not disebut Arc 0 | CR-7365/7367 | Arc 0 | shown (rule) | CH-002 dibersihkan; muncul nanti Arc 2-3. |

| LR-011 | Corvine (black mechanical horse spirit, Door-bound Eden) mulai dipakai Eden for misi 13th Vigil; still rahasia publik | CR-7373, world-lock/creatures | Arc 2 CH-055+ (early-to-mid) | planned | Owner request Arc 2 #1. Must muncul natural (mounted mission beat), not retcon cameo Arc 1. |
| LR-012 | Cerita Arc 2 berkembang mulus from Arc 1 (no hard cut/disconnect) | CR-7373 | Arc 2 CH-055 opening onward | planned | Owner request Arc 2 #2. Bridge aftermath CH-054 (gate sealed, biaya/trauma, squad alive) ke hook inheritance docket. |
| LR-013 | Eden combat variety required: rotasi kemampuan (Exa lance, shadow/Noctyrr, Corvine mounted, Sepiroth/Vault contact limited, unarmed restraint, command/tactics, aura/mana sensing, Exa wing-block hold) — hindari monoton | CR-7373, combat canon | Arc 2 all battle chapters | planned | Owner request Arc 2 #3. Every battle still A/X/Y/Z + progression log. |
| LR-014 | Mulai interaksi Eden with Sepiroth and Melsche (Tutor/remnant echo Emperor Melsche; canon-safe, bukan villain retcon) | CR-7373, characters/world canon | Arc 2 | planned | Owner request Arc 2 #4. Jaga batas pengetahuan/scene (dream/void/Vault context). |
| LR-015 | Mulai interaksi Eden with Duke Argentine and keluarga Argentine | CR-7373, characters canon | Arc 2 | planned | Owner request Arc 2 #5. Jaga identitas publik Eden Wren still rahasia; interaksi can via surat/parcel/household/private context sesuai canon. |

## Aturan update
- When exists rule canon new (CR aktif): tambah row di tabel this.
- When chapter draft: tandai `planned`/`shown` + evidence (chapter/scene).
- When QA: cek row `gap` that relevan with scope chapter.
