# Asset library (The Bible, Lived)

**Purpose:** cut regeneration costs a little on every episode, and keep characters and places consistent across the series, without visible repetition.

**Owner, 2026-12-04:** "if it can cut costs even a little each week and improve quality then it's a win win and then possibly after 2-3 months we'll have enough to really cut costs".

## What's in it
- **`assets.json`:** every paid image and clip, tagged with:
  - class, era, topic tags and characters
  - file paths (the files live under `episodes/<ep>/ai/`)
  - which episodes used it
- **Seeded from ep001 v6:** 79 assets, 35 of them with motion clips.

| Class | What it is | Reuse |
|---|---|---|
| `character` | reference sheets (Anna, Leah, the parable king and servant, Peter and Jesus) | Always. They keep faces and costumes the same; they're never shown on screen. |
| `place` | establishing plates | After the cooldown. Use a different crop, move or grade. |
| `ambient` | motifs and B-roll with no main character acting: three crosses, a torn scroll falling, coins, manuscripts, a lake at dawn | After the cooldown. Mirror, re-crop or re-grade it. |
| `figure` | a recurring figure in a general pose: Jesus teaching or praying, Paul writing, Peter, Anna praying or journaling | After the cooldown, and sparingly. |
| `story` | a moment tied to one episode's story | **Never on screen again.** It can only be used as a reference for a pose or look in a new image. |

## Rules (enforced by `lib.py check`)
- **Cooldown:** an asset can't reappear on screen until 4 episodes after its last use. At 6–7 episodes a month, that's about 3 weeks.
- **Limit:** at most 6 reused shots per episode. Every reuse is varied: mirrored, a different crop or camera move, or a different grade or time of day.
- **Jesus:** shown from behind or at a distance only, as in every new shot.
- **Records:** each episode records what it reused (`lib.py use`). Its own new assets are added, so the library grows with every episode.

## Usage
```
python3 library/lib.py find prayer --era modern --for ep006   # reusable matches, cooldown checked
python3 library/lib.py check ep006 x8 cr2 p6                 # validate a planned reuse list
python3 library/lib.py use ep006 x8 cr2 p6                   # record it once the episode is built
```

## Where the savings come from
1. **Clips are the bigger cost** ($0.21 per 5 s). One reused ambient or figure clip saves $0.21, plus any retakes.
2. **Place plates and character sheets** make new images land right first time, so there are fewer retakes. Ep001 needed 4 retakes.
3. **Expected:** about $1.50–2.50 saved per episode at first, growing as the library fills. After 2–3 months (about 15–20 episodes), common needs should mostly come from the library:
   - prayer, Scripture study, Jesus teaching
   - the cross, Galilee, night and dawn
   - Paul writing, and money or debt motifs

   At that point new money goes mainly to each episode's story moments.

**Open creative question for the owner:** should Anna be a recurring modern character across episodes? It would build viewer familiarity, and her general shots (praying, journaling, walking, sunrise) could then be reused far more. The default is a new modern character in each episode.
