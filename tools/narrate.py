"""Narrate an episode script with local Kokoro TTS (Apache-2.0, $0, offline).

Generates one clip per sentence, assembles a single narration track with
controlled pauses, and writes timings.json (beat + sentence start/end) that the
renderer uses to sync scenes and scripture cards.

usage: python3 tools/narrate.py episodes/ep001 [--voice bm_george] [--speed 0.92]
"""
import json, re, sys, time, pathlib, argparse
import numpy as np, soundfile as sf

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import scripture

SR = 24000
PAUSE_SENTENCE = 0.32
PAUSE_BEAT = 0.75
PAUSE_SCENE = 1.25
LEAD_IN = 1.2


# Phonetic respellings fed to TTS only. Captions, timings and the scripture check keep the script spelling.
# Verified by ASR: plain "Leah" is heard as "Lee"; "Lee-uh" is heard as "Leah".
PRONOUNCE = {r"\bLeah\b": "Lee-uh"}


def tts_text(s):
    for pat, rep in PRONOUNCE.items():
        s = re.sub(pat, rep, s)
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"').replace("—", ", ")
    s = s.replace('"', "").replace("'Pay", "Pay").replace("you owe!'", "you owe!")
    return s


def sentences(text):
    parts = re.split(r'(?<=[.!?][”’"\'])\s+(?=[A-Z“‘"\'])|(?<=[.!?])\s+(?=[A-Z“‘"\'])', text.strip())
    return [p for p in parts if p.strip()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("episode"); ap.add_argument("--voice", default="bm_george")
    ap.add_argument("--speed", type=float, default=0.92); ap.add_argument("--lang", default="en-gb")
    ap.add_argument("--tight", action="store_true"); ap.add_argument("--script", default="script.json"); ap.add_argument("--out", default="narration")
    # opt-in (verse v009/v010, 2026-12-09): fit a fixed script inside the 45 s Shorts limit without changing its words
    ap.add_argument("--pause_sentence", type=float); ap.add_argument("--tail", type=float)
    # opt-in phoneme fix for a word, e.g. --phon "four=fˈɔɹ" (v010: the British voice's non-rhotic "four" was heard as
    # "full"/"fall" by ASR; the rhotic vowel is heard as "four"). Applied only to sentences containing the word.
    ap.add_argument("--phon", action="append", default=[])
    # opt-in TTS-only respelling, e.g. --say "LORD’s=Lord's" (the phonemizer drops the 's of an all-caps "LORD’s")
    ap.add_argument("--say", action="append", default=[])
    a = ap.parse_args()
    ep = ROOT / a.episode
    global PAUSE_SENTENCE, PAUSE_BEAT, PAUSE_SCENE, LEAD_IN
    if a.tight: PAUSE_SENTENCE, PAUSE_BEAT, PAUSE_SCENE, LEAD_IN = 0.2, 0.35, 0.45, 0.25
    if a.pause_sentence is not None: PAUSE_SENTENCE = a.pause_sentence
    data = json.loads((ep / a.script).read_text())
    def say(x):
        for f in a.say: x = x.replace(*f.split("=", 1))
        return tts_text(x)
    from kokoro_onnx import Kokoro
    k = Kokoro(str(ROOT / ".cache/kokoro-v1.0.onnx"), str(ROOT / ".cache/voices-v1.0.bin"))
    out = ep / "build"; out.mkdir(exist_ok=True)
    track = [np.zeros(int(LEAD_IN * SR), np.float32)]
    t = LEAD_IN; beats = []; prev_scene = None; t0 = time.time(); chars = 0
    for bi, beat in enumerate(data["beats"]):
        text, quotes = scripture.resolve(beat["text"])
        if prev_scene is not None:
            gap = PAUSE_SCENE if beat["scene"] != prev_scene else PAUSE_BEAT
            track.append(np.zeros(int(gap * SR), np.float32)); t += gap
        prev_scene = beat["scene"]
        bstart = t; sents = []
        for si, s in enumerate(sentences(text)):
            if si:
                track.append(np.zeros(int(PAUSE_SENTENCE * SR), np.float32)); t += PAUSE_SENTENCE
            fixes = [f.split("=", 1) for f in a.phon if re.search(rf"\b{f.split('=', 1)[0]}\b", s, re.I)]
            if fixes:
                ph = k.tokenizer.phonemize(say(s), a.lang)
                for w, rep in fixes:
                    ph = re.sub(rf"(?<!\S){re.escape(k.tokenizer.phonemize(w, a.lang).strip(' .'))}(?=[\s.,!?;:]|$)", rep, ph)
                audio, sr = k.create(ph, voice=a.voice, speed=a.speed, lang=a.lang, is_phonemes=True)
            else:
                audio, sr = k.create(say(s), voice=a.voice, speed=a.speed, lang=a.lang)
            assert sr == SR
            # trim leading/trailing silence for tight, controllable pacing
            nz = np.where(np.abs(audio) > 0.004)[0]
            audio = audio[max(0, nz[0] - 240): nz[-1] + 600] if len(nz) else audio
            chars += len(s)
            sents.append({"text": s, "start": round(t, 3), "end": round(t + len(audio) / SR, 3)})
            track.append(audio.astype(np.float32)); t += len(audio) / SR
        beats.append({"id": beat["id"], "scene": beat["scene"], "kind": beat["kind"], "start": round(bstart, 3),
                      "end": round(t, 3), "sentences": sents, "quotes": quotes, "cards": beat.get("cards", [])})
        print(f"{beat['id']} {beat['scene']:10} {bstart:7.2f}-{t:7.2f}", flush=True)
    tail = a.tail if a.tail is not None else (1.2 if a.tight else 2.5)
    track.append(np.zeros(int(tail * SR), np.float32)); t += tail
    y = np.concatenate(track)
    sf.write(out / f"{a.out}.wav", y, SR)
    meta = {"voice": f"kokoro:{a.voice}", "speed": a.speed, "duration": round(t, 3), "chars": chars,
            "compute_seconds": round(time.time() - t0, 1), "beats": beats}
    (out / f"{a.out}_timings.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False))
    print(f"total {t/60:.2f} min, {chars} chars, compute {time.time()-t0:.0f}s")


if __name__ == "__main__":
    main()
