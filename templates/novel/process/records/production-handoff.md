# Production handoff (any AI)
Kind: RECORD | Owns: the exact steps for any AI to continue chapter production from this novel's repo state | Not here: the rules themselves -> AGENTS.md, roles/writer.md

Any AI that can read files, run python3, commit and push can continue production; the repo is the memory.
1. Read AGENTS.md, engine/writer-guide.md, engine/writing-standard.md, the novel's input/style/style-pack.md, input/novel.md and input/rules/world-lock.md.
2. Run `python3 tools/start.py`; if it prints a HOLD, write nothing. Chapters are written only on the owner's order.
3. World: `python3 tools/world_slice.py N-N` before drafting; a World Architect pass every 10 chapters and a world pack before each arc (roles/world-architect.md).
4. For chapter N: read its outline row and logic card, draft in process/drafts/, revise by hand, `python3 tools/gate.py N`, then `python3 tools/bk.py N SUMMARY STATE` and `python3 tools/save.py "message" --trailer "<line>"`.
5. Never repair text with a script; decide story questions yourself and log them in process/decisions.md.
