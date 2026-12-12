# race004 "Which Continent Has the Most Christians?": data and method

This is a real-world statistics race (idea-bank kind C), not a Bible word count. It shows the number of Christians on each continent from 1900 to 2025, plus the 2050 projection.

**Code**
- Data: `tools/race/build_continents.py` reads the transcription and writes `data/world/race_continents.csv`.
- Check: `tools/race/check_continents.py`. It re-reads the transcription on its own and prints PASS or FAIL. With `--pdf` it also matches every transcribed row against the text of the source PDF.

## Source
- **Table.** "Status of Global Christianity, 2025, in the Context of 1900–2050", Center for the Study of Global Christianity (CSGC), Gordon-Conwell Theological Seminary.
  - It cites Gina A. Zurlo and Todd M. Johnson, eds., *World Christian Database* (Leiden/Boston: Brill, accessed January 2025).
  - It is the table published with Zurlo, Johnson and Crossing, "World Christianity 2025: Regional Perspectives", *International Bulletin of Mission Research* 49 (1), January 2025, pp. 62–74, doi:10.1177/23969393241283291.
- **Rows used.** 34 (Europe, including Russia), 35 (Northern America), 37 (Africa), 38 (Asia), 39 (Latin America) and 40 (Oceania), for the source's columns 1900, 1970, 2000, 2020, 2025 and 2050.
  - The rows are transcribed verbatim in `data/world/csgc_status_2025_continents.txt`, with row 10 (all Christians) and rows 33 and 36 (Global North and Global South) for the arithmetic check.
  - The copy read was the one-page PDF at https://silkwavemission.com//e-letter/year_2025/e-news/02/Status-of-Global-Christianity-2025.pdf. It was read on 2026-12-11 with `pdftotext -layout`.
  - The publisher's page for the series is https://www.gordonconwell.edu/center-for-global-christianity/research/quick-facts/.
- **Dated overtakes.** The narration says "Latin America passed Europe in 2014. Then, in 2018, Africa passed Latin America." This is taken from the abstract of the same IBMR article: "Africa became the continent with the most Christians in 2018, passing Latin America (which passed Europe in 2014)."
  - The copy read: https://silkwavemission.com//e-letter/year_2025/e-news/02/zurlo-et-al-2024-world-christianity-2025-regional-perspectives.pdf.
  - These two years are the authors' statements. They are not columns of the table, so the chart never shows a 2014 or 2018 row.

## What the numbers are
- **Every figure is an estimate** of the World Christian Database.
  - The 2025 column is labelled "(estimate)" on screen. The 2050 column is a projection. On screen it is labelled "2050 (projection)", its section reads "Projection, not data", its bars are faded and hatched with a dashed outline, and the spotlight unit reads "MILLION · PROJECTED". The narration says "is projected to".
  - The spotlight subtitle says "Christians, est." The footnote says "Estimates in millions".
