# race002 "Which Woman Is Named Most in the Bible?": counting method

**Code**
- Counter: `tools/race/count_women.py`. It reuses the text loader and the name regex of `tools/race/count_names.py` (race001).
- Independent recount: `tools/race/check_women_counts.py`.
- Re-run both with `python3 tools/race/count_women.py && python3 tools/race/check_women_counts.py`.

**Data**
- `data/bible/race_women_by_verse.csv`: the table the video is drawn from. It has one row for every verse where a shown count changes, plus the last verse of every chapter. It includes every name that ever reaches the top 11 (30 names).
- `data/bible/race_women_by_chapter.csv` and `race_women_by_book.csv`: cumulative counts for all 139 names.
- `data/bible/race_women_extra.json`: final counts, Mary woman by woman, the exclusions with reasons, verse-level lead changes, and verse lists for the top 12.

## Text and order
- **Translation.** World English Bible (WEB, public domain), `.cache/eng-web/eng-web_vpl.txt`, the same file race001 used.
- **Canon.** The 66-book Protestant canon only: 31,103 verses and 1,189 chapters. The deuterocanonical books in the file are skipped. Esther is the Hebrew-text book (`EST`), so the Greek additions are not counted.
- **Cross-check.** The other 66-book WEB file, `data/bible/engwebp_vpl.txt`, gives the same top 10.
- **Order.** Counts are cumulative in canonical book order, Genesis → Malachi, Matthew → Revelation, verse by verse. The race shows where each name stands after each verse in that order. This is reading order, not historical order.

## Rules (the same as race001)
1. **Names as written.** Whole words, case-sensitive. Possessives count ("Rachel's" counts for Rachel). A name joined to another word by a hyphen does not count.
2. **Name mentions, not distinct women.** Each bar is one name, and it groups every woman who bears it.
   - **"Mary"** is at least six women: Mary the mother of Jesus 19, Mary Magdalene 14, Mary of Bethany 11, Mary the mother of James and Joses 7, the wife of Clopas 1 (perhaps the same woman as the mother of James), the mother of John Mark 1, and Mary in Rome 1. Total 54.
   - **"Tamar"** is three women: Judah's daughter-in-law 8, David's daughter 14, Absalom's daughter 1.
   - **Also grouped:** "Abigail" is two women, "Milcah" two, "Adah" two, and "Basemath" two or three.
   - **Where it is said:** on screen in the footnote ("One bar per name: every Mary counted together"), in the narration ("that's every Mary together, at least six women"), and in the description.
3. **Aliases stay separate, as in race001.** Sarai (17) and Sarah (42) are separate bars, as Abram and Abraham were. So are Hadassah (1) and Esther (55), Prisca and Priscilla, Tabitha and Dorcas, and Bathshua and Bathsheba.
   - The Short's ending shows the one merge that changes the result, clearly labelled "Sarah + Sarai … as one woman": **59**.
   - Merging Hadassah into Esther gives 56. So counted by woman, Sarah (59) leads. Counted by name, Esther (55) leads.
4. **Women only.** Pronouns, titles and descriptions are not counted ("the queen", "his mother", "the woman of Samaria"). So this measures how often a woman's **name** is written.

## Candidates
The counter checks 139 women's names: every woman's name we could find in the 66 books (`CANDIDATES` in the code).

To check that nothing was missed, every capitalised word in the 66 books with 12 or more mentions was listed. Each one is either a counted woman's name, a man's name, a place, a people, a title, a divine name or an ordinary word. The only women-related words on that list that are not counted are:
- **Asherah** (37): a goddess;
- **Anah** (12): a man in Gen 36:24, and not clearly a woman anywhere.

So no uncounted woman's name could reach the final top 10, where the cut is 22.

**Left out entirely, by decision:**
- goddesses (Asherah, Ashtoreth, Artemis);
- Oholah and Oholibah, the two allegorical sisters standing for Samaria and Jerusalem in Ezekiel 23;
- Ephrathah, which is mostly the place (Bethlehem); the woman is counted under "Ephrath";
- Ahlai and Anah, because their verses do not say a woman is meant.

