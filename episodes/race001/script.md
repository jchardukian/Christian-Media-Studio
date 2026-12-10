# race001: "Who's Named Most in the Bible?" (bar chart race)

Status: v1 test, built 2026-12-10, $0 (code-drawn race, local Kokoro narration `bm_george` at speed 1.0 like the long-forms; Shorts at 1.06 `--tight`). Not published.

Every claim is checked against the WEB text or the computed counts (`data/bible/race_names_*.csv`, `race_names_extra.json`); method and limits: `docs/research/race-names-method.md`. Scripture quotations verified verbatim by `tools/scripture.py`. The **Sync** column gives the race position pinned to a spoken word (`pass:A>B` = the moment A's count passes B's).

## Long-form (16:9, 5:15.1)

**b01** (0:01.2, scene `rhook`): Here's a fact that surprises a lot of people. In the Bible, the name David appears more often than the name Jesus.
- Sync: “surprises” → GEN 3:6
- Source: Final counts: David 1,139, Jesus 979 (data/bible/race_names_by_book.csv, last row).

**b02** (0:09.9, scene `rhook`): We counted people's names in all 66 books, from Genesis to Revelation, in the World English Bible. Let's watch the race, book by book.
- Sync: “counted” → GEN 3:17; “race,” → GEN 4:1
- Source: 66-book canon, WEB; 89 candidate names plus a scan of every capitalised word (no uncounted person's name reaches the top 12); method note.

**b03** (0:21.2, scene `rgen`): Genesis opens with Adam. Then Cain takes the lead, and Noah passes him during the flood.
- Sync: “Adam.” → GEN 4:2; “Cain” → GEN 4:8; “passes” → pass:Noah>Cain
- Source: Lead changes: Adam (Gen 3), Cain (Gen 4), Noah passes Cain in Gen 7 (chapter data).

**b04** (0:28.4, scene `rgen`): Next comes Abram. In chapter 17, God gives him a new name. “Your name will no more be called Abram, but your name will be Abraham”. We count names as they are written, so Abram and Abraham are two separate bars. Abraham takes first place in chapter 22.
- Sync: “Abram.” → pass:Abram>Noah; “17,” → GEN 17:1; “Abraham.” → GEN 17:5; “first” → pass:Abraham>Abram
- Card: GEN 17:5
- Source: Gen 17:5 quoted verbatim (tools/scripture.py). Abram passes Noah at Gen 15:7; Abraham passes Abram at Gen 22:11 (verse scan).

**b05** (0:48.8, scene `rgen`): Then comes Jacob. He passes his grandfather Abraham in chapter 34, and Genesis ends with Jacob in first place, with 190 mentions, and his son Joseph close behind.
- Sync: “Then” → GEN 25:19; “passes” → pass:Jacob>Abraham; “ends” → GEN 50:1; “behind.” → end:GEN
- Source: Jacob passes Abraham at Gen 34:13; end of Genesis: Jacob 190, Joseph 158 (by-book CSV). Abraham is Jacob's grandfather (Gen 25:26 Jacob son of Isaac; Isaac son of Abraham, Gen 21:3).

**b06** (1:03.3, scene `rgen`): Jacob is also given a new name, Israel, in chapter 32. But in the Bible, Israel is mostly the name of a nation, so Israel and Judah are left out of this count. So are God and the LORD.
- Sync: “Jacob” → EXO 1:1; “LORD.” → EXO 12:1
- Source: Gen 32:28 (Jacob renamed Israel). Exclusions: method note.

**b07** (1:18.1, scene `rlaw`): Exodus belongs to Moses. He passes Jacob in chapter 24, and from there, Moses leads for a long, long time. Exodus alone names him 298 times.
- Sync: “passes” → pass:Moses>Jacob; “298” → end:EXO
- Source: Moses passes Jacob at Exo 24:6; Exodus: Moses 298 (extra.json per_book).

**b08** (1:32.1, scene `rlaw`): His brother Aaron climbs into second place in Numbers. And Joshua climbs the chart in the book that bears his name.
- Sync: “Aaron” → NUM 1:1; “second” → pass:Aaron>Jacob; “Joshua” → JOS 1:1; “name.” → end:JOS
- Source: Aaron passes Jacob into 2nd at Num 3:3; Joshua 196 by end of Joshua.

**b09** (1:40.8, scene `rlaw`): Then, in the last verses of Ruth, a new name appears for the first time. “He is the father of Jesse, the father of David.”
- Sync: “Then,” → RUT 1:1; “David.” → RUT 4:17
- Card: RUT 4:17
- Source: Ruth 4:17 quoted verbatim; David's first mention (verse scan).

**b10** (1:50.3, scene `rkings`): First Samuel is a two-man race. Saul is named 298 times in this one book. That matches Moses in Exodus, the most for any name we counted in a single book. And David is right behind him, at 291.
- Sync: “First” → 1SA 1:1; “race.” → 1SA 9:1; “291.” → end:1SA
- Source: 1 Samuel: Saul 298, David 291; Moses in Exodus 298; no other counted name has more in one book.

**b11** (2:08.3, scene `rkings`): In Second Samuel, David moves past Saul and Aaron, into second place. Absalom and Joab join the chart, and Solomon arrives in Kings.
- Sync: “In” → 2SA 1:1; “second” → 2SA 5:1; “Solomon” → 1KI 1:1; “Kings.” → 1KI 4:1
- Source: 2 Samuel: David passes Saul and Aaron at 2 Sam 2:4 (rank 2 at end of 2 Sam: David 580); Absalom 102 and Joab 102 enter the top 12; Solomon enters in 1 Kings (161).

**b12** (2:18.8, scene `rkings`): But Moses is still first. It takes until First Chronicles, chapter 14, verse 8, for David to finally pass him.
- Sync: “But” → 2KI 1:1; “takes” → 1CH 9:1; “pass” → pass:David>Moses
- Source: David passes Moses at 1 Chr 14:8 (734 vs 733).

**b13** (2:28.7, scene `rquiet`): After that, the lead never changes again. The Psalms add 88 more mentions of David. And Jacob climbs again in the Psalms and Isaiah, where his name is often paired with Israel, as a name for the whole people. We still count it as written.
- Sync: “After” → 1CH 20:1; “Psalms” → PSA 1:1; “Isaiah,” → ISA 40:1; “written.” → JER 1:1
- Source: No lead change after 1 Chr 14:8 (chapter data). Psalms: David 88. Isaiah: 22 of 40 Jacob verses also name Israel; Psalms 12 of 34.

**b14** (2:46.8, scene `rquiet`): By the end of Malachi, David has 1,080 mentions. And the name Jesus? Zero, so far.
- Sync: “Malachi,” → end:MAL
- Source: End of Malachi: David 1,080; Jesus 0.

**b15** (2:56.0, scene `rgospel`): Then the New Testament opens. “The book of the genealogy of Jesus Christ, the son of David, the son of Abraham.” Jesus, David and Abraham, all in the very first verse.
- Sync: “book” → MAT 1:1; “verse.” → MAT 1:17
- Card: MAT 1:1
- Source: Matt 1:1 quoted verbatim.

**b16** (3:09.3, scene `rgospel`): And Jesus surges. He passes Aaron in Luke, then Jacob and Saul early in John. The Gospel of John names Jesus 253 times, more than any other book.
- Sync: “surges.” → MAT 3:1; “Aaron” → pass:Jesus>Aaron; “Jacob” → pass:Jesus>Jacob; “Saul” → pass:Jesus>Saul; “book.” → end:JOH
- Source: Jesus passes Aaron at Luke 22:48, Jacob at John 1:37, Saul at John 4:10. John: Jesus 253, the highest per-book count for Jesus.

**b17** (3:23.0, scene `rletters`): In Acts, another Saul appears. “But Saul, who is also called Paul”, is counted on the same Saul bar, because we count the name. From then on, he's called Paul, and Paul and Peter race each other.
- Sync: “Acts,” → ACT 7:1; “Paul,” → ACT 13:9; “race” → ACT 28:1
- Card: ACT 13:9
- Source: Acts 13:9 quoted verbatim. Saul in Acts: 26 of 424. Paul 131 mentions in Acts.

**b18** (3:36.7, scene `rletters`): In the letters, Jesus keeps climbing. And in the very first verse of First Thessalonians, he passes Moses.
- Sync: “letters,” → ROM 1:1; “passes” → pass:Jesus>Moses
- Source: Jesus passes Moses at 1 Thess 1:1 (844 vs 843).

**b19** (3:44.8, scene `rletters`): Peter edges past Paul in the first verse of First Peter, a letter that opens with his own name. He finishes one ahead, 162 to 161.
- Sync: “Peter” → HEB 13:1; “past” → pass:Peter>Paul; “finishes” → 1JO 1:1
- Source: Peter passes Paul at 1 Pet 1:1; final 162 vs 161. 1 Pet 1:1 opens 'Peter, an apostle of Jesus Christ'.

**b20** (3:57.5, scene `rletters`): In Revelation, David's name appears for the last time, in the words of Jesus himself. “I am the root and the offspring of David, the Bright and Morning Star.” And the Bible's final verse names Jesus.
- Sync: “Revelation,” → REV 1:1; “am” → REV 22:16; “Jesus.” → end
- Card: REV 22:16
- Source: Rev 22:16 quoted verbatim; David's last mention (verse scan). Rev 22:21 names Jesus.

**b21** (4:12.3, scene `rend`): So here's the final count. David, 1,139. Jesus, 979. Moses, 857. Then Saul, Jacob, Aaron and Solomon. Abraham and Joseph, tied at 251. Then Joshua, Peter and Paul.
- Highlights: David, Jesus, Moses, Saul, Jacob, Aaron, Solomon, Abraham, Joseph, Joshua, Peter, Paul
- Source: Final top 12 (by-book CSV, last row). Abraham and Joseph tie at 251.

**b22** (4:34.4, scene `rend`): But remember, this counts names as they are written. Jesus is also called Christ, Lord, Son of Man, and the Lamb. The word Christ appears 561 times. Count Jesus and Christ together, with Jesus Christ counted once, and he has 1,290, well ahead of David.
- Highlights: Jesus
- On screen: the Jesus bar grows a striped gold extension to 1,290, labelled “Jesus (incl. ‘Christ’)” and “+ ‘Christ’”
- Source: Christ 561; Jesus-or-Christ with 'Jesus Christ'/'Christ Jesus' counted once = 1,290 (extra.json). Titles: Christ, Lord, Son of Man, Lamb are all used for Jesus in the NT (e.g. Rev 5:6 'a Lamb'; Mat 8:20 'the Son of Man').

**b23** (4:56.1, scene `rend`): And some of David's mentions are phrases like David's city, which appears 46 times, and son of David, which appears 25 times.
- Highlights: David
- Source: WEB phrase counts: 'David’s city' 46, 'son of David' 25 (grep over the 66 books).

**b24** (5:06.2, scene `rend`): Which name surprised you most? Tell us in the comments, and subscribe for more from The Bible, Lived.
- Source: Call to action.

## Short (9:16, 0:54.7)

**s1** (0:00.2): Who's named most in the Bible? We counted people's names, from Genesis to Revelation.
- Sync: “Revelation.” → GEN 3:20

**s2** (0:06.7): Adam, Cain and Noah lead early. Then Abraham. Then Jacob takes over.
- Sync: “Adam,” → GEN 3:24; “Cain” → GEN 4:20; “Noah” → GEN 7:10; “Abraham.” → GEN 22:15; “Jacob” → pass:Jacob>Abraham

**s3** (0:13.0): In Exodus, Moses passes Jacob, and he holds first place for a long time.
- Sync: “Exodus,” → EXO 10:1; “passes” → pass:Moses>Jacob; “time.” → RUT 1:1

**s4** (0:18.5): Then Saul and David flood the books of Samuel.
- Sync: “Saul” → 1SA 9:1; “Samuel.” → 2SA 12:1

**s5** (0:21.6): In First Chronicles, David finally passes Moses.
- Sync: “passes” → pass:David>Moses

**s6** (0:25.4): Now the Gospels. Jesus surges from zero, past Jacob, past Saul.
- Sync: “Now” → MAL 4:1; “Jesus” → MAT 1:1; “Jacob,” → pass:Jesus>Jacob; “Saul.” → pass:Jesus>Saul

**s7** (0:30.8): In First Thessalonians, he passes Moses.
- Sync: “passes” → pass:Jesus>Moses

**s8** (0:34.3): But on the last page, David is still first. 1,139 mentions. Jesus, 979.
- Sync: “page,” → end

**s9** (0:43.3): That's counting names as written. Jesus is also called Christ, Lord, and Son of Man. Count Christ as well, and Jesus leads.

**s10** (0:52.7): Follow for more.

Short sources: as the long-form beats (lead changes; David passes Moses at 1 Chr 14:8; Jesus passes Jacob (John 1:37), Saul (John 4:10), Moses (1 Thess 1:1); final 1,139 vs 979; 'Christ' extension 1,290).
Short word count: 111. Hook on screen from frame 0: “Who’s named most in the Bible?”.
