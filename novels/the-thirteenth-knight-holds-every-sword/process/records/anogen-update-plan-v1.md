# Anogen Update Plan v1.1 (Pause Fase 4)
Kind: WORK | Owns: execution plan for Anogen system update before Fase 4 rebuild | Not here: canon facts -> master-canon.md
Status: ACTIVE - decisions locked (K0-A,K1-A,K2-A,K3-A,K4-B,K5-A). Execution pending verification.

## 0) Keputusan & Batas (LOCKED)
- **FASE 4 PAUSE.** Jangan mulai Fase 4.1 rebuild sampai update Anogen selesai, semua gate/test hijau, dan owner konfirmasi lanjut.
- Canon source tunggal: `process/records/master-canon.md`.
- Derived machine rules (sync, bukan sumber canon): `input/rules/world-lock.json`, `input/rules/reveal-guard.json`, `input/rules/canon-facts.json`, `process/records/world-lock.md`.
- Konflik canon: `master-canon.md` menang -> perbaiki master-canon -> `python tools/sync_master_canon.py --write` -> `--check` -> gate.
- No-guess canon: jangan fabrikasi umur/tahun/rank/nama/relasi/storage/tech/timeline. Jika tidak ada sumber: tandai UNKNOWN di record.
- Dilarang push git. Dilarang commit `.serena/`.
- Style-lock (E7): file terkunci tidak diubah tanpa owner order. **Owner sudah memberi order D1b/D2b** (K1/K2). Perubahan style-lock hanya untuk hash `tools/check_chapter.py` yang sah.
- K5-A: NOTE `node missing` dari `ai_tells.py` = **TIDAK lolos gate**.

## 1) Tujuan
Membuat Anogen benar-benar siap pakai untuk rebuild Fase 4: canon tidak drift, workflow jelas, anti-filler/AI-tell aktif, tool konsisten, tanpa regresi.

## 2) Definisi Selesai (DoD)
1. Semua item A-D selesai.
2. Tidak ada perubahan setengah-jadi yang merusak gate.
3. K4-B terverifikasi (tidak merusak JSON/teks aktif).
4. Bukti command output hijau (lihat Workstream E).
5. `git status` bersih dari file sampah; `.serena` tidak ada.
6. Fase 4.1 tetap belum dimulai.

## 3) Workstream A - Workflow & Dokumen (aman)
### A1. Pause Fase 4 eksplisit (K3-A)
- `fase-4-readiness-packet.md`: status PAUSE; start CH-002 rebuild = BLOCKED sampai update selesai + gates/tests green + owner konfirmasi.
- `arc-0-production-checklist.md`: state pre-rebuild jelas.
**DoD:** tidak ada dokumen aktif yang menyiratkan Fase 4.1 dimulai.

### A2. Workflow produksi final
- `opencode-production-workflow.md` wajib memuat: master-canon source, no-guess, anti-filler, 1 chapter/cycle, gate wajib (`gate.py`, `ai_tells`, `canon_check`, `calendar_check`, `format_check`, `validate`), Node required (missing-node NOTE = fail), role main vs subagent read-only.
**DoD:** workflow bisa dijalankan tanpa asumsi.

### A3. Templates produksi anti-miss
- `template-plot-card.md`: master-canon IDs, scene function, state change, anti-filler, epigraph, ai-tell self-check.
- `template-gate-checklist.md`: sync_master_canon, gate, ai_tells, canon/calendar 0 warning, validate/format.
- `template-summary.md`: IDs + gate notes.
- `template-arc-tracker.md`: ID master-canon.
**DoD:** template memaksa disiplin.

### A4. Normalisasi referensi (K4-B)
- Ganti massal string `master-canon.md (uppercase label)` -> `master-canon.md` pada file aktif (md/json/txt scope yang dipilih).
- Verifikasi JSON tetap valid; verifikasi makna kalimat tidak rusak.
**Bukti:** cek JSON parse + rg sisa string.

## 4) Workstream B - Anti-Filler/Padding & AI-Tell
### B1. Definisi operasional filler/padding
Filler/padding = teks yang menambah kata tapi tidak menambah aksi, keputusan, konsekuensi, perubahan status/relasi, info canon relevan, atau emosi yang mengubah keadaan.

