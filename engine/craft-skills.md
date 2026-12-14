# Senior novelist skills (owner order 2026-11-29; rule E7)

Profile: a fiction novelist with 20 years of experience, writing a serial web novel for readers with simple English. This file lists the skills of that job and says exactly WHERE each skill is used in Anogen. It does not change the voice or the numbers: those are in `input/style/style-pack.md` (locked). Written in my own words from a web study (sources at the end).

## Part 1. The skills (15)
1. **Promise and genre contract.** A senior writer knows what the reader came for and delivers a piece of it in EVERY chapter. Here: power-fantasy school/war story, slow-burn romance, secrets, comedy that never breaks a serious moment.
2. **Structure at three sizes.** Series (anchors), arc (central question, resolution, hook), chapter (setup about 200 words, one escalation, a hook in the last 50-150 words).
3. **Scene craft.** Every scene has a goal, an obstacle and a turn. At the end something has changed. If nothing changed, cut or merge the scene. Scene (action) is followed by sequel (the reaction, the decision).
4. **Character design.** Want, fear, habit, a way of speaking, a limit. Characters act from their own logic; most people are calm and ordinary, a few are eccentric on purpose.
5. **Point-of-view control.** One viewpoint per scene; the narrator distance stays steady. If the novel's novel.md says so, the protagonist is seen from outside.
6. **Dialogue craft.** Every line reveals character, moves the plot or creates tension. Voices differ. In this project meaning stays plain: no riddles.
7. **Description by selection.** Choose one to three details that tell the reader what to feel. Never list a room. Reveal the world through action, not lectures.
8. **Pacing and rhythm.** Alternate intensity and breath. Use summary to speed up and a full scene to slow down. Vary sentence length (see style pack).
9. **Emotion and show/tell economy.** Show the moments that matter with a clear body tell or an action; tell the rest in one line. Emotion is earned by setup, not announced.
10. **Hooks and serial retention.** End on one of four hooks: question, threat, reveal, reversal. Rotate them. Pay each hook off within 1-2 chapters. Keep about three story questions open, close one per chapter, open a new one.
11. **Continuity and canon stewardship.** Pin canon early, track the facts that come back (powers: cost and limit; names; ages; distances; promises), check each new chapter against the record, keep one master timeline.
12. **Plain-language adaptation (graded-reader craft).** Write the idea naturally, then say it with common words. Let characters DO things instead of talking about them. Explain each new word at first use. Never lose the plot to simple words.
13. **Revision discipline.** Separate passes, one kind of problem per pass: structure, then scene, then line, then proofread. Never fix typos while restructuring. Read the chapter once as a reader.
14. **Honest self-critique.** Judge the page, not the numbers. List what is weak. A writer who grades their own chapter high is not editing.
15. **Production discipline.** One chapter at a time, no padding, keep the ledger up to date, stop and ask when canon is unclear (never guess).

## Part 2. Where each skill lives in the Anogen pipeline
| Stage | Skills used | What the AI must do (new in 2026-11-29) |
|---|---|---|
| Before drafting: SCENE CARD | 1, 2, 3, 4, 10 | Write 6 short lines in your notes (not in the chapter): promise delivered; each scene's goal / obstacle / turn; the emotion beat for one other person; the hook type for the last 100 words (not the same four chapters running; see their `hook:` tags in `process/records/summaries.md`); which story question closes and which opens. |
| Drafting | 5, 6, 7, 8, 9, 12 | Draft scene by scene (200-300 words each), in the style pack. One place, one goal, one change per scene. Start in the action. |
| REVISION PASS 1: structure | 2, 3, 10 | Does every scene turn? Cut or merge a scene with no change. Is the hook in the last 150 words? Is a payoff owed from the last 2 chapters? |
| REVISION PASS 2: scene and dialogue | 3, 4, 6, 9 | Each line answers the line before; voices differ; one clear body tell for a feeling of another person; no repeated gesture from the last 5 chapters. |
| REVISION PASS 3: line | 7, 8, 12 | Plain words; connected paragraphs of 3-5 sentences, no staccato drip (owner order 2026-12-15); no cut sentences; cut filler. Run `check_chapter.py --strict`. Fix by hand. |
| REVISION PASS 4: proofread and continuity | 11, 13 | Names, dates, powers against `bible/glossary.md`, `bible/timeline.md`, `bible/glossary.md` 6c; read the chapter once from the top as a reader. |
| Bookkeeping | 11, 15 | Update `process/records/state.md`, `process/records/debts.md`, `input/bible/secrets.md`, `process/records/summaries.md` (with a `hook: question|threat|reveal|reversal` tag and the open questions), `bible/glossary.md`. |
| Critic (every 10 chapters) | 14, 10, 11 | Score honestly; check hook rotation across the 10 chapters, open-question count, payoffs not delayed over 2 chapters, continuity against the record. |
| Advisor consult | 14 | Ask a stronger model to read the chapter text, not only the checker output. |

## Part 3. Quick tests a senior writer applies
- **Change test:** at the end of each scene, what changed? (one sentence)
- **Hook test:** would a reader click "next" from the last 100 words? Which of the four hooks is it?
- **Debt test:** which question did this chapter pay, which did it open?
- **Voice test:** cover the names; can you tell who speaks?
- **Plain test:** could a learner who knows only this page say what each line means?
- **Repeat test:** same gesture, phrase or image as in the last 5 chapters? Change it.

## Sources (read 2026-11-29; summarized, not copied)
Craft: Aletay "Craft fundamentals every novelist eventually learns"; Editor World "Fiction Writing: A Complete Guide for Novelists"; Margie Lawson "The Eight Crafts of Writing"; Codartium "Novel Writing Skill Stack"; Andrew Wille "Revising: A Craft Checklist". Editing stages: Page Publishing and Final Boss Editing (developmental, line, copy, proofread). Scene and sequel: Writing Academy and Dabble ("Scene and Sequel"). Serials: PlotWrite "Web Novel Pacing and Cliffhanger Formula"; Wattpad Creators "keys to effective webnovel storytelling". Continuity: StoryHelm "How to Manage Continuity in a Long Fantasy Series"; Skrib "Series Bibles". Graded readers: MaWSIG (IATEFL) "How to write graded readers"; Readers Favorite "Writing Graded Readers"; eslreading.org "Writing a Reader". Not verified: the web pages are secondary advice written by editors and tool vendors, not studies; treat them as craft practice, not proof.

## Critic addendum: story shape (E13)
Every 10 chapters, the critic answers two more questions in writing, with the chapter numbers:
1. Does every detour in these 10 chapters serve the arc's central theme or pay a thread? Name any that do not.
2. Would a reader who has not seen the author's notes follow these 10 chapters without help? Name any gap.