## Ambiguous names: where the same spelling is not a woman
If a verse does not say whether a person is a woman or a man, the verse is left out.

**Counted only in the listed verses (`ONLY`):**
| Name | Counted | Left out |
|---|---|---|
| Maacah | 14 verses: David's wife, Abijam/Asa's mother, Caleb's concubine, Machir's wife, Jeiel's wife, Rehoboam's wife | The kingdom of Maacah (2 Sam 10:6, 8; 1 Chr 19:7); Abel Beth Maacah (2 Sam 20:14, 15; 1 Kgs 15:20; 2 Kgs 15:29); Achish son of Maacah (1 Kgs 2:39, a man); Gen 22:24, 1 Chr 11:43 and 27:16 (sex not stated) |
| Noah | Zelophehad's daughter: Num 26:33, 27:1, 36:11; Josh 17:3 | Noah of the flood |
| Tirzah | Zelophehad's daughter (the same 4 verses) | the city Tirzah (13 verses) |
| Abijah | Hezron's wife (1 Chr 2:24); Hezekiah's mother (2 Chr 29:1) | 26 mentions of men named Abijah |
| Timna | Gen 36:12, 22; 1 Chr 1:39 | "chief Timna"; the son of Eliphaz in 1 Chr 1:36 |
| Shua | 1 Chr 7:32 | the Canaanite man Shua (Gen 38:2, 12; 1 Chr 2:3) |
| Hushim | 1 Chr 8:8, 11 | the men in Gen 46:23 and 1 Chr 7:12 |
| Abihail | 1 Chr 2:29; 2 Chr 11:18 | Esther's father (Esth 2:15; 9:29) and two other men |
| Shelomith | Lev 24:11; 1 Chr 3:19 | the men in 1 Chr 23:18 and Ezra 8:10; 2 Chr 11:20 (not stated) |
| Ephah | 1 Chr 2:46 | the men and the Midianite tribe |
| Gomer | Hos 1:3 | Gomer son of Japheth and his people |
| Ephrath | 1 Chr 2:19 | Ephrath = Bethlehem |
| Puah | Exo 1:15 (the midwife) | the men in Judg 10:1 and 1 Chr 7:1 |

**Counted everywhere except the listed verses (`EXCLUDE`):**
| Name | Left out |
|---|---|
| **Tamar** | Six place-names: Hazazon Tamar (Gen 14:7; 2 Chr 20:2), Baal Tamar (Judg 20:33), "Tamar in the wilderness" (1 Kgs 9:18), and the border point in Ezek 47:19 and 48:28. This is the only exclusion that touches the final top 10 (29 raw → 23). |
| Rahab | The sea monster / poetic name for Egypt: Job 9:13, 26:12; Ps 87:4, 89:10; Isa 30:7, 51:9 (14 raw → 8) |
| Athaliah | Two men: 1 Chr 8:26; Ezra 8:7 (17 → 15) |
| Miriam | 1 Chr 4:17, a child of Mered's wife whose sex is not stated (15 → 14) |
| Oholibamah | "chief Oholibamah" (Gen 36:41; 1 Chr 1:52) |
| Naamah | the town (Josh 15:41) |
| Mahalath | the tune in the heading of Ps 53 |
| Bilhah | the town (1 Chr 4:29) |
| Naarah | the town (Josh 16:7) |
| Hoglah | Beth Hoglah (Josh 15:6; 18:19, 21) |
| Mahlah | 1 Chr 7:18, sex not stated |
| Mehetabel | Neh 6:10, an ancestor of Shemaiah not said to be a woman |
| Hephzibah | Isa 62:4, a new name for the land |
| Noadiah | Ezra 8:33, a Levite man |

**Kept, with a note:**
- **Jezebel** includes Rev 2:20 ("that woman, Jezebel"), a woman in Thyatira called by that name.
- **Rachel** includes Jer 31:15 and Matt 2:18 ("Rachel weeping for her children").
- **Hagar** includes Gal 4:24-25, where Paul uses her in an allegory.
- **Zeruiah** is David's sister (1 Chr 2:16). Almost every mention is "son(s) of Zeruiah" (Joab, Abishai, Asahel).
- **Leah** and **Dinah** are each one woman.

