# Style pack: the ONE style source (LOCKED, owner order 2026-11-29, rule E7; replaces the old LEVEL / plain-reading style rules)
Kind: STYLE | Owns: the one style source (hash-locked) | Not here: story content

Read this file before any other style file. If another file disagrees with this one, this file wins. Goal (owner): the story must be as easy and fast to read as *Holy Emperor's Grandson is a Necromancer* (pace and clarity reference ONLY; never copy its words, names or scenes). Language stays very simple (CEFR A1-A2): the owner finds B1 too hard.

## 1. Voice
- Close third person, past tense. The narrator is plain and may comment in ONE short sentence when it helps the reader ("It was clear what he wanted."). No clever or literary sentences.
- Eden stays flat and quiet (canon). His feelings are never narrated. The reader learns them from his small actions, objects, and what other people see and say about him. Other people show feeling openly with clear body tells.
- Humor: dry lines in dialogue and a short narrator remark. No riddles.

## 2. Paragraphs and rhythm (the main reason the reference reads fast)
- Paragraphs are SHORT: 1-2 sentences, about 15-20 words on average. One reaction = one paragraph.
- Sentences are mostly 6-12 words. Add very short ones (2-5 words) for impact. One longer sentence (up to 20 words) is fine to explain one idea. Never join many ideas with commas to make a giant sentence. Never cut a sentence in the middle.
- A line of silence or a pause may be "..." on its own line.
- SCENE SETTING (owner orders 2026-12-01, changed 2026-12-08): in the first 3 sentences of every scene say when (day or hour) and who is there. Say where too, but the place may come through a character's movement (a door, a stair, a cold corridor) instead of a list. The light or weather is one cue, given when it matters to what the character does. Then go to action or dialogue. KEEP the description: the reader must always see the place, the time, the light, the objects and the people (one concrete detail each at first sight: size, material, colour, position). Never cut description to save words and never convert it into a summary. No tour of wonders: one plain detail at a time.
- PHYSICAL ANCHORS (owner order 2026-12-07, replaces 2026-12-06): a recurring character, an important object or a place is described ONCE, at its first mention in the novel, from bible/characters.md, bible/appearance.md and bible/kits.md, in motion, 1-2 cues. After that the look is never repeated (no hair/eye/build tag on a name, no epithet, no cue in a dialogue tag). Describe again only when the look changes or a reveal shows a hidden trait for the first time. Never leave a first appearance as a bare name.

## 3. Feelings and tells
- Show a feeling with one clear body tell or action: mouth shut, eyes wide, a hand on a sword, a step back, a laugh that stopped. The reader should never have to guess who feels what.
- A short narrator note may name a feeling for other people (not Eden): "Lysette was angry. Her pencil snapped."

## 4. Dialogue
- One idea per line. Casual, direct, with attitude. Each speaker keeps a habit (Lysette: numbers and orders; Felix: the running joke; Valerius: few words).
- Every line answers the line before it, or the narration says plainly that the person dodges.
- Tags are mostly "said". Use a beat (an action) instead of an adverb.
- Dialogue share is a guide only (about 20-40%). Never pad. A fight or a quiet scene may have less.
- DIALOGUE FIRST (owner order 2026-12-01): when characters explain something (a plan, a rule, news, backstory, what a power does, a lesson), they say it to each other in short lines with a question and an answer. Do not put an explanation in narration when two people in the scene can say it. Narration keeps the place, the time, the light, the objects, the bodies and the actions. Turning an explanation into dialogue never removes the description around it.

## 5. Words
- ADJECTIVES (owner order 2026-12-08): at a noun's first sight use at most ONE adjective. Other cues come from action, use or consequence (a singed edge, soot on the hands), never a stack of adjectives ("raven-black, alabaster, gleaming silver").
- Everyday words (about the 2,000 most common). If a hard word is needed, explain it in the same or next sentence, and add it to input/bible/glossary.md.
- No idiom unless its meaning is clear in the same sentence. No slang that needs culture.
- One thing, one name. Repeat the same plain word. Use the first name; a surname only after narration links it.
- At most 12 capitalized names and terms per chapter; at most 2 new named people and 2 new world terms.
- FIGURATIVE LANGUAGE (owner order 2026-12-01): allowed, but only EASY (level A2): compare two common things the reader can see ("as big as a door", "a voice like a bell"). No idiom, no mood metaphor, no riddle, nothing that needs another culture. At most 10% of the sentences in a chapter may contain a comparison (tools/world_check.py counts "like a", "as if", "as though" and "as ... as"; the critic reads for the rest). Do not overdo it: most paragraphs have none.
- Plain word map: group (not lance) for a student team; a black opening (not Door) for Eden's power, "tap" for the trigger; grey dust for enemy remains, ash only for fire; school head, doctor, lamp man.

