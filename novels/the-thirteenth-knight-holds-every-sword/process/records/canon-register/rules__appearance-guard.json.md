# Canon register: novels/the-thirteenth-knight-holds-every-sword/input/rules/appearance-guard.json
Kind: RECORD | Owns: project record | Not here: canon facts -> input/bible/; chapter prose -> output/chapters/

- Source: `novels/the-thirteenth-knight-holds-every-sword/input/rules/appearance-guard.json`
- Records: 40
- Types: RULE=40

| id | type | key | fact |
|---|---|---|---|
| CR-0777 | RULE | _kind | RULE |
| CR-0778 | RULE | banned_names.Felix Ardent | Felix Ashgrove |
| CR-0779 | RULE | banned_names.Clara Wynn | Clara Belmont |
| CR-0780 | RULE | banned_names.Seraphine Vale | Seraphine Aurenmark |
| CR-0781 | RULE | banned_names.Valerius Crowe | Valerius Aurenmark |
| CR-0782 | RULE | banned_surnames.Ardent | Felix Ashgrove (not Ardent) |
| CR-0783 | RULE | banned_surnames.Wynn | Clara Belmont (not Wynn) |
| CR-0784 | RULE | banned_surnames.Crowe | Valerius Aurenmark (not Crowe) |
| CR-0785 | RULE | banned_patterns[0].pattern | \\bLysette\\b[^\\n]{0,120}\\bbrown hair\\b\|\\bbrown hair\\b[^\\n]{0,120}\\bLysette\\b |
| CR-0786 | RULE | banned_patterns[0].message | Lysette hair must be silver (bible/characters.md). |
| CR-0787 | RULE | banned_patterns[1].pattern | \\bLysette\\b[^\\n]{0,120}\\bblack hair\\b\|\\bblack hair\\b[^\\n]{0,120}\\bLysette\\b |
| CR-0788 | RULE | banned_patterns[1].message | Lysette hair must be silver (bible/characters.md). |
| CR-0789 | RULE | banned_patterns[2].pattern | \\bLysette\\b[^\\n]{0,120}\\bblond(?:e)? hair\\b\|\\bblond(?:e)? hair\\b[^\\n]{0,120}\\bLysette\\b |
| CR-0790 | RULE | banned_patterns[2].message | Lysette hair must be silver (bible/characters.md). |
| CR-0791 | RULE | banned_patterns[3].pattern | \\bHarrow\\b[^\\n]{0,120}\\b(two\|second\|both) arms?\\b\|\\b(two\|second\|both) arms?\\b[^\\n]{0,120}\\bHarrow\\b |
| CR-0792 | RULE | banned_patterns[3].message | Tesfane Okoru has one arm, plated with [Tuun] (bible/characters.md); never a second arm. |
| CR-0793 | RULE | banned_patterns[4].pattern | \\bHarrow\\b[^\\n]{0,120}\\biron fingers\\b\|\\biron fingers\\b[^\\n]{0,120}\\bHarrow\\b |
| CR-0794 | RULE | banned_patterns[4].message | Tesfane Okoru has scarred knuckles, not iron fingers. |
| CR-0795 | RULE | banned_patterns[5].pattern | \\bIlsabet\\b[^\\n,.;]{0,60}\\b(grey\|gray\|silver\|blond\|blonde\|white) hair\\b\|\\b(grey\|gray\|silver\|blond\|blonde\|white) hair\\b[^\\n,.;]{0,60}\\bIlsabet\\b |
| CR-0796 | RULE | banned_patterns[5].message | Ilsabet Rorke's hair is dark red-brown, tied back (bible/appearance.md 25). Her grey arm is not hair. |
| CR-0797 | RULE | banned_patterns[6].pattern | \\bValerius\\b[^\\n,.;]{0,60}\\b(grey\|gray\|green\|brown) eyes\\b\|\\b(grey\|gray\|green\|brown) eyes\\b[^\\n,.;]{0,60}\\bValerius\\b |
| CR-0798 | RULE | banned_patterns[6].message | Valerius Aurenmark's eyes are blue (bible/appearance.md 6). |
| CR-0799 | RULE | banned_patterns[7].pattern | \\bEden\\b[^\\n,.;]{0,60}\\b(blue\|grey\|gray\|green\|brown\|violet) eyes\\b\|\\b(blue\|grey\|gray\|green\|brown\|violet) eyes\\b[^\\n,.;]{0,60}\\bEden\\b |
| CR-0800 | RULE | banned_patterns[7].message | Eden's eyes are gold (bible/appearance.md 1); the reveal plan keeps them unstated until arc 3. |
| CR-0801 | RULE | banned_patterns[8].pattern | \\bEden\\b[^\\n,.;]{0,60}\\b(silver\|blond\|blonde\|grey\|gray) hair\\b\|\\b(silver\|blond\|blonde\|grey\|gray) hair\\b[^\\n,.;]{0,60}\\bEden\\b |
| CR-0802 | RULE | banned_patterns[8].message | Eden's hair is dark black-brown (bible/appearance.md 1). |
| CR-0803 | RULE | banned_patterns[9].pattern | \\bYsolde\\b[^\\n,.;]{0,60}\\b(grey\|gray\|silver) (braid\|hair)\\b |
| CR-0804 | RULE | banned_patterns[9].message | Ysolde Lisle's hair is dark, pinned back (bible/appearance.md 9). |
| CR-0805 | RULE | banned_patterns[10].pattern | \\bYsolde\\b[^\\n,.;]{0,60}\\bnot much older than\\b\|\\bnot much older than Lysette\\b |
| CR-0806 | RULE | banned_patterns[10].message | Ysolde Lisle is 48; she is old enough to be Lysette's mother (bible/appearance.md 9). |
| CR-0807 | RULE | banned_patterns[11].pattern | roof garden had been his for (two\|three\|four) years |
| CR-0808 | RULE | banned_patterns[11].message | Eden has used the roof since Year 1: five years by Year 5 (owner order 2026-12-15). |
| CR-0809 | RULE | banned_patterns[12].pattern | \\bWystan\\b[^\\n]{0,80}\\b(is dead\|was dead\|died\|is buried\|funeral\|dead for)\\b |
| CR-0810 | RULE | banned_patterns[12].message | Wystan Wren is alive (bible/secrets.md 13); he appears in person in arc 2. |
| CR-0811 | RULE | banned_patterns[13].pattern | school of (about )?(five hundred and fifty\|550)\\b |
| CR-0812 | RULE | banned_patterns[13].message | About 550 students a year group, about 3,300 in all (bible/world.md 219). Never the whole school. |
| CR-0813 | RULE | banned_patterns[14].pattern | \\bKing Theodric\\b[^\\n]{0,120}\\b(sixty\|old wood\|thin grey hair\|tall, spare)\\b |
| CR-0814 | RULE | banned_patterns[14].message | King Theodric IV is 49, broad, dark hair gray at the temples (bible/appearance.md 28). |
| CR-0815 | RULE | banned_patterns[15].pattern | \\bArgentine\\b |
| CR-0816 | RULE | banned_patterns[15].message | Eden's house name Argentine is hidden until the arc 3 reveal (reveal-guard argentine_heir); use Eden or Wren on the page. |
