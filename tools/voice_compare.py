"""Generate the same excerpt with several voices for side-by-side comparison."""
import sys, json, time, soundfile as sf, pathlib
from kokoro_onnx import Kokoro
ROOT = pathlib.Path(__file__).resolve().parents[1]
EXCERPT = ("Now, here's where the numbers matter. A talent wasn't a coin. It was a huge unit of money, "
           "roughly six thousand denarii. So ten thousand talents is around sixty million days of wages. "
           "Jesus' first listeners would have laughed, or gasped. This isn't a debt anyone could pay. That's the point. "
           "Lord, have patience with me, and I will repay you all!")
out = ROOT / ".cache/voicetest"; out.mkdir(parents=True, exist_ok=True)
k = Kokoro(str(ROOT/".cache/kokoro-v1.0.onnx"), str(ROOT/".cache/voices-v1.0.bin"))
for v in ["bm_george", "bm_fable", "bm_lewis", "am_michael", "am_onyx", "af_heart", "bf_emma"]:
    t0 = time.time(); s, sr = k.create(EXCERPT, voice=v, speed=0.92, lang="en-gb" if v.startswith("b") else "en-us")
    sf.write(out/f"kokoro_{v}.wav", s, sr); print(v, round(len(s)/sr,1), "s audio,", round(time.time()-t0,1), "s compute")
print(len(EXCERPT), "chars")
