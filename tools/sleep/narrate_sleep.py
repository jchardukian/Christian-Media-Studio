#!/usr/bin/env python3
"""Slow sleep narration with the channel's Kokoro voice (bm_george, $0, offline).

Same voice and clean-up as tools/narrate.py, but paced for sleep: a longer pause between sentences, ~1.35 s between
verses, ~5 s between psalms. Each psalm is cached in build/cache/ (wav + sentence lengths), so changing the psalm list
only synthesises new psalms. Writes build/narration.wav (24 kHz) and build/narration_timings.json in narrate.py's
format (beats = verses, with sentences), which tools/align_words.py reads.
usage: narrate_sleep.py EPDIR [--speed 0.82]"""
import argparse, json, pathlib, re, sys, time
import numpy as np, soundfile as sf
ROOT = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "tools"))
import scripture, narrate

SR = 24000
GAP = {"sentence": 0.6, "verse": 1.35, "psalm": 5.0, "pair": 3.5, "after_intro": 4.0, "reprise": 6.5, "outro": 3.5}
LEAD_IN, TAIL = 3.5, 24.0
SAY = [("LORD’s", "Lord's"), ("LORD's", "Lord's")]   # the phonemizer drops the 's of an all-caps LORD's (verse Shorts fix)


def say(s):
    for a, b in SAY: s = s.replace(a, b)
    return narrate.tts_text(s)


def synth(k, s, speed):
    a, sr = k.create(say(s), voice="bm_george", speed=speed, lang="en-gb"); assert sr == SR
    nz = np.where(np.abs(a) > 0.004)[0]
    a = a[max(0, nz[0] - 240): nz[-1] + 600] if len(nz) else a
    # gentle per-sentence level match (voiced RMS to a fixed target) so no verse jumps out
    v = a[np.abs(a) > 0.01]; rms = float(np.sqrt(np.mean(v ** 2))) if len(v) else 0.1
    g = np.clip(0.085 / max(rms, 1e-4), 0.7, 1.4)
    return (a * g).astype(np.float32)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("episode"); ap.add_argument("--speed", type=float, default=0.82)
    a = ap.parse_args(); ep = ROOT / a.episode; B = ep / "build"; C = B / "cache"; C.mkdir(parents=True, exist_ok=True)
    S = json.loads((ep / "script.json").read_text())
    from kokoro_onnx import Kokoro
    k = Kokoro(str(ROOT / ".cache/kokoro-v1.0.onnx"), str(ROOT / ".cache/voices-v1.0.bin"))
    groups = []   # consecutive beats with the same scene = one cache unit
    for b in S["beats"]:
        if groups and groups[-1][0] == b["scene"]: groups[-1][1].append(b)
        else: groups.append((b["scene"], [b]))
    track = [np.zeros(int(LEAD_IN * SR), np.float32)]; t = LEAD_IN; beats = []; t0 = time.time(); prev = None
    for scene, bs in groups:
        texts = [[s for s in narrate.sentences(scripture.resolve(b["text"])[0])] for b in bs]
        key = re.sub(r"\W", "", scene) + f"_{a.speed}"
        wav, js = C / f"{key}.wav", C / f"{key}.json"
        if js.exists() and json.loads(js.read_text())["texts"] == texts:
            lens = json.loads(js.read_text())["lens"]; y, _ = sf.read(wav, dtype="float32")
            clips, o = [], 0
            for L in [x for bl in lens for x in bl]: clips.append(y[o:o + L]); o += L
        else:
            clips, lens = [], []
            for ss in texts:
                lens.append([])
                for s in ss:
                    c = synth(k, s, a.speed); clips.append(c); lens[-1].append(len(c))
            sf.write(wav, np.concatenate(clips), SR, subtype="PCM_16"); js.write_text(json.dumps({"texts": texts, "lens": lens}))
            print(f"synth {scene} {sum(len(c) for c in clips) / SR:.1f}s  (elapsed {time.time() - t0:.0f}s)", flush=True)
        if prev is not None:
            gap = (GAP["after_intro"] if prev == "intro" else GAP["reprise"] if scene == "close" else GAP["outro"] if scene == "outro"
                   else GAP["pair"] if (prev, scene) == ("psa42", "psa43") else GAP["psalm"])
            track.append(np.zeros(int(gap * SR), np.float32)); t += gap
        prev = scene; ci = 0
        for bi, (b, ss) in enumerate(zip(bs, texts)):
            if bi:
                gap = GAP["sentence"] + 0.2 if b["kind"] == "intro" else GAP["verse"]
                track.append(np.zeros(int(gap * SR), np.float32)); t += gap
            bstart = t; sents = []
            for si, s in enumerate(ss):
                if si:
                    gap = GAP["sentence"] + (0.25 if b["kind"] == "intro" else 0)
                    track.append(np.zeros(int(gap * SR), np.float32)); t += gap
                c = clips[ci]; ci += 1
                sents.append({"text": s, "start": round(t, 3), "end": round(t + len(c) / SR, 3)})
                track.append(c); t += len(c) / SR
            beats.append({"id": b["id"], "scene": b["scene"], "kind": b["kind"], "psalm": b.get("psalm"), "verse": b.get("verse"),
                          "look": b["look"], "start": round(bstart, 3), "end": round(t, 3), "sentences": sents})
    track.append(np.zeros(int(TAIL * SR), np.float32)); t += TAIL
    sf.write(B / "narration.wav", np.concatenate(track), SR, subtype="FLOAT")
    (B / "narration_timings.json").write_text(json.dumps({"voice": "kokoro:bm_george", "speed": a.speed, "duration": round(t, 3),
                                                          "gaps": GAP, "beats": beats}, indent=1, ensure_ascii=False))
    print(f"total {t / 60:.2f} min, compute {time.time() - t0:.0f}s")


if __name__ == "__main__":
    main()
