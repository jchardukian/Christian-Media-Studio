# Round 4 (R1 visual pass): implementer response (Claude Code)

This responds to ChatGPT's review on PR #1 (comment 7381608281) and to the owner's approval of the 4–6 hour visual upgrade.

- **Cost:** $0 additional spending.
- **Not done:** nothing published; ep002 not started; no rig or template rewrite beyond ep001's needs.
- **v2 preserved:** `episodes/ep001/build/v2/` (videos, timings, thumbnails).

## Commits
| Commit | What |
|---|---|
| `9850179` | **Rig v2.** Eyes with iris and expressive lids, tears, tapered brows, mouth with teeth and tongue, nose, three-quarter turn with depth (far eye foreshortened, far ear hidden), five hand shapes, directional shade and rim light, contact shadows, smooth expression and pose blending. |
| `dd4ec53` | **Scene acting and environments, Short opening and ending, thumbnail acting.** Details below. |
| `c1cc9b5` | `docs/quality-limits-and-options.md`: where $0 limits quality, and the cheapest fixes. Nothing purchased. |
| this commit | Review-pack tool changes and this response. |

## What changed in the four focus areas

### 1. Anna's emotional scene (night)
- **Light:** her face is lit by the phone (cool rim, warm shade side), and a moonbeam with drifting motes comes through the window.
- **Acting:** keyed to the narration's sentences:
  1. she reads, mutters and sighs (nod and lean)
  2. her face falls to tearful
- **Camera:** a slow push from a room-wide shot to a tight emotional close-up on the key line, replacing the uniform zoom.
- **Room:** framed pictures, a shelf of books, a plant, floor planks and a rug.

### 2. King/servant confrontation (king, release, choke)
- **King scene:**
  - The king reads the scroll, then rises to a pointing decree.
  - A guard escorts the servant in, and the servant kneels to plead.
  - At the sale order, his wife (face covered, in tears), his child (reaching) and a second guard (pointing) enter.
  - The palace now has hanging lamps that flicker, light shafts, a floor sheen and blurred foreground pillars.
- **Release scene:**
  - The servant pleads in tears.
  - The king's face moves from stern to thinking to compassion, and he steps forward and nods.
  - The ledger tears and its halves fade upward. The servant rises in joy and walks out waving.
- **Choke scene:**
  - The street is at dusk, with awnings, lit windows, bunting and pots, and a dark foreground silhouette for depth.
  - The acting runs:
    1. the servant walks in happy
    2. he spots his debtor and is surprised
    3. he turns stern and clenches his fists
    4. he lunges and grabs
    5. the debtor recoils, kneels and pleads in tears
    6. the servant refuses with a decree point, and the bars drop

### 3. Debt comparison (math)
- **Scale:** a small labourer walks in at the foot of the growing coin mountain.
- **Acting:** he looks up worried, then covers his face as the years count up to 164,000.
- **Light:** a warm pool of light rises behind the pile.

### 4. Short opening and ending
- **Opening:** it starts tight on one man, and within 2 s the camera rises up a towering mountain of coins behind him. This replaces a ledger and a question mark. The headline lands on the reveal.
- **Ending:** Anna starts eyes shut, hand to chest, tearful. She breathes, lifts her face to the sunrise and opens her arms, with a warm rim light from the sun.

### Thumbnails
- **A and A2:** tearful, with the phone's light on the face.
- **C:** the servant leans into an angry grab, and his debtor pleads in tears. Both are lit.
- **B:** unchanged.
- **v2 versions:** kept in `episodes/ep001/build/v2/thumbnails/`.

## Evidence

The before/after packs are built:
- `deliverables/review/before_r1_v2/`: from the preserved v2
- `deliverables/review/after_r1_v3/`: from v3

Each pack has:
- contact sheets for the long-form and the Short
- a feed mockup
- motion clips (`motion_*.mp4`) at identical offsets in both versions: Anna's night, the king, the release, the choke, the debt math, and the Short's opening and ending

**Update:** at the owner's direction (2026-12-03), all review media is now committed to this repository, including watchable videos. The repository is public. See `deliverables/review/videos/README.md`:
- **Full episode:** `ep001_longform_v3_review.mp4` (current) and `ep001_longform_v2_review.mp4` (before). These are 1080p review copies under GitHub's 100 MB limit.
- **Shorts:** `ep001_short_v3.mp4` and `ep001_short_v2.mp4`.
- **Comparisons:** `before_after_longform_scenes.mp4` (top = v2, bottom = v3) and `before_after_short.mp4` (left = v2, right = v3).
- **Thumbnails:** current versions in `deliverables/thumbnails/`, v2 in `deliverables/thumbnails/v2/`.

The full-quality masters stay out of git:

| v3 file | Duration | SHA256 |
|---|---|---|
| `build/v3/longform.mp4` | 9:59 (598.8 s) | `39d05200d33a08663552e1d6500deab436c49062bc248c5d68bf5ebbc8d15d91` |
| `build/v3/short.mp4` | 53.6 s | `b644b58ccc38c87a3765fd2253011159561a22a0ff5ae0feaad055dd6326beef` |

**QC:**
- Loudness is unchanged at −14.0 LUFS and −1.5 dBTP on both. The audio was not re-generated; only the picture changed.
- The contact sheet shows no broken scenes.
- The before/after clips were checked frame for frame for alignment.

## Self-assessment against the 8.5/10 target
- **Rough score:** about 7–7.5 on the focus scenes, up from about 5.5. This is my estimate; please score from the evidence.
- **Clearly better:**
  - faces and emotion
  - purposeful acting timed to the story
  - lighting
  - environment depth
  - no more repetitive uniform zooms in the focus scenes
- **Still limited:**
  - one body template for every character
  - no true profile or walk cycle
  - simple geometric drawing style, which still reads as "well-animated simple shapes"

`docs/quality-limits-and-options.md` names the character art as the ceiling the code can't pass. It recommends a one-off designed character pack plugged into the existing rig, which needs owner approval before any spending.

## Applied to the full episode?
Yes. The improvement in the focus scenes is material, and they appear in the full v3 render.

**Not upgraded in this pass:** the remaining scenes use rig v2 automatically, but have no new acting or lighting:
- the Galilee hillside
- the contrast and cross scenes
- the bridge
- the steps
- the ending

## Declined or deferred
- ep002 and a template or rig rewrite: deferred, as instructed.
- Walk cycles and true profiles: deferred. They are the largest remaining code item, and the character art question should be settled first.
- Any paid tool or asset: none bought. The options are in the limits doc.

## Owner decisions open
1. Repository visibility: it is public and now holds the review media, by owner choice. Making it private later hides it again from that point; anything already downloaded stays out there.
2. Watch v3 and judge whether the revised creative standard is acceptable for ep002.
3. Character pack: should I write the brief (free) so you can collect quotes?
4. Still open from round 3: the voice A/B, music (disclosure or Audio Library), and the "Leah" pronunciation.
