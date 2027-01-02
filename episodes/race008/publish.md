# race008 Short: publish draft (NOT scheduled; owner review first)

**SCHEDULED 2026-12-15 (owner: "Yes"):** YouTube Wed Jan 13 2027, 12 PM CT, post 6b20b430cc963722844809cc (race008_short_yt_ae807bf9.mp4); TikTok Wed Jan 13 2027, 1 PM CT, post 6b20b432de170f7913c83060 (race008_short_v1_708022ff.mp4). Description adds the line "Who surprised you? / Which mountain did you guess? What should we race next?".

Files:
- `deliverables/review/videos/race008_short_v1.mp4`: TikTok master, Follow close.
- `deliverables/review/videos/race008_short_yt.mp4`: YouTube, Subscribe close.

Method, rules and every claim checked: `docs/research/race-mountains-method.md` (`python3 tools/race/count_mountains.py`).
The emblems are drawn in code by `tools/race/mountain_emblems.py`. Sheet: `deliverables/review/race008_emblems_sheet.png`.

## YouTube Short
**Title (54/60):** Mount Sinai Leads for 23 Books but Doesn't Win #shorts

**Description:**
Mount Sinai takes the lead in Exodus and holds it through the end of Jeremiah, 23 books, and it still doesn't win. We raced
every mountain the Bible names, verse by verse, Genesis to Revelation. Mount Hor, where Aaron died, climbs to second.
The Psalms and Isaiah keep naming Mount Zion until the two are tied in Lamentations, 17 each. Joel 2:32 ("in Mount Zion
and in Jerusalem there will be those who escape") puts Zion ahead for good. The Mount of Olives finishes third after the
Ascension, and Hebrews 12:22 has the last word: "you have come to Mount Zion".
Final count: Mount Zion 24 · Mount Sinai 21 · Mount of Olives 15 · Seir 14 · Hor 12.

How we counted: World English Bible (WEB), all 66 books. A name counts only where the verse calls it a mountain: "Mount Zion",
"the mountain of Zion", "the mountains of Gilead", plus 8 verses that name the mountain in apposition ("Horeb, the
mountain of God"; "the mountain called Olivet"). "Zion" on its own, meaning the city or the people, is not counted.
"Olivet" counts as the Mount of Olives. Horeb has its own bar (3). Counted together with Sinai, the two make 24, which
ties Zion, so Sinai still doesn't win. Every mention counts, including two in one verse. Numbers on screen are the real running count at
the verse shown, and movement between verses is animation. This is a count of names, not a ranking of which mountain matters most.

Narration: synthetic (AI) voice. The chart, animation and mountain emblems are drawn in code by us; no AI images were made
for this video. Music: original. Scripture: World English Bible (WEB), public domain.

#Bible #BibleFacts #MountZion #MountSinai #Shorts

**Tags:** bible, bible facts, mount zion, mount sinai, mount of olives, mountains in the bible, bar chart race, world english bible
**Category:** Education · Made for kids: no · Altered or synthetic content: yes (synthetic voice)

## TikTok caption
Mount Sinai leads for 23 books and still loses. Zion 24 · Sinai 21 · Mount of Olives 15. Counted only where the World
English Bible calls it a mountain ("Mount Zion", "the mountain of Zion"); Zion the city is not counted. #Bible #BibleFacts
#BibleTok #Christian #MountZion (Synthetic voice; chart and emblems drawn in code; Scripture: WEB, public domain.)

## Pinned comment (optional)
Hebrews 12:22: "you have come to Mount Zion." Which Bible place should we race next?

## AI label
Mark "altered or synthetic content: yes" on YouTube and turn on the AI-generated label on TikTok, because the narration
is a synthetic voice. The section backdrops are our earlier AI-made scene pictures, heavily blurred and dimmed behind the
chart, as in race007. The chart, numerals and emblems are drawn in code.

## Suggested slot
Wed Jan 13 (race slot). Not scheduled.

## Files and QC (2026-12-14)
| File | Close | Duration | LUFS | True peak | Chimes | sha256 |
|---|---|---|---|---|---|---|
| race008_short_v1.mp4 (TikTok) | "Follow so you don't miss the next one." | 56.267 s (1688 fr) | -14.2 | -1.5 dBTP | 3 (0.30, 26.77, 35.61 s) | `708022ff5b50ad829dd22773d725fc4c003a2f61abad4c36435114a58957bd9a` |
| race008_short_yt.mp4 (YouTube) | "Subscribe to see the next one." + end card "Subscribe to see the next race" | 56.0 s (1680 fr) | -14.2 | -1.5 dBTP | 3 (0.30, 26.77, 35.61 s) | `ae807bf988404d6e7e9d5f24fd6b5e8c2726ca28ffee0a2eff30402babbd005c` |

- Both files: 0 decode errors and no freeze over 2 s. Whisper ASR hears the close correctly. The only other ASR differences
  are number and contraction spelling, and "Hor", which it hears as "hall" (the British voice drops the r).
- Contact sheets:
  - `deliverables/review/race008_short_v1_first10s_contact.jpg`
  - `deliverables/review/race008_short_v1_endcard_contact.jpg`
  - `deliverables/review/race008_short_yt_first10s_contact.jpg`
  - `deliverables/review/race008_short_yt_endcard_contact.jpg`
- Post only the _yt file to YouTube and only the _v1 file to TikTok.
