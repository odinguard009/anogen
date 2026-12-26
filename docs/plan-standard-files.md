# Anogen: standard file plan (DONE 2026-12-01; the live standard is docs/standard.md)

## 1. Tujuan and prinsip

Status: DIKERJAKAN (fase F0-F5). which dikerjakan berbeda from rencana di tiga hal, dicatat di docs/decisions.md. Teks di bawah adalah rencana aslinya. this standar umum dulu, berlaku for novel apa pun. Novel 13th Knight hanya dipakai sebagai kolom contoh.

- Satu berkas = satu fungsi = satu JENIS isi. Satu fakta = satu rumah. Berkas lain hanya menunjuk ke rumahnya, not menyalin.
- Susunan ditulis sekali sebagai manifes mesin (engine/layout.json). Template novel, pemeriksa, and bagan dibuat from manifes that.
- Slot inti must bermakna for novel apa pun (diuji with novel bayangan: misteri sekolah without sihir). Slot khusus genre bersifat pilihan and dipesan novel lewat orders.json.
- all nama folder and berkas bahasa Inggris. Bahasa Indonesia hanya for obrolan and halaman this.
- INPUT hanya berisi hal which not ditulis alur bab. Apa pun which berubah tiap bab exists di PROSES.

## 2. Sumber bentrokan which already terjadi

- Perintah Anda ditulis sebagai prosa di banyak berkas sekaligus (inbox, decisions, bible, style): bentrok dua kali or more.
- decisions.md memuat teks canon (misal putusan kalender) padahal ia hanya sejarah; setting_audit melewatinya.
- Satu topik tersebar: kekuatan di power-system, armor, gear, summoning-logic, first-use, cast-combat; romansa di tiga berkas; pengetahuan tokoh di knowledge, secrets, reveal-ladder.
- Fakta still and keadaan which berubah bercampur (misal pangkat awal vs pangkat sekarang, rahasia vs siapa already tahu).
- Rencana (not yet terjadi) and catatan (already terjadi) bercampur di bible and outline.
- Nama berkas not menyatakan fungsi (twists-1, twists-2, cast-combat-1, cast-combat-2).

## 3. Susunan 3 bagan di tingkat novel

| Folder | Bagan | Isi | Ditulis oleh |
|---|---|---|---|
| novels/<slug>/input/ | 1 INPUT | bahan baku and aturan: apa which benar, apa which dilarang, apa which direncanakan, bagaimana menulis | Anda lewat AI (pabrik hanya menulis inbox and daftar pesanan) |
| novels/<slug>/process/ | 2 PROSES | apa which berubah tiap bab: catatan, keadaan, daftar utang, draf, keputusan, cache | pabrik |
| novels/<slug>/output/ | 3 OUTPUT | bab so, EPUB, halaman baca, arsip | pabrik |

Pabrik bersama (tools, engine, roles, templates, docs, tests) exists di akar repo = bagan PROSES tingkat pabrik. Nama old story, ops, chapters, out hilang (pemetaan di tabel 12).

## 4. Dua belas jenis isi and dua jenis teknis (satu berkas hanya satu jenis)

| Jenis | Uji satu kalimat | Contoh isi |
|---|---|---|
| RULE | berisi 'must' or 'dilarang'; can diperiksa mesin or mengunci kata | aturan dunia, kata terlarang, kapan rahasia boleh muncul |
| FACT | benar sejak halaman 1 until Anda mengubahnya; not berubah because bab ditulis | tempat, aturan sistem khusus, profil still tokoh, rahasia tersembunyi |
| PLAN | tentang bab which not yet ditulis; usang setelah ditulis | peta arc, satu baris per bab, ritme |
| STYLE | tentang CARA menulis kalimat; without isi cerita | paket gaya, tingkat baca, teknik humor |
| ORDER | kata-kata Anda apa adanya, bertanggal | permintaan awal, antrean ide |
| CONFIG | saklar and daftar for alat; without prosa | alat which dipesan, daftar genre |
| LEDGER | daftar butir which STATUSNYA bergerak tiap bab | benang cerita terbuka/terbayar, utang, siapa tahu apa |
| RECORD | apa which dilakukan halaman; ditambah per bab, blok sebuah bab hanya diganti if bab that ditulis ulang | ringkasan per bab with tag |
| STATE | potret terakhir; ditimpa tiap bab | di mana tokoh, luka, pangkat sekarang |
| DECISION | sejarah alasan, bertanggal; BUKAN sumber canon | mengapa aturan diubah |
| PRODUCT | hasil for pembaca | bab, EPUB, halaman baca |
| REFERENCE | bahan luar; bukan canon | catatan riset |
| DERIVED (teknis) | dibuat otomatis from berkas lain; not pernah diedit tangan | index.md from layout.json |
| WORK (teknis) | berkas kerja sementara which boleh diedit berulang; hilang setelah gate | draf bab |

