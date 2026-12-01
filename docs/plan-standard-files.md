# Anogen: standard file plan (DONE 2026-12-01; the live standard is docs/standard.md)

## 1. Tujuan dan prinsip

Status: DIKERJAKAN (fase F0-F5). Yang dikerjakan berbeda dari rencana di tiga hal, dicatat di docs/decisions.md. Teks di bawah adalah rencana aslinya. Ini standar umum dulu, berlaku untuk novel apa pun. Novel 13th Knight hanya dipakai sebagai kolom contoh.

- Satu berkas = satu fungsi = satu JENIS isi. Satu fakta = satu rumah. Berkas lain hanya menunjuk ke rumahnya, tidak menyalin.
- Susunan ditulis sekali sebagai manifes mesin (engine/layout.json). Template novel, pemeriksa, dan bagan dibuat dari manifes itu.
- Slot inti harus bermakna untuk novel apa pun (diuji dengan novel bayangan: misteri sekolah tanpa sihir). Slot khusus genre bersifat pilihan dan dipesan novel lewat orders.json.
- Semua nama folder dan berkas bahasa Inggris. Bahasa Indonesia hanya untuk obrolan dan halaman ini.
- INPUT hanya berisi hal yang tidak ditulis alur bab. Apa pun yang berubah tiap bab ada di PROSES.

## 2. Sumber bentrokan yang sudah terjadi

- Perintah Anda ditulis sebagai prosa di banyak berkas sekaligus (inbox, decisions, bible, style): bentrok dua kali atau lebih.
- decisions.md memuat teks canon (misal putusan kalender) padahal ia hanya sejarah; setting_audit melewatinya.
- Satu topik tersebar: kekuatan di power-system, armor, gear, summoning-logic, first-use, cast-combat; romansa di tiga berkas; pengetahuan tokoh di knowledge, secrets, reveal-ladder.
- Fakta tetap dan keadaan yang berubah bercampur (misal pangkat awal vs pangkat sekarang, rahasia vs siapa sudah tahu).
- Rencana (belum terjadi) dan catatan (sudah terjadi) bercampur di bible dan outline.
- Nama berkas tidak menyatakan fungsi (twists-1, twists-2, cast-combat-1, cast-combat-2).

## 3. Susunan 3 bagan di tingkat novel

| Folder | Bagan | Isi | Ditulis oleh |
|---|---|---|---|
| novels/<slug>/input/ | 1 INPUT | bahan baku dan aturan: apa yang benar, apa yang dilarang, apa yang direncanakan, bagaimana menulis | Anda lewat AI (pabrik hanya menulis inbox dan daftar pesanan) |
| novels/<slug>/process/ | 2 PROSES | apa yang berubah tiap bab: catatan, keadaan, daftar utang, draf, keputusan, cache | pabrik |
| novels/<slug>/output/ | 3 OUTPUT | bab jadi, EPUB, halaman baca, arsip | pabrik |

Pabrik bersama (tools, engine, roles, templates, docs, tests) ada di akar repo = bagan PROSES tingkat pabrik. Nama lama story, ops, chapters, out hilang (pemetaan di tabel 12).

## 4. Dua belas jenis isi dan dua jenis teknis (satu berkas hanya satu jenis)

| Jenis | Uji satu kalimat | Contoh isi |
|---|---|---|
| RULE | berisi 'harus' atau 'dilarang'; bisa diperiksa mesin atau mengunci kata | aturan dunia, kata terlarang, kapan rahasia boleh muncul |
| FACT | benar sejak halaman 1 sampai Anda mengubahnya; TIDAK berubah karena bab ditulis | tempat, aturan sistem khusus, profil tetap tokoh, rahasia tersembunyi |
| PLAN | tentang bab yang belum ditulis; usang setelah ditulis | peta arc, satu baris per bab, ritme |
| STYLE | tentang CARA menulis kalimat; tanpa isi cerita | paket gaya, tingkat baca, teknik humor |
| ORDER | kata-kata Anda apa adanya, bertanggal | permintaan awal, antrean ide |
| CONFIG | saklar dan daftar untuk alat; tanpa prosa | alat yang dipesan, daftar genre |
| LEDGER | daftar butir yang STATUSNYA bergerak tiap bab | benang cerita terbuka/terbayar, utang, siapa tahu apa |
| RECORD | apa yang dilakukan halaman; ditambah per bab, blok sebuah bab hanya diganti jika bab itu ditulis ulang | ringkasan per bab dengan tag |
| STATE | potret terakhir; ditimpa tiap bab | di mana tokoh, luka, pangkat sekarang |
| DECISION | sejarah alasan, bertanggal; BUKAN sumber canon | mengapa aturan diubah |
| PRODUCT | hasil untuk pembaca | bab, EPUB, halaman baca |
| REFERENCE | bahan luar; bukan canon | catatan riset |
| DERIVED (teknis) | dibuat otomatis dari berkas lain; tidak pernah diedit tangan | index.md dari layout.json |
| WORK (teknis) | berkas kerja sementara yang boleh diedit berulang; hilang setelah gate | draf bab |

