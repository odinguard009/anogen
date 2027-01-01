# OpenCode Chapter Gate Checklist (MANDATORY)
Kind: RECORD | Owns: Mandatory per-chapter gate checklist, evidence rules, and failure-prevention controls | Not here: canon truth, chapter prose

## A. Non-negotiable rules
- Follow Anogen workflow. No self-made workflow.
- Master canon = `process/records/master-canon.md`. If conflict, master canon wins.
- No filler/rambling. 2500-3200 words per chapter, but only useful story substance.
- No production without gates. No CH N+1 before CH N is green.
- Max 2 agents total. Main agent writes; optional QA subagent is read-only.
- Large batch assignment (even 50+ chapters) does NOT change process: execute one chapter at a time, in order, full gates each. No speed/progress chasing; quality first.

## B. Before writing CH N
1. Read beat row for CH N (arc beatsheet).
2. Read previous chapter ending (hook continuity).
3. Read relevant canon/rules: master-canon, BRV/cadence/ability QA tracker, battle format (if fight), world-lock constraints.
4. Confirm names/terms exist in canon/glossary; do not invent names. If a new name is needed, stop and register properly before use.
5. Confirm forbidden words/terms are not used (check world-lock/validator patterns: no `cart/carts/wagon/wagons`, no retired terms, no forbidden admin/archive-war terms).

## C. After drafting CH N (must run, capture evidence)
Run in this order:
1. `python tools/format_check.py N N --novel the-thirteenth-knight-holds-every-sword`
2. `python tools/ai_tells.py N --novel the-thirteenth-knight-holds-every-sword`
3. `python tools/validate.py N N --novel the-thirteenth-knight-holds-every-sword`

Pass condition: 0 ERROR and 0 WARNING for content. "not committed" is git-state only; resolve at planned commit/release point, not by ignoring.

## D. Fix loop (mandatory)
- If any error/warning appears: fix root cause, rerun step C from failed tool onward until clean.
- Do not patch blindly. Re-read the exact flagged line/paragraph.
- Recheck word count after edits (>=2500, <=3200 target).

## E. Batch / global gates
- Every <=5 chapters and before release:
  - `python tools/canon_check.py`
  - `python tools/calendar_check.py`
- Must be 0 error / 0 warning (or explicitly documented old debt with owner-approved handling; default is fix now).

## F. Release gate (every 10 chapters, cumulative from CH 1)
- Release EPUB + DOCX to GitHub releases every 10 chapters (001-010, 001-020, ...).
- Tag: `By Opencode`.
- Before release: all chapter gates green + canon/calendar green + format/ai_tells/validate green for release range.
- Verify release assets exist and are downloadable.

## G. Evidence log (per chapter)
Record in `process/records/chapter-gate-log.md`:
- chapter, date/time, word count
- format_check result
- ai_tells result
- validate result
- canon/calendar batch result (when run)
- issues found + fix applied
- final status PASS/FAIL

## H. Common failure traps (must avoid)
- Using unregistered character names (causes unknown-name/cast_check errors).
- Forbidden world-lock words (`cart`, `carts`, `wagon` etc.).
- "Sword" false-positive pattern (e.g. `Sword forms`) triggering name-link rule; use safe phrasing like `blade forms`.
- Hook not picked up in next chapter opening.
- One-sentence paragraph spam / staccato rhythm.
- "not X but Y" AI tell patterns.
- Title starts with The/A or too long.
- Curly quotes.
- Missing smile line / feel-check warning.
- Creating new repo files without registering in `engine/layout.json`.

## I. Two-question rule (every finished chapter)
1. Apa ada yang kurang?
2. Apa hasil sudah maksimal?
If either is "belum", fix until "sudah". Do not proceed.

## J. Lessons from failure (must not repeat)
- Never move to CH N+1 before CH N is green.
- Never assume partial checks are enough; run format_check + ai_tells + validate.
- Never invent unregistered names/terms; verify canon/glossary/world-lock first.
- Never add repo files without layout.json contract/registration.
- Never leave warnings unresolved.
- Large batch (50+ chapters) still means one chapter at a time, full gates, quality first.
