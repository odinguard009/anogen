# Audit: The Thirteenth Knight Holds Every Sword (Bab 1–80) + Audit Repo Anogen

Tanggal: 2026-12-07. Sumber: EPUB `chapters-1-80.epub` (identik dengan repo bab 1–80, diff ternormalisasi = 0) dan repo lokal (worktree `sync-github-local-repo-20dcab`). Tidak ada file repo yang diubah. Tidak ada commit.

Rujukan `[CCC.P]` = bab CCC, paragraf ke-P (baris non-kosong; judul = 1). Daftar lengkap baris-ke-baris ada di **appendix-a-line-by-line.md** (±430 baris catatan, per bab).

---

## 0. Ringkasan (baca ini dulu)

**Cerita.** Plotnya utuh dan outline terpenuhi (Hald = Pilar Ketujuh dibuka di bab 80, sesuai rencana). Tapi eksekusinya rusak di empat lapis:

1. **Kanon bocor.** Nama, senjata, warna mata, dan gelar tokoh utama berubah dari bab ke bab (Valerius jadi "Kade"/"Argent", Clara jadi "Morn", Rowan jadi "Hale", mata Eden "dark-eyed" padahal emas, Oris/Sunward tertukar, Felix pakai busur, Corentin hidup di bab 21 padahal sudah mati di kanon).
2. **Artefak merge/duplikat.** Adegan, kalimat penutup, dan cliffhanger muncul dua–tiga kali; ada tag bocor di tengah dialog, kepemilikan rusak (`Nama, atribut,'s ...`), awal kalimat huruf kecil.
3. **Gaya merosot.** Persentase paragraf ≤6 kata naik dari 40% (bab 1–10) ke 79% (bab 71–80), bab 86 = 82%. Panjang bab menempel di lantai 2000 kata. Adegan laga berputar dalam satu loop satu-baris (bab 63 ≈300 baris).
4. **Aturan rahasia dilanggar.** The Door/Inead dipakai terang-terangan, `[Void Heir]` terbongkar (036.82, 049.19), Pilar/Vigil diketahui kadet (bab 41), jam/hari tidak konsisten.

**Repo.** Pabrik ini **merah di CI: 100 dari 100 run terakhir gagal** (50 "Quality Check" + 50 "tests"), minimal sejak 2026-12-06. `save.py` tetap commit+push tanpa cek apa pun. Validator memberi 254 peringatan (derau), sementara kesalahan nyata (nama kanon salah) hanya WARNING dan tenggelam. Checker tidak pernah membandingkan bab dengan bible.

**Akar masalah sistemik:** (1) CI merah diabaikan, `save.py` tanpa gerbang; (2) tak ada pengecek bab-vs-bible; (3) peringatan nama = WARNING + banjir derau; (4) tak ada deteksi duplikat/merge/loop/drift; (5) tak ada ledger kalender; (6) penulis = hakim (E1) sehingga artefak merge lolos; (7) aturan N13 ("jangkar fisik") membuat model menyuntik tag penampilan secara mekanis (275 injeksi di 61 bab).

---

## 1. Angka kuantitatif (86 bab, `appendix-c-per-chapter-numbers.json`)

| Metrik | Hasil | Catatan |
|---|---|---|
| Kata/bab | median 2051,5; min 2012; max 2513 | Target 2100–2400 hanya 14 dari 86 bab; 65 bab ≤2100 |
| 20 bab terakhir | median 2016 | Menempel lantai 2000 (E4) |
| Paragraf ≤6 kata (per dekade bab) | 40, 34, 35, 32, 44, 54, 63, 72, 79 % | Bab 86: 82% → mode staccato |
| Injeksi tag penampilan | 275 di 61 bab | Efek N13 |
| Kepemilikan rusak | bab 3, 18, 22, 24, 29, 48, 58 (regex); baca manual juga 15, 23, 31, 35, 63 | |
| "dark-eyed" | bab 7, 17, 37, 47, 57 | Kanon: mata emas |
| "count/counted" | 219× di 58 bab | Tic |
| "Obviously" | 9× | |
| Awal kalimat huruf kecil | 040.62, 044.44, 051.231 | |
| Apostrof lengkung | bab 41 | |
| "Fourty-nine" | 053.185 | lang_check lolos |

