# WORLD LOCK: The Thirteenth Knight Holds Every Sword
Owner orders 2026-12-01 (Odin). This file WINS over every other story file. If another file disagrees, that file is wrong: fix it or archive it. Machine copy: `story/world-lock.json` (read by `tools/world_check.py`).
Marked [owner] = Odin said it. Marked [design] = the AI proposed it to fit an owner order; Odin may change it by saying so.

## 1. What the world is [owner]
- The world is **Elysmar**, a planet. It is NOT Earth and no Earth country, city or people is ever named (no China, Europe, Africa, and so on).
- Land and sea are laid out like Earth's, but the planet has three times Earth's surface. Distances, cities and crowds are three times larger.
- Several continents are already hit by the invasion from the south pole.
- The reader must meet the world's scale on the page: every chapter has one scale cue (a distance, a travel time, a crowd, a map).

## 2. Time and technology [owner: 1980s level plus mana engineering]
- The year is PR 112 (Pale Reckoning). The tech level is the 1980s plus **mana engineering**: the same ideas as Earth's 1980s, run on mana instead of oil and power plants.
- Allowed: cars and buses, trams, trains, telephones and telephone exchanges, radio, television, tape recorders, typewriters, calculators, elevators, concrete and steel buildings, mana lamps, mana batteries, mana engines, mana-lock guns, aircraft and helicopters (few, mana-fuelled), newspapers, printing presses.
- [design] Mana versions the AI may use: **veinline** (rail that carries mana from the veins and runs the trains), **mana stone** (battery and fuel), **ward glass** (window glass that stops a bullet), **mana lamp**, **bellwire** (a mana-driven alarm line along a wall).
- Forbidden words and ideas (the checker reports them): horse-drawn carriage, coach, wagon, cart pulled by a horse, bandits on a road, musket, quill, candles as ordinary light, gas lamps, lamplighter. Use car, truck, bus, gang or raiders, rifle, pen, mana lamp.
- Horses exist as animals only (a stable, a riding school). Knights' swords, shields, lances and spears are still real weapons (see tech.md).
- A chapter may add at most 2 new tech terms.

## 3. The enemy: one main name, then the kinds [owner]
- **The Hush** is the place: the starving dimension below the Void that the invasion comes from.
- **Hushborn** is the main name of every creature that comes out of the Hush. Say "Hushborn" first, then the kind.
- The kinds, each with ONE fixed word:
  - **Husk**: a grey, mindless swarmer, the size of a dog or a horse.
  - **Stalker**: a thin grey ambusher that lies flat on stone.
  - **Choir**: a swollen one that takes all sound from a place.
  - **Veil**: a Hushborn that drinks a person's shadow and wears their face and voice. Sentence at first use: "A Veil is a Hushborn that wears a dead person's face."
  - **Hierarch**: a Hushborn general with a human mind.
  - **Mawgate**: not a creature but a living tunnel that lets Hushborn come up under a camp.
- **The Pale** is the dead grey land that the Hush has eaten (about 30% now). It is a place, never a creature.
- **Grey dust** is what a dead Hushborn or a Veil's victim turns into. Never write "ash" for it.
- "Grey" is only a colour word. It is never the name of a monster, a land or a person.
- **Ashen Crowns** is a HUMAN terror group. The word "ash" means nothing else in the story.
- Plain sentence at first use of every kind: what you see, in one sentence (see enemies.md).

## 4. Institutions: Earth names for the same job [owner order 2026-12-01]
The old fantasy name (left) is retired. Use the plain name (right). The reader should understand the job from the name alone.

| Retired name | Use this | Job |
|---|---|---|
| Justiciar Seal / "the Seal" | **Crown Police** ("the police") | police and internal security: investigation, arrests, treason cases |
| Crownguard | **Royal Guard** | guards the king, the capital and the Assembly |
| Rampart Host | **Wall Army** | army that holds the Southern Wall |
| Tidewatch | **Navy** | warships and coast patrol |
| Thornwardens | **Rangers** | forest and frontier scouts |
| Wellspire | **Mage Corps** | mages, guards the Crown Well |
| Mercyhold | **Medical Corps** | doctors, field hospitals |
| Galewing | **Air Cavalry** | griffon riders, fast response |
| Hearthwrights | **Supply Corps** | supply, roads, camps, wells |
| Bellwardens | **Training Command** | teachers and wardens of the academy |
| Cipher Court | **Intelligence Service** | spies and foreign affairs |
| Sapper Forge | **Engineer Corps** | siege and tunnel engineers, mana-arms workshops |
| Concord (of Solmarch) | **Assembly of Nations** ("the Assembly") | meeting of the thirteen nations |
| Thirteenth Vigil | **Thirteenth Vigil** (keep) | the secret unit; title of the story, no Earth twin |
- Ranks use Earth titles: Commissioner (police), Admiral, General, Marshal, Master of the Guard. "Lady Justiciar Beatrix Hollen" becomes **Commissioner Beatrix Hollen**.
- School bodies keep plain names: Discipline Committee, Observatory, Atrium, telephone Exchange.
- [design] In the chapters written before this order, "the Seal" and "Concord" still appear. They are replaced in the rename pass (section 8), not by hand.

## 5. Places and houses [owner]
- Planet Elysmar > continent Halveren > kingdom **Verandel** > capital **Solmarch** > districts (Crown Quarter, Bell Lane) > the Hallowcrest Royal Academy.
- **Silverfell** is a PLACE: the grey-stone palace on a lake two days north of Solmarch, where the Argentine family lives. It is never a family name and never replaces the family name.
- **Argentine** is ONLY the family: Duke Aldous Argentine, Eden Aster Argentine. Write "Duke Argentine" or "the Duke", never "Duke of Silverfell".
- First use of a place in a chapter: its kind in plain words ("the palace of Silverfell", "the kingdom of Verandel").

## 6. Language rules added by this order
- No similes that need thought and no mood metaphors. A comparison is allowed only when both things are common and the meaning is said ("as tall as a door"). The checker counts "like a", "as if", "as though" and reports more than 2 per 1000 words.
- No idioms. A word a 15-year-old non-native reader must look up is replaced.
- [design] Scene opening: within the first 3 sentences of every scene say WHERE, WHEN (day or hour), LIGHT or WEATHER, and WHO. One scale cue per chapter. This replaces the old "one grand image per chapter" limit as the floor; a second grand image is allowed.

## 7. Chapter titles [owner order 2026-12-01]
- One to three words. Never start with "The", "A" or "An". Never repeat a title. Pick a word or phrase that names the chapter (an object, a person, a place, a fact). A title must be safe to print (no real person, no real brand).
- Enforced by `tools/world_check.py` for chapters from 251 (ERROR). Earlier chapters get a WARNING; 164 of the first 250 start with "The" and six titles repeat. They are retitled in the rename pass.

## 8. Rename pass (waiting for the owner's order; no chapter is edited before it)
Chapters 1-250 still use retired names. When Odin orders the pass: run `tools/rename.py` with `story/rename-map.json`, then fix by hand the sentences that the dry run flags ("a Seal" as one officer becomes "a police officer", and so on), retitle chapters, run `python3 tools/check_chapter.py` and `python3 tools/validate.py 1-250`, re-review and rebuild the EPUBs.
