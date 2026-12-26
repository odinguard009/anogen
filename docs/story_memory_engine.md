# Story Memory Engine (Stage 5)

Markdown still sumber kebenaran. `process/memory.sqlite` (SQLite + FTS5, gitignored, can dibangun ulang kapan saja) hanya indeks turunan.

## Alat
`python3 tools/memory_index.py update|rebuild|query|stats|arc-digest`
- **Indeks otomatis:** `query`/`arc-digest` memanggil `update` more dulu; `save.py` memanggilnya (best effort, not pernah menggagalkan save) setelah tiap bab disimpan. Hanya file which hash-nya berubah which diindeks ulang.
- **Sumber -> tipe:** summaries (+arsip) = chapter; process/records/threads.md = thread; twists-*.md = twist; process/records/debts.md = debt; secrets.md = secret; timeline.md = event; characters.md = character; outline/arc-*.md = arc_outline.
- **Kolom:** id, type, chapter, arc, characters, summary, importance, status, source (provenance `file:baris`), last_updated, confidence, related_events, supersedes.
- **Aturan penurunan (without AI, without penilaian):** `characters` = nama kanon (`bible/glossary.md`) which muncul di teks; `arc` from rentang arc di `process/engine.json`; `importance=major` hanya bila barisnya sendiri menulis "(big)"/"major"; `status` from `[open]/[paid]` or `SUPERSEDED`; `confidence` selalu `derived`.
- **Deduplikasi:** baris bertipe sama with teks identik dimasukkan sekali (jumlah duplikat dilaporkan).
- **Query:** `--text` (FTS5), `--chars`, `--chapter` + `--near`, `--arc`, `--type`, `--status`, `--limit`; hasil urut major dulu.
- **Rolling arc digest:** `arc-digest K [--write]` = kalimat pertama tiap ringkasan bab di arc K (deterministik, with provenance). Bukan ringkasan tulisan AI.
- **Pemulihan:** indeks rusak dipindah ke `memory.sqlite.corrupt` and dibangun ulang from markdown.

## Hubungan with retrieval old
`memory_retrieve.py` (berbasis nama and nomor bab, dipakai `--retrieve`) not diganti. Indeks FTS adalah jalur tambahan for pertanyaan bebas (mis. "siapa which tahu soal liontin?"). None yet bukti bahwa salah satu more good.

## not yet diuji / none yet
- Precision and recall retrieval: **Not tested** (not exists kumpulan pertanyaan berlabel; membuatnya from data which sama will sirkular).
- Skala 850 bab: **Not tested**. when this 259 baris for 25 bab (Measured); FTS5 lokal cepat on ukuran that, tetapi not exists pengujian on ribuan baris.
- Validasi data cerita terstruktur (status karakter berubah without event, kontradiksi timeline) membutuhkan data terstruktur which none yet; markdown timeline berupa prosa. not diimplementasikan, not dipalsukan. `validate.py` hanya memeriksa hal which pasti (struktur, file, utang jatuh tempo, nama di luar kanon sebagai WARNING).
- Vector database: not ditambahkan; none yet bukti SQLite/FTS5 gagal.