Bukti checker buta: `check_chapter.py --strict` memberi "SUMMARY: OK" untuk bab 56, 63, 70, 78, 80 yang cacatnya parah. `world_check` 0 error; `lang_check` 0 error; `reveal_guard` 0 pelanggaran (padahal "Void Heir" bocor di 036/049, karena tidak ada di `reveal-guard.json`).

---

## 2. Temuan cerita per kelas (dengan rujukan)

### A. Konflik nama/kanon
- **Valerius**: "Kade" (046, 054), "Valerius Argent" (020, 025). Kanon: Crown Prince Valerius Aurenmark.
- **Clara**: "Morn" (042, 043; "Miss Morn" 053.39). Kanon: Belmont.
- **Rowan**: "Hale" (042). Kanon: Tallis.
- **Felix**: "Ashford"/"Ashcroft" (002); di 047.135 menjawab "Perrin" untuk namanya sendiri.
- **Lysette**: "Captain Lysette Hollen" ×4 (071.43, 072.10, 074.8, 079.20); "cousin yang menerima koin" sebagai aib House Hollen (074.106) — kanon: aib = Corentin (Veil, dibunuh Eden di PR110).
- **Keluarga Pell/Perrin**: Sgt Pell, Minister Pell, Pellan, Instructor Pell, Perrin ×3 — satu keluarga dengan lima ejaan/jabatan.
- **Nama lain**: "Crown Princess Seraphine" (064.13), "Estervale", "Solmere", "Elayne", "Edric" (067.124, 074.96), "Ostrevaal".
- **Faksi musuh**: 5 nama (Ashen Crown, Crowns, a Crown, Ashen rebels, Ember); "Hush" vs "Hushborn".

### B. Senjata / penampilan
- [Oris]/[Sunward] tertukar (046–048). Felix pakai busur "[Long Trail]" (071.123), kanon: senapan [Nera]. Lysette pegang senapan (048/049), kanon: dua pistol [Rill]/[Tesk]. Lysette dengan rambut ibu "pinned back" (069.149).
- Mata Eden "dark-eyed" ×5 (kanon emas).
- Okoru: tiga deskripsi (lebar beruban / tinggi satu lengan / padat). Harrow: botak lebar vs kurus berparut. Rambut Seraphine (004.17). Inead kadang polos, kadang emas. Jenis graft (daging abu vs garis besi).

### C. Kanon salah/bertentangan
- Corentin hidup di bab 21/27 (kanon: sudah jadi Veil dan mati).
- "Veil" dipakai sebagai mata-mata (076.43) — kanon: Hushborn yang memakai wajah orang mati.
- Sapu tangan: tiga versi bertentangan (002/005/010/026).
- Sayap dipakai ofensif (003, 023, 025). Helm Duke vs kanon Sevar. Telepati Gorrath/Vesk.
- Thessa meminjamkan perisai (047).
- Lysette bertukar [Witness]/[Citation]/"Witness lens".

### D. Artefak merge / duplikat
- **Akhir ganda**: bab 37, 38, 55, 63, 70, 78 (batu tertelan 3×), 80 (kartu palsu ditemukan 3×; lockbox muncul sebelum diperkenalkan).
- **Cliffhanger hilang**: 032→033, 060→061–063, 063→064.
- **Tag bocor di dalam dialog**: 058.172, 059.207, 060.132.
- **Kepemilikan rusak**: lihat §1.
- **Baris duplikat**: banyak di bab 5–16, 36–40 (catatan A).
- **Loop laga satu-baris**: bab 11 (konstruk ×4), 45, 48, 49, 56, 61, 63 (~300 baris), 70, 71.