## 5. Sembilan aturan anti-bentrok

- C1. Satu berkas hanya satu jenis (tabel 4). Berkas menyatakan jenisnya di baris kedua (tabel 9).
- C2. Satu fakta, satu rumah. Berkas lain menulis 'see: berkas#bagian', not menyalin teks.
- C3. Nama (tokoh, tempat, istilah) didaftarkan sekali di glossary.md bersama berkas rumahnya. Nama which menjadi judul entri di dua berkas = ERROR.
- C4. Prioritas hanya berlaku for RULE terhadap which lain; jenis which berbeda not saling bersaing. Urutan which already exists still: world-lock > novel.md > style-pack > berkas bible lain.
- C5. Pasangan mesin and prosa: JSON berwenang; prosanya menulis 'derived from <json>' and not boleh bertentangan.
- C6. ORDER: setelah diproses, isinya pindah ke berkas rumah; butir inbox ditandai selesai with penunjuk, without salinan isi.
- C7. DECISION hanya sejarah. Canon not boleh hidup di decisions.md; teks canon di sana dipindah ke rumahnya (and decisions.md mulai diaudit).
- C8. Perubahan di tengah cerita (luka, pangkat, lokasi, siapa tahu apa) not pernah ditulis ke FACT; ditulis ke STATE or LEDGER oleh alur bab.
- C9. Alur bab not pernah menulis ke INPUT. Tokoh, tempat, or istilah new which muncul di sebuah bab dicatat di ringkasan bab with tag 'new:' (nama, jenis, satu kalimat). Planner mempromosikannya ke glossary and berkas FACT which tepat when akhir arc, and mencatatnya di decisions.md. until that, pemeriksa nama menganggap nama bertag new: already terdaftar.

## 6. Bagan 1 INPUT: slot inti (sama di all novel)

Setiap slot diuji with novel bayangan 'misteri sekolah without sihir': semuanya still bermakna (systems = aturan sekolah, groups = geng and guru). Kolom terakhir hanya contoh from 13th Knight.

