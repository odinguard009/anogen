# Anogen: standard file plan (DRAFT, nothing moved yet)

## 1. Tujuan dan prinsip

Rencana ini BELUM dikerjakan: tidak ada berkas yang dipindah. Isinya rancangan standar berkas untuk 3 kelompok (INPUT, PROSES, OUTPUT) supaya setiap novel dan pabrik selalu punya susunan dan isi yang sama.

- Prinsip 1: susunan ditulis SEKALI sebagai manifes mesin (engine/layout.json). Template novel, pemeriksa, dan bagan dibuat dari manifes itu.
- Prinsip 2: semua novel punya berkas inti yang SAMA, walau isinya kosong (judul + satu baris 'belum dipakai'). Berkas di luar daftar dilarang.
- Prinsip 3: yang distandarkan bukan hanya nama berkas, tetapi juga judul bagian (H2) di dalam tiap berkas (tabel 5).
- Prinsip 4: isi lama dipindah dan digabung, bukan ditulis ulang. Keputusan bible yang final tidak dibuka lagi (E8).
- Prinsip 5: semua nama folder dan berkas memakai bahasa Inggris (kode, AGENTS.md, dan cerita sudah Inggris). Bahasa Indonesia hanya untuk obrolan dan halaman ini.
- Prinsip 6: berkas milik alat pilihan (genre, romance) ada HANYA jika novel memesannya, di input/modules/<nama>/. Tidak dipesan = tidak ada berkas dan tidak ada pemeriksaan.

## 2. Temuan keadaan sekarang

- Bible novel 13th Knight: 55 berkas datar (sekitar 53.700 kata), nama tidak beraturan (twists-1/2, cast-combat-1/2, gods dan gods-hosts, romance, romance-plan, romance-pairs.json).
- Template novel baru hanya punya 3 berkas bible, jadi novel baru dan novel lama sudah berbeda.
- Catatan yang ditulis pabrik (state, summaries, debts, memori, skor) bercampur dengan bahan baku Anda di story/bible/.
- tools/ berisi 44 berkas datar. Gaya kode sudah mirip tetapi belum tertulis sebagai standar.
- Hal baik: semua jalur folder terkumpul di tools/common.py, jadi memindah folder murah. Yang mahal: menggabung isi bible dan memperbarui dokumen.

## 3. Susunan 3 bagan di tingkat novel

Tiap novel punya tepat tiga folder, bernama sesuai bagan.

| Folder | Bagan | Isi | Ditulis oleh |
|---|---|---|---|
| novels/<slug>/input/ | 1 INPUT | bahan baku dan aturan novel: canon, gaya, outline, perintah Anda | Anda lewat AI (pabrik hanya menulis inbox dan daftar pesanan) |
| novels/<slug>/process/ | 2 PROSES | keadaan kerja novel: engine.json, keputusan, catatan bab, draf, pemeriksa khusus novel, cache | pabrik |
| novels/<slug>/output/ | 3 OUTPUT | bab jadi, EPUB, halaman baca, arsip | pabrik |

Pabrik bersama (tools, engine, roles, templates, docs, tests) ada di akar repo dan merupakan bagan PROSES tingkat pabrik. Nama lama story, ops, chapters, out hilang; pemetaannya di tabel 9.

## 4. Bagan 1 INPUT: berkas inti (sama di semua novel)

Berkas ini ada di setiap novel. Berkas lain di input/ dilarang oleh pemeriksa; topik baru khusus satu novel jadi bagian (H2) di berkas inti terdekat. Semua .json tetap berdiri sendiri di rules/ karena dibaca alat; aturannya tetap ditulis sekali sebagai mesin lalu sebagai prosa.