### E. Padding / kalimat penutup rusak
053.293, 058.68, 059.308, 060.301, 077.420–429, 079.292–421 — kalimat akhir sampah/filler atau terpotong demi mencapai 2000 kata.

### F. Pelanggaran aturan rahasia/N-rules
- The Door/Inead dipakai publik (045–050, 078). `[Void Heir]` terpampang di roster dinding (036.82) dan 049.19. Pilar & Vigil diketahui kadet (041). Strent surat membongkar Wren=Argentine (030.21). Perasaan Eden dinarasikan padahal POV harus datar (N6): 050.237, 051.100–104, 067.250.
- Meta-bocor: "the cell did what the outline said", "This was the fight card".
- Silverfell tidak pernah dinamai.

### G. Linimasa
- Kontradiksi hari: bab 57/58/59/60/61/62/68; turnamen Rabu→Sabtu→Minggu; lonceng di malam hari. Kalender bab 58 (3 Maret) → bab 86 (12 Juni) vs laju cerita belum diverifikasi.

### H. Tic & pola
- "count" (219×), "Later" sebagai tic dialog, "Maybe/Yes", "Obviously", "That's not an answer". Motif sama ≥4×. Bab 75–76 pasif (pengawasan saja, tanpa gerak plot).

---

## 3. Solusi permanen untuk cerita (disarankan)

Prinsip: **jangan perbaiki bab dengan skrip pemotong kalimat** (aturan CLAUDE.md). Perbaikan = (a) alat deteksi baru yang memblokir di gerbang, (b) keputusan pemilik, (c) rewrite bab terpilih atas perintahmu.

### 3.1 Alat baru (tidak menyentuh file terkunci E7; cukup log di `docs/decisions.md`)
1. **`cast_check.py`** — bangun `cast.json` dari `characters.md` + `glossary.md` + `kits.md`: nama lengkap, alias yang diizinkan, senjata, rambut, mata, gelar. Bab yang menyebut Valerius selain "Valerius/Aurenmark/Crown Prince", Clara selain "Belmont", dst. = **ERROR**. Senjata ≠ kit = ERROR. "dark-eyed" untuk Eden = ERROR. Ini sendiri menutup kelas A, B, dan sebagian C.
2. **Naikkan nama tak dikenal & `[Kurung]` tak dikenal dari WARNING ke ERROR**, dengan baseline allowlist agar tidak membanjiri.
3. **`rhythm_check.py`** — ERROR bila: rasio paragraf ≤6 kata >55%; kalimat/paragraf nyaris-duplikat; loop beat (n-gram berulang ≥4× berurutan); tic counter di atas ambang; kalimat penutup bab mencurigakan (sangat pendek/tak berakhir tanda baca/tak bersambung); kata bab <2050 tiga bab berturut-turut = WARNING.
4. **Deteksi merge/akhir ganda** — dua paragraf penutup yang menyelesaikan beat yang sama; tag `Nama, attr,'s`; tag di dalam kutipan; awal kalimat huruf kecil; apostrof lengkung.
5. **Ledger kalender + `calendar_check`** — `process/records/calendar.md` (bab → hari/tanggal); cek kata hari dalam bab terhadap ledger.
6. **Ledger hook** — tiap cliffhanger harus dijawab ≤3 bab (cek lewat bk.py).
7. **Isi `reveal-guard.json`**: Void Heir, Inead publik, Pilar/Vigil untuk kadet, nama asli Wren, dll.
8. **Baca-independen wajib** per bab (advisor consult sebelum `bk.py`), karena penulis = hakim (E1) meloloskan artefak merge.

