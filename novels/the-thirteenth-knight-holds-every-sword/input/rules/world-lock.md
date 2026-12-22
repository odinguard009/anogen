# World Lock (Aevum v4 rebuild)
Kind: RULE | Owns: world lock rules | Not here: story prose
Code: RUL-001
Kind: RULE | Single world-rule source. Conflicts: this file wins for locks.

## 1) Structure
- Arc 0-20 (21 arc), max 1000 chapter, chapter count mengikuti arc (tidak fixed per arc).
- Final boss Arc 19: Ulmereth/Hollow Sovereign. Melsche bukan villain.
- War/war-scene ada di Arc 0-4.
- Bab-bab lama pra-reset diarsipkan. Rebuild mulai ulang dari Arc 0.

## 2) Aevum Power System
- Pakai Aevum (TRM/SYS): Aevaseed, mana, aura, Unbind (2 kata), Overbloom (3 kata).
- Tenet dihapus sebagai istilah; gunakan Trait/manifestasi Aevaseed.
- Tier publik: Common, Rare, Special, Relic, Legendary, Epic, Mythic, Divine.
- Semua armor full-body berplate (termasuk cloak/hood/robe), apply 1 beat, proteksi ash-blight.
- Spirit tetap: 1 orang 1 spirit, base + max 2 mode.

## 2b) Tech Lock (Elysmar = 1980 + mana engineering)
- Teknologi setara Bumi 1980 + mana engineering: ada mobil, bus, truk, tram, kereta veinline, pesawat/mana-aircraft terbatas, kapal, telepon, radio, televisi, mesin tik, elevator, beton/baja, lampu mana, senjata api terbatas.
- Tidak ada microchip, komputer digital modern, internet/HP/smartphone, satelit, roket antariksa, nuklir, atau space travel.
- Mana field mengganggu serbuk mesiu/sirkuit halus; senjata api/meriam tidak mengakhiri perang karena aura/wards/Pale/Choir.

## 2c) Storage / Vault Lock
- Vacuss Door (Eden's Void Door) = kekuatan eksklusif Eden. Bukan Vault Card.
- Sepiroth Gate (Eden's Heaven Vault Ark Gate) = kekuatan eksklusif Eden. Bukan Vault Card.
- Exa, Inead, Corvine, Umra tersimpan di storage eksklusif Eden (Vacuss Door/Sepiroth Gate sesuai fiturnya).
- Inead via Sepiroth Vault. Sepiroth Vault = vault khusus eksklusif Sepiroth, berada di dalam Ark Heaven Vault.
- Stillwater = dimensi spirit. Jiwa spirit yang sudah dikontrak manusia bisa pulang ke Stillwater, tapi tubuh mekanik spirit tetap harus tersimpan di Heaven Vault.
- Vault Card digunakan untuk akses Heaven Vault. Kategori Vault Card: Item Vault Card, Weapon Vault Card, Armor Vault Card, Spirit Vault Card, dll (sesuai jenis isi/akses).
- Spirit Vault Card: memanggil jiwa spirit dari Stillwater + tubuh mekanik spirit dari Heaven Vault secara bersamaan.
- Item/Weapon/Armor/Spirit tidak disimpan sembarangan di luar sistem storage yang sah (Vault Card/Heaven Vault atau storage eksklusif Eden yang tercatat).

## 3) Eden
- 3 Aevaseed: Noctyrr (B, Melsche legacy), Arkheva (C, Sepiroth), Corvalis (W, Eden).
- [Exa] Divine relic: Wing Guard block/hold only; tidak bisa bergerak bebas saat wing keluar; fold ke lance untuk bergerak.
- [Inead] Divine relic Sepiroth conduit: copy item ada di Heaven Vault + manifest 1 copy + 1 efek; tidak copy makhluk hidup/jiwa; copy sementara.
- Vault Card hanya manusia ber-Aiwa-spark; Veil/Hushborn gagal -> ash-frost.
- Noctyrr radius mulai 1 km, bisa bertambah per arc (cap 30 km), butuh shadow; clean light ganggu.

## 4) Battle/Chapter Rules
- Chapter min 2500 kata, max 4000 (no padding).
- Battle scene min 400 kata, tanpa max.
- 1 chapter boleh multi-battle.
- Setiap card wajib: plot, battle plan, ability activation, romance progress, comedy beat, horror/mystery beat, heart-touching moment, aftermath/cost, disclosure level, progression log (battle/karakter).
- Worldbuilding per chapter: 1 World Slice wajib (domain, slice, delivery, Known->New). 70/30 aksi vs detail dunia. Rotasi domain; jangan ulang fakta yang sudah terbayar. Staged reveal (tunjukkan dulu, jelaskan belakangan).
- Clarity: tiap battle punya momen A aktif, efek X, limit Y, musuh balas Z.
- Victory valid: kill/retreat/rescue/secure evidence/delay/seal.
- Progression log wajib: setiap adegan battle mencatat level/state kekuatan karakter yang terlibat (sebelum->sesudah), gain/peningkatan, dan cost/limit. Tidak ada battle yang nihil progres.

## 5) Story Rules
- Close 3rd past, satu POV per adegan.
- No harem, no explicit, consent clear.
- Romance semua pair utama punya progress card.
- Comedy/horror/character development wajib seimbang (bukan battle-only).
- Heart-touching moment wajib per arc.

## 6) Safety/Canon Locks
- Veil non-public; no Veil inside guarded school grounds (kecuali nanti didefinisikan ulang eksplisit).
- Jangan expose rahasia Thirteenth/identitas lebih awal dari reveal ladder.
- Melsche bukan villain.
- Register ID wajib untuk input/plan/canon baru (CR).

## 7) Migration
- Eksekusi MIG-001..010 (lihat aevum-plan/story-arc-overhaul-v4-execution-prep.md) sebelum drafting.
- Detail lengkap: process/records/aevum-plan/*.

## 24. Canon Status Register
- Sumber status canon: `process/records/canon-register.jsonl` (append-only CR) + `process/records/canon-register.md` (ringkasan).
- Setiap input/record baru wajib punya CR (`tools/register_input.py`).
- Jika ada konflik status, catatan CR terbaru yang `active` + file canon/bible/rules aktif menang; record arsip tidak boleh menimpa canon aktif.
- CR yang sudah tidak berlaku harus ditandai superseded oleh CR baru (jangan hapus riwayat).
