"""Re-cut an extra Short's narration from narration that already exists ($0: no new voice is generated).

Every spoken sentence of the Short is a sentence that was already narrated (Kokoro, one clip per sentence) in the
episode's long-form (build/narration.wav) or one of its Shorts (build/shortN_narration.wav). Each beat of the Short's
spec lists its sentences in "src" ("long:b01.0" = long-form beat b01, sentence 0; "short1:t5.1" = Short 1 beat t5,
sentence 1). The beat text must resolve (scripture tokens included) to exactly those sentences, so captions, cards and
the scripture check match the audio word for word. Long-form sentences (speed 1.0) are time-stretched to the Shorts'
pace (1.06); Short sentences are already at 1.06. Pauses follow narrate.py --tight.

usage: python3 tools/recut_narration.py episodes/ep004 short4      ->  build/short4_narration.wav + _timings.json
"""
import json, re, sys, subprocess, tempfile, pathlib
import numpy as np, soundfile as sf

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import scripture
from narrate import sentences

SR, SPEED = 24000, 1.06
PAUSE_SENTENCE, PAUSE_BEAT, PAUSE_SCENE, LEAD_IN, TAIL = 0.2, 0.35, 0.45, 0.25, 1.2


def load(build, name):
    T = json.loads((build / f"{name}_timings.json").read_text())
    y, sr = sf.read(build / f"{name}.wav", dtype="float32"); assert sr == SR
    return T, y


def stretch(y, f):
    if abs(f - 1) < 1e-3: return y
    with tempfile.TemporaryDirectory() as d:
        a, b = f"{d}/a.wav", f"{d}/b.wav"; sf.write(a, y, SR)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a, "-af", f"atempo={f}", "-ar", str(SR), b], check=True)
        return sf.read(b, dtype="float32")[0]


def main():
    ep, name = ROOT / sys.argv[1], sys.argv[2]
    build = ep / "build"; spec = json.loads((ep / f"{name}.json").read_text())
    srcs = {}
    def sentence(ref):
        which, sid = ref.split(":"); bid, si = sid.rsplit(".", 1)
        key = "narration" if which == "long" else f"{which}_narration"
        if key not in srcs: srcs[key] = load(build, key)
        T, y = srcs[key]
        s = next(b for b in T["beats"] if b["id"] == bid)["sentences"][int(si)]
        a = y[max(0, int((s["start"] - 0.01) * SR)): int((s["end"] + 0.02) * SR)]
        return s["text"], stretch(a, SPEED / T["speed"])
    track = [np.zeros(int(LEAD_IN * SR), np.float32)]; t = LEAD_IN; beats = []; prev = None
    for beat in spec["beats"]:
        text, quotes = scripture.resolve(beat["text"]); want = sentences(text)
        assert len(want) == len(beat["src"]), (beat["id"], want)
        if prev is not None:
            gap = PAUSE_SCENE if beat["scene"] != prev else PAUSE_BEAT
            track.append(np.zeros(int(gap * SR), np.float32)); t += gap
        prev = beat["scene"]; bstart = t; sents = []
        for i, (w, ref) in enumerate(zip(want, beat["src"])):
            got, audio = sentence(ref)
            assert got == w, f"{beat['id']}: spec sentence {w!r} != source {ref} {got!r}"
            if i: track.append(np.zeros(int(PAUSE_SENTENCE * SR), np.float32)); t += PAUSE_SENTENCE
            sents.append({"text": w, "start": round(t, 3), "end": round(t + len(audio) / SR, 3), "src": ref})
            track.append(audio); t += len(audio) / SR
        beats.append({"id": beat["id"], "scene": beat["scene"], "kind": beat["kind"], "start": round(bstart, 3), "end": round(t, 3),
                      "sentences": sents, "quotes": quotes, "cards": beat.get("cards", [])})
        print(f"{beat['id']} {beat['scene']:10} {bstart:7.2f}-{t:7.2f}", flush=True)
    track.append(np.zeros(int(TAIL * SR), np.float32)); t += TAIL
    sf.write(build / f"{name}_narration.wav", np.concatenate(track), SR)
    meta = {"voice": "kokoro:bm_george", "speed": SPEED, "duration": round(t, 3), "recut_from": sorted(srcs), "beats": beats}
    (build / f"{name}_narration_timings.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False))
    print(f"total {t:.2f} s (re-cut, no new narration)")


if __name__ == "__main__":
    main()
