# Arc 0 Production Checklist
Kind: WORK | Owns: project record | Not here: canon facts -> input/bible/; chapter prose -> output/chapters/

Kind: PROCESS
Status: active
Scope: Arc 0 (CH-001..CH-010) — Rooftop Before the Case
Rule: quality-first, 1 chapter per produksi (draft -> QA -> record -> lanjut). Jangan produksi batch tanpa konfirmasi.

## 0) Gate sebelum mulai (harus hijau)
- [ ] Baca `process/records/active-canon-locks.md` (ringkas lock aktif).
- [ ] Cek fakta karakter/setting dari bible/world-lock (umur, year, rank, nama, relasi, storage, tech). **Dilarang menebak.**
- [ ] Cek `process/records/locked-rule-trace.md`: rule aktif yang relevan (Vault/tech/progression/world-slice) harus muncul natural di prose, bukan cuma di docs. Tandai planned/shown/gap.
- [ ] Tulis `world:`/jenis world-building di summary dan plotline/beat sheet per chapter (biar tidak hilang).
- [ ] `python tools/canon_check.py` = PASS (0 errors, 0 other/warnings)
- [ ] `python tools/calendar_check.py` = PASS (0 errors, 0 warnings)
- [ ] Tidak ada warning tersisa (jika muncul: perbaiki atau exempt eksplisit dengan alasan faktual + evidence).
- [ ] `input/rules/world-lock.md` dibaca (Aevum v4, storage/vault, tech 1980+mana, progression log, world slice)
- [ ] `process/records/arc-0-beat-sheet.md` + card target dibaca
- [ ] `process/records/world-reveal-ledger.md` dicek (hindari ulang fakta)
- [ ] `process/records/character-progression-ledger.md` dicek (carry-over luka/gain)
- [ ] `process/records/ch-001-known-qa-baseline.md` dicek (isolasi noise CH-001)
- [ ] `process/records/opencode-production-workflow.md` dipakai saat sesi OpenCode
- [ ] `process/records/war-registry.md` dicek bila chapter punya war-scene

## 1) Urutan produksi Arc 0
- [x] CH-001 — The Rooftop (final aktif)
- [ ] CH-002 — Aevum Doctrine and Field Law (NEXT)
- [ ] CH-003 — Registry Card
- [ ] CH-004 — The Runner
- [ ] CH-005 — Ash-Frost
- [ ] CH-006 — The Wrong Face
- [ ] CH-007 — Debrief
- [ ] CH-008 — North Lantern Rain (full-team battle)
- [ ] CH-009 — Rain on Iron (HEART-01)
- [ ] CH-010 — The Human Knot (Arc 1 hook: Sera Iven)

## 2) Wajib per chapter (sebelum draft dianggap selesai)
- [ ] Word count 2500-4000 (no padding)
- [ ] Plot jelas (goal/conflict/payoff/hook)
- [ ] Battle plan ada (atau "no battle" eksplisit); battle scene >= 400 kata
- [ ] Battle clarity: A (aksi) / X (efek) / Y (limit) / Z (balasan musuh)
- [ ] **Progression Log** per battle: sebelum -> sesudah | gain/progres | cost/limit (semua karakter yang bertarung)
- [ ] Ability activation: [Name] Aevaseed ... [Action] ... [Unbind]/[Overbloom] bila dipakai
- [ ] Romance progress (all active pairs; Arc 0 aktif ROM-001/003/006/008/010)
- [ ] Comedy beat (1-2, natural)
- [ ] Horror/mystery beat
- [ ] Heart-touching moment
- [ ] Aftermath/cost
- [ ] Disclosure level (publik/internal/rahasia)
- [ ] **World Slice**: 1 domain, 1 slice, delivery, Known->New, rule 70/30
- [ ] Continuity: TL/Geo/karakter/objek konsisten dengan CH-001 dan ledger

## 3) Aturan Arc 0 yang jangan drift
- CH-001 canon: Tallow Row, duty sheet + Registry staff card, Lysette bawa Eden ke Aevum Doctrine and Field Law, identitas hooded stranger rahasia.
- Corvine: belum muncul sebagai penjelasan publik; boleh cameo/aksi rahasia hanya jika card mengunci (default Arc 1 opening). Penjelasan spirit beast di Arc 2.
- Vault/Storage: Vacuss Door/Sepiroth Gate eksklusif Eden; Sepiroth Vault di dalam Ark Heaven Vault; Stillwater = jiwa bisa pulang, tubuh mekanik tetap di Heaven Vault; Spirit Vault Card memanggil keduanya; kategori Vault Card (Item/Weapon/Armor/Spirit/dll).
- Tech: 1980 + mana engineering; no microchip/digital modern/internet/HP/satelit/roket/nuklir/space travel.
- Eden tidak pamer [Exa]/[Inead] publik. Tidak ada label Veil ke publik.
- Piers/Mira/Tomas bukan fokus solo battle. Main cast solo wajib: Eden/Lysette/Rowan/Clara/Felix (terpeta).
- WAR-001 (S) muncul di CH-004.

## 4) QA command (per chapter)
- `python tools/check_chapter.py <N>` (jika tersedia untuk flow ini)
- `python tools/validate.py`
- `python tools/canon_check.py`
- (opsional) rhythm/anti-slop manual pass untuk dialog/narasi

## 5) Records yang wajib diupdate setelah CH-N lolos
- `output/chapters/chapter-00N.md`
- `process/records/summaries.md` (format `## Ch N` + hook tag line)
- `process/records/state.md`
- `process/records/progress.md`
- `process/records/threads.md`
- `process/records/continuity-ledger.md`
- `process/records/world-reveal-ledger.md` (tandai fakta dunia yang benar-benar muncul)
- `process/records/character-progression-ledger.md` (sebelum->sesudah/gain/cost per battle)
- `process/engine.json` (current_chapter/next_chapter bila perlu)
- CR register (draft + QA/fix)

## 6) Release Arc 0 (setelah CH-010 lolos)
- Pastikan CH-001..CH-010 semua lolos QA/canon.
- Update `engine.json` + `process/records/release-state.json`.
- Build: `python tools/export.py --arc 0 --formats epub,docx --force`
- Copy ke `output/releases/arc-0/` dengan nama "By Opencode" (kumulatif mulai CH-001).
- Publish: `gh release create ...` (notes jelas, By Opencode).
- Verifikasi: `gh release view ...` asset ada.
- Catat CR release + URL.

## 7) Template Progression Log (copy)
- Nama: <state sebelum> -> <state sesudah> | gain: <skill/insting/kontrol> | cost: <luka/stamina/risiko/sosial>
