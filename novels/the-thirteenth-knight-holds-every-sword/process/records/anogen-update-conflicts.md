# Anogen Update - Daftar Konflik / Keputusan
Kind: RECORD | Owns: open conflicts requiring owner decision | Not here: canon facts -> master-canon.md
Status: DECIDED (K0-A, K1-A, K2-A, K3-A, K4-B, K5-A) - execution pending

## K0 - State kerja setengah-jadi (URGENT)
**Konteks:** eksekusi D1b/D2b sempat dimulai lalu di-stop. Working tree punya perubahan belum commit:
- docs/templates: `arc-0-production-checklist.md`, `opencode-production-workflow.md`, `template-plot-card.md`, `template-gate-checklist.md`, `template-summary.md`, `fase-4-readiness-packet.md` (baru)
- code/config: `tools/check_chapter.py` (D1b/D2b), `input/rules/world-lock.json` (`name_count_exempt_terms`)
- lock: `engine/style-lock.sha256` hash check_chapter sudah diupdate (owner order D1b/D2b) tapi belum diverifikasi oleh gate/test penuh

**Keputusan owner:** **K0-A** - lanjut dari state ini, rapikan + selesaikan D1b/D2b + verifikasi gate/test sampai hijau. **Tetap pause Fase 4.1**.

## K1 - D1b kapitalisasi vs name-count (owner order D1b)
**Masalah:** `format_check` minta istilah canon kapital (mis. `Field Law`), `check_chapter` menghitung istilah kapital sebagai nama/term (max 16).
**Keputusan owner:** **K1-A** - exempt minimal istilah konflik nyata saja (`Field Law`, `Aevum Doctrine`, `Pale Reckoning`).
**Implementasi:** config `name_count_exempt_terms` di `world-lock.json` + dukungan di `check_chapter.py` + update style-lock hash.
**Batas:** jangan exempt nama karakter; jangan menurunkan guard.

## K2 - D2b stray-word vs cast schema (owner order D2b)
**Masalah:** `check_chapter.py` lama cocok untuk cast list; world-lock sekarang cast dict. Deteksi stray-word butuh nama first-name.
**Keputusan owner:** **K2-A** - full key + first token saja.
**Implementasi:** `_NAMES` mendukung cast dict (full key + first token) di `check_chapter.py` + update style-lock hash.
**Batas:** jangan ambil semua token nama (risiko false positive).

## K3 - Pause Fase 4
**Masalah:** Fase 4 harus jelas di-pause sampai update Anogen selesai.
**Keputusan owner:** **K3-A** - tulis eksplisit: "PAUSE Fase 4 execution until Anogen update complete; resume Fase 4.1 only after update gates green + owner confirmation".

## K4 - Normalisasi label "master-canon.md (uppercase label)"
**Masalah:** teks `master-canon.md (uppercase label)` uppercase masih muncul di beberapa dokumen.
**Keputusan owner:** **K4-B** - ganti massal semua string `master-canon.md (uppercase label)` menjadi `master-canon.md` (sudah diterapkan ke file aktif md/json/txt; perlu verifikasi tidak merusak makna/JSON).

## K5 - AI-tell Node missing
**Masalah:** `ai_tells.py` bergantung Node; jika Node hilang hasil NOTE, bukan ERROR.
**Keputusan owner:** **K5-A** - NOTE `node missing` = gate belum lolos (Node wajib tersedia).

## Status keputusan
- [x] K0 diputuskan: K0-A
- [x] K1 diputuskan: K1-A
- [x] K2 diputuskan: K2-A
- [x] K3 diputuskan: K3-A
- [x] K4 diputuskan: K4-B
- [x] K5 diputuskan: K5-A