### B2. Guardrail teknis
- `gate.py` sudah memanggil `ai_tells.py`, `rhythm_check.py --enforce`, `format_check.py --enforce`, `canon/calendar/validate` chain.
- `ai_tells.py` aktif untuk English; butuh Node.
- K5-A: missing-node NOTE = tidak lolos.
**Bukti:** `python tools/ai_tells.py 1 --novel the-thirteenth-knight-holds-every-sword` = 0 errors, 0 warnings.

### B3. Guardrail proses manual
- Plot card wajib: "apa yang berubah di akhir chapter?"
- Jika wordcount kurang: tambah beat konkret, bukan pengulangan.
- Sebelum gate: potong recap bloat, dialog hampa, emosi berulang.

## 5) Workstream C - Kesehatan Tool/Config
### C1. Regresi yang sudah diperbaiki (jangan regress)
- `common.read()` fallback arsip input.
- `layout_check` fallback arsip/aktif.
- `docs_check` fallback arsip.
- `memory_index.py` `_resolve()` fixed.
- `world_slice.py` import `STORY` fixed.
- `test_tools.py` fixture fallback layout arsip.
**Bukti:** `python tools/test_tools.py` = ALL TESTS PASSED.

### C2. D1b - Kapitalisasi vs name-count (K1-A)
- Tambah dukungan config `name_count_exempt_terms` di `check_chapter.py`.
- Isi minimal di `world-lock.json`: `Field Law`, `Aevum Doctrine`, `Pale Reckoning`.
- Jangan exempt nama karakter. Jangan turunkan limit.
- Update style-lock hash `tools/check_chapter.py` (owner order D1b).
**Bukti:** `check_chapter.py` CH001 = SUMMARY: OK; `format_check` CH001 = ok.

### C3. D2b - Stray-word vs cast schema (K2-A)
- `_NAMES` mendukung cast dict: full key + first token saja.
- Update style-lock hash `tools/check_chapter.py` (satu paket D1b/D2b).
**Bukti:** test_tools.py pass (termasuk syntax_check/stray word case).

### C4. Style-lock procedure (wajib)
- Hanya karena owner order D1b/D2b.
- Hash dihitung dari bytes file dengan LF normalization.
- Update `engine/style-lock.sha256`.
- Jalankan `policy_check.py`, `ci.py`, `test_tools.py`.

## 6) Workstream D - Urutan Eksekusi Aman
1. Rapikan docs/templates/plan (A1-A4, K3-A/K4-B) - aman.
2. Pastikan code/config D1b/D2b minimal (C2/C3).
3. Update style-lock hash (C4).
4. Verifikasi penuh (E).
5. Fix issue bila ada (tanpa melemahkan guard).
6. Commit bersih per batch logis, no push.
7. Laporan bukti; Fase 4.1 tetap pause.

## 7) Workstream E - Verifikasi (bukti wajib)
```bat
python tools/sync_master_canon.py --check
python tools/canon_check.py
python tools/calendar_check.py
python tools/setting_audit.py
python tools/layout_check.py
python tools/docs_check.py
python tools/policy_check.py
python tools/format_check.py 1-1 --novel the-thirteenth-knight-holds-every-sword
python tools/validate.py 1-100 --novel the-thirteenth-knight-holds-every-sword
python tools/ai_tells.py 1 --novel the-thirteenth-knight-holds-every-sword
python tools/ci.py
python tools/test_tools.py
```
Kriteria lulus:
- sync/canon/calendar/setting/layout/docs/policy/format/validate hijau
- ai_tells 0 errors dan bukan missing-node NOTE
- CI GREEN
- test_tools ALL TESTS PASSED

## 8) Risiko Sisa
- False positive stray-word setelah D2b (mitigasi: K2-A first token only + test).
- Istilah kapital lain konflik saat rebuild (mitigasi: tambah exempt term minimal dengan bukti).
- Perubahan K4-B merusak string JSON/teks (mitigasi: JSON parse + gate).
- AI-tell tergantung Node (K5-A).
- Fase 4.1 harus tetap pause sampai owner konfirmasi lanjut.