## 6. Powers, weapons, armor (canon rules stay)
- Named weapons, powers, jobs, classes: **[Name]** in bold brackets, in narration and in dialogue (input/style/capitalization.md). After first use use the plain phrase from input/bible/glossary.md section 6c.
- First use of a power or weapon: 2-4 plain sentences: what it looks like, what the body does, what it does to the target, its limit. Say what the reader SEES.
- Armor-up and fights follow input/bible/equipment.md and engine/battle.md.

## 7. Chapter shape
- 2000-2500 words, never padded. Real beats only. Scene breaks: `* * *`.
- First line `# Chapter N: Title` (title 1-3 words, never starting with The/A/An, never repeated; world-lock.md section 7). End on an action, an object, or a line of dialogue; no moral.
- No sex, no ecchi, no harem (hard limit).

## 8. Hard syntax rules (the checker enforces these as ERRORS)
- A sentence must not be cut in the middle: no period followed by a lowercase letter (except after "..." and abbreviations).
- No stray word at the start of a sentence ("He Rowan asked", "At he said").
- No paragraph over 120 words. No chapter without dialogue.
- Read every chapter once more after the checker: a clean checker does not prove a good chapter.

## Model beats (mine, level A1-A2)
1. Room: "The switchroom was long and narrow. One lamp stood by the board. Eden counted three ways out."
2. Fight: "The Husk swung. Eden opened the black wings. Wood hit iron and stopped. He drove the lance into its knee."
3. Feeling of another person: "Lysette stopped talking. She looked at the cloth in her hands. She did not let it go."
4. Pause: "Harman read the page. Then he read it again."
   "..."
   "It will fail in three hours," he said.

## 9. Look, aura, gear, spirits and Void Knights (owner order 2026-11-29; unlocked and relocked the same day)
- **Look and aura.** Every armor, weapon, spirit beast, technique, ability and Unbind must look cool and carry visible aura: light, a shimmer, a hum, a cold pressure, a bending shadow, a line of gold. Show it once at first use in one or two SIMPLE sentences (bright, dark, cold, gold line, flash, hum), then a short sign each time after. Never cute, never clumsy. Eden's gear comes first.
- **Armor applies at once.** Armor does not go on piece by piece. One flash, one hard sound, and the body is covered (Garo-style). The armor's pattern (base colour, accent pattern, light or texture) shows at that moment. Never write a plate-by-plate sequence.
- **Gear storage belongs to the user.** Exa and Umra come up out of Eden's shadow and go back into it; Inead opens as gold light from the Vault beside his hand (bible/systems.md). No case, sling or bag. Every other user keeps gear in the way set in input/bible/equipment.md (for example Felix's rifle rides in his panther's shadow; Seraphine's gun lives in a red hatbox).
- **Spirit beasts.** Mechanical magical animals, never human-shaped, with no centaur mode. Called only when needed, alone or with the armor. Their modes are mount, armor layer, vehicle or weapon (input/bible/creatures.md).
- **Void Knights.** Melsche, the Tutor, the Twelve Pillars and the Sleeping Legion soldiers are souls, not living people. They wear black armor always, in sleep and dreams too, and the armor never comes off. Never call them alive, a man or a boy (input/bible/creatures.md).
- Simple words still win. Describe the look with plain nouns and verbs. Do not stack adjectives. One picture per sentence.

## 10. Descriptive quality checklist (every chapter; no info dump)
- First mention = one visible cue. When a recurring character, object or place appears for the FIRST time in the novel, show 1-2 physical cues from `input/bible/appearance.md` (hair/eyes/face/build/posture/distinguishing detail) through action, not a list. On every later appearance do not describe the look again; use action, voice, gesture and dialogue instead. Re-describe only for a look change or a first-time reveal.
- Objects/places feel real. Give important objects and rooms one concrete detail (material, condition, sound, smell, temperature, weight, color, wear). Example: "a brass mana lamp, its glass chimney smudged with soot."
- Subject + action clarity. Avoid vague "it/there" chains. Name who acts, what they touch, and what changes.
- Sensory spread. Across the chapter include small sensory details (sound, texture, smell, light, temperature) where natural.
- Keep it alive, not heavy. 1-2 concrete details per beat/paragraph cluster. Do not pause the scene for description tours.
- Canon lock: Hollen family trait = silver hair (Lysette/Corentin/mother). Argentine gold eyes stay unobvious until reveal plan.
