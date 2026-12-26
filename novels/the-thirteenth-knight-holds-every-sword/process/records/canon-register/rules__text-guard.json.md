# Canon register: novels/the-thirteenth-knight-holds-every-sword/input/rules/text-guard.json
Kind: RECORD | Owns: project record | Not here: canon facts -> input/bible/; chapter prose -> output/chapters/

- Source: `novels/the-thirteenth-knight-holds-every-sword/input/rules/text-guard.json`
- Records: 227
- Types: RULE=227

| id | type | key | fact |
|---|---|---|---|
| CR-0817 | RULE | _kind | RULE |
| CR-0818 | RULE | _about | Machine rules for tools/cast_check.py, rhythm_check.py and calendar_check.py (owner order 2026-12-07 after the audit of chapters 1-80). enforce_from = first chapter where a hit is an ERROR; older chapters only WARN (known debt until rewritten on the owner's order). forbidden = wrong names, titles, weapons, eyes (canon: bible/characters.md, kits.md, appearance.md). characters = N13 describe-once ledger: look terms may appear only in the chapter of first mention, unless the outline line says look-change: id. |
| CR-0819 | RULE | enforce_from | 1 |
| CR-0820 | RULE | scene_logic_from | 1 |
| CR-0821 | RULE | unknown_min_hits | 2 |
| CR-0822 | RULE | known_extra[0] | Two |
| CR-0823 | RULE | known_extra[1] | Pass |
| CR-0824 | RULE | known_extra[2] | Ione |
| CR-0825 | RULE | known_extra[3] | Marsh |
| CR-0826 | RULE | known_extra[4] | Tomas |
| CR-0827 | RULE | known_extra[5] | Vell |
| CR-0828 | RULE | known_extra[6] | Piers |
| CR-0829 | RULE | known_extra[7] | Lund |
| CR-0830 | RULE | known_extra[8] | Kest |
| CR-0831 | RULE | known_extra[9] | Halewick |
| CR-0832 | RULE | known_extra[10] | Hask |
| CR-0833 | RULE | known_extra[11] | Mera |
| CR-0834 | RULE | known_extra[12] | Dain |
| CR-0835 | RULE | known_extra[13] | Fen |
| CR-0836 | RULE | known_extra[14] | Dace |
| CR-0837 | RULE | known_extra[15] | Post |
| CR-0838 | RULE | known_extra[16] | Meren |
| CR-0839 | RULE | known_extra[17] | Holt |
| CR-0840 | RULE | known_extra[18] | Halden |
| CR-0841 | RULE | known_extra[19] | Armand |
| CR-0842 | RULE | known_extra[20] | Valen |
| CR-0843 | RULE | known_extra[21] | Ralik |
| CR-0844 | RULE | known_extra[22] | Mira |
| CR-0845 | RULE | known_extra[23] | Vault |
| CR-0846 | RULE | known_extra[24] | Cards |
| CR-0847 | RULE | known_extra[25] | Heaven |
| CR-0848 | RULE | known_extra[26] | Merrin |
| CR-0849 | RULE | known_extra[27] | Joris |
| CR-0850 | RULE | known_extra[28] | Six |
| CR-0851 | RULE | known_extra[29] | Three |
| CR-0852 | RULE | known_extra[30] | Five |
| CR-0853 | RULE | known_extra[31] | Eight |
| CR-0854 | RULE | known_extra[32] | Seven |
| CR-0855 | RULE | known_extra[33] | Bramwell |
| CR-0856 | RULE | known_extra[34] | Meret |
| CR-0857 | RULE | known_extra[35] | Sera |
| CR-0858 | RULE | known_extra[36] | Haro |
| CR-0859 | RULE | known_extra[37] | Bren |
| CR-0860 | RULE | known_extra[38] | Hanna |
| CR-0861 | RULE | known_extra[39] | Reed |
| CR-0862 | RULE | known_extra[40] | Pike |
| CR-0863 | RULE | known_extra[41] | Hal |
| CR-0864 | RULE | known_extra[42] | Phone |
| CR-0865 | RULE | known_extra[43] | Exchange |
| CR-0866 | RULE | known_extra[44] | Tallow |
| CR-0867 | RULE | known_extra[45] | Joren |
| CR-0868 | RULE | known_extra[46] | Renard |
| CR-0869 | RULE | known_extra[47] | Captain |
| CR-0870 | RULE | known_extra[48] | Nia |
| CR-0871 | RULE | known_extra[49] | Pella |
| CR-0872 | RULE | known_extra[50] | Dorin |
| CR-0873 | RULE | known_extra[51] | Oren |
| CR-0874 | RULE | known_extra[52] | Lott |
| CR-0875 | RULE | known_extra[53] | Perrin |
| CR-0876 | RULE | known_extra[54] | Zerphinia |
| CR-0877 | RULE | known_extra[55] | Asterion |
| CR-0878 | RULE | forbidden[0].id | valerius-name |
| CR-0879 | RULE | forbidden[0].pattern | Valerius (Kade\|Argent\|Argentine)\\b\|\\bKade\\b |
| CR-0880 | RULE | forbidden[0].ignore_case | False |
| CR-0881 | RULE | forbidden[0].why | he is Crown Prince Valerius Aurenmark |
| CR-0882 | RULE | forbidden[1].id | clara-name |
| CR-0883 | RULE | forbidden[1].pattern | \\b(Clara\|Miss) Morn\\b\|\\bMorn\\b |
| CR-0884 | RULE | forbidden[1].ignore_case | False |
| CR-0885 | RULE | forbidden[1].why | she is Clara Belmont |
| CR-0886 | RULE | forbidden[2].id | rowan-name |
| CR-0887 | RULE | forbidden[2].pattern | \\bRowan Hale\\b\|\\bHale\\b |
| CR-0888 | RULE | forbidden[2].ignore_case | False |
| CR-0889 | RULE | forbidden[2].why | he is Rowan Tallis |
| CR-0890 | RULE | forbidden[3].id | felix-name |
| CR-0891 | RULE | forbidden[3].pattern | \\bAsh(ford\|croft)\\b |
| CR-0892 | RULE | forbidden[3].why | he is Felix Ashgrove |
| CR-0893 | RULE | forbidden[4].id | seraphine-title |
| CR-0894 | RULE | forbidden[4].pattern | Crown Princess |
| CR-0895 | RULE | forbidden[4].why | she is Princess Seraphine Aurenmark; the Crown Prince is Valerius |
| CR-0896 | RULE | forbidden[5].id | hollen-title |
| CR-0897 | RULE | forbidden[5].pattern | Captain (Lysette \|Beatrix )?Hollen\\b |
| CR-0898 | RULE | forbidden[5].why | Lysette is a cadet; her mother is Commissioner Beatrix Hollen (kits.md) |
| CR-0899 | RULE | forbidden[6].id | felix-weapon |
| CR-0900 | RULE | forbidden[6].pattern | Felix[^.\\n]{0,60}\\b(bow\|crossbow\|arrows?)\\b |
| CR-0901 | RULE | forbidden[6].why | Felix carries the mana-lock rifle [Nera], his skill Long Trail curves a rifle slug (kits.md); nobody in this world shoots arrows |
| CR-0902 | RULE | forbidden[7].id | eden-eyes |
| CR-0903 | RULE | forbidden[7].pattern | \\bdark-eyed\\b |
| CR-0904 | RULE | forbidden[7].why | Eden's eyes are gold (the Argentine mark); for other people name the color |
| CR-0905 | RULE | forbidden[8].id | place-names |
| CR-0906 | RULE | forbidden[8].pattern | \\b(Estervale\|Solmere)\\b |
| CR-0907 | RULE | forbidden[8].why | not in the glossary; the capital is Solmarch |
| CR-0908 | RULE | forbidden[9].id | pell-family |
| CR-0909 | RULE | forbidden[9].pattern | \\b(Sgt\\.?\|Sergeant\|Instructor) Pell\\b |
| CR-0910 | RULE | forbidden[9].why | Pell is Minister Pell; the Year Six student is Pellan |
| CR-0911 | RULE | forbidden[10].id | witness |
| CR-0912 | RULE | forbidden[10].pattern | Witness lens |
| CR-0913 | RULE | forbidden[10].why | Lysette's tenet is [Witness]; her signature is [Citation] |
| CR-0914 | RULE | forbidden[11].id | spelling |
| CR-0915 | RULE | forbidden[11].pattern | \\bFourty\\b |
| CR-0916 | RULE | forbidden[11].why | forty |
| CR-0917 | RULE | forbidden[12].id | curly-apostrophe |
| CR-0918 | RULE | forbidden[12].pattern | ’ |
| CR-0919 | RULE | forbidden[12].why | use the straight apostrophe like the other chapters |
| CR-0920 | RULE | forbidden[13].id | broken-possessive |
| CR-0921 | RULE | forbidden[13].pattern | ,\\s*'s\\b |
| CR-0922 | RULE | forbidden[13].why | broken possessive (a tag was inserted before 's) |
| CR-0923 | RULE | forbidden[14].id | corentin-alive |
| CR-0924 | RULE | forbidden[14].pattern | Corentin (is\|was) (alive\|still alive\|waiting) |
| CR-0925 | RULE | forbidden[14].why | Corentin became a Veil and was killed by Eden (PR 110) |
| CR-0926 | RULE | characters[0].id | eden |
| CR-0927 | RULE | characters[0].names | Eden |
| CR-0928 | RULE | characters[0].look | black-brown hair\|dark hair\|gold(?:en)? eyes?\|gold-eyed\|slim in (?:his\|the) coat |
| CR-0929 | RULE | characters[0].first_max | 3 |
| CR-0930 | RULE | characters[1].id | lysette |
| CR-0931 | RULE | characters[1].names | Lysette |
| CR-0932 | RULE | characters[1].look | silver hair\|silver braid\|thin braid\|blue-violet\|gold hoop\|washed-out skin\|shadowed (?:lower )?lids |
| CR-0933 | RULE | characters[1].first_max | 3 |
| CR-0934 | RULE | characters[2].id | rowan |
| CR-0935 | RULE | characters[2].names | Rowan |
| CR-0936 | RULE | characters[2].look | light-brown hair\|sun-brown(?:ed)?\|warm brown eyes\|open grin |
| CR-0937 | RULE | characters[2].first_max | 3 |
| CR-0938 | RULE | characters[3].id | clara |
| CR-0939 | RULE | characters[3].names | Clara |
| CR-0940 | RULE | characters[3].look | low braid\|hazel\|round (?:soft )?face\|warm brown skin |
| CR-0941 | RULE | characters[3].first_max | 3 |
| CR-0942 | RULE | characters[4].id | felix |
| CR-0943 | RULE | characters[4].names | Felix |
| CR-0944 | RULE | characters[4].look | gray-green eyes\|narrow shoulders\|dark messy hair\|messy dark hair\|lean build |
| CR-0945 | RULE | characters[4].first_max | 3 |
| CR-0946 | RULE | characters[5].id | valerius |
| CR-0947 | RULE | characters[5].names | Valerius |
| CR-0948 | RULE | characters[5].look | pale-gold hair\|sharp jaw\|blue eyes\|polished uniform |
| CR-0949 | RULE | characters[5].first_max | 3 |
| CR-0950 | RULE | characters[6].id | seraphine |
| CR-0951 | RULE | characters[6].names | Seraphine |
| CR-0952 | RULE | characters[6].look | pale-gold hair\|bright eyes\|golden hair |
| CR-0953 | RULE | characters[6].first_max | 3 |
| CR-0954 | RULE | characters[7].id | okoru |
| CR-0955 | RULE | characters[7].names | Harrow |
| CR-0956 | RULE | characters[7].look | cropped black hair\|dark skin\|scarred (?:brow\|knuckles) |
| CR-0957 | RULE | characters[7].first_max | 3 |
| CR-0958 | RULE | characters[8].id | ysolde |
| CR-0959 | RULE | characters[8].names | Ysolde |
| CR-0960 | RULE | characters[8].look | pinned[- ]back\|gray eyes\|pale,? tired\|neat plain coat |
| CR-0961 | RULE | characters[8].first_max | 3 |
| CR-0962 | RULE | characters[9].id | hildegard |
| CR-0963 | RULE | characters[9].names | Hildegard\|Ostwald |
| CR-0964 | RULE | characters[9].look | iron-gray\|clouded eye\|half-blind |
| CR-0965 | RULE | characters[9].first_max | 3 |
| CR-0966 | RULE | characters[10].id | aldous |
| CR-0967 | RULE | characters[10].names | Aldous |
| CR-0968 | RULE | characters[10].look | gray temples\|gold eyes |
| CR-0969 | RULE | characters[10].first_max | 3 |
| CR-0970 | RULE | characters[11].id | strent |
| CR-0971 | RULE | characters[11].names | Strent |
| CR-0972 | RULE | characters[11].look | gray-brown hair\|mild (?:brown )?eyes |
| CR-0973 | RULE | characters[11].first_max | 3 |
| CR-0974 | RULE | characters[12].id | kell |
| CR-0975 | RULE | characters[12].names | Kell |
| CR-0976 | RULE | characters[12].look | slicked[- ]back\|clean-shaven |
| CR-0977 | RULE | characters[12].first_max | 3 |
| CR-0978 | RULE | characters[13].id | halberg |
| CR-0979 | RULE | characters[13].names | Halberg |
| CR-0980 | RULE | characters[13].look | brushed-back\|cold pale |
| CR-0981 | RULE | characters[13].first_max | 3 |
| CR-0982 | RULE | rhythm.enforce_from | 1 |
| CR-0983 | RULE | rhythm.short_para_words | 6 |
| CR-0984 | RULE | rhythm.short_para_ratio_max | 0.4 |
| CR-0985 | RULE | rhythm.single_sentence_narration_max | 0.25 |
| CR-0986 | RULE | rhythm.staccato_words | 5 |
| CR-0987 | RULE | rhythm.staccato_run | 3 |
| CR-0988 | RULE | rhythm.tiny_narration_words | 8 |
| CR-0989 | RULE | rhythm.tiny_narration_run | 3 |
| CR-0990 | RULE | rhythm.min_words_warn | 2050 |
| CR-0991 | RULE | rhythm.loop_ngram | 5 |
| CR-0992 | RULE | rhythm.loop_repeat_max | 3 |
| CR-0993 | RULE | rhythm.tics.count | 8 |
| CR-0994 | RULE | rhythm.tics.counted | 4 |
| CR-0995 | RULE | rhythm.tics.obviously | 1 |
| CR-0996 | RULE | rhythm.tics.later | 6 |
| CR-0997 | RULE | rhythm.tics.that's not an answer | 1 |
| CR-0998 | RULE | canon_fix[0].wrong | Lysette Ward |
| CR-0999 | RULE | canon_fix[0].right | Lysette Hollen |
| CR-1000 | RULE | canon_fix[0].why | canon surname (found in old ch 94, archived, 2026-12-10) |
| CR-1001 | RULE | canon_fix[1].wrong | Seraphine Verne |
| CR-1002 | RULE | canon_fix[1].right | Seraphine Aurenmark |
| CR-1003 | RULE | canon_fix[1].why | canon: Princess Seraphine Aurenmark (appearance.md 7) |
| CR-1004 | RULE | canon_fix[2].wrong | Rowan Mercer |
| CR-1005 | RULE | canon_fix[2].right | Rowan Tallis |
| CR-1006 | RULE | canon_fix[2].why | canon surname (appearance.md 3) |
| CR-1007 | RULE | canon_fix[3].wrong | Clara Halm |
| CR-1008 | RULE | canon_fix[3].right | Clara Belmont |
| CR-1009 | RULE | canon_fix[3].why | canon surname (appearance.md 4) |
| CR-1010 | RULE | canon_fix[4].wrong | Felix Sten |
| CR-1011 | RULE | canon_fix[4].right | Felix Ashgrove |
| CR-1012 | RULE | canon_fix[4].why | canon surname (appearance.md 5) |
| CR-1013 | RULE | canon_fix[5].wrong | Felix Perrin Audenne |
| CR-1014 | RULE | canon_fix[5].right | Felix Perrin Ashgrove |
| CR-1015 | RULE | canon_fix[5].why | canon surname; Perrin is the middle name (glossary) |
| CR-1016 | RULE | canon_fix[6].wrong | Duke Edrin |
| CR-1017 | RULE | canon_fix[6].right | Duke Aldous |
| CR-1018 | RULE | canon_fix[6].why | canon: Duke Aldous Argentine (appearance.md 11) |
| CR-1019 | RULE | canon_fix[7].wrong | King Aldric |
| CR-1020 | RULE | canon_fix[7].right | King Theodric IV |
| CR-1021 | RULE | canon_fix[7].why | canon: King Theodric IV (appearance.md 28); Aldric is not the king |
| CR-1022 | RULE | canon_fix[8].wrong | Minister Harrow |
| CR-1023 | RULE | canon_fix[8].right | Minister Dorran |
| CR-1024 | RULE | canon_fix[8].why | Harrow is the canon Ashen leader Desmond Okoru |
| CR-1025 | RULE | canon_fix[9].wrong | Minister Pellor |
| CR-1026 | RULE | canon_fix[9].right | Minister Ardell |
| CR-1027 | RULE | canon_fix[9].why | avoid the near-name of Minister Pell (appearance.md 20) |
| CR-1028 | RULE | canon_fix[10].wrong | Master Pell |
| CR-1029 | RULE | canon_fix[10].right | Master Tennick |
| CR-1030 | RULE | canon_fix[10].why | avoid the near-name of Minister Pell (appearance.md 20) |
| CR-1031 | RULE | meta_words[0] | \\boutline\\b |
| CR-1032 | RULE | meta_words[1] | \\bS[0-3]\\b |
| CR-1033 | RULE | meta_words[2] | \\bknowledge stage\\b |
| CR-1034 | RULE | meta_words[3] | \\bowner order\\b |
| CR-1035 | RULE | meta_words[4] | \\bcanon\\b |
| CR-1036 | RULE | pov_words[0] | we |
| CR-1037 | RULE | pov_words[1] | us |
| CR-1038 | RULE | pov_words[2] | our |
| CR-1039 | RULE | length_max_by_chapter.1 | 3000 |
| CR-1040 | RULE | card.card_required | True |
| CR-1041 | RULE | card.card_new_names_max | 3 |
| CR-1042 | RULE | card.card_new_names_max_by_chapter.1 | 4 |
| CR-1043 | RULE | card.card_new_terms_max | 2 |
