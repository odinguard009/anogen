# Production Quality Rules
Kind: RULE | Owns: permanent writing/production rules for this novel | Not here: world facts (world-lock/bible), plot (outline), per-chapter state (process/records)

These rules are permanent. Follow them for rewrites and new chapters.

## 1. No stop / no filler
- Do not stop between chapters unless a hard blocker exists (e.g. GitHub 403) or the owner gives a new instruction.
- No staccato padding. Do not write one-line/one-word paragraphs in a row to create fake tension.
- No quota filler. Every sentence must carry action, emotion, information, or a concrete sensory detail.
- If a metaphor is not instantly clear to a 15-year-old non-native reader, cut it.

## 2. Scene clarity (mandatory)
- Every scene opening states: where, when, light/weather, who is present.
- Before a character acts in a location, the chapter must place them there.
- Keep subject/object clear. Avoid ambiguous "he/it/they" when two characters of same gender are present.
- Show object positions when they matter (weapon, cup, key, door, badge, paper).

## 3. Security realism (plot logic)
- Solmarch, the palace, and Hallowcrest are protected (guards, badges, lists, patrols, checks). Attacks do not succeed because "there was no security".
- Breaches happen through plausible vectors: insider help, forged/turned badges, copied keys, service routes, deliveries, disguised access, social cover, or exploited routine.
- When a breach happens, show the normal check and the specific failure.

## 4. Geography canon (fix)
- Solmarch (capital) is inside Verandel, far from the southern border wall. It is not on the Greyland edge.
- Greyland / the Pale / Southern Wall are frontier realities far to the south; their pressure reaches the capital through refugees, politics, reports, and troops, not by placing the capital next to the wall.
- Any old text implying the capital sits on the Greyland border must be corrected when touched.

## 5. Combat canon
- Eden's lance shield-wings are DEFENSIVE ONLY: block, deflect, brace, cover, close a gap. They are not used to slash, stab, cut, or attack.
- Felix Ashcroft uses sniper rifle [Nera]. He does not use a bow/arrows as his active weapon.
- Battles must be readable: who moved, where, with what weapon, what changed. No vague "they fought".
- Battle chapters must use named techniques/moves when the outline or character kit provides them; keep names consistent.

## 6. Anogen production checklist (every chapter)
1. Read outline beat + previous summaries/state + knowledge + relevant bible/rules.
2. Draft scene-first (2000-2500 words target).
3. Manual quality pass: cut filler, clarify subjects, verify continuity/canon/knowledge rules.
4. Run `python3 tools/check_chapter.py <draft> --strict`.
5. Run `python3 tools/gate.py <N>`.
6. Update `process/records/summaries.md` and `process/records/state.md`.
7. Commit chapter + records only. Push. Do not push local audit/epub junk unless required.
8. Every 10 chapters: build cumulative EPUB and create/update GitHub release/tag `by-opencode-arc<arc>-ch<NNNN>` with "by opencode" metadata.

## 7. Rewrite priority
- Fix canon/plot holes first when touching a chapter.
- Preserve plot beats and continuity unless the beat itself is the bug; then fix with minimal ripple and update records/outline as needed.
