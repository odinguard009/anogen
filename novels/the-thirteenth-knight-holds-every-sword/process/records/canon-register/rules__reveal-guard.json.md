# Canon register: novels/the-thirteenth-knight-holds-every-sword/input/rules/reveal-guard.json
Kind: RECORD | Owns: project record | Not here: canon facts -> input/bible/; chapter prose -> output/chapters/

- Source: `novels/the-thirteenth-knight-holds-every-sword/input/rules/reveal-guard.json`
- Records: 168
- Types: RULE=168

| id | type | key | fact |
|---|---|---|---|
| CR-0609 | RULE | _kind | RULE |
| CR-0610 | RULE | _about | Machine-readable reveal ladder (owner order 2026-11-30). Each entry: a secret, first_allowed (the first chapter where its EXPLICIT form may appear; from secrets.md 'reveal planned'), case-insensitive regex patterns for the explicit form (hints are allowed earlier), and grandfathered chapters (WARNING only, a temporary list that must be empty once the chapters are revised). A new match before first_allowed is an ERROR in validate.py. Edit only on the owner's order. |
| CR-0611 | RULE | entries[0].id | eden_thirteenth |
| CR-0612 | RULE | entries[0].secret | The reader learns that Eden is the hooded man, the Thirteenth, in Arc 1 ch 18 / A1-18 (novel chapter 18). Identity statement stays gated; names/technique labels handled separately (owner order 2026-12-17). |
| CR-0613 | RULE | entries[0].first_allowed | 18 |
| CR-0614 | RULE | entries[0].patterns[0] | \\bEden\\b[^\\n]{0,60}\\b(was\|is) the (Thirteenth\|Black Thirteen)\\b |
| CR-0615 | RULE | entries[0].patterns[1] | \\bthe (Thirteenth\|Black Thirteen)\\b[^\\n]{0,40}\\b(was\|is) Eden\\b |
| CR-0616 | RULE | entries[0].patterns[2] | \\bVoid Heir\\b |
| CR-0617 | RULE | entries[1].id | eden_secret_gear_names |
| CR-0618 | RULE | entries[1].secret | Eden secret gear/technique names (Umra/Inead/Noctyrr Gate/Vault Gate) may appear from chapter 2 onward (owner order 2026-12-17). Identity link remains gated by eden_thirteenth. |
| CR-0619 | RULE | entries[1].first_allowed | 2 |
| CR-0620 | RULE | entries[1].patterns[0] | \\[Umra\\] |
| CR-0621 | RULE | entries[1].patterns[1] | \\[Inead\\] |
| CR-0622 | RULE | entries[1].patterns[2] | \\[Noctyrr Gate\\] |
| CR-0623 | RULE | entries[1].patterns[3] | \\[Vault Gate\\] |
| CR-0624 | RULE | entries[2].id | hush_flesh |
| CR-0625 | RULE | entries[2].secret | Gray grafts are Hush flesh from the Tailor |
| CR-0626 | RULE | entries[2].first_allowed | 80 |
| CR-0627 | RULE | entries[2].patterns[0] | The Hush in the flesh |
| CR-0628 | RULE | entries[2].patterns[1] | gray is flesh |
| CR-0629 | RULE | entries[2].patterns[2] | living flesh |
| CR-0630 | RULE | entries[3].id | volkhovar_finances |
| CR-0631 | RULE | entries[3].secret | Volkhovar finances the Emberhouse Compact |
| CR-0632 | RULE | entries[3].first_allowed | 81 |
| CR-0633 | RULE | entries[3].patterns[0] | has been a partner of the Volkhovar |
| CR-0634 | RULE | entries[3].patterns[1] | Volkhovar[^<br>]{0,200}(finances\|pays for\|paid for the grafts) |
| CR-0635 | RULE | entries[4].id | rowan_lirenne |
| CR-0636 | RULE | entries[4].secret | Rowan is of the Lirenne blood (lost heir) |
| CR-0637 | RULE | entries[4].first_allowed | 110 |
| CR-0638 | RULE | entries[4].patterns[0] | Lirenne blood |
| CR-0639 | RULE | entries[4].patterns[1] | Rowan[^<br>]{0,120}Lirenne |
| CR-0640 | RULE | entries[5].id | liora_vault |
| CR-0641 | RULE | entries[5].secret | Liora was a Valkyrie of the Vault; Eden opened the Gate and she sealed him |
| CR-0642 | RULE | entries[5].first_allowed | 501 |
| CR-0643 | RULE | entries[5].patterns[0] | Liora[^<br>]{0,200}(Vault\|Valkyrie) |
| CR-0644 | RULE | entries[5].patterns[1] | (Valkyrie\|Vault gate)[^<br>]{0,200}Liora |
| CR-0645 | RULE | entries[6].id | argentine_heir |
| CR-0646 | RULE | entries[6].secret | Eden is the Argentine heir (the Duke is his father). Reader-facing explicit confirmation is allowed from Arc 2 Silverfell/Argentine-territory visit onward; clues/hints may appear earlier. Public declaration remains Arc 3 graduation beat. |
| CR-0647 | RULE | entries[6].first_allowed | 92 |
| CR-0648 | RULE | entries[6].patterns[0] | as your father was |
| CR-0649 | RULE | entries[6].patterns[1] | \\*Your father,\\* |
| CR-0650 | RULE | entries[6].patterns[2] | \\*Your father\\.\\* |
| CR-0651 | RULE | entries[6].patterns[3] | \\*Aldous\\.\\* |
| CR-0652 | RULE | entries[7].id | merrow_regent |
| CR-0653 | RULE | entries[7].secret | Merrow is the Regent (owner order 2026-11-30: reveal at ch 150; the office word 'Regent' may appear earlier, but never in a paragraph with Merrow) |
| CR-0654 | RULE | entries[7].first_allowed | 127 |
| CR-0655 | RULE | entries[7].patterns[0] | \\bMerrow\\b[^\\n]{0,300}\\bRegent\\b |
| CR-0656 | RULE | entries[7].patterns[1] | \\bRegent\\b[^\\n]{0,300}\\bMerrow\\b |
| CR-0657 | RULE | entries[8].id | eden_hearth |
| CR-0658 | RULE | entries[8].secret | Eden has his own Tenet, [Hearth], a door-frame that opens both ways only on another's choice; it sleeps unread because Aiwa cannot read the nothing around him |
| CR-0659 | RULE | entries[8].first_allowed | 755 |
| CR-0660 | RULE | entries[8].patterns[0] | \\[Hearth\\] |
| CR-0661 | RULE | entries[8].patterns[1] | Eden's (own\|real\|true) Tenet[^\\n]{0,80}Hearth |
| CR-0662 | RULE | entries[9].id | aiwa_planet |
| CR-0663 | RULE | entries[9].secret | The planet is alive: Aiwa (the planet's mind; arc 15). Arc 12 may say a middle name links a person to 'the planet' and that Myrrhen is 'her eldest', but never the planet's mind or the name Aiwa. |
| CR-0664 | RULE | entries[9].first_allowed | 755 |
| CR-0665 | RULE | entries[9].patterns[0] | \\bAiwa\\b |
| CR-0666 | RULE | entries[9].patterns[1] | mind of the planet |
| CR-0667 | RULE | entries[9].patterns[2] | planet's mind |
| CR-0668 | RULE | entries[9].patterns[3] | planet (is\|was) alive |
| CR-0669 | RULE | entries[9].patterns[4] | (living\|conscious) planet |
| CR-0670 | RULE | entries[10].id | corentin_veil |
| CR-0671 | RULE | entries[10].secret | Corentin Hollen was a Veil that Eden killed |
| CR-0672 | RULE | entries[10].first_allowed | 110 |
| CR-0673 | RULE | entries[10].patterns[0] | Corentin[^<br>]{0,200}Veil |
| CR-0674 | RULE | entries[10].patterns[1] | Veil[^<br>]{0,200}Corentin |
| CR-0675 | RULE | entries[11].id | liora_letter_ysolde |
| CR-0676 | RULE | entries[11].secret | Ysolde holds Liora's letter |
| CR-0677 | RULE | entries[11].first_allowed | 120 |
| CR-0678 | RULE | entries[11].patterns[0] | Liora's (sealed )?letter |
| CR-0679 | RULE | entries[11].patterns[1] | letter from Liora |
| CR-0680 | RULE | entries[11].patterns[2] | Liora[^<br>]{0,80}\\bletter\\b[^<br>]{0,80}Ysolde |
| CR-0681 | RULE | entries[12].id | lysette_feather |
| CR-0682 | RULE | entries[12].secret | Liora's feather is in Lysette |
| CR-0683 | RULE | entries[12].first_allowed | 301 |
| CR-0684 | RULE | entries[12].patterns[0] | Liora's feather |
| CR-0685 | RULE | entries[12].patterns[1] | Liora[^<br>]{0,60}feather |
| CR-0686 | RULE | entries[13].id | void_host_in_eden |
| CR-0687 | RULE | entries[13].secret | The Void Host sleeps in Eden |
| CR-0688 | RULE | entries[13].first_allowed | 449 |
| CR-0689 | RULE | entries[13].patterns[0] | Void Host[^<br>]{0,200}Eden |
| CR-0690 | RULE | entries[13].patterns[1] | Eden[^<br>]{0,200}Void Host |
| CR-0691 | RULE | entries[14].id | romance_confession_eden_lysette |
| CR-0692 | RULE | entries[14].secret | Eden and Lysette declare love (Lysette at 450; Eden and first kiss at 500) |
| CR-0693 | RULE | entries[14].first_allowed | 549 |
| CR-0694 | RULE | entries[14].patterns[0] | (?=.*\\bEden\\b)(?=.*\\bLysette\\b).*(I love you\|in love with you\|I have loved you) |
| CR-0695 | RULE | entries[15].id | romance_confession_felix_seraphine |
| CR-0696 | RULE | entries[15].secret | Felix and Seraphine declare love (input/modules/romance/romance-plan.md 3: confession ch 466) |
| CR-0697 | RULE | entries[15].first_allowed | 449 |
| CR-0698 | RULE | entries[15].patterns[0] | (?=.*\\bFelix\\b)(?=.*\\bSeraphine\\b).*(I love you\|in love with you\|I have loved you) |
| CR-0699 | RULE | entries[16].id | dragon_word |
| CR-0700 | RULE | entries[16].secret | The dream guardian is a dragon (the word itself; rumor from ch 200) |
| CR-0701 | RULE | entries[16].first_allowed | 101 |
| CR-0702 | RULE | entries[16].patterns[0] | \\bdragons?\\b |
| CR-0703 | RULE | entries[17].id | sepiroth_name |
| CR-0704 | RULE | entries[17].secret | The dream guardian is named Sepiroth |
| CR-0705 | RULE | entries[17].first_allowed | 251 |
| CR-0706 | RULE | entries[17].patterns[0] | \\bSepiroth\\b |
| CR-0707 | RULE | entries[18].id | sepiroth_sovereign |
| CR-0708 | RULE | entries[18].secret | Sepiroth is a Sovereign of Keeping (the dream guardian's true rank) |
| CR-0709 | RULE | entries[18].first_allowed | 549 |
| CR-0710 | RULE | entries[18].patterns[0] | Sovereign of Keeping |
| CR-0711 | RULE | entries[18].patterns[1] | Sovereign Sepiroth |
| CR-0712 | RULE | entries[19].id | mother_truth |
| CR-0713 | RULE | entries[19].secret | Mother truth, evidence step: Myrrhen speaks through Clara once (arc 12). The planet's mind and name are guarded by aiwa_planet (arc 15). |
| CR-0714 | RULE | entries[19].first_allowed | 549 |
| CR-0715 | RULE | entries[19].patterns[0] | Myrrhen through Clara |
| CR-0716 | RULE | entries[19].patterns[1] | I am her eldest |
| CR-0717 | RULE | entries[20].id | eden_young_master |
| CR-0718 | RULE | entries[20].secret | Eden is the Argentine heir: household calls him 'young master' only when nobody outside the house can hear. Allowed from Arc 2 Silverfell/Argentine-territory visit onward; keep private. |
| CR-0719 | RULE | entries[20].first_allowed | 92 |
| CR-0720 | RULE | entries[20].patterns[0] | \\b[Yy]oung master\\b |
| CR-0721 | RULE | entries[20].patterns[1] | \\bhis son, Eden\\b |
| CR-0722 | RULE | entries[21].id | eden_vigil_spoken |
| CR-0723 | RULE | entries[21].secret | Eden is the Thirteenth Vigil: no one outside the knows-list hears him speak for the Vigil |
| CR-0724 | RULE | entries[21].first_allowed | 150 |
| CR-0725 | RULE | entries[21].patterns[0] | \\bthe Vigil will attend\\b |
| CR-0726 | RULE | entries[21].patterns[1] | \\bthe Vigil is not afraid\\b |
| CR-0727 | RULE | entries[21].patterns[2] | \\bthe water is afraid of the Vigil\\b |
| CR-0728 | RULE | entries[22].id | middle_name_planet |
| CR-0729 | RULE | entries[22].secret | A middle name links a person to the planet and gives a planetary power; Veils cannot speak anyone's middle name (arc 12; the planet's mind and the name Aiwa wait for arc 15, aiwa_planet) |
| CR-0730 | RULE | entries[22].first_allowed | 549 |
| CR-0731 | RULE | entries[22].patterns[0] | middle name[^\\n]{0,160}(the planet's gift\|links? (a\|the) (person\|one) to the planet) |
| CR-0732 | RULE | entries[22].patterns[1] | (the planet's gift)[^\\n]{0,160}middle name |
| CR-0733 | RULE | entries[23].id | spinewright_kaelthos |
| CR-0734 | RULE | entries[23].secret | The Spinewrights (the Zerphinia smiths) descend from the body of Kaelthos the Forgefather, whose body is the Crownspine |
| CR-0735 | RULE | entries[23].first_allowed | 549 |
| CR-0736 | RULE | entries[23].patterns[0] | (Spinewrights?\|forge-people)[^\\n]{0,160}(Kaelthos\|Forgefather\|descend(ed\|ant)s? (of\|from) (a\|the) (dragon\|god)) |
| CR-0737 | RULE | entries[23].patterns[1] | (Kaelthos\|Forgefather)[^\\n]{0,160}(Spinewrights?\|forge-people) |
| CR-0738 | RULE | entries[23].patterns[2] | Crownspine[^\\n]{0,120}(body of\|is the body\|Kaelthos\|Forgefather) |
| CR-0739 | RULE | entries[23].patterns[3] | (Kaelthos\|Forgefather)[^\\n]{0,120}(body\|bones?)[^\\n]{0,60}Crownspine |
| CR-0740 | RULE | entries[24].id | planet_rejection |
| CR-0741 | RULE | entries[24].secret | Ability in people is the planet's reaction against the invasion; the colors of hair and eyes come from it |
| CR-0742 | RULE | entries[24].first_allowed | 549 |
| CR-0743 | RULE | entries[24].patterns[0] | planet's reaction |
| CR-0744 | RULE | entries[24].patterns[1] | planet[^\\n]{0,80}(rejects\|rejection\|reacts) (to )?the (invasion\|Hush\|invaders) |
| CR-0745 | RULE | entries[24].patterns[2] | colou?r(ed)? (hair\|eyes)[^\\n]{0,120}(mutation\|planet) |
| CR-0746 | RULE | entries[25].id | void_heir_reading |
| CR-0747 | RULE | entries[25].secret | Eden's true reading is [Void Heir]; it is a hidden third line on the register, never said aloud (glossary: never said aloud; reveal in arc 11, from chapter 491) |
| CR-0748 | RULE | entries[25].first_allowed | 501 |
| CR-0749 | RULE | entries[25].patterns[0] | \\[Void Heir\\] |
| CR-0750 | RULE | entries[25].patterns[1] | \\bVoid Heir\\b |
| CR-0751 | RULE | entries[26].id | kept_weapons |
| CR-0752 | RULE | entries[26].secret | Five Vault weapons from the Long Day rest in the shadows of Eden's friends by his choice |
| CR-0753 | RULE | entries[26].first_allowed | 745 |
| CR-0754 | RULE | entries[26].patterns[0] | Shadow Keep |
| CR-0755 | RULE | entries[26].patterns[1] | (Rootspear\|Bronze Palm\|Plumb Line\|Spool Hook\|Warden Bell)[^\\n]{0,160}(in\|from\|out of) (her\|his\|their) (own )?shadow |
| CR-0756 | RULE | entries[26].patterns[2] | never (went\|returned\|gone) (back )?to the Vault |
| CR-0757 | RULE | entries[27].id | melsche_nexus |
| CR-0758 | RULE | entries[27].secret | Melsche, the Emperor of Void, came from Nexus and was exiled into the void before Elysmar existed (owner order 2026-12-14; reveal arc 16). Not on the page before the reveal. |
| CR-0759 | RULE | entries[27].first_allowed | 800 |
| CR-0760 | RULE | entries[27].patterns[0] | Nexus[^\\n]{0,120}Melsche |
| CR-0761 | RULE | entries[27].patterns[1] | Melsche[^\\n]{0,120}Nexus |
| CR-0762 | RULE | entries[27].patterns[2] | exiled from Nexus |
| CR-0763 | RULE | entries[27].note | Re-pinned 2026-12-15 to the last arc's final quarter (arc 16 is chapters 759-800 in the 800-chapter plan). |
| CR-0764 | RULE | entries[28].id | exa_first_use |
| CR-0765 | RULE | entries[28].secret | Exa may be named on the page from chapter 2 onward (owner order 2026-12-17: technique/item names allowed early; keep identity reveal separate). |
| CR-0766 | RULE | entries[28].first_allowed | 2 |
| CR-0767 | RULE | entries[28].patterns[0] | \\[Exa\\] |
| CR-0768 | RULE | entries[28].patterns[1] | \\bExa\\b |
| CR-0769 | RULE | entries[28].note | Owner order 2026-12-17: technique and technique/item name usage allowed from ch 2; identity reveal (eden_thirteenth) remains ch 18. |
| CR-0770 | RULE | entries[29].id | wystan_surname |
| CR-0771 | RULE | entries[29].secret | The Argentine house smith's surname Wren is never printed before arc 3 (Ch101+). Use Wystan, Master Wystan, the Gold Hearth, the Golden Hammer. |
| CR-0772 | RULE | entries[29].first_allowed | 101 |
| CR-0773 | RULE | entries[29].patterns[0] | \\bWystan\\s+Wren\\b |
| CR-0774 | RULE | _note_2026_12_13 | Rebuild v5: reveals are placed by arc. Arc 1 has chapter numbers (1-44). From 2026-12-15 every first_allowed above 44 sits inside its reveal arc in the 800-chapter plan (outline/series.md: arc 2 starts at 45, arc 3 at 91, arc 4 at 143, arc 5 at 191, arc 6 at 241, arc 7 at 291, arc 8 at 335, arc 9 at 385, arc 10 at 439, arc 11 at 491, arc 12 at 539, arc 13 at 591, arc 14 at 641, arc 15 at 699, arc 16 at 759); they are refined when each arc gets cards (input/proposals.md R6). |
| CR-0775 | RULE | _note_2026_12_17 | Arc 0 occupies novel chapters 1-10. Arc 1 occupies novel chapters 11-54 (A1-11..A1-54). 2026-12-17 owner order: technique/item names allowed from ch2 (exa_first_use + eden_secret_gear_names first_allowed=2); eden identity statement remains first_allowed 18. |
| CR-0776 | RULE | _note_2026_12_17_renumber | 2026-12-17 renumber: Arc 0=Ch1-10, Arc 1=Ch11-54, Arc 2=Ch55-100, Arc 3=Ch101-152, Arc 4=153-200, Arc 5=201-250, Arc 6=251-300, Arc 7=301-344, Arc 8=345-394, Arc 9=395-448, Arc 10=449-500, Arc 11=501-548, Arc 12=549-600, Arc 13=601-650, Arc 14=651-708, Arc 15=709-768, Arc 16=769-810 (provisional). Existing guards >54 shifted +10 except Argentine reader reveal relaxed per owner direction (clues early; explicit reader confirmation from Ch92 Silverfell visit; public declaration at Arc 3 graduation beat). |