## 5. Sembilan aturan anti-bentrok

- C1. Satu berkas hanya satu jenis (tabel 4). Berkas menyatakan jenisnya di baris kedua (tabel 9).
- C2. Satu fakta, satu rumah. Berkas lain menulis 'see: berkas#bagian', tidak menyalin teks.
- C3. Nama (tokoh, tempat, istilah) didaftarkan sekali di glossary.md bersama berkas rumahnya. Nama yang menjadi judul entri di dua berkas = ERROR.
- C4. Prioritas hanya berlaku untuk RULE terhadap yang lain; jenis yang berbeda tidak saling bersaing. Urutan yang sudah ada tetap: world-lock > novel.md > style-pack > berkas bible lain.
- C5. Pasangan mesin dan prosa: JSON berwenang; prosanya menulis 'derived from <json>' dan tidak boleh bertentangan.
- C6. ORDER: setelah diproses, isinya pindah ke berkas rumah; butir inbox ditandai selesai dengan penunjuk, tanpa salinan isi.
- C7. DECISION hanya sejarah. Canon tidak boleh hidup di decisions.md; teks canon di sana dipindah ke rumahnya (dan decisions.md mulai diaudit).
- C8. Perubahan di tengah cerita (luka, pangkat, lokasi, siapa tahu apa) tidak pernah ditulis ke FACT; ditulis ke STATE atau LEDGER oleh alur bab.
- C9. Alur bab tidak pernah menulis ke INPUT. Tokoh, tempat, atau istilah baru yang muncul di sebuah bab dicatat di ringkasan bab dengan tag 'new:' (nama, jenis, satu kalimat). Planner mempromosikannya ke glossary dan berkas FACT yang tepat saat akhir arc, dan mencatatnya di decisions.md. Sampai itu, pemeriksa nama menganggap nama bertag new: sudah terdaftar.

## 6. Bagan 1 INPUT: slot inti (sama di semua novel)

Setiap slot diuji dengan novel bayangan 'misteri sekolah tanpa sihir': semuanya tetap bermakna (systems = aturan sekolah, groups = geng dan guru). Kolom terakhir hanya contoh dari 13th Knight.

