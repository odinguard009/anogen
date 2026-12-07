# State now
Kind: STATE | Owns: snapshot now: where characters are, wounds, ranks, open situation (overwritten each chapter) | Not here: fixed profiles -> input/bible/characters.md

## Before ch 1 (restart 2026-12-07)

- Owner order 2026-12-07: chapters 1-86 were archived (output/archive/superseded-2026-12-07/chapters/, with the old summaries, state, debts and threads in .../records/). Another AI rewrites the novel from chapter 1, in chapter order, following docs/rewrite-runbook.md. The archived chapters are reference only (plot beats, good lines); canon is input/bible and the outline, not the old text.
- HOLD is set. Write nothing until the owner gives an explicit writing order and clears the HOLD (`python3 tools/engine_state.py hold clear`).
- Rules for every new chapter: world-lock and canon, N12, N13 (describe a character, object or place once, at its first mention in the novel), `python3 tools/gate.py N` at full strength, then `bk.py`.

## Next
- Ch 1 per outline arc 1.
