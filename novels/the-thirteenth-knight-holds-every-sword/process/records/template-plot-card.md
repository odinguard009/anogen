# Template - Plot Card (per chapter)
Kind: WORK | Owns: pre-draft production plan for one chapter | Not here: canon -> master-canon.md; prose -> output/chapters/
Status: TEMPLATE (Fase 4 update). Copy/fill per chapter before drafting.

## 0) Header
- Chapter: CH-___
- Arc: ARC-___ (master-canon ID)
- Date/Time (in-world): 
- Location(s): (LOC-___)
- POV: 
- Cast present: (CHR-___)
- Chapter goal (story, 1 sentence): 
- Word target: 2500-4000 (substance only; never filler/padding)

## 1) Master-Canon IDs (must exist / be verified)
- CHR:
- LOCA/WRLD:
- POWR/AEV/GEAR/ITM:
- REL/GRR/DRA/HB/OVR (if any):
- RUL/FACTION/PLOT refs (if relevant):
- Source note: checked in `process/records/master-canon.md` (section IDs): ___

## 2) Scene Beats (repeat per scene)
### Scene 1
- Goal:
- Obstacle/conflict:
- Action (concrete, visible):
- Decision:
- Consequence (state change):
- Hook/out:

### Scene 2 (if any)
- Goal / Obstacle / Action / Decision / Consequence / Hook:

## 3) Power / Combat (if used)
- Aevaseed Call:
- Conduit (weapon/armor/spirit/item/body/interface):
- Effect:
- Cost/limit (mana/stamina/focus/cooldown/collateral/radius/etc):
- Enemy response/counter:
- State change after:
- POWER TRACK:
  - Characters:
  - Aevaseed call(s):
  - Conduit(s):
  - Effect+cost/limit:
  - S-real/S-shown:
  - Evolution/reforge:
  - Secret/no-witness yes/no:

## 4) Relationship / Knowledge / Continuity
- Relationship delta (REL-___): CharA->CharB, before->after, reason (or "none")
- Knowledge delta (who learns what; who must NOT learn):
- Debts opened:
- Debts paid:
- Promises/injuries/resources changed:
- Handoff to next chapter:

## 5) Anti-Filler / Quality Plan (required)
- Scene function (why this chapter exists):
- What changes by chapter end (must be concrete):
- Risk of filler/padding: low/medium/high
- If low wordcount: add concrete beat (action/consequence/reveal emotion) — NOT repetition
- Dialogue purpose (conflict/decision/character), not small-talk padding:

## 6) Epigraph / Style / AI-Tell
- Epigraph (if used): source line/ref from `input/outline/epigraphs.md` checked: yes/no
- POV/tense: close 3rd past (unless canon says otherwise)
- Style reminders: no filler, no recap bloat, show state change
- AI-tell self-check: read aloud/scan for generic phrasing, canned emotion, empty transitions

## 7) Safety / Canon Checklist (must pass before draft is promoted)
- [ ] Master-canon IDs verified (no guess)
- [ ] Reveal/secret lock safe (no forbidden leak)
- [ ] Eden secret gear only in private/vigil/no-witness
- [ ] Bracket rule respected (named gear/technique/Aevaseed only)
- [ ] No filler/padding (substance only)
- [ ] Power clarity shown (if used)
- [ ] State changed by end of chapter
- [ ] `python tools/gate.py N` planned after draft
- [ ] `python tools/canon_check.py` = 0 errors, 0 other
- [ ] `python tools/calendar_check.py` = 0 errors, 0 warnings