| Berkas | Jenis | Memiliki (Owns) | Bukan di sini (Not here -> rumah) | Contoh di 13th Knight |
|---|---|---|---|---|
| novel.md | RULE | aturan terkunci tingkat novel (N1-N11) | fakta dunia -> bible; gaya -> style-pack | N1-N11: judul bab, baca polos, batas arc |
| brief.md | ORDER | permintaan awal dan batas arc dan buku | ide baru -> inbox.md | seed novel, batas arc dan buku |
| inbox.md | ORDER | antrean ide dan belokan arah dari Anda | hasil yang sudah diproses -> rumahnya | ide: ..., belokkan arah: ... |
| modules.json | CONFIG | alat dan slot pilihan yang dipesan, pengaturan konteks, DAN pengaturan produksi (story_language, chapter_word, output_formats, batas kata) yang sekarang ada di blok Machine settings brief.md dan pindah ke sini pada fase F1 | prosa apa pun | modul genres dan romance; blok Machine settings |
| rules/world-lock.json (+ world-lock.md turunan) | RULE | istilah dan nama yang boleh dan dilarang, daftar tokoh untuk penjaga | penjelasan dunia -> world.md | nama dan istilah yang dilarang |
| rules/canon-facts.json | RULE | fakta terpaku dengan pola dan berkas rujukannya | teks fakta itu sendiri -> rumahnya | kalender, pangkat tetap |
| rules/reveal-guard.json | RULE | bab paling awal sebuah rahasia boleh muncul | isi rahasia -> secrets.md | satu rahasia, bab paling awal |
| style/style-pack.md | STYLE | satu-satunya sumber gaya (terkunci hash) | isi cerita | paket gaya |
| style/profile.md, audience.md, banned.md, capitalization.md, techniques.md | STYLE | sudut pandang dan suara, tingkat baca, kata terlarang, huruf besar, teknik khusus novel (aturan deskripsi pertama kali, humor, intrik) | isi cerita (siapa yang lucu -> characters) | first-use, intrigue-craft, bagian teknik comedy |
| index.md | DERIVED | daftar isi dibuat otomatis dari layout.json dan header berkas | ditulis tangan | bible/index.md (diganti) |
| bible/premise.md | FACT | janji cerita: pitch, pertanyaan pusat, nada | dunia -> world; arah akhir -> outline/series | premise |
| bible/world.md | FACT | tempat, masyarakat, lembaga, kehidupan sehari-hari | aturan khusus -> systems; sejarah bertanggal -> timeline | world, continents, nations, politics, academy |
| bible/systems.md | FACT | aturan khusus dunia: sihir, teknologi, hukum, olahraga, atau aturan sekolah; batas, biaya, tingkatan | kemampuan satu tokoh -> characters; peralatan -> equipment (jika dipesan) | power-system, tech, summoning-logic |
| bible/characters.md | FACT | profil TETAP tiap tokoh bernama | kondisi sekarang -> state; rahasia -> secrets; alur -> outline | characters, liora, mother, argentine |
| bible/groups.md | FACT | organisasi dan pihak yang berlawanan (kelompok) | tokoh individu -> characters | orders, ashen-crowns, invaders |
| bible/relationships.md | FACT | ikatan yang sudah ada di awal: keluarga, sejarah, persaingan | perkembangannya -> state dan records; rencana tahap -> modul romance | bagian hubungan dari romance |
| bible/secrets.md | FACT | kebenaran tersembunyi (apa yang benar tapi belum diketahui) | siapa tahu apa -> records/knowledge; kapan boleh muncul -> reveal-guard | secrets |
| bible/timeline.md | FACT | aturan kalender dan peristiwa bertanggal yang tetap | rencana bab -> outline; sejarah bab -> records | calendar, timeline |
| bible/glossary.md | FACT | registri nama dan istilah: ejaan, arti satu baris, berkas rumah, nama yang dipensiunkan | penjelasan panjang -> rumahnya | glossary, names, canon_names |
| outline/series.md | PLAN | peta arc dan arah akhir | per bab -> arc-K | series |
| outline/arc-K.md | PLAN | rencana tiap bab di arc K | fakta dunia | arc-1 sampai arc-18 |
| outline/reveals.md | PLAN | rencana pembangunan tiap reveal dan twist: langkah, bab, urutan; termasuk kematian yang direncanakan | isi rahasia -> secrets; bab paling awal -> reveal-guard | twists-1/2, reveal-ladder, deaths |
| outline/pacing.md, epigraphs.md | PLAN | ritme antar bab; kutipan awal bab yang direncanakan | - | pacing, epigraphs |
| research/ | REFERENCE | bahan riset luar | dianggap canon | - |

Slot pilihan (ada hanya jika dipesan lewat modules.json; selain itu berkasnya tidak ada dan tidak diperiksa):

| Slot | Jenis | Memiliki | Contoh 13th Knight |
|---|---|---|---|
| bible/creatures.md | FACT | jenis makhluk bukan tokoh bernama (monster, roh, dewa, titan) | enemies, spirits, gods, gods-hosts, titans, void-knights |
| bible/combat.md | FACT | aturan dan peran bertarung, kartu pertarungan | cast-combat-1/2, engine/battle.md tetap di pabrik |
| bible/equipment.md | FACT | senjata, baju, benda | armor, gear |
| modules/genres/ | CONFIG, RULE | genres.json (daftar genre), genre-guard.json, genres.md (piagam), comedy-voices.json | genres.md, genre-guard.json, genres.json, comedy-voices.json |
| modules/romance/ | PLAN, RULE | romance-plan.md (tahap), romance-pairs.json | romance-plan, romance-pairs.json |

## 7. Bagan 2 PROSES: slot di novel dan di pabrik

Slot novel (process/):

