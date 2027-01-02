#!/usr/bin/env python3
"""Original ambient bed for the Psalms-for-sleep videos ($0): FluidSynth + FluidR3_GM, as tools/music.py, but slower.

Warm pad and slow strings hold each chord for 14 s (D major, the key of the channel's underscore), with smooth voice
leading; a soft piano plays one low-register note per chord (sometimes a second, a step away), always the chord tone
nearest the last note, so there are no melodic jumps. No percussion, no bells or chimes, no high register.
usage: music_sleep.py EPDIR   -> EPDIR/build/music.wav (48 kHz stereo, about -31 LUFS)
opt-in (teaser Short, 2026-12-13): FADE_IN / FADE_OUT env (seconds; defaults 4 and 20 as for the long video)"""
import json, os, pathlib, random, subprocess, sys
import mido

ROOT = pathlib.Path(__file__).resolve().parents[2]
SF2 = "/usr/share/sounds/sf2/FluidR3_GM.sf2"
CH = 14.0   # seconds per chord
PROG_A = [("D", 38, [54, 57, 62, 64]), ("Bm", 35, [54, 59, 62, 66]), ("G", 43, [55, 59, 62, 66]), ("D/F#", 42, [54, 57, 62, 64]),
          ("Em", 40, [55, 59, 62, 67]), ("G", 43, [55, 59, 62, 67]), ("Asus", 45, [52, 57, 62, 64]), ("A", 45, [52, 57, 61, 64])]
PROG_B = [("G", 43, [55, 59, 62, 66]), ("D/F#", 42, [54, 57, 62, 66]), ("Em", 40, [55, 59, 62, 64]), ("Bm", 35, [54, 59, 62, 66]),
          ("G", 43, [55, 59, 62, 67]), ("D", 38, [54, 57, 62, 64]), ("Em7", 40, [55, 59, 62, 64]), ("Asus", 45, [52, 57, 62, 64])]


def main():
    ep = ROOT / sys.argv[1]; B = ep / "build"
    total = json.loads((B / "narration_timings.json").read_text())["duration"] + 2
    FI, FO = float(os.environ.get("FADE_IN", 4)), float(os.environ.get("FADE_OUT", 20))
    BPM = 60; tpb = 480; sec = lambda x: int(round(x * tpb))            # 1 beat = 1 s
    mid = mido.MidiFile(ticks_per_beat=tpb); ev = {"pad": [], "str": [], "bass": [], "pno": []}
    rnd = random.Random(23); t = 0.0; k = 0; last = 62
    while t < total:
        prog = PROG_A if (k // 8) % 2 == 0 else PROG_B
        name, bass, notes = prog[k % 8]
        v = 52 + rnd.randint(-3, 3)
        for n in notes:                                      # pad (overlaps the next chord by 1.5 s for a seamless swell)
            ev["pad"] += [(t, "on", n, v), (t + CH + 1.5, "off", n, 0)]
        for n in notes[:2]:
            ev["str"] += [(t + 0.3, "on", n - 12, v - 10), (t + CH + 1.2, "off", n - 12, 0)]
        ev["bass"] += [(t, "on", bass, 40), (t + CH + 1.0, "off", bass, 0)]
        pool = sorted(set(notes + [n - 12 for n in notes]))
        pool = [n for n in pool if 50 <= n <= 66]
        n1 = min(pool, key=lambda n: (abs(n - last), rnd.random())); last = n1
        ev["pno"] += [(t + 0.6, "on", n1, 30 + rnd.randint(-3, 3)), (t + 6.5, "off", n1, 0)]
        if rnd.random() < 0.5:
            near = [n for n in pool if 0 < abs(n - n1) <= 4]
            if near:
                n2 = rnd.choice(near); last = n2
                ev["pno"] += [(t + 7.4, "on", n2, 26 + rnd.randint(-3, 3)), (t + 13.0, "off", n2, 0)]
        t += CH; k += 1
    progs = {"pad": (0, 89, 70), "str": (1, 49, 52), "bass": (2, 48, 44), "pno": (3, 0, 58)}   # warm pad, slow strings, strings, piano
    for nm, (ch, pr, vol) in progs.items():
        tr = mido.MidiTrack(); mid.tracks.append(tr)
        if nm == "pad": tr.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(BPM)))
        tr += [mido.Message("program_change", channel=ch, program=pr, time=0),
               mido.Message("control_change", channel=ch, control=91, value=110, time=0),
               mido.Message("control_change", channel=ch, control=93, value=40, time=0),
               mido.Message("control_change", channel=ch, control=7, value=vol, time=0)]
        last_tick = 0
        for when, kind, n, vel in sorted(ev[nm], key=lambda e: (e[0], e[1] == "on")):
            tk = sec(when); tr.append(mido.Message("note_on" if kind == "on" else "note_off", channel=ch, note=n, velocity=vel, time=tk - last_tick)); last_tick = tk
    midp = B / "music_sleep.mid"; mid.save(midp); raw = B / "music_raw.wav"
    subprocess.run(["fluidsynth", "-ni", "-g", "0.6", "-r", "48000", "-F", str(raw), SF2, str(midp)], check=True, capture_output=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(raw), "-af",
                    f"atrim=0:{total},afade=t=in:d={FI},afade=t=out:st={total - FO}:d={FO},highpass=f=45,lowpass=f=5000,"
                    "equalizer=f=2500:t=q:w=1.2:g=-5,loudnorm=I=-31:TP=-6:LRA=7", "-ar", "48000", "-ac", "2", str(B / "music.wav")], check=True)
    raw.unlink()
    print("music:", B / "music.wav", f"{total:.1f}s, {k} chords")


if __name__ == "__main__":
    main()
