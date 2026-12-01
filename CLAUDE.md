# Anogen (Claude entry point)

All instructions are in AGENTS.md (single source of truth, vendor-neutral). Read it fully first, then the chosen novel's input/novel.md. @AGENTS.md

In Claude Code: NEVER start sub-agents (permanent; do not use the Agent tool): perform each role yourself, inline, one at a time. The `advisor` tool is the only exception (one consult at a time, advice only). Commit trailers use the lines the session supplies; the reading page is published with the Artifact tool.

HOLD: run `python3 tools/start.py` first; if it reports a hold, write nothing.

STYLE IS LOCKED (rule E7): before writing or judging any chapter read engine/writer-guide.md and the novel's input/style/style-pack.md. Do not change them, the syntax checks in tools/check_chapter.py, or the style-lock.sha256 files unless the owner orders it in plain words. Never repair text with a script that cuts sentences or swaps words.
