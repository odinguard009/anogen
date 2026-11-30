# Romance (pure slow-burn; no sexual content; no ecchi; no harem)

## Three couples
- Eden and Lysette (aching slow-burn; handkerchief): roof dance (26), rupture (140), names (198), forgetting (420-445), confessions (450, 500), full confession (637, Arc 14), proposal (600), wedding (832, trimmed epilogue arc). Yearning throughout; pure feelings only.
- Valerius and Ishani (banter rivals; the lamp): meet (115), clauses (520), dream war (550-585), wedding (830).
- Felix and Seraphine (oblivious-earnest; "Eaten today?"): first laugh (147), lost at sea (382-397), confession (466), wedding (828).
- Support: Rowan and Clara.

## Rules
- Pure romance. No sexual content. No ecchi. No harem. Yearning early, climax later. Complications allowed.
- Eden x Lysette: slow-burn + yearning; mutual confession only at >=75% total story (~ch 637). Before that: yearning, small moments, no declaration.
- No lewd scenes or text. Romance is pure and genuine, not lust-driven.

## Graduation ball (Arc 4, ~ch 200)
After Eden reveals identity as Argentine, he invites Lysette to be his dance partner. He picks her up at her mansion. She wears a dress that suits her. Eden feels something stir (body data, not named feeling). Lysette praises Eden's look; Eden pauses a few seconds then praises Lysette. They travel together to the ball. Attended by king, Duke Argentine, and important guests. Their entrance stuns everyone. Dance written beautifully, natural, not forced.

## PERMANENT ROMANCE RULES (owner order 2026-11-30: find the problems, fix them for good)
Audit findings (chapters 1-121 and the outline): (1) Valerius and Ishani have no scene together on the page, and the planned meeting (romance.md: ch 115) was never written; (2) Felix and Seraphine have four romance-coded beats in 121 chapters, and the planned first laugh together (ch 147) is not in the outline; (3) Eden and Lysette have 13 beats, with gaps (ch 3-12) that break "yearning throughout"; (4) Seraphine's lines to Eden in ch 4 and ch 10 ("I like a boy with a column", "you would save me, right?") read as romantic interest toward Eden, which contradicts her pairing with Felix; (5) no declaration exists before ch 637, and no sexual content exists (both confirmed).

Rules, each enforced by a tool:
RR1. Each pair in romance-pairs.json has a visible beat (a cue, or a shared object such as the scarf, the lunch, the handkerchief) at least every ten chapters once active. tools/romance_check.py warns when a gap appears.
RR2. Every outline window of ten lines names both members of each active pair. Enforced by romance_check.py (WARNING).
RR3. Non-partner romance cues are forbidden. Seraphine's teasing of Eden is friendship only; romance-coded lines from a non-partner are a WARNING (non_partner_flirt list). Felix is the one who receives her tease.
RR4. Milestones in romance-pairs.json are checked by chapter: Valerius and Ishani meet on the page by ch 115 (or the owner moves the milestone in the file, not in the chapter).
RR5. No declaration before ch 637. Enforced by reveal-guard.json (romance_confession, first_allowed 637, ERROR).
RR6. No sexual content. Enforced by romance_check.py explicit_words (ERROR).
RR7. Eden-Lysette yearning shows through objects and tells (the scarf, the lunch, the blank page, the list), never through Eden narrating a feeling. Lysette and others can carry the feeling openly.
RR8. A romance beat is never inside a tense or grief scene (the Vault, the Wound, the graft horror, the first sitting's Theodora question, Rowan's refusal). It goes before or after the key beat, as with comedy.

Status (2026-11-30): RR1, RR2, RR3, RR4, RR5, RR6 are enforced by tools (validate WARNING or ERROR). RR7 and RR8 are critic checks. The chapters are NOT changed yet; the fixes for Valerius-Ishani, Felix-Seraphine, Eden-Lysette gaps, and Seraphine's lines wait for the owner's order.