| Berkas | Fungsi | Menampung (isi lama) |
|---|---|---|
| NOVEL.md | aturan terkunci novel (N1-N11) | NOVEL.md |
| brief.md | permintaan Anda, batas arc dan buku | story/brief.md |
| inbox.md | ide dan belokan arah dari Anda | story/inbox.md |
| orders.json | pesanan alat (modules) + pengaturan konteks | modules.json, context.json |
| rules/world-lock.json + world-lock.md | aturan dunia, nama terlarang, daftar tokoh untuk penjaga | story/world-lock.* |
| rules/canon-facts.json | fakta terpaku dan keputusan pensiun | bible/canon-facts.json |
| rules/reveal-guard.json | kapan rahasia boleh muncul | bible/reveal-guard.json |
| style/style-pack.md | satu-satunya sumber gaya (terkunci hash) | sama |
| style/profile.md, banned.md, audience.md, capitalization.md | profil gaya, kata terlarang, tingkat baca, huruf besar | sama |
| bible/INDEX.md | daftar isi bible | bible/INDEX.md |
| bible/premise.md | premis dan arah akhir | premise |
| bible/world.md | dunia, benua, bangsa, politik, teknologi, akademi | world, continents, nations, politics, tech, academy |
| bible/powers.md | sistem kekuatan, perlengkapan, pemanggilan | power-system, armor, gear, summoning-logic, first-use |
| bible/beings.md | dewa, roh, titan, musuh, penyerbu, ksatria void, Ashen Crowns | gods, gods-hosts, spirits, titans, enemies, invaders, ashen-crowns, void-knights |
| bible/factions.md | ordo dan lembaga (tanpa musuh; musuh ada di beings) | orders |
| bible/characters.md | tokoh, kemampuan tempur, riwayat | characters, cast-combat-1/2, argentine, liora, mother |
| bible/relationships.md | hubungan antar tokoh | bagian hubungan dari romance.md |
| bible/secrets.md | rahasia, tangga reveal, twist, buku pengetahuan | secrets, reveal-ladder, twists-1/2, knowledge |
| bible/threads.md | benang cerita yang dibuka dan harus dibayar | threads |
| bible/timeline.md | kalender, garis waktu, kematian | calendar, timeline, deaths |
| bible/glossary.md | istilah dan daftar nama | glossary, names.md, canon_names.txt |
| bible/craft.md | catatan teknik khusus novel | comedy, intrigue-craft, consistency |
| rules/comedy-voices.json | suara komedi untuk alat (mesin) | bible/comedy-voices.json |
| outline/series.md, pacing.md, epigraphs.md, arc-K.md | peta seri, ritme, kutipan awal bab, rencana tiap arc | story/outline/* |
| research/ | bahan riset (boleh kosong) | sama |

Berkas pesanan (hanya ada jika novel memesan alatnya), di input/modules/<nama>/:

| Modul | Berkas | Menampung |
|---|---|---|
| genres | genres.md, genres.json (daftar genre dan subgenre), genre-guard.json | bible/genres.md, genres.json, genre-guard.json |
| romance | romance-plan.md, romance-pairs.json | bible/romance-plan.md, romance-pairs.json |

Pemetaan 55 berkas ke berkas inti berdasarkan nama dan ukuran. Isinya belum saya baca satu per satu, jadi beberapa bagian bisa pindah tempat saat digabung.

## 5. Standar isi di dalam berkas (judul bagian tetap)

Ini jawaban atas 'isi sudah disesuaikan dan distandarkan'. layout_check memeriksa bahwa tiap berkas punya judul H2 ini, dalam urutan ini. Isi bebas, judul tetap. Bagian yang kosong ditulis 'belum dipakai'.

| Berkas | Judul bagian tetap (H2) |
|---|---|
| premise.md | Premise; Central question; Ending direction; Tone and promise |
| world.md | Overview; Geography; Nations and politics; Technology; Institutions; Daily life |
| powers.md | Overview; Rules and limits; Ranks and ladder; Equipment; Costs and weaknesses; First-use rules |
| beings.md | Gods; Spirits; Titans; Enemies; Invaders; Other beings (tiap makhluk: nama, sifat, kekuatan, kelemahan, bab muncul) |
| factions.md | Overview; satu bagian per ordo atau lembaga (tujuan, anggota, aturan, hubungan) |
| characters.md | Cast list; lalu satu blok per tokoh dengan H3 tetap: Role; Age and look; Voice; Power; Secret; Arc; First chapter |
| relationships.md | Pairs and bonds; Rivalries; Family; Changes by arc |
| secrets.md | Secrets; Reveal ladder; Twists; Knowledge ledger (siapa tahu apa, sejak bab) |
| threads.md | Open threads; Paid threads; Planned payoffs |
| timeline.md | Calendar rules; Timeline; Deaths |
| glossary.md | Terms; Names; Retired names (dengan alasan) |
| craft.md | Humor; Intrigue; Consistency notes |
| outline/arc-K.md | Header (rentang bab); Central question; Enemy; Resolution; lalu satu baris per bab 'Ch N / goal / conflict / payoff / hook / htype / pov / type' |
| NOVEL.md | N1-N11 (satu bagian per aturan novel) |
| brief.md | Request; Limits; Owner answers |
| records/summaries.md | satu blok '## Ch N - Title' per bab dengan baris tag hook, open, debts, knows, first-use |

## 6. Bagan 2 PROSES: berkas inti di novel dan di pabrik

Bagian novel (process/):

| Berkas | Fungsi | Menampung (isi lama) |
|---|---|---|
| engine.json | keadaan arc, batch, HOLD | ops/engine.json |
| decisions.md | keputusan novel bertanggal | ops/decisions.md |
| blocked.md | alasan berhenti atau HOLD | ops/blocked.md |
| records/summaries.md | blok ringkasan per bab (ditulis bk.py) | bible/summaries.md |
| records/state.md | keadaan cerita terakhir | bible/state.md |
| records/debts.md | janji terbuka dan utang | bible/debts.md |
| records/variety-log.json | log variasi pembuka dan penutup | story/variety_log.json |
| records/audit.json | cap hasil setting_audit | ops/setting-audit.json |
| records/reading-page-url.txt | tautan halaman baca terbit | ops/reading-page.txt |
| drafts/ | draf bab sebelum gate | ops/rewrite-drafts, rewrite-cards |
| checks/*.py | pemeriksa khusus novel (misal kalender), dimuat novel_checks.py | checks/ |
| cache/ (tidak di-commit) | konteks, memori, kunci, log pemakaian, cadangan engine.json | ops/ctx-cache, memory.sqlite, lock.json, context-log.jsonl, usage.jsonl, engine.json.bak |

Bagian pabrik (akar repo), susunan tetap:

| Folder | Isi tetap |
|---|---|
| tools/guard/ | gate, validate, check_chapter, world_check, reveal_guard, setting_audit, policy_check, canon_check, debts, layout_check (baru) |
| tools/flow/ | start, status, engine_state, lock, bk, novel, inbox, modules, save, archive, schedule, verify_batch |
| tools/context/ | context_pack, memory_index, memory_retrieve, rewrite_diff, prepass, precheck, variety |
| tools/optional/ | alat pesanan: genre_check, genre_advisor, romance_check, feel_check |
| tools/release/ | build_epub, release_epub, build_reading_page |
| tools/common.py | satu-satunya tempat jalur dan pembantu |
| engine/ | WRITER-GUIDE, CRAFT-SKILLS, plain-reading, battle, models.json, style-lock.sha256, layout.json (manifes baru) |
| roles/ | planner.md, writer.md |
| templates/novel/ | kerangka novel kosong, dibuat dari layout.json |
| docs/ tests/ .github/ | decisions.md (log pabrik), STANDARD.md (aturan format), tes, CI |

Berkas yang dihapus (tidak punya fungsi lagi): scores.csv, run-log.md, rewrite-queue.md, schedule.json (jadwal selalu MATI; perintah schedule.py diganti satu penanda di engine.json), proposals-audit.md, bible/writer-digest.md (salinan turunan), style/archive/old-chapter-*.md (pindah ke output/archive/). Pengelompokan tools/ ke subfolder adalah fase terpisah (F6).

## 7. Bagan 3 OUTPUT: berkas inti

| Berkas | Fungsi | Menampung (isi lama) |
|---|---|---|
| chapters/chapter-NNN.md | bab jadi, baris pertama '# Chapter N: Title' | chapters/ |
| epub/arc-K.epub | EPUB per arc, hanya saat arc lengkap | out/arc-K.epub |
| reading-page/index.html | halaman baca | out/reading-page.html |
| archive/ | riwayat dan bab lama yang digantikan | archive/ |

Nama output tetap dan bisa diprediksi, jadi alat rilis dan CI tidak menebak.

## 8. Standar penulisan berkas dan kode

Ditulis di docs/STANDARD.md dan ditegakkan alat, bukan ingatan AI.

| Jenis | Standar |
|---|---|
| Semua teks | UTF-8, akhir baris LF, satu baris kosong di akhir berkas, tanpa spasi di ujung baris (save.py sudah menormalkan; ditambah pemeriksa). |
| Markdown | Baris pertama '# Judul'; baris kedua 'Purpose: ...' (satu kalimat); bagian pakai H2 sesuai tabel 5; nama berkas huruf kecil dengan tanda hubung. Tanggal ubah tidak ditulis tangan (git sudah mencatat). |
| JSON | Indentasi 1 spasi, kunci '_about' paling atas, tanpa komentar, nama kunci snake_case. |
| Kode Python | Docstring modul: ringkasan satu baris, 'Usage:', kode keluar; fungsi main() dan blok __main__; snake_case; semua jalur lewat common.py; tidak ada nama tokoh atau novel di kode. |
| Keluaran alat | Baris diawali ERROR, WARNING, atau INFO; baris akhir ringkasan satu baris; kode keluar 0 lolos, 1 ada ERROR, 2 salah pakai, 3 terkunci. |
| Catatan keputusan | Satu entri per keputusan: '- YYYY-MM-DD judul: satu atau dua kalimat'. Pabrik di docs/decisions.md, novel di process/decisions.md. |
| Penamaan | novel: slug huruf kecil; bab: chapter-NNN.md; arc: arc-K.md; aturan pabrik E1-E11, aturan novel N1-N11. |
| Pemeriksa | layout_check membaca engine/layout.json: berkas inti hilang, berkas di luar daftar, judul bagian salah, format teks atau JSON salah. ERROR memblokir commit seperti penjaga lain. Dijalankan start.py, validate.py, setting_audit, CI. |

## 9. Pemetaan jalur lama ke baru

| Jalur lama (per novel) | Jalur baru |
|---|---|
| story/ (kecuali catatan pabrik) | input/ |
| story/world-lock.*, bible/*.json | input/rules/ |
| story/bible/state, summaries, debts | process/records/ |
| ops/ | process/ (cache ke process/cache/) |
| checks/ | process/checks/ |
| chapters/ | output/chapters/ |
| out/ | output/epub/ dan output/reading-page/ |
| archive/ | output/archive/ |

## 10. Fase kerja (tiap fase diuji dan di-push sendiri)

| Fase | Pekerjaan | Risiko |
|---|---|---|
| F0 | tulis engine/layout.json dan docs/STANDARD.md; layout_check hanya MELAPOR | rendah |
| F1 | template novel dibuat penuh dari manifes; tes: novel baru mendapat semua berkas inti | rendah |
| F2 | pindahkan catatan pabrik (state, summaries, debts) keluar dari bible; perbarui bk.py dan debts.py; hapus berkas mati | sedang: alur bab menyentuh ini |
| F3 | gabung 55 berkas bible ke berkas inti (git mv + gabung per bagian, judul asli dipertahankan, judul H2 standar ditambah); perbarui INDEX dan canon-facts | tinggi: paling banyak isi |
| F4 | ganti nama folder ke input/process/output lewat common.py; perbarui dokumen, CI, tes, hash terkunci (rehash_lock) | sedang |
| F5 | layout_check mulai memblokir; format berkas dan kode ditegakkan; bagan v5 terbit | rendah |
| F6 | opsional: kelompokkan tools/ ke subfolder | sedang: impor dan CI |

Struktur dipindah sebelum isi, isi sebelum penegakan, jadi alat tetap jalan di setiap langkah.

## 11. Yang tidak diverifikasi dan keputusan Anda

- Tidak diverifikasi: pemetaan 55 berkas ke berkas inti; isi tiap berkas belum saya baca. power-system.md (11.000 kata) sebaiknya dipecah jadi ringkasan dan rujukan saat digabung.
- Tidak diverifikasi: alur bab penuh dengan susunan baru; sampai sekarang hanya diuji pada novel uji kosong, belum pada bab nyata.
- Keputusan A: ganti nama folder ke input/process/output (usulan saya; cocok dengan 3 bagan, risiko sedang) atau tetap story/ops/chapters/out dan hanya membakukan isi dalamnya (lebih murah)?
- Keputusan B: 13 berkas bible inti (termasuk INDEX) sudah pas, atau ada kategori yang ingin berdiri sendiri (misalnya dewa dan roh terpisah dari musuh)?
- Keputusan C: setuju bab, EPUB, halaman baca dipisah subfolder di output/ seperti tabel 7?
- Keputusan D: aturan berkas alat pilihan (prinsip 6): hanya ada jika dipesan (usulan saya), atau selalu ada walau kosong?
- Keputusan E: schedule.json dan schedule.py dihapus karena jadwal selalu MATI: setuju?
