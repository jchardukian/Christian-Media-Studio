# Poll end card and thumbnail kit (from The Bible, Lived ep001)

These files are copied as-is from a working pipeline. Paths and names inside them are specific to that channel. The notes below say what to change.

| File | What it does | Change for a new channel |
|---|---|---|
| `poll-pipeline.md` | The rules: 4 slots always full, default order, honesty rule, refill, pinned comment | Topics and the slot table |
| `poll.py` | Generates the painted thumbnail art (no text), with an optional character reference image | `STYLE`, `COMP` and each `T[...]` prompt; the import of `shots` (it supplies the style strings) |
| `fal.py` | fal.ai client with a hard spending cap and a ledger (`ledger.json`); `image()` and `video()` | `CAP`; auth (here a proxy injects the key, so set your own `Authorization: Key ...`) |
| `thumbs_v6.js` | Adds the headline text to each image in headless Chromium and writes 1280×720 JPGs | Headlines, colours, font path (Nunito Black), input and output folders |
| `endcard.js` | Builds the "You pick the next story" card as an HTML/CSS animation, captures it frame by frame, outputs `endcard_long.mp4` (16:9) or `endcard_short.mp4` (9:16) | Title text, the 4 thumbnail paths, background image (a blurred last frame), timing |
| `finish_v6.sh` | `fin()` appends the card to the video with a 0.6 s cross-dissolve and mixes the card's voice line over the music tail | Input and output paths |
| `example_thumbnail.jpg`, `example_endcard.jpg` | What the result looks like | |

**Requirements:**
- Node with Playwright (Chromium) and Python 3.
- ffmpeg, for the background blur and the joining.
- A fal.ai key, only to generate new art.

**Steps per episode:**
1. Generate 1 new thumbnail image for the refilled slot (`poll.py`, about $0.08).
2. Add its text (`thumbs_v6.js`).
3. Make the end card with the current 4 (`endcard.js long|short`).
4. Add the card to the video (`fin` in `finish_v6.sh`).
5. Pin the poll comment.
