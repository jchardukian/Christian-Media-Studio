"""Original underscore, composed programmatically and rendered with FluidSynth +
FluidR3_GM (MIT-licensed soundfont). Fully original => no Content ID / licence risk.

Cues follow the narration's scene map: each cue = (scene_id_start, mood).
usage: python3 tools/music.py episodes/ep001 [--timings narration_timings.json] [--out music.wav]
"""
import json, sys, subprocess, pathlib, argparse, random
import mido

ROOT = pathlib.Path(__file__).resolve().parents[1]
SF2 = "/usr/share/sounds/sf2/FluidR3_GM.sf2"
BPM = 66
# chord progressions (root-position triads + 7ths), MIDI note numbers around D
PROG = {
    "night":   [("Bm", [47, 54, 59, 62, 66]), ("G", [43, 50, 55, 59, 62]), ("D", [50, 54, 57, 62, 66]), ("A", [45, 52, 57, 61, 64])],
    "story":   [("D", [50, 54, 57, 62, 66]), ("Bm", [47, 54, 59, 62, 66]), ("G", [43, 50, 55, 59, 62]), ("A", [45, 52, 57, 61, 64])],
    "tense":   [("Em", [40, 47, 52, 55, 59]), ("C", [36, 43, 48, 52, 55]), ("Em", [40, 47, 52, 55, 59]), ("B7", [35, 47, 51, 54, 57])],
    "reflect": [("G", [43, 50, 55, 59, 62]), ("D/F#", [42, 50, 54, 57, 62]), ("Em", [40, 47, 52, 55, 59]), ("A", [45, 52, 57, 61, 64])],
    "warm":    [("D", [50, 54, 57, 62, 66]), ("A/C#", [49, 52, 57, 61, 64]), ("Bm", [47, 54, 59, 62, 66]), ("G", [43, 50, 55, 59, 62])],
}
CUES = [  # scene where cue begins -> mood
    ("night", "night"), ("king", "story"), ("release", "warm"), ("choke", "tense"),
    ("contrast", "reflect"), ("handover", "story"), ("cross", "reflect"), ("steps", "warm"), ("resolution", "warm"),
    # ep003 (unanswered prayer)
    ("psalm", "reflect"), ("garden", "tense"), ("meaning", "reflect"), ("widow", "story"), ("spirit", "reflect"),
    # ep005 (doubt); scene names not used by other episodes
    ("phone", "night"), ("thomas", "story"), ("upperroom", "warm"), ("healed", "warm"),
    # race001 (bar chart race; scene names unique to it)
    ("rhook", "story"), ("rgen", "story"), ("rlaw", "story"), ("rkings", "warm"), ("rquiet", "reflect"), ("rgospel", "warm"),
    ("rletters", "story"), ("rend", "reflect"),
    # ep006 (Enoch & Elijah, "never died"); scene names unique to it
    ("nhook", "night"), ("ngen5", "reflect"), ("nenoch", "warm"), ("nelijah", "story"), ("nwhirl", "tense"), ("nsearch", "reflect"),
    ("nthird", "story"), ("nmelchi", "reflect"), ("nmoses", "story"), ("nscore", "warm"), ("npuzzle", "reflect"), ("nend", "warm"),
    # pillars p012 (why hasn't God destroyed Satan yet?, 2027-01-02; scene names unique to it)
    ("whook", "tense"), ("wtime", "night"), ("wfield", "story"), ("wcross", "reflect"), ("wmercy", "warm"), ("wend", "warm"),
    # Short
    # verse v023 (2026-12-18): warm turn on "People came to him from everywhere" (scene name unique to v023)
    ("pcame", "warm"),
    ("hook", "night"), ("smath", "story"), ("sfree", "warm"), ("sgrab", "tense"), ("scontrast", "reflect"), ("send", "warm"),
]


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("episode")
    ap.add_argument("--timings", default="narration_timings.json"); ap.add_argument("--out", default="music.wav")
    a = ap.parse_args()
    build = ROOT / a.episode / "build"
    T = json.loads((build / a.timings).read_text())
    starts = {}
    for b in T["beats"]:
        starts.setdefault(b["scene"], b["start"])
    total = T["duration"] + 4
    cues = sorted((starts[s] - 1.0 if i else 0.0, m) for i, (s, m) in enumerate(CUES) if s in starts)
    beat = 60 / BPM
    mid = mido.MidiFile(ticks_per_beat=480)
    tracks = {n: mido.MidiTrack() for n in ("piano", "pad", "bass")}
    for t in tracks.values(): mid.tracks.append(t)
    tracks["piano"].append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(BPM)))
    progs = {"piano": (0, 0), "pad": (1, 49), "bass": (2, 48)}  # acoustic grand, slow strings, strings
    for n, (ch, pr) in progs.items():
        tracks[n].append(mido.Message("program_change", channel=ch, program=pr, time=0))
        tracks[n].append(mido.Message("control_change", channel=ch, control=91, value=90 if n != "bass" else 60, time=0))  # reverb
        tracks[n].append(mido.Message("control_change", channel=ch, control=7, value={"piano": 92, "pad": 62, "bass": 58}[n], time=0))
    events = {n: [] for n in tracks}  # (abs_seconds, msg)
    rnd = random.Random(7)
    t = 0.0; bar = 0
    def mood_at(x):
        m = cues[0][1]
        for s, mm in cues:
            if x >= s: m = mm
        return m
    while t < total:
        mood = mood_at(t)
        name, notes = PROG[mood][bar % 4]
        bar_len = 4 * beat
        vel = {"night": 46, "story": 50, "tense": 44, "reflect": 48, "warm": 56}[mood]
        # pad: sustained chord (upper 3 notes) for full bar
        for nt in notes[1:4]:
            events["pad"].append((t, mido.Message("note_on", channel=1, note=nt, velocity=vel - 10)))
            events["pad"].append((t + bar_len * 0.98, mido.Message("note_off", channel=1, note=nt, velocity=0)))
        # bass: root
        events["bass"].append((t, mido.Message("note_on", channel=2, note=notes[0] - 12 if notes[0] > 40 else notes[0], velocity=vel - 8)))
        events["bass"].append((t + bar_len * 0.97, mido.Message("note_off", channel=2, note=notes[0] - 12 if notes[0] > 40 else notes[0], velocity=0)))
        # piano: gentle broken chord, sparser in "tense"/"night"
        pattern = [0, 2, 3, 4, 3, 2, 1, 2] if mood in ("warm", "story") else [0, 3, 4, 3]
        step = bar_len / len(pattern)
        for i, idx in enumerate(pattern):
            if mood == "tense" and i % 2: continue
            nt = notes[idx] + 12
            if rnd.random() < 0.12: continue
            tt = t + i * step + rnd.uniform(0, 0.03)
            v = vel + rnd.randint(-6, 6) - (8 if i else 0)
            events["piano"].append((tt, mido.Message("note_on", channel=0, note=nt, velocity=max(20, v))))
            events["piano"].append((tt + step * 1.9, mido.Message("note_off", channel=0, note=nt, velocity=0)))
        # occasional melody note on top in warm sections
        if mood == "warm" and bar % 2 == 0:
            nt = notes[4] + 12 + rnd.choice([0, 2, -1 if False else 0])
            events["piano"].append((t + beat * 2, mido.Message("note_on", channel=0, note=nt, velocity=vel - 4)))
            events["piano"].append((t + beat * 3.8, mido.Message("note_off", channel=0, note=nt, velocity=0)))
        t += bar_len; bar += 1
    for n, ev in events.items():
        ev.sort(key=lambda x: (x[0], x[1].type == "note_on"))
        last = 0
        for s, msg in ev:
            ticks = int(round((s - last) / beat * 480)); last = last + ticks * beat / 480
            tracks[n].append(msg.copy(time=max(0, ticks)))
    midp = build / "music.mid"; mid.save(midp)
    raw = build / "music_raw.wav"
    subprocess.run(["fluidsynth", "-ni", "-g", "0.7", "-r", "48000", "-F", str(raw), SF2, str(midp)], check=True, capture_output=True)
    # trim, fade in/out, gentle EQ to keep the voice band clear
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(raw), "-af",
                    f"atrim=0:{total},afade=t=in:d=3,afade=t=out:st={total-6}:d=6,highpass=f=60,equalizer=f=2500:t=q:w=1.2:g=-4,loudnorm=I=-24:TP=-3",
                    "-ar", "48000", str(build / a.out)], check=True)
    print("music:", build / a.out, f"{total:.1f}s", [m for _, m in cues])


if __name__ == "__main__":
    main()