### 3.2 Keputusan yang hanya bisa kamu buat
- **Ubah aturan N13** (tag fisik sekali per bab per tokoh, tidak pernah di tag dialog/laporan). Ini menyentuh writer-guide terkunci → perlu perintah tegas dalam kata-kata biasa.
- **Nasib bab 1–86 yang sudah terbit**: rewrite terarah (disarankan prioritas: 56, 63, 70, 78, 80 + bab dengan kanon salah) atau biarkan dan perbaiki mulai bab 87. Tanpa perintah rewrite, bab tidak disentuh (E10).
- **Ketegasan "Corentin"**: kanon vs bab 21/27 — bab yang disesuaikan, bukan kanon (keputusan yang sudah terkunci).

---

## 4. Audit repo (lokal) — temuan

| # | Temuan | Dampak |
|---|---|---|
| R1 | **CI merah 100/100 run** (Quality Check + tests) | Setiap push ke main gagal; tak ada sinyal |
| R2 | Akar R1: `layout_check` menuntut 3 folder kosong di novel hidup (`input/research`, `process/drafts`, `process/cache`); Git tak menyimpan folder kosong; template punya `.gitkeep`, novel hidup tidak → 3 ERROR di validate (CI), 2 ERROR lokal | validate gagal → gate/bk gagal → job tests ikut gagal |
| R3 | `test_tools.py`: 155 PASS, 6 FAIL lalu crash `FileNotFoundError` baris 683 (`novels/idg/output/chapters/chapter-001.md`). Dugaan: efek R2 (belum diverifikasi) | tes tak bisa selesai |
| R4 | `start.py`: 2 ERROR, setting audit FAIL | pabrik melapor "perbaiki ERROR" |
| R5 | `validate` bab 1–86: 254 peringatan, 2 error. Rinci: 86 "no smile line" + 81 "six chapters with N smile lines" (feel_check salah kalibrasi, menyala di setiap bab); 25 "summary has no open: question"; jendela genre 6×8; peringatan nama (Voss, Solmere, Reach, Pellan, Morn, Mern, Halvek, Grace, Elayne, Dorn, Brenner, Bren) | Peringatan asli tertimbun |
| R6 | `docs_check`: 1 error — `characters.md:2` menyebut `bible/wardrobe.md` yang tak ada | |
| R7 | `save.py` tanpa gerbang validate/test/CI sebelum commit+push | Penyebab kerusakan menumpuk |
| R8 | `engine.json`: arc 1 & 2 masih "planned" padahal bab 1–86 ada; `engine_state next` = "batch complete (86/50)"; `reading-page-url.txt` kosong | state tak sinkron |
| R9 | `.gitignore` memuat entri `C:*` (bug jalur Windows di `build_epub.py`); `audit.json` terlacak tapi diregenerasi tiap run → pohon kotor | |
| R10 | `check_chapter.py --help` dianggap path; `feel_check.py` crash pada beberapa bentuk argumen | minor |
| R11 | Semua commit oleh `odinguard00` dengan trailer "Generated-by: opencode" (AI lain); 1962 commit | jejak, bukan bug |
| R12 | `canon_check.py` hanya cek outline+bible, **bukan bab** | akar §0(2) |

---

## 5. Perbaikan repo yang disarankan (urut prioritas)

**P0 — hentikan pendarahan (≈1 jam kerja)**
1. Tambah `.gitkeep` ke `input/research`, `process/drafts`, `process/cache` di novel hidup (dan hapus ignore-nya); lunakkan `layout_check` agar folder kosong = NOTE bila `.gitkeep` ada. Targetkan CI hijau.
2. Perbaiki crash `test_tools.py` baris 683 (fixture `novels/idg`) setelah P0.1; verifikasi 6 FAIL hilang.
3. `save.py` jalankan `validate` + `policy_check` (+ `test_tools` cepat) sebelum commit; **tolak push bila CI akan merah**; tambah skrip lokal `ci.py` yang meniru dua workflow.
4. Perbaiki `docs_check` (`wardrobe.md`): buat file atau hapus rujukan.