| Berkas | Jenis | Memiliki | Bukan di sini | Menampung (isi lama) |
|---|---|---|---|---|
| engine.json | STATE | arc, batch, HOLD (mesin) | - | ops/engine.json |
| blocked.md | STATE | alasan berhenti atau HOLD | - | ops/blocked.md |
| decisions.md | DECISION | sejarah keputusan bertanggal (bukan canon) | teks canon -> rumahnya | ops/decisions.md |
| records/summaries.md | RECORD | satu blok per bab dengan tag hook, open, debts, knows, first-use (ditulis bk.py) | - | bible/summaries.md |
| records/state.md | STATE | potret sekarang: lokasi, luka, pangkat, situasi terbuka (ditimpa tiap bab) | profil tetap -> characters | bible/state.md |
| records/threads.md | LEDGER | benang cerita: dibuka di bab mana, jatuh tempo arc mana, status | peristiwa -> summaries | bible/threads.md |
| records/debts.md | LEDGER | janji kecil yang harus dibayar | benang besar -> threads | bible/debts.md |
| records/knowledge.md | LEDGER | siapa tahu apa sejak bab berapa | kebenaran tersembunyi -> secrets | bible/knowledge.md |
| records/variety-log.json | RECORD | log variasi pembuka dan penutup | - | story/variety_log.json |
| records/audit.json, reading-page-url.txt | STATE | cap audit; tautan halaman baca | - | ops/setting-audit.json, reading-page.txt |
| drafts/ | WORK | draf bab; diedit berulang sampai gate, lalu hilang | - | ops/rewrite-drafts, rewrite-cards |
| checks/*.py | CONFIG | pemeriksa khusus novel (kalender) | - | checks/ |
| cache/ (tidak di-commit) | - | konteks, memori, kunci, log pemakaian, cadangan | - | ctx-cache, memory.sqlite, lock.json, context-log, usage, engine.json.bak |

Slot pabrik (akar repo), susunan tetap:

| Folder | Fungsi (satu jenis: alat atau aturan mesin) |
|---|---|
| tools/guard/ | penjaga: gate, validate, check_chapter, world_check, reveal_guard, setting_audit, policy_check, canon_check, debts, layout_check (baru) |
| tools/flow/ | alur: start, status, engine_state, lock, bk, novel, inbox, modules, save, archive, verify_batch |
| tools/context/ | konteks: context_pack, memory_index, memory_retrieve, rewrite_diff, prepass, precheck, variety |
| tools/optional/ | alat pesanan: genre_check, genre_advisor, romance_check, feel_check |
| tools/release/ | rilis: build_epub, release_epub, build_reading_page |
| tools/common.py | satu-satunya tempat jalur dan pembantu |
| tools/release/ | tambahan: export.py (format output pesanan novel), chapter_model.py (satu pengurai markdown) |
| engine/ | aturan mesin: writer-guide, craft-skills, plain-reading, battle, models.json, style-lock.sha256, layout.json (baru); owner.json = CONFIG tingkat pabrik (bahasa chat pemilik) |
| roles/ | dua peran: planner.md, writer.md |
| templates/novel/ | kerangka novel kosong dari layout.json, setiap berkas sudah berisi header kontrak |
| docs/ tests/ .github/ | decisions.md (log pabrik), STANDARD.md, tes, CI |

Dihapus (tanpa fungsi lagi): scores.csv, run-log.md, rewrite-queue.md, proposals-audit.md, bible/writer-digest.md (salinan turunan), schedule.json dan schedule.py (jadwal selalu MATI; satu penanda di engine.json), style/archive/old-chapter-*.md (pindah ke output/archive/).

## 8. Bagan 3 OUTPUT: slot

| Berkas | Jenis | Fungsi | Menampung (isi lama) |
|---|---|---|---|
| chapters/chapter-NNN.md | PRODUCT | bab jadi, baris pertama '# Chapter N: Title' | chapters/ |
| epub/arc-K.epub | PRODUCT | EPUB per arc, hanya saat arc lengkap | out/arc-K.epub |
| reading-page/index.html | PRODUCT | halaman baca | out/reading-page.html |
| archive/ | REFERENCE | bab lama yang digantikan dan riwayat | archive/ |

## 9. Header kontrak di setiap berkas dan judul bagian tetap

Setiap berkas markdown di template berisi baris 1 judul dan baris 2 kontrak, sehingga novel baru dan AI yang menulis langsung tahu batasnya. Contoh:

- # Characters
- Kind: FACT | Owns: fixed profile of each named individual | Not here: current state -> process/records/state.md; hidden truths -> secrets.md; story beats -> outline/arc-K.md
- Untuk .json: kunci _kind dan _about. Untuk .py, .txt, .csv, .sqlite: jenisnya ditulis di engine/layout.json (bukan di berkasnya).

| Berkas | Judul bagian tetap (H2) |
|---|---|
| premise.md | Pitch; Central question; Tone and promise |
| world.md | Overview; Places; Societies; Institutions; Daily life |
| systems.md | Overview; Rules; Limits and costs; Levels or ranks |
| characters.md | Cast list; lalu satu blok per tokoh dengan H3 tetap: Role; Age and look; Voice; Starting abilities; Fixed history; First chapter |
| groups.md | Overview; satu H3 per kelompok: Purpose; Members; Rules; Relations |
| relationships.md | Bonds at start; Family; Rivalries and alliances |
| secrets.md | Hidden truths; Planned misdirection |
| timeline.md | Calendar rules; Dated events |
| glossary.md | Names; Terms; Retired names (dengan alasan) |
| style/techniques.md | Techniques (satu H3 per teknik) |
| outline/arc-K.md | Header (rentang bab); Central question; Opposition; Resolution; Chapter lines ('Ch N / goal / conflict / payoff / hook / htype / pov / type') |
| records/threads.md, debts.md, knowledge.md | Open; Paid (setiap butir: bab dibuka, jatuh tempo, status) |
| records/state.md | Characters now; Places now; Open situation |

Bagian tanpa isi ditulis 'unused'. Isi di bawah judul bebas; judulnya tetap.

## 10. Apa yang bisa dan tidak bisa ditegakkan mesin

Pemeriksa baru: tools/layout_check.py (dari engine/layout.json), dijalankan start.py, validate.py, setting_audit, dan CI. ERROR memblokir commit.

| Pemeriksaan | Tingkat | Dapat dibangun? |
|---|---|---|
| Berkas inti hilang atau berkas di luar daftar | ERROR | ya |
| Baris 2 'Kind: ... / Owns: ... / Not here: ...' hilang atau jenisnya salah | ERROR | ya |
| Judul H2 standar hilang atau urutan salah | ERROR | ya |
| Baris panjang (80+ karakter) yang sama di dua berkas | ERROR | ya (sebagian sudah ada di context_pack) |
| Nama yang menjadi judul entri (H2 atau H3) di dua berkas, atau judul entri FACT tanpa baris di glossary | ERROR | ya (mesin tidak bisa mengenali nama di dalam kalimat, jadi hanya judul entri yang diperiksa) |
| Butir inbox selesai tanpa penunjuk | WARNING | ya |
| Teks canon di decisions.md | ERROR | TERBATAS: hanya istilah yang dipensiunkan dan pola yang dipaku di canon-facts.json; selebihnya hanya disiplin penulis (C7) |
| Pola lintas jenis (misal baris 'Ch N /' di luar outline dan records) | WARNING (tebakan) | ya, tapi hanya heuristik |
| Dua berkas mengatakan hal bertentangan dengan kata berbeda | - | TIDAK bisa penuh oleh mesin; hanya dikurangi oleh aturan C2 dan dicek saat audit membaca |

## 11. Standar penulisan berkas dan kode (docs/STANDARD.md)

| Jenis | Standar |
|---|---|
| Semua teks | UTF-8, akhir baris LF, satu baris kosong di akhir, tanpa spasi ujung baris. |
| Markdown | Baris 1 '# Judul'; baris 2 header kontrak; bagian pakai H2 tabel 9; nama berkas huruf kecil dengan tanda hubung; tanggal ubah tidak ditulis tangan (git mencatat). |
| JSON | Indentasi 1 spasi, '_about' paling atas, tanpa komentar, kunci snake_case. |
| Kode Python | Docstring modul: ringkasan, 'Usage:', kode keluar; main() dan blok __main__; snake_case; jalur hanya lewat common.py; tanpa nama tokoh atau novel. |
| Keluaran alat | Baris diawali ERROR, WARNING, atau INFO; baris akhir ringkasan; kode keluar 0 lolos, 1 ada ERROR, 2 salah pakai, 3 terkunci. |
| Catatan keputusan | '- YYYY-MM-DD judul: satu atau dua kalimat'. Pabrik di docs/decisions.md, novel di process/decisions.md. |
| Penamaan | SEMUA nama berkas dan folder huruf kecil (ditegakkan setting_audit); satu-satunya pengecualian AGENTS.md dan CLAUDE.md karena alat AI mencari nama persis itu. novel: slug huruf kecil; bab: chapter-NNN.md; arc: arc-K.md; E1-E11 pabrik, N1-N11 novel. |

## 12. Pemetaan jalur lama ke baru

| Jalur lama (per novel) | Jalur baru |
|---|---|
| story/ (kecuali catatan pabrik) | input/ |
| story/world-lock.*, bible/*.json | input/rules/ (romance dan genre ke input/modules/) |
| story/bible/state, summaries, debts, threads, knowledge | process/records/ |
| ops/ | process/ (cache ke process/cache/) |
| checks/ | process/checks/ |
| chapters/ | output/chapters/ |
| out/ | output/epub/ dan output/reading-page/ |
| archive/ | output/archive/ |

## 13. Fase kerja (tiap fase diuji dan di-push sendiri; belum ada yang dimulai)

| Fase | Pekerjaan | Risiko |
|---|---|---|
| F0 | tulis engine/layout.json dan docs/STANDARD.md; layout_check hanya MELAPOR | rendah |
| F1 | template novel dibuat penuh dari manifes dengan header kontrak; tes: novel baru mendapat semua slot inti | rendah |
| F2 | pindahkan LEDGER, STATE, RECORD keluar dari bible ke records; tambah tag new: di ringkasan (bk.py) dan langkah promosi planner; perbarui debts.py; hapus berkas mati; pindahkan teks canon dari decisions.md ke rumahnya | sedang: alur bab |
| F3 | gabung bible 13th Knight (pemetaan lengkap: ops/migration-map.md di novel) ke slot inti per jenis (git mv + gabung per bagian, judul asli dipertahankan, judul H2 standar ditambah); buat glossary sebagai registri nama | tinggi: paling banyak isi |
| F4 | ganti nama folder ke input/process/output lewat common.py; perbarui dokumen, CI, tes, hash terkunci (rehash_lock) | sedang |
| F5 | layout_check mulai memblokir; standar format ditegakkan; bagan v5 terbit | rendah |
| F6 | opsional: kelompokkan tools/ ke subfolder | sedang |

Struktur dipindah sebelum isi, isi sebelum penegakan, jadi alat tetap jalan di setiap langkah.

## 14. Yang tidak diverifikasi dan keputusan Anda

- Terverifikasi oleh skrip: setiap dari 108 berkas hidup novel 13th Knight punya tujuan atau status hapus (ops/migration-map.md di novel). Tidak diverifikasi: isi tiap berkas belum saya baca satu per satu, jadi pembagian isi bisa bergeser saat dikerjakan. power-system.md (11.000 kata) sebaiknya dipecah saat digabung.
- Tidak diverifikasi: alur bab penuh dengan susunan baru; baru diuji pada novel uji kosong, belum pada bab nyata.
- Tidak bisa dijamin: bentrok makna antar kalimat (dua berkas bertentangan dengan kata berbeda) tidak bisa dideteksi penuh oleh mesin (tabel 10). Rencana ini hanya mengurangi peluangnya.
- Rencana ini sudah ditinjau advisor dua kali; temuannya sudah dimasukkan.
- Keputusan A: ganti nama folder ke input/process/output (usulan saya) atau tetap story/ops/chapters/out dan hanya membakukan isinya (lebih murah)?
- Keputusan B: slot inti pada tabel 6 sudah pas, atau ada yang ingin berdiri sendiri atau digabung?
- Keputusan C: bab, EPUB, halaman baca dipisah subfolder di output/ (tabel 8): setuju?
- Keputusan D: slot pilihan (creatures, combat, equipment, modul) hanya ada jika dipesan (usulan saya), atau selalu ada walau kosong?
- Keputusan E: schedule.json dan schedule.py dihapus: setuju?
- Catatan bahasa dan format (perintah 2026-12-01, sudah dikerjakan): bahasa cerita, kata judul bab, dan format output adalah pengaturan per novel; bahasa chat tingkat pabrik. Hanya aksara Latin yang didukung.
- Keputusan F: decisions.md mulai diaudit dan teks canon di dalamnya dipindah ke berkas rumahnya: setuju?