- **Regions are the continents as the United Nations defines them.** The IBMR article says it uses "continents as defined by the United Nations". The table names how many UN regions each continent covers.
  - Europe includes Russia (the source's own label, 4 regions). The bar and spotlight name it "Europe (incl. Russia)".
  - Latin America is 3 regions: Central America, the Caribbean and South America. The spotlight subtitle says "incl. Central America & Caribbean".
  - Northern America is 1 region: the UN's "Northern America" (the United States, Canada, Greenland, Bermuda, and Saint Pierre and Miquelon).
  - Africa (5 regions), Asia (5) and Oceania (4) are as usual.
- **"Christians"** is row 10 of the table: affiliated Christians (row 23) plus unaffiliated Christians (row 28), all traditions. For 1900, 522,440,000 + 35,906,000 = 558,346,000.
- **Rounding.**
  - The source gives whole numbers to the thousand. The chart shows millions: one decimal place below 100 million (e.g. Africa 1900 = 9.6), whole millions from 100 up (e.g. 754).
  - The narration rounds further: "about 560 million" for 562.1, "about 754 million" for 754.2, "552 million" for 551.9, and "almost 1.3 billion" for 1,288.6 million.

## What the video shows
- **Only the source's years are data.** The chart has exactly six data rows: 1900, 1970, 2000, 2020, 2025 (estimate) and 2050 (projection).
  - The year label always names the nearest of those six (renderer option `row_label: "nearest"`). It never shows a year the source does not give.
  - While the chart moves from one source year to the next, the bars and numbers in between are animation; they are not data. The footnote says "Only the source's years are data". When the chart rests on a source year, every number on screen is that year's figure.
- **The 2000 → 2020 snapshot (v2).**
  - Between 2000 and 2020 the source has no row. A blend between the two would show Africa passing Europe before Latin America does, the reverse of the source's dates: Latin America passed Europe in 2014, and Africa passed Latin America in 2018.
  - So the chart does not animate across this gap. It holds the exact 2000 figures, dims (to 12%), and cuts straight to the exact 2020 figures and ranks while dim, at the word "changes" (renderer option `snaps`). Then it comes back up.
  - No value or rank between 2000 and 2020 is ever drawn. A check over every frame from 19.6 s to 24.6 s confirms that the values equal the 2000 or 2020 row and that the drawn order equals the value order.
  - While the chart is dim, an event card gives the source's dates with no counts: "2014: Latin America passes Europe. 2018: Africa passes Latin America. Dates from the source · CSGC / IBMR 2025".
  - v1 instead blended 2000 → 2020 in 1.7 s, which drew made-up in-between ranks. v1 is superseded.
- **Opening.** The chart is on screen from frame 0 at 1900, with Europe leading. It moves to 1970 while the opening question is spoken, so ranks swap in the first two seconds: Latin America passes Northern America, and Africa passes Asia.
- **Footnote.** "Estimates in millions · World Christian Database (CSGC, 2025)" / "Regions as the source defines them · only its years are data".
- **Spotlight.** It shows the leader, or the continent being talked about while its bar is highlighted. The "NEW LEADER" ribbon appears only when first place really changes (Africa, at 2020).

**Rankings by source year (millions):**

| Year | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| 1900 | Europe 380.6 | Northern America 79.3 | Latin America 62.0 | Asia 22.0 | Africa 9.6 | Oceania 4.8 |
| 1970 | Europe 490.5 | Latin America 270.0 | Northern America 202.4 | Africa 137.9 | Asia 97.4 | Oceania 18.0 |
| 2000 | Europe 562.1 | Latin America 482.9 | Africa 383.5 | Asia 281.1 | Northern America 254.1 | Oceania 24.4 |
| 2020 | Africa 663.7 | Latin America 600.6 | Europe 567.0 | Asia 385.1 | Northern America 273.6 | Oceania 29.6 |
| 2025 (est.) | Africa 754.2 | Latin America 620.1 | Europe 551.9 | Asia 416.8 | Northern America 271.8 | Oceania 30.5 |
| 2050 (proj.) | Africa 1,288.6 | Latin America 678.9 | Asia 581.9 | Europe 473.6 | Northern America 255.9 | Oceania 33.3 |

**Checks** (`check_continents.py`, PASS):
- **The transcription adds up.** For every year:
  - the six continents sum to row 10, all Christians;
  - Europe plus Northern America gives Global North;
  - the other four give Global South;
  - the source's 2020–2025 growth column agrees with the two figures, for all nine rows.
- **The CSV equals the source**, divided by a million and rounded to 0.1.
- **Every fact the narration states holds in the source:**
  - in 1970, Latin America is second and Africa is above Asia;
  - in 2000, Europe leads with 562.1;
  - in 2020, Africa leads;
  - in 2025, Africa has 754.2 and Europe 551.9, down from 567.0 in 2020;
  - in 2050, Africa has 1,288.6 and Asia passes Europe;
  - in 1900, Africa had 9.6 million;
  - the 2014/2018 quote is present.
- **With `--pdf`,** all nine transcribed rows appear verbatim in the PDF text.

## Images and sound
- **Continent globes.** These are drawn in code by `tools/race/continent_emblems.py`: an orthographic globe centred on each continent, with the continent in gold. The map data is Natural Earth 1:110m Admin 0 countries, which is public domain (https://www.naturalearthdata.com/about/terms-of-use/). The file used was https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_110m_admin_0_countries.geojson.
  - There are no flags, no faces and no AI images, at $0.
  - The globes follow the region definitions above: Europe includes Russia, and Latin America includes Central America and the Caribbean.
- **Section backdrops** are existing blurred images from `episodes/verse/ai/img/`, re-used at $0.
- **Narration:** Kokoro `bm_george` (synthetic), from `tools/narrate.py`.
- **Music:** original, made by `tools/music.py`.
- **Mix:** −14 LUFS, true peak ≤ −1 dBTP.
