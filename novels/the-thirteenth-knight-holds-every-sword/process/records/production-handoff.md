# Production handoff (any AI)
Kind: RECORD | Owns: the exact steps to write arc 1 from chapter 1 with any AI | Not here: the rules themselves -> AGENTS.md, roles/writer.md

Written 2026-12-15 so any AI that can read files, run python3, commit and push can continue production. You need no memory of earlier sessions: the repo is the memory.

## Start
1. Read AGENTS.md to the end, then engine/writer-guide.md, engine/writing-standard.md, input/style/style-pack.md, input/novel.md and input/rules/world-lock.md.
2. Run `python3 tools/start.py`. If it prints a HOLD, write nothing. Otherwise do what its NEXT line says.
3. Orders come from the owner in chat (Odin): "kerjakan N bab" starts N chapters; "generate 1 arc maksimal N bab" starts a whole arc. Without such an order, write no chapter.

## One chapter (N = the next missing chapter number)
0. World: run `python3 tools/world_slice.py N-N` (only the world facts this chapter needs). `bk.py` runs `world_scan.py` and `ledger_check.py` every 5th chapter; every 10th chapter is a World Architect pass (roles/world-architect.md); `start.py` says when a pass is due and when the next arc's world pack is missing.
1. Read the chapter's row in input/outline/arc-1.md (section 5) and its logic card process/drafts/cards/ch-NNN-logic.md. The row wins on date, turn and hook; the card is a skeleton to follow and deepen. Also read the rows just before and after it, the reader's chain (section 9) and the knowledge ledger (process/records/knowledge.md).
2. Follow roles/writer.md: draft in process/drafts/ch-NNN.md, four revision passes by hand, no one-line-paragraph staccato (the style pack and writer guide say when a short line is allowed).
3. Length: 2000 to 2500 words; chapter 1 may run to 3000 (input/rules/text-guard.json, length_max_by_chapter).
4. `python3 tools/gate.py N` must pass. Never repair text with a script that cuts sentences or swaps words; fix it by rewriting by hand.
5. `python3 tools/bk.py N "<summary>" "<state>"` records the chapter, then `python3 tools/save.py "message" --trailer "<attribution line>"` commits and pushes after the CI gate.
6. Read the chapter once more as a reader: connected paragraphs, Eden thinks on the page, a clear reason for each entrance.

## Rules that are easy to break
- Eden is never named as the Thirteenth before chapter 8 (reveal-guard). The Argentine house smith is "Wystan"/"the Gold Hearth", never "Wystan Wren", before arc 3 (world-lock 5b).
- One Lantern Ball model: a small hand-made lantern is the invitation, the yes goes on a slip to the Committee, each pair builds a big lantern from a store frame; squads draw a lantern night (chapter 7). Squad Nine = Eden, Felix, Rowan, Clara and Lysette (she takes Piers Lund's empty seat).
- Vault Card: the call is instant but needs the spoken seal word; it fails under the Choir and on Pale ground.
- Story decisions are yours to make and log in process/decisions.md; do not ask the owner story questions. HOLD, merges and writing orders are the owner's.

## When something blocks
Run `python3 tools/ci.py --full`; fix what it names. If a card and a row disagree, the row wins; fix the card. If canon is silent, decide for logic and quality and log it.

## Arc 2 handoff (Planner, 2026-12-15)
- Arc 2 = ch 45-90 (46 chapters). Rows: input/outline/arc-2.md section 5. Scene cards: process/drafts/cards/ch-045-logic.md to ch-090-logic.md (card check passes). Scorecard: arc-2.md section 10.
- First chapter: 45 (Tue 9 Feb, the Registry hall, three case files). Production starts only on the owner's writing order ("kerjakan N bab" or "tulis bab berikutnya").
- Carry-ins from arc 1 used in arc 2: the holders-list page (paid ch 63), Thessa at the Lists (ch 64), Felix's middle name kept private, the Veil's copied slip (not recovered; carried). Carried to arc 3 with a reason: the brass store card, the council watch on the Solmarch cell, Ilsabet Rorke sent south.
- Reveal guard: rowan_lirenne (first allowed ch 100) means the Lirenne link stays off the page; liora and argentine entries are untouched in arc 2.
- Arc 3 and arc 4: world packs are drafts; their rows and cards come later, by the owner's order.
