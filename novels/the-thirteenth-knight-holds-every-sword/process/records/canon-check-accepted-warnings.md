# Canon Check Warnings (Arc 0) — RESOLVED
Kind: RECORD | Owns: project record | Not here: canon facts -> input/bible/; chapter prose -> output/chapters/

Kind: QA
Status: resolved
Date: 2026-12-22

## Result
`python tools/canon_check.py` => **CANON CHECK: 0 error(s), 0 other**

## Warnings yang tadi muncul dan cara perbaikan

### A. Weekend dates (faktual) — fixed by explicit marker
- outline ch 1: `Sun 1 to Mon 2 Nov PR 112` — ditandai `weekend: ok` di `input/outline/arc-0.md` (insiden Minggu malam -> Senin pagi, faktual).
- outline ch 6: `Sat 7 Nov PR 112` — `weekend: ok` (depot ambush Sabtu, faktual).
- outline ch 7: `Sun 8 Nov PR 112` — `weekend: ok` (debrief Minggu, faktual).
Alasan: tanggal akhir pekan memang faktual; marker eksplisit (bukan diabaikan diam-diam).

### B. Text names weekday (referensi hari lampau) — fixed by explicit accepted list
- ch 3: Monday,Sunday (duty sheet "Sunday night into Monday morning") — accepted di `process/checks/weekday-accepted.txt`.
- ch 4: Sunday (pertanyaan tentang exchange runner Sunday night) — accepted.
- ch 10: Monday (slip "Last seen: Monday night") — accepted.
Alasan: referensi faktual ke event lampau, bukan tanggal chapter yang salah.

### C. Calendar mapping info — resolved as side effect
- 3 baris mapping (ch1/6/7) berasal dari `canon_repair.py` dry-run suggestions; hilang setelah `weekend: ok` ditambahkan.

## Rule
- Novel lolos canon_check hanya jika **0 errors AND 0 other/warnings**.
- Warning baru tidak boleh diabaikan diam-diam. Perbaiki, atau exempt eksplisit dengan alasan faktual + evidence.
