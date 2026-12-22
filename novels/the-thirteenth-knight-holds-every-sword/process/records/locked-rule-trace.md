# Locked Rule Trace
Kind: RECORD | Owns: locked-rule trace evidence | Not here: canon facts

Kind: RULE
Status: active
Purpose: Melacak rule canon yang dikunci agar muncul di card/record/prose. Mencegah "ada di docs tapi hilang di cerita".

## Status values
- `locked` = rule aktif, belum dijadwalkan tampil
- `planned` = dijadwalkan di chapter/scene tertentu
- `shown` = sudah muncul natural di prose
- `gap` = seharusnya/sudah sempat ada peluang tapi belum muncul / terlewat (perlu perbaikan)

## Trace

| Rule ID | Rule (ringkas) | Source | Target/Scope | Status | Evidence / Note |
|---|---|---|---|---|---|
| LR-001 | Vault Card kategori (Item/Weapon/Armor/Spirit) + Aiwa-spark only; panggil sesuai kategori | world-lock/systems (CR-7343/7344) | Arc 0+ (saat ada ambil/simpan gear/item) | shown (Arc 0) | CH-002: Armor/Item/Weapon Vault Card + penjelasan Aiwa-spark/kategori. CH-003: Item Vault Card. CH-004: Armor+Item. CH-005: Item Vault Card pribadi vs evidence locker. CH-006: Item Vault Card. CH-008: Armor/Item/Weapon. CH-009: biaya mana/aura (konteks pakai). Reader-clarity pass 2026-12-22. |
| LR-002 | Vacuss Door / Sepiroth Gate eksklusif Eden; bukan Vault Card; Exa/Inead/Corvine/Umra storage eksklusif Eden | world-lock/systems (CR-7343/7344) | Saat Eden pakai storage eksklusif (Arc 1+ / saat relevan) | planned | Jangan tampil sebelum momen natural; jangan salah sebut sebagai Vault Card. |
| LR-003 | Stillwater (jiwa) + Heaven Vault body mekanik; Spirit Vault Card panggil jiwa+body | world-lock/systems (CR-7343/7344) | Saat spirit dipanggil/disimpan (Corvine/Eden arc relevan) | planned | Belum saatnya di Arc 0. |
| LR-004 | No-guess fakta karakter (umur/year/rank/nama/relasi) | CR-7351/CR-7359 | Semua chapter/record | shown (rule) / past gap fixed | Insiden: Eden sempat ditulis 17/Year 5 dan Lysette 16/Year 4 di record (salah). Sudah diperbaiki ke 18/Year 5 per bible. Insiden: CH-002..04 sempat pakai surname salah (Piers Lowen/Mira Solenne/Tomas Varr/Felix Ardent) -> diperbaiki ke Lund/Dosh/Hine/Ashford (2026-12-22). Wajib verifikasi sebelum tulis. |
| LR-005 | Tech 1980+mana; no microchip/PC modern/internet/HP/satelit/roket/nuklir | world-lock (CR-7314/7336) | Semua chapter | shown (ongoing) | Cek saat QA; canon_check/era guard membantu. |
| LR-006 | World Slice wajib + ditulis di summary/plotline/beat sheet | CR-7346/7347/7360 | Semua chapter | shown | CH-001..CH-010 punya `world:` di summary/outline dan index beat sheet. |
| LR-007 | Progression log wajib per battle | CR-7338/7339/7340 | Semua battle chapter | shown (Arc 0) | Ledger Arc 0 diisi. |
| LR-008 | canon_check ERROR => fix immediately | CR-7358 | Semua kerja | shown (rule) | Wajib sebelum lanjut. |
| LR-009 | Terminologi mana/aura (bukan istilah lama) | CR-7366 | Semua teks aktif | shown (Arc 0) | Global rename + CH-002/4/8/9 diperjelas; tidak ada sisa istilah lama. |
| LR-010 | Unbind/Overbloom jangan disebut Arc 0 | CR-7365/7367 | Arc 0 | shown (rule) | CH-002 dibersihkan; muncul nanti Arc 2-3. |

## Aturan update
- Saat ada rule canon baru (CR aktif): tambah row di tabel ini.
- Saat chapter draft: tandai `planned`/`shown` + evidence (chapter/scene).
- Saat QA: cek row `gap` yang relevan dengan scope chapter.
