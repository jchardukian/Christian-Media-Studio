#!/usr/bin/env python3
"""Narration for a Psalms-for-sleep teaser Short: the same Kokoro voice and clean-up as narrate_sleep.py (bm_george,
per-sentence level match, the LORD's fix), but paced for a Short: the voice starts almost at once (hook) and the gaps
are shorter, so a whole psalm fits in under a minute while still sounding unhurried.
Writes build/narration.wav (24 kHz) and build/narration_timings.json (narrate.py format; align_words.py reads it).
usage: narrate_short.py EPDIR [--speed 0.9] [--lead 0.25] [--verse 0.75] [--sentence 0.42] [--cta 1.1] [--tail 1.6]"""
import argparse, json, pathlib, sys
import numpy as np, soundfile as sf
ROOT = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "tools")); sys.path.insert(0, str(ROOT / "tools/sleep"))
import scripture, narrate
from narrate_sleep import synth, SR


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("episode")
    for k, v in (("speed", 0.9), ("lead", 0.25), ("verse", 0.75), ("sentence", 0.42), ("cta", 1.1), ("tail", 1.6)):
        ap.add_argument("--" + k, type=float, default=v)
    a = ap.parse_args(); ep = ROOT / a.episode; B = ep / "build"; B.mkdir(parents=True, exist_ok=True)
    S = json.loads((ep / "script.json").read_text())
    from kokoro_onnx import Kokoro
    k = Kokoro(str(ROOT / ".cache/kokoro-v1.0.onnx"), str(ROOT / ".cache/voices-v1.0.bin"))
    sil = lambda d: np.zeros(int(round(d * SR)), np.float32)
    track = [sil(a.lead)]; t = a.lead; beats = []
    for bi, b in enumerate(S["beats"]):
        if bi:
            g = a.cta if b["kind"] == "cta" else a.verse
            track.append(sil(g)); t += g
        b0 = t; sents = []
        for si, s in enumerate(narrate.sentences(scripture.resolve(b["text"])[0])):
            if si: track.append(sil(a.sentence)); t += a.sentence
            c = synth(k, s, a.speed)
            sents.append({"text": s, "start": round(t, 3), "end": round(t + len(c) / SR, 3)}); track.append(c); t += len(c) / SR
        beats.append({"id": b["id"], "kind": b["kind"], "psalm": b.get("psalm"), "verse": b.get("verse"), "look": "dusk",
                      "start": round(b0, 3), "end": round(t, 3), "sentences": sents})
    track.append(sil(a.tail)); t += a.tail
    sf.write(B / "narration.wav", np.concatenate(track), SR, subtype="FLOAT")
    (B / "narration_timings.json").write_text(json.dumps({"voice": "kokoro:bm_george", "speed": a.speed, "duration": round(t, 3),
        "gaps": {k_: getattr(a, k_) for k_ in ("lead", "verse", "sentence", "cta", "tail")}, "beats": beats}, indent=1, ensure_ascii=False))
    print(f"total {t:.2f} s; psalm ends {beats[-2]['end']:.2f} s")


if __name__ == "__main__":
    main()