| Berkas | Jenis | Memiliki (Owns) | Bukan di sini (Not here -> rumah) | Contoh di 13th Knight |
|---|---|---|---|---|
| novel.md | RULE | aturan terkunci tingkat novel (N1-N11) | fakta dunia -> bible; gaya -> style-pack | N1-N11: judul bab, baca polos, batas arc |
| brief.md | ORDER | permintaan awal and batas arc and buku | ide new -> inbox.md | seed novel, batas arc and buku |
| inbox.md | ORDER | antrean ide and belokan arah from Anda | hasil which already diproses -> rumahnya | ide: ..., belokkan arah: ... |
| modules.json | CONFIG | alat and slot pilihan which dipesan, pengaturan konteks, and pengaturan produksi (story_language, chapter_word, output_formats, batas kata) which sekarang exists di blok Machine settings brief.md and pindah ke sini on fase F1 | prosa apa pun | modul genres and romance; blok Machine settings |
| rules/world-lock.json (+ world-lock.md turunan) | RULE | istilah and nama which boleh and dilarang, daftar tokoh for penjaga | penjelasan dunia -> world.md | nama and istilah which dilarang |
| rules/canon-facts.json | RULE | fakta terpaku with pola and berkas rujukannya | teks fakta that sendiri -> rumahnya | kalender, pangkat still |
| rules/reveal-guard.json | RULE | bab paling awal sebuah rahasia boleh muncul | isi rahasia -> secrets.md | satu rahasia, bab paling awal |
| style/style-pack.md | STYLE | satu-satunya sumber gaya (terkunci hash) | isi cerita | paket gaya |
| style/profile.md, audience.md, banned.md, capitalization.md, techniques.md | STYLE | sudut pandang and suara, tingkat baca, kata terlarang, huruf besar, teknik khusus novel (aturan deskripsi pertama kali, humor, intrik) | isi cerita (siapa which lucu -> characters) | first-use, intrigue-craft, bagian teknik comedy |
| index.md | DERIVED | daftar isi dibuat otomatis from layout.json and header berkas | ditulis tangan | bible/index.md (diganti) |
| bible/premise.md | FACT | janji cerita: pitch, pertanyaan pusat, nada | dunia -> world; arah akhir -> outline/series | premise |
| bible/world.md | FACT | tempat, masyarakat, lembaga, kehidupan sehari-hari | aturan khusus -> systems; sejarah bertanggal -> timeline | world, continents, nations, politics, academy |
| bible/systems.md | FACT | aturan khusus dunia: sihir, teknologi, hukum, olahraga, or aturan sekolah; batas, biaya, tingkatan | kemampuan satu tokoh -> characters; peralatan -> equipment (if dipesan) | power-system, tech, summoning-logic |
| bible/characters.md | FACT | profil still tiap tokoh bernama | kondisi sekarang -> state; rahasia -> secrets; alur -> outline | characters, liora, mother, argentine |
| bible/groups.md | FACT | organisasi and pihak which berlawanan (kelompok) | tokoh individu -> characters | orders, ashen-crowns, invaders |
| bible/relationships.md | FACT | ikatan which already exists di awal: keluarga, sejarah, persaingan | perkembangannya -> state and records; rencana tahap -> modul romance | bagian hubungan from romance |
| bible/secrets.md | FACT | kebenaran tersembunyi (apa which benar but not yet diketahui) | siapa tahu apa -> records/knowledge; kapan boleh muncul -> reveal-guard | secrets |
| bible/timeline.md | FACT | aturan kalender and peristiwa bertanggal which still | rencana bab -> outline; sejarah bab -> records | calendar, timeline |
| bible/glossary.md | FACT | registri nama and istilah: ejaan, arti satu baris, berkas rumah, nama which dipensiunkan | penjelasan panjang -> rumahnya | glossary, names, canon_names |
| outline/series.md | PLAN | peta arc and arah akhir | per bab -> arc-K | series |
| outline/arc-K.md | PLAN | rencana tiap bab di arc K | fakta dunia | arc-1 until arc-18 |
| outline/reveals.md | PLAN | rencana pembangunan tiap reveal and twist: langkah, bab, urutan; termasuk kematian which direncanakan | isi rahasia -> secrets; bab paling awal -> reveal-guard | twists-1/2, reveal-ladder, deaths |
| outline/pacing.md, epigraphs.md | PLAN | ritme antar bab; kutipan awal bab which direncanakan | - | pacing, epigraphs |
| research/ | REFERENCE | bahan riset luar | dianggap canon | - |

Slot pilihan (exists hanya if dipesan lewat modules.json; selain that berkasnya not exists and not diperiksa):

| Slot | Jenis | Memiliki | Contoh 13th Knight |
|---|---|---|---|
| bible/creatures.md | FACT | jenis makhluk bukan tokoh bernama (monster, roh, dewa, titan) | enemies, spirits, gods, gods-hosts, titans, void-knights |
| bible/combat.md | FACT | aturan and peran bertarung, kartu pertarungan | cast-combat-1/2, engine/battle.md still di pabrik |
| bible/equipment.md | FACT | senjata, baju, benda | armor, gear |
| modules/genres/ | CONFIG, RULE | genres.json (daftar genre), genre-guard.json, genres.md (piagam), comedy-voices.json | genres.md, genre-guard.json, genres.json, comedy-voices.json |
| modules/romance/ | PLAN, RULE | romance-plan.md (tahap), romance-pairs.json | romance-plan, romance-pairs.json |

## 7. Bagan 2 PROSES: slot di novel and di pabrik

Slot novel (process/):

