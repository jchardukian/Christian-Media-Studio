# race001 "Who's Named Most in the Bible?": counting method

Data: `data/bible/race_names_by_book.csv` (cumulative counts at the end of each book; row 0 is the start, with every count at zero). Also `data/bible/race_names_by_chapter.csv` (the same per chapter; the renderer uses it to time overtakes inside a book) and `data/bible/race_names_extra.json` (per-book counts, "Christ", verse lists for David/Jesus/Moses/Christ). Code: `tools/race/count_names.py`. Re-run it with `python3 tools/race/count_names.py`.

## Text
- World English Bible (public domain), `.cache/eng-web/eng-web_vpl.txt`, one verse per line.
- 66-book Protestant canon only, in the usual order Genesis → Malachi, Matthew → Revelation: 31,103 verses, 1,189 chapters. The deuterocanonical books in the file (Tobit … 4 Maccabees, Greek Esther/Daniel) are skipped. Daniel and Esther are the Hebrew-text books (`DAN`, `EST`).
- Cross-check: the 66-book WEB in `data/bible/engwebp_vpl.txt` gives the same counts for David, Jesus, Moses and Christ.

## Counting rules
1. **Names as written.** Whole words, case-sensitive ("Lot" the man is counted; "lot" as in casting lots is not). Possessives count: "David’s" and "Jesus’" count for David and Jesus.
2. **No hyphen compounds.** A name joined to another word by a hyphen is not counted.
3. **Grouped by the name, not the person.** "Saul" is King Saul *and* Saul of Tarsus (26 of the 424 are in Acts). "John" is the Baptist, the apostle and John Mark. "Joshua" includes Joshua the high priest (Haggai, Zechariah). "Jesus" includes "Jesus who is called Justus" (Colossians 4:11, one mention). On screen the framing is "name mentions", never "how often this person appears".
4. **Different names for one person stay separate.** "Abram" (64) and "Abraham" (251) are separate bars, and so are "Sarai" and "Sarah". "Simon" (77) is not added to Peter (162). "Israel" is not added to Jacob. If Abram were merged into Abraham, Abraham would have 315 and rank 7th; the top 3 would not change.
5. **People only.** Not counted: nations, tribes and places, even when they share a person's name. That means:
   - **Israel and Judah** (mostly the nation, kingdom and tribe);
   - the other tribal names (Reuben, Simeon, Levi, Dan, Naphtali, Gad, Asher, Issachar, Zebulun, Benjamin, Ephraim, Manasseh), which are mostly tribes or territories;
   - nations and places (Edom, Moab, Egypt …);
   - titles (Pharaoh, Caesar) and God, LORD, Lord and Yahweh.
6. **Per-name exclusions where the spelling is not that person's name:**
   - "Eli" in Matthew 27:46 ("Eli, Eli, lima sabachthani", "My God").
   - "Abel" followed by another name, which makes it a place (Abel Beth Maacah, Abel Meholah, Abel Mizraim …).
   - "Bar Jesus" (Acts 13:6, the sorcerer Elymas). The only effect is that "Jesus" is 979, not 980.
7. **Candidates.** 89 common people's names were counted (see `CANDIDATES` in the code). The data picks the top 12: at every moment the race shows the 12 highest counts, so early leaders like Adam, Cain and Noah appear and later drop out.

## Results (66 books)
| # | Name | Mentions |
|---|---|---|
| 1 | David | 1,139 |
| 2 | Jesus | 979 |
| 3 | Moses | 857 |
| 4 | Saul | 424 |
| 5 | Jacob | 386 |
| 6 | Aaron | 352 |
| 7 | Solomon | 306 |
| 8= | Abraham | 251 |
| 8= | Joseph | 251 |
| 10 | Joshua | 222 |
| 11 | Peter | 162 |
| 12 | Paul | 161 |

Next: Jeremiah 150, Joab 146, Samuel 143, John 133, Isaac 132, Hezekiah 131.

**"Christ"** is counted separately and is not in the race data: 561 mentions. Counting "Jesus" or "Christ", with "Jesus Christ" / "Christ Jesus" counted once (250 such pairs), gives **1,290**. That is ahead of David's 1,139. The race shows this only as a separate, clearly labelled extension, "Jesus (incl. ‘Christ’)", at the end. Other titles (Lord, Son of Man, the Lamb …) are not counted at all.

**The hook "David is named more often than Jesus" holds** for the name as written (1,139 vs 979). It does not hold if "Christ" is included, so every version says so out loud and on screen.

## Lead changes (chapter-level data; verse found by a verse scan)
Adam (Gen 3) → Cain (Gen 4) → Noah (Gen 7) → Abram (Gen 15:7) → Abraham (Gen 22:11) → Jacob (Gen 34:13) → Moses (Exodus 24:6) → David (1 Chronicles 14:8). David leads from there to Revelation.

Other overtakes used in the narration:
- Jesus passes Aaron at Luke 22:48, Jacob at John 1:37, Saul at John 4:10 and Moses at 1 Thessalonians 1:1.
- Peter finally passes Paul at 1 Peter 1:1 (162 to 161 at the end).

## Facts used in the scripts (all from the text or the counts)
- Most for one name in one book, among the names counted: Saul in 1 Samuel and Moses in Exodus, 298 each. David has 291 in 1 Samuel. Jesus has 253 in John.
- David's first mention is Ruth 4:17. His last is Revelation 22:16, spoken by Jesus. The last verse of the Bible (Revelation 22:21) names Jesus.
- Psalms names David 88 times.
- In Isaiah, 22 of the 40 verses that name Jacob also name Israel (Psalms: 12 of 34), so "Jacob" there is often the people. It is still counted as written.
- WEB phrases: "David’s city" appears 46 times and "son of David" 25 times.

## Known limits
- Grouping by name merges different people (several Johns, Marys, Judases, Josephs, Sauls …). "Joseph" also includes a few tribal uses ("children of Joseph"). "Jacob" includes its uses for the people in the poetry and prophets.
- Pronouns and titles are not counted ("he", "the king", "the Lord", "the Son of Man"). So this measures how often a **name** is written, not how much a person features.
- Psalm headings are part of verse 1 in this file, so "A Psalm by David" counts.
- Chapter-level interpolation is used for timing the animation only. Every number shown at a book boundary or at the end is exact.
- Counts are for the WEB. Other translations differ (for example, the KJV has "Jesus" for Joshua in Acts 7:45 and Hebrews 4:8, and its own spellings).
- The candidate list has 89 names. To check that nothing was missed, every capitalised word in the 66 books was counted. Every word with 150 or more mentions that is not a candidate is one of these: a divine name or title (Yahweh, God, Lord, Christ, Spirit, Father, Son), a nation, tribe, people or place (Israel 2,584, Judah 842, Jerusalem, Egypt, Babylon, Philistines, Levites, Jews, Jordan, Ephraim 180, Moab, Benjamin 168, Zion), Pharaoh (a title), or an ordinary word. So no excluded person's name would reach the 12th place (161).
- Judgment calls that could be argued: Benjamin (168) and Ephraim (180) would enter the top 12 if counted as people. In the text they are mostly tribes, so they are left out with the other tribal names.
