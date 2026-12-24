# Active Canon Locks (READ BEFORE WRITING)
Kind: RECORD | Owns: project record | Not here: canon facts -> input/bible/; chapter prose -> output/chapters/

Kind: RULE
Status: active
Purpose: Daftar ringkas lock yang wajib dipatuhi agar tidak terlewat/diarang. Ini bukan pengganti bible/world-lock; ini pintu masuk wajib.

## Cara pakai (wajib)
- Sebelum draft chapter: baca file ini + bagian bible/world-lock yang relevan.
- Jika rule dipakai di chapter: tunjukkan natural di prose (bukan cuma dokumen).
- Jika rule belum bisa ditunjukkan: catat di `locked-rule-trace.md` sebagai gap, jangan pura-pura sudah muncul.
- Dilarang menebak fakta. Verifikasi dulu.

## Karakter (jangan diarang)
- Eden Wystan Wren = Eden Wren, 18, Year 5, Hallowcrest, kerabat Great Family Wren, bukan pewaris utama.
- Lysette Hollen, 18, Year 5 (discipline committee leader / prefect).
- Rowan Tallis, Clara Belmont, Felix Ashford, Piers Lund, Mira Dosh, Tomas Hine: 18, Year 5 (cek `input/bible/characters.md` untuk role/detail).
- Jangan ubah umur/year/rank/nama keluarga.

## Storage / Vault (LOCKED)
- Vault Card = storage system luas; hanya yang punya Aiwa-spark. Kategori: Item / Weapon / Armor / Spirit / dll. Panggil sesuai kategori.
- Spirit Vault Card: menyimpan jiwa + body (mekanis) spirit bersamaan.
- Item/Armor/Spirit tidak disimpan sembarangan di luar storage sah.
- Vacuss Door (Eden Void Door) = pintu ruang hampa eksklusif Eden; bukan Vault Card.
- Sepiroth Gate (Eden Heaven Vault Ark Gate) = gerbang eksklusif Eden; bukan Vault Card.
- Exa / Inead / Corvine / Umra tersimpan eksklusif via storage Eden (Vacuss Door/Sepiroth Gate sesuai konteks).
- Inead via Sepiroth Vault (eksklusif Sepiroth), di dalam Ark Heaven Vault.
- Stillwater = dimensi spirit; jiwa spirit kontrak bisa pulang ke Stillwater, body mekanik tetap di Heaven Vault.
- Di prose: saat ada aksi ambil/simpan gear/weapon/armor/spirit/item, tunjukkan sistem storage yang benar.

## Tech / Era (LOCKED)
- 1980 + mana engineering: mobil/bus/truk/tram/kereta veinline/pesawat-mana terbatas/kapal/telepon/radio/televisi/mesin tik/elevator/beton-baja/lampu mana/senjata api terbatas.
- Dilarang: microchip, komputer digital modern, internet, HP, satelit, roket, nuklir, space travel. Mana field fouls powder/fine circuits.

## Aevum / Disclosure
- Aevaseed, mana, aura, Unbind (2 kata), Overbloom (3 kata). No "Tenet". No default permanent price.
- Disclosure timing: Arc 0 fokus Aevaseed/mana/aura dasar. **Jangan sebut Unbind/Overbloom di Arc 0** (terlalu dini). Mention Unbind/Overbloom nanti di Arc 2 atau 3 sebagai tahapan power berikutnya.
- Wrought/Convey/Bastion.
- Veil/Eden secret jangan bocor ke publik sebelum arc yang ditentukan.

## Gates / Release (LOCKED)
- Sebelum produksi (drafting/preflight) dan sesudah produksi (QA/release): jalankan `python tools/canon_check.py`, `python tools/calendar_check.py`, dan `python tools/validate.py <range>`.
- `canon_check` dan `calendar_check` wajib 0 error DAN 0 warning/other.
- `validate` wajib 0 error DAN 0 warning. Jika masih ada warning/error, perbaiki segera sebelum lanjut.
- Tidak boleh ada warning saat file rilis. Sebelum export/upload release, pastikan semua gate di atas hijau (0 warning).

## Style/Story locks
- 2500-4000 kata/chapter. No padding.
- Battle A/X/Y/Z; progression log per battle; World Slice per chapter.
- Romance all active pairs, comedy, horror/mystery, heart-touching, aftermath/cost, disclosure.
- No harem, no explicit, consent clear.

## Source of truth
- `input/rules/world-lock.md`
- `input/bible/systems.md`
- `input/bible/characters.md`
- `process/records/locked-rule-trace.md`