| Berkas | Jenis | Memiliki | Bukan di sini | Menampung (isi old) |
|---|---|---|---|---|
| engine.json | STATE | arc, batch, HOLD (mesin) | - | ops/engine.json |
| blocked.md | STATE | alasan berhenti or HOLD | - | ops/blocked.md |
| decisions.md | DECISION | sejarah keputusan bertanggal (bukan canon) | teks canon -> rumahnya | ops/decisions.md |
| records/summaries.md | RECORD | satu blok per bab with tag hook, open, debts, knows, first-use (ditulis bk.py) | - | bible/summaries.md |
| records/state.md | STATE | potret sekarang: lokasi, luka, pangkat, situasi terbuka (ditimpa tiap bab) | profil still -> characters | bible/state.md |
| records/threads.md | LEDGER | benang cerita: dibuka di bab mana, jatuh tempo arc mana, status | peristiwa -> summaries | bible/threads.md |
| records/debts.md | LEDGER | janji kecil which must dibayar | benang besar -> threads | bible/debts.md |
| records/knowledge.md | LEDGER | siapa tahu apa sejak bab berapa | kebenaran tersembunyi -> secrets | bible/knowledge.md |
| records/variety-log.json | RECORD | log variasi pembuka and penutup | - | story/variety_log.json |
| records/audit.json, reading-page-url.txt | STATE | cap audit; tautan halaman baca | - | ops/setting-audit.json, reading-page.txt |
| drafts/ | WORK | draf bab; diedit berulang until gate, then hilang | - | ops/rewrite-drafts, rewrite-cards |
| checks/*.py | CONFIG | pemeriksa khusus novel (kalender) | - | checks/ |
| cache/ (not di-commit) | - | konteks, memori, kunci, log pemakaian, cadangan | - | ctx-cache, memory.sqlite, lock.json, context-log, usage, engine.json.bak |

Slot pabrik (akar repo), susunan still:

| Folder | Fungsi (satu jenis: alat or aturan mesin) |
|---|---|
| tools/guard/ | penjaga: gate, validate, check_chapter, world_check, reveal_guard, setting_audit, policy_check, canon_check, debts, layout_check (new) |
| tools/flow/ | alur: start, status, engine_state, lock, bk, novel, inbox, modules, save, archive, verify_batch |
| tools/context/ | konteks: context_pack, memory_index, memory_retrieve, rewrite_diff, prepass, precheck, variety |
| tools/optional/ | alat pesanan: genre_check, genre_advisor, romance_check, feel_check |
| tools/release/ | rilis: build_epub, release_epub, build_reading_page |
| tools/common.py | satu-satunya tempat jalur and pembantu |
| tools/release/ | tambahan: export.py (format output pesanan novel), chapter_model.py (satu pengurai markdown) |
| engine/ | aturan mesin: writer-guide, craft-skills, plain-reading, battle, models.json, style-lock.sha256, layout.json (new); owner.json = CONFIG tingkat pabrik (bahasa chat pemilik) |
| roles/ | dua peran: planner.md, writer.md |
| templates/novel/ | kerangka novel kosong from layout.json, setiap berkas already berisi header kontrak |
| docs/ tests/ .github/ | decisions.md (log pabrik), STANDARD.md, tes, CI |

Dihapus (without fungsi lagi): scores.csv, run-log.md, rewrite-queue.md, proposals-audit.md, bible/writer-digest.md (salinan turunan), schedule.json and schedule.py (jadwal selalu MATI; satu penanda di engine.json), style/archive/old-chapter-*.md (pindah ke output/archive/).

## 8. Bagan 3 OUTPUT: slot

| Berkas | Jenis | Fungsi | Menampung (isi old) |
|---|---|---|---|
| chapters/chapter-NNN.md | PRODUCT | bab so, baris pertama '# Chapter N: Title' | chapters/ |
| epub/arc-K.epub | PRODUCT | EPUB per arc, hanya when arc lengkap | out/arc-K.epub |
| reading-page/index.html | PRODUCT | halaman baca | out/reading-page.html |
| archive/ | REFERENCE | bab old which digantikan and riwayat | archive/ |

## 9. Header kontrak di setiap berkas and judul bagian still

Setiap berkas markdown di template berisi baris 1 judul and baris 2 kontrak, sehingga novel new and AI which menulis langsung tahu batasnya. Contoh:

- # Characters
- Kind: FACT | Owns: fixed profile of each named individual | Not here: current state -> process/records/state.md; hidden truths -> secrets.md; story beats -> outline/arc-K.md
- for .json: kunci _kind and _about. for .py, .txt, .csv, .sqlite: jenisnya ditulis di engine/layout.json (bukan di berkasnya).

| Berkas | Judul bagian still (H2) |
|---|---|
| premise.md | Pitch; Central question; Tone and promise |
| world.md | Overview; Places; Societies; Institutions; Daily life |
| systems.md | Overview; Rules; Limits and costs; Levels or ranks |
| characters.md | Cast list; then satu blok per tokoh with H3 still: Role; Age and look; Voice; Starting abilities; Fixed history; First chapter |
| groups.md | Overview; satu H3 per kelompok: Purpose; Members; Rules; Relations |
| relationships.md | Bonds at start; Family; Rivalries and alliances |
| secrets.md | Hidden truths; Planned misdirection |
| timeline.md | Calendar rules; Dated events |
| glossary.md | Names; Terms; Retired names (with alasan) |
| style/techniques.md | Techniques (satu H3 per teknik) |
| outline/arc-K.md | Header (rentang bab); Central question; Opposition; Resolution; Chapter lines ('Ch N / goal / conflict / payoff / hook / htype / pov / type') |
| records/threads.md, debts.md, knowledge.md | Open; Paid (setiap butir: bab dibuka, jatuh tempo, status) |
| records/state.md | Characters now; Places now; Open situation |

Bagian without isi ditulis 'unused'. Isi di bawah judul bebas; judulnya still.

## 10. Apa which can and not can ditegakkan mesin

Pemeriksa new: tools/layout_check.py (from engine/layout.json), dijalankan start.py, validate.py, setting_audit, and CI. ERROR memblokir commit.

| Pemeriksaan | Tingkat | Dapat dibangun? |
|---|---|---|
| Berkas inti hilang or berkas di luar daftar | ERROR | ya |
| Baris 2 'Kind: ... / Owns: ... / Not here: ...' hilang or jenisnya salah | ERROR | ya |
| Judul H2 standar hilang or urutan salah | ERROR | ya |
| Baris panjang (80+ karakter) which sama di dua berkas | ERROR | ya (sebagian already exists di context_pack) |
| Nama which menjadi judul entri (H2 or H3) di dua berkas, or judul entri FACT without baris di glossary | ERROR | ya (mesin not can mengenali nama di in kalimat, so hanya judul entri which diperiksa) |
| Butir inbox selesai without penunjuk | WARNING | ya |
| Teks canon di decisions.md | ERROR | TERBATAS: hanya istilah which dipensiunkan and pola which dipaku di canon-facts.json; selebihnya hanya disiplin penulis (C7) |
| Pola lintas jenis (misal baris 'Ch N /' di luar outline and records) | WARNING (tebakan) | ya, but hanya heuristik |
| Dua berkas mengatakan hal bertentangan with kata berbeda | - | not can penuh oleh mesin; hanya dikurangi oleh aturan C2 and dicek when audit membaca |

## 11. Standar penulisan berkas and kode (docs/STANDARD.md)

| Jenis | Standar |
|---|---|
| all teks | UTF-8, akhir baris LF, satu baris kosong di akhir, without spasi ujung baris. |
| Markdown | Baris 1 '# Judul'; baris 2 header kontrak; bagian pakai H2 tabel 9; nama berkas huruf kecil with tanda hubung; tanggal ubah not ditulis tangan (git mencatat). |
| JSON | Indentasi 1 spasi, '_about' paling atas, without komentar, kunci snake_case. |
| Kode Python | Docstring modul: ringkasan, 'Usage:', kode keluar; main() and blok __main__; snake_case; jalur hanya lewat common.py; without nama tokoh or novel. |
| Keluaran alat | Baris diawali ERROR, WARNING, or INFO; baris akhir ringkasan; kode keluar 0 lolos, 1 exists ERROR, 2 salah pakai, 3 terkunci. |
| Catatan keputusan | '- YYYY-MM-DD judul: satu or dua kalimat'. Pabrik di docs/decisions.md, novel di process/decisions.md. |
| Penamaan | all nama berkas and folder huruf kecil (ditegakkan setting_audit); satu-satunya pengecualian AGENTS.md and CLAUDE.md because alat AI mencari nama persis that. novel: slug huruf kecil; bab: chapter-NNN.md; arc: arc-K.md; E1-E11 pabrik, N1-N11 novel. |

## 12. Pemetaan jalur old ke new

| Jalur old (per novel) | Jalur new |
|---|---|
| story/ (kecuali catatan pabrik) | input/ |
| story/world-lock.*, bible/*.json | input/rules/ (romance and genre ke input/modules/) |
| story/bible/state, summaries, debts, threads, knowledge | process/records/ |
| ops/ | process/ (cache ke process/cache/) |
| checks/ | process/checks/ |
| chapters/ | output/chapters/ |
| out/ | output/epub/ and output/reading-page/ |
| archive/ | output/archive/ |

## 13. Fase kerja (tiap fase diuji and di-push sendiri; none yet which dimulai)

| Fase | Pekerjaan | Risiko |
|---|---|---|
| F0 | tulis engine/layout.json and docs/STANDARD.md; layout_check hanya MELAPOR | rendah |
| F1 | template novel dibuat penuh from manifes with header kontrak; tes: novel new mendapat all slot inti | rendah |
| F2 | pindahkan LEDGER, STATE, RECORD keluar from bible ke records; tambah tag new: di ringkasan (bk.py) and langkah promosi planner; perbarui debts.py; hapus berkas mati; pindahkan teks canon from decisions.md ke rumahnya | sedang: alur bab |
| F3 | gabung bible 13th Knight (pemetaan lengkap: ops/migration-map.md di novel) ke slot inti per jenis (git mv + gabung per bagian, judul asli dipertahankan, judul H2 standar ditambah); buat glossary sebagai registri nama | tinggi: paling banyak isi |
| F4 | ganti nama folder ke input/process/output lewat common.py; perbarui dokumen, CI, tes, hash terkunci (rehash_lock) | sedang |
| F5 | layout_check mulai memblokir; standar format ditegakkan; bagan v5 terbit | rendah |
| F6 | opsional: kelompokkan tools/ ke subfolder | sedang |

Struktur dipindah sebelum isi, isi sebelum penegakan, so alat still jalan di setiap langkah.

## 14. which not diverifikasi and keputusan Anda

- Terverifikasi oleh skrip: setiap from 108 berkas hidup novel 13th Knight punya tujuan or status hapus (ops/migration-map.md di novel). not diverifikasi: isi tiap berkas not yet I baca satu per satu, so pembagian isi can bergeser when dikerjakan. power-system.md (11.000 kata) sebaiknya dipecah when digabung.
- not diverifikasi: alur bab penuh with susunan new; new diuji on novel uji kosong, not yet on bab nyata.
- not can dijamin: bentrok makna antar kalimat (dua berkas bertentangan with kata berbeda) not can dideteksi penuh oleh mesin (tabel 10). Rencana this hanya mengurangi peluangnya.
- Rencana this already ditinjau advisor dua kali; temuannya already dimasukkan.
- Keputusan A: ganti nama folder ke input/process/output (usulan I) or still story/ops/chapters/out and hanya membakukan isinya (more murah)?
- Keputusan B: slot inti on tabel 6 already pas, or exists which ingin berdiri sendiri or digabung?
- Keputusan C: bab, EPUB, halaman baca dipisah subfolder di output/ (tabel 8): setuju?
- Keputusan D: slot pilihan (creatures, combat, equipment, modul) hanya exists if dipesan (usulan I), or selalu exists walau kosong?
- Keputusan E: schedule.json and schedule.py dihapus: setuju?
- Catatan bahasa and format (perintah 2026-12-01, already dikerjakan): bahasa cerita, kata judul bab, and format output adalah pengaturan per novel; bahasa chat tingkat pabrik. Hanya aksara Latin which didukung.
- Keputusan F: decisions.md mulai diaudit and teks canon di dalamnya dipindah ke berkas rumahnya: setuju?