## Results (66 books, WEB)
| # | Name | Mentions | Who |
|---|---|---|---|
| 1 | Esther | 55 | one woman (all in Esther) |
| 2 | Mary | 54 | at least six women |
| 3 | Rachel | 48 | one woman |
| 4 | Sarah | 42 | one woman; also Sarai 17 |
| 5 | Leah | 35 | one woman |
| 6 | Rebekah | 31 | one woman |
| 7 | Zeruiah | 26 | one woman |
| 8= | Tamar | 23 | three women |
| 8= | Jezebel | 23 | the queen + Rev 2:20 |
| 10 | Naomi | 22 | one woman |

- **Next:** Sarai 17, Michal 17, Abigail 17, Athaliah 15, Hagar 14, Miriam 14, Maacah 14, Ruth 13, Hannah 13, Martha 13.
- **Ties** on screen are broken by first appearance: the woman named first ranks higher. That is why Tamar is shown above Jezebel.

## The hook: "It isn't Mary"
It is true in both readings:
- **By name, as counted and shown:** Esther 55, Mary 54.
- **By woman:** Sarah (with Sarai) 59 and Esther (with Hadassah) 56. The most-named Mary, the mother of Jesus, has 19.

It is close: Esther leads Mary by 1, so it holds for the WEB as counted here. Other translations spell names differently. For example, the KJV writes "Sara" in Hebrews 11:11 and 1 Peter 3:6 and "Rebecca" in Romans 9:10, so their totals would differ. The description says "World English Bible".

## Lead changes (verse level)
1. Eve: Gen 3:20, the first woman named.
2. Adah: Gen 4:23, tied with Zillah at 3.
3. Sarai: Gen 12:5.
4. Sarah: Gen 20:16. She passes her own earlier name, Sarai.
5. Rachel: Gen 35:19, the verse that records her death.
6. Esther: Esther 8:4.

Esther then leads to Revelation.

Other overtakes used in the narration:
- Mary passes Sarah at John 11:19, 39 to 38.
- Mary passes Rachel at John 20:11, Mary Magdalene at the tomb. Mary has 49 against Rachel's 48.
- Mary's last mention is Romans 16:6, which brings her to 54.

## Facts used in the script (all checked against the counts above)
- "Sarai leads early. Renamed Sarah, she passes her own old name": Sarah 18 > Sarai 17 at Gen 20:16.
- "Rachel takes first place, in the very verse that records her death": Gen 35:19, "Rachel died, and was buried on the way to Ephrath". Rachel 37 > Sarah 36.
- "She stays on top through Moses, the judges and the kings": Rachel leads from Gen 35:19 to Esther 8:4.
- "In just ten chapters, she races past Rachel": Esther has 10 chapters; she passes Rachel (46 at that point) in 8:4.
- "At the empty tomb, she passes Rachel too": John 20:11.
- "Esther, 55. Mary, 54. One short." Final counts.
- "Count Sarai and Sarah as one woman, and Sarah leads, with 59": 42 + 17 = 59, more than Esther (55, or 56 with Hadassah).

## How the race is drawn
- The video reads `race_women_by_verse.csv`. Between two rows it blends only two adjacent verse states, and the numbers are rounded. So every value on screen, the fast opening included, is a real cumulative count at a real verse. The race001 chapter-level table spread a chapter's counts evenly; this table does not.
- `tools/race/check_women_counts.py` recounts the top 10 with its own tokenizer and checks every row of that table. It also checks the eight names that move in the Genesis opening.

## Known limits
- Grouping by name merges different women (the Marys, the Tamars). Separate names for one woman stay apart (Sarai/Sarah).
- Women named only by a description are invisible here. Examples: Lot's wife, Pharaoh's daughter, the Samaritan woman, the Queen of Sheba.
- Psalm headings are part of verse 1 in this file. This does not affect any woman's name.
- The counts are for the WEB. Other translations differ.