**P1 — kurangi derau, naikkan sinyal**
5. Kalibrasi ulang/matikan peringatan smile di `feel_check`; perbaiki crash argumennya.
6. Ubah peringatan nama/kurung tak dikenal jadi ERROR (dengan baseline), pasang `cast_check.py` (§3.1).
7. Sinkronkan `engine.json` (status arc, penghitung batch), isi `reading-page-url.txt`.
8. Hentikan pelacakan `audit.json`; hapus `C:*` dari `.gitignore` dan perbaiki bug jalur di `build_epub.py`.

**P2 — pertahanan jangka panjang**
9. `rhythm_check`, deteksi merge/akhir-ganda, ledger kalender & hook, isi `reveal-guard.json` (§3.1).
10. `canon_check.py` diperluas ke bab, bukan hanya outline/bible.
11. Konsult independen wajib per bab (E1: penulis = hakim).
12. Tambah tes regresi untuk tiap alat baru memakai contoh cacat nyata dari bab 56/63/70/78/80.

---

## 6. Yang TIDAK saya verifikasi (jujur)

- Bab 81–86 tidak diaudit rinci (hanya angka kuantitatif; bab 81–86 ada di repo, bukan di EPUB).
- Akar 6 kegagalan `test_tools.py` — dugaan efek layout/validate, belum dibuktikan dengan memperbaiki dan menjalankan ulang.
- Kalender bab 58 → 86 vs laju cerita.
- Beberapa detail kanon (Elayne, Edric, Solmere, [Teth] vs [Last Shadow], kekuatan es Valerius).
- Apakah cek AI-tell (butuh node) berjalan di CI.
- Perilaku sandbox bab-bab awal.
- Audit ini membaca teks (bukan ejaan EPUB/format output); kualitas EPUB (tata letak, ToC) tidak diuji.

---

## 7. Lampiran
- `appendix-a-line-by-line.md` — catatan per bab (inti permintaan "baris ke baris").
- `appendix-b-validate-output.txt` — keluaran `validate` bab 1–86.
- `appendix-c-per-chapter-numbers.json` — angka per bab.

---

## 8. Status after the fixes (2026-12-07, same day)

Done and verified in this session (commands in brackets):
- CI: the causes of the red runs are fixed; `python3 tools/ci.py --full` is GREEN; `python3 tools/test_tools.py` = 285 PASS, 0 FAIL (before: 155 PASS, 6 FAIL, then a crash).
- Writer context pack: it was truncated on every run (Characters 76% lost, World lock 48% lost). Caps and budget raised; `ci.py` now fails when the pack is truncated.
- CRLF: the checks were blind on Windows checkouts (86 false "no smile line" warnings). `read()` normalizes, `.gitattributes` forces LF. Validation warnings 254 -> 65.
- New guards, wired into gate, validate and ci: `cast_check.py`, `rhythm_check.py`, `calendar_check.py` (+14 tests). ERROR from chapter 87; chapters 1-86 are WARNING debt.
- N13 replaced by "describe once, at first mention" (novel.md, style-pack.md, appearance.md, text-guard.json ledger).
- Canon fixed by hand in the chapters (names, titles, weapon, eyes, places, broken possessives, floor-safe word counts) and logged in the novel's `process/decisions.md`; names registered in the glossary; arc-2 header and timeline row aligned with the per-chapter dates.
- `save.py` refuses to commit or push when CI would be red.

Still open (needs the owner's rewrite order, not done on purpose):
- 146 look repeats in chapters 1-86 (N13 debt, `cast_check.py --all`), 31 chapters with staccato paragraphs, 59 chapters under 2050 words, 6 tic chapters, 3 lowercase starts, about 25 duplicated paragraphs or sentences, 29 hook handovers to read (`rhythm_check.py --all`, `calendar_check.py --all`).
- Chapters with merged or doubled endings and loop fights (56, 63, 70, 78, 80), dropped cliffhangers (32 to 33, 60 to 63), Corentin alive in ch 21 and 27, the Veil used as a spy (76), ch 30 opening weekday, the Void Heir exposure in ch 36 and 49 (grandfathered WARNING).
- The reading page URL is still not recorded (needs the host's page tool).
