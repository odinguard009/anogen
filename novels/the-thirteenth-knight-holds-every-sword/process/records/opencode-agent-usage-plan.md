# OpenCode Agent Usage Plan (PERMANENT)
Kind: RECORD | Owns: Permanent 2-agent usage plan for production (quality-first, no parallel writing) | Not here: canon truth, chapter prose

## Goal
Increase efficiency without reducing Anogen quality. Max 2 agents.

## Composition
- Agent 1 (Main/Producer, mandatory): only writer/editor. Owns canon decisions, drafting, fixes, and final gates.
- Agent 2 (QA Reviewer, optional, read-only): audits draft only; never edits files.

## When to use Agent 2
- After draft is ready, for risky chapters (BRV/A2/reveal, Eden secret rules, RUL-021 battles, arc transitions) or repeated-error audits.
- Not required for every routine chapter.

## Per-chapter flow
1. Agent 1 reads beat/canon/rules and drafts CH N.
2. Agent 1 runs gates: format_check, ai_tells, validate.
3. Agent 2 (if used) receives context packet (chapter, beat, rules, draft path, checklist) and returns issues with evidence (line/quote) + fix suggestions.
4. Agent 1 verifies findings against master-canon/validator, applies fixes, reruns gates until 0 error/0 warning.
5. Agent 1 does two-question check (kurang?/maksimal?) before moving on.

## Guardrails
- Max 2 active agents total. No third agent.
- No parallel chapter writing/production.
- Agent 2 never writes; Agent 1 is final authority.
- Fallback to single-agent mode if Agent 2 unavailable; gates unchanged.
- Speed gain comes from reduced rework, not skipped gates.
