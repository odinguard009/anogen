# Genres of this novel (owner decision 2026-11-30; binding)
Kind: RULE | Owns: genre charter | Not here: story content

The novel is: Action, Adventure, Fantasy, Comedy, Horror (for battle and ambience only), Romance, Mystery, Shounen.

Not every chapter carries every genre. The whole story must keep each genre present, and no genre may disappear for a stretch. Each genre has a guard in input/modules/genres/genre-guard.json, checked by tools/genre_check.py (called from tools/validate.py as WARNING, and listed per window in the audit).

## What each genre means here
- **Action**: fights and physical danger that the reader can follow step by step (tactician's plan, not spectacle). Battle chapters have a fight card. Guard: a fight-cue window (see input/modules/genres/genre-guard.json).
- **Adventure**: movement through real places with a goal: roads, trains, quays, tunnels, the funicular, the hill, the old hall. Guard: place and travel cues.
- **Fantasy**: the world's own rules and objects: mana, Veil, Ember, Hush, the Vault, Gate, the Dragon, Keeping, spirits, relics, Unbind, the Void. Guard: world-term cues.
- **Comedy**: light beats inside scenes, natural and never forced (input/style/techniques.md, NATURAL HUMOUR). Guard: feel_check.py smile lines (existing).
- **Horror**: dread, the gray, the grafted, the dead. ONLY in battle chapters and in ambience (narration that sets the scene). Never in dialogue, never in a comic chapter, and never as the chapter's main mood outside battle. Guard: horror cues must not occur in dialogue, and not in comic-typed chapters.
- **Romance**: the pairs and stages in input/modules/romance/romance-plan.md. Guard: romance_check.py (existing).
- **Mystery**: open questions that the story keeps and pays. Every chapter ends with at least one open question in its summary (open: field), and each arc pays off what it opens. Guard: summaries open-field check.
- **Shounen**: growth through training, duels, exhibitions, rivals and promises; friendship as the engine (the circle; the lists; Harrow's drill; Han; the exhibition). Guard: growth-cue window.

## Rules
G1. Each genre has a window guard (ten chapters). A window that lacks a genre's minimum is a WARNING, and the audit names it.
G2. Horror is restricted in scope: a horror cue in dialogue, or any horror cue in a comic-typed chapter, is a WARNING.
G3. Mystery is structural: a chapter whose summary has no `open:` question is a WARNING.
G4. Genre balance is reported per arc (INFO) so no genre drifts to zero across an arc.
G5. The writer and critic read this file; the critic confirms that the chapter's genres match its outline line (`type:` and `comedy:`/`romance:` tags) and that horror stays in battle or ambience.
G6. This charter may be changed only on the owner's order. The guard thresholds may be tuned by the assistant when the calibration shows they are not measuring the genre, and the change is recorded in process/decisions.md.
