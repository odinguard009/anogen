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
- One Winter Ball model: a written invitation is given, the yes goes on a slip to the Committee, and pairs attend the formal dance in the glass atrium (no lantern custom). Squad Nine = Eden, Rowan, Clara, Piers Lund, Mira, Tomas (Lysette is Discipline Committee supervisor; Felix is close friend, not fixed Squad Nine member).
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

## Arc 3 handoff (Planner, 2026-12-16; for opencode or any other AI)
STANDING OWNER ORDER (full auto, do not stop to ask or report until done): write all of arc 3 = ch 91-142 (52 chapters), following the Anogen flow, canon, bible, logic and quality; choose quality when deciding; log decisions in process/decisions.md. Release EPUB and DOCX to GitHub Releases every 10 chapters; each release is cumulative and starts again from chapter 1 (`python3 tools/export.py --novel the-thirteenth-knight-holds-every-sword --upto N`, then `gh release create chapters-1-N ... --repo odinguard009/anogen`; `tools/release_upto.py N` does it and refuses an existing tag). Only the newest release matters; ignore older ones. At arc end: `engine_state.py arc-complete 3`, `export.py --arc 3`, `release_epub.py 3`. Never use sub-agents (the advisor consult is the only exception). Report to the owner in Indonesian, 3-6 lines, only at the end.

State at handoff:
- Chapters 1-93 are written, gated and recorded. Branch prod/arc-1 (the GitHub repo is odinguard009/anogen). `python3 tools/start.py` says what is next: chapter 94.
- All 52 arc 3 rows are in input/outline/arc-3.md section 5 and all 52 logic cards are in process/drafts/cards/ch-091-logic.md .. ch-142-logic.md. Cards 93-142 were generated from the rows and are skeletons: when you draft a chapter, deepen its card first (props must appear at least twice in the text, each with a "without:" clause of at least 4 words; the scene logic check reads the card).
- Chapter 94 (Valerius POV, Ishani and the Saravant delegation at the Hallowcrest arrival gate) is drafted in process/drafts/ch-094.md but NOT passed. The gate fails on battle clarity: the word "wing" is used for buildings ("guest wings", "Saravant wing") and the checker wants every "wing" to have an owner (lance, Exa, shaft, ring). Rewrite those sentences by hand with "block" or "hall" (never with a script). Then run `python3 ../../tools/gate.py 94` from the novel folder.
- Chapter 95 (Lysette POV, the Registry annex, a struck copy and a clean copy of a Black Ledger cable) is drafted in process/drafts/ch-095.md at about 1250 words: it needs about 800 more words of real scene, not padding. The gate needs chapter 94 in output/chapters first.
- Next after that: chapters 96-142 from the rows. World Architect passes after ch 100, 110, 120, 130, 140 (`bk.py` prints when due); the canon sweep runs every 10 chapters.

Arc 3 rules learned (all enforced by gate.py):
- Calendar: PR 113 Sep-Dec = 2027, PR 114 Jan-Jun = 2028 (input/bible/timeline.md wins). Write dates as `Wkd D Mon PR 113|114`. `python3 tools/calendar_check.py 91-142 --novel the-thirteenth-knight-holds-every-sword`.
- Forbidden world words: cart, carriage(s), coach, wagon, horse-drawn, candle, "the Ash". Use motor car, lantern, lamp. "dust" alone needs "gray dust". "very" at most 8 times, "nobody" at most 5.
- Rule-of-three lists (`a, b, and c`) at most 6 per chapter; one-sentence paragraphs at most 25%; no run of more than 5 short sentences; paragraphs at most 120 words; at most 16 distinct capitalized names.
- Names: every new name goes into input/bible/glossary.md (Names) before drafting. Introduce a surname link once ("Lysette Hollen", "Rowan Tallis"). "Wystan Wren" is not printed before arc 3's reveal (use "Wystan"). "Lirenne" never pairs with "Rowan" before ch 100 (reveal id rowan_lirenne; planned for ch 112). "Argentine" is blocked by input/rules/appearance-guard.json until the reveal (ch 138 allowed, used ch 140): at that point change the guard by hand, log it, and rehash if the tool says so.
- Hook types must rotate (no more than 3 of one type in a row). The first chapter of an arc needs its planned epigraph under the title (input/outline/epigraphs.md).
- Record a chapter with `python3 tools/bk.py N SUMMARY_FILE STATE_FILE --trailer "<attribution line>" --novel the-thirteenth-knight-holds-every-sword` (the summary file starts `## Ch N - Title`, the state file starts `# State now`; copy the format from the end of process/records/summaries.md and state.md). bk.py commits and pushes; run it in the background if your host times out.
- Factory text-guard words, the style lock (E7) and the checkers are locked: never edit tools/check_chapter.py, engine/writer-guide.md or the style packs to get a chapter through.

