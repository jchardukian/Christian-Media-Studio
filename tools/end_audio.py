"""Spoken poll line for the end card, over a quiet music bed (local Kokoro TTS, $0).
The line must match the number of options on the card.
usage: python3 tools/end_audio.py episodes/ep004 2   ->  ai/out/end_audio_long.wav, ai/out/end_audio_short.wav"""
import sys, pathlib, numpy as np, soundfile as sf, librosa
ROOT = pathlib.Path(__file__).resolve().parents[1]
WORDS = {2: ("two", "1 or 2"), 3: ("three", "1, 2 or 3"), 4: ("four", "1, 2, 3 or 4")}
ep, n = ROOT / sys.argv[1], int(sys.argv[2]); word, nums = WORDS[n]
from kokoro_onnx import Kokoro
k = Kokoro(str(ROOT / ".cache/kokoro-v1.0.onnx"), str(ROOT / ".cache/voices-v1.0.bin"))
music, msr = sf.read(ep / "build/music.wav"); music = music.mean(1) if music.ndim > 1 else music
for mode, dur, line in (("long", 7.6, f"Which story should we tell next? Pick one of these {word} and comment the number below."),
                        ("short", 6.4, f"Which story should we tell next? Comment {nums}.")):
    v, sr = k.create(line, voice="bm_george", speed=1.0, lang="en-us")
    nz = np.where(np.abs(v) > 0.004)[0]; v = v[max(0, nz[0] - 240): nz[-1] + 600]
    v = librosa.resample(v.astype(np.float32), orig_sr=sr, target_sr=48000)
    N = int(dur * 48000); out = np.zeros(N, np.float32)
    bed = librosa.resample(music[-int(dur * msr):].astype(np.float32), orig_sr=msr, target_sr=48000)[:N]
    bed = bed / (np.abs(bed).max() + 1e-9) * 0.12; fade = np.ones(len(bed)); f = int(0.8 * 48000)
    fade[:f] = np.linspace(0, 1, f); fade[-f:] = np.linspace(1, 0, f); out[:len(bed)] += bed * fade
    s = int(0.6 * 48000); assert s + len(v) < N - 24000, f"{mode} line too long"
    out[s:s + len(v)] += v / (np.abs(v).max() + 1e-9) * 0.6
    sf.write(ep / f"ai/out/end_audio_{mode}.wav", np.stack([out, out], 1), 48000)
    print(mode, f"{len(v) / 48000:.2f} s voice in {dur} s:", line)
