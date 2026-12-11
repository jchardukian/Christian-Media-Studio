"""Procedural sound design + final mix.

All effects are synthesized here (no samples, no licences). Event times come from
narration timings so they stay in sync with the picture.
Mix: narration (priority) + music ducked by sidechain + SFX -> -14 LUFS, -1.5 dBTP.

usage: python3 tools/sfx_mix.py episodes/ep001 [--events ep_events.py] [--prefix ""]
"""
import json, sys, re, pathlib, subprocess, argparse
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt

ROOT = pathlib.Path(__file__).resolve().parents[1]
SR = 48000
rng = np.random.default_rng(3)


def env(n, a=0.005, r=0.3):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / r)


def bp(x, lo, hi):
    return sosfilt(butter(2, [lo, hi], btype="band", fs=SR, output="sos"), x)


def lp(x, f):
    return sosfilt(butter(2, f, btype="low", fs=SR, output="sos"), x)


def whoosh(d=1.1):
    n = int(d * SR); t = np.arange(n) / SR
    x = rng.standard_normal(n)
    # sweep: blend of low and high band with moving balance
    lo, hi = bp(x, 200, 900), bp(x, 900, 4000)
    k = np.sin(np.pi * t / d) ** 2
    y = (lo * (1 - t / d) + hi * (t / d)) * k
    return y / np.abs(y).max() * 0.35


def chime(f=880, d=2.8):
    n = int(d * SR); t = np.arange(n) / SR
    y = sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t / (d * dec)) for m, a, dec in [(1, 1, 0.35), (2.76, 0.35, 0.16), (5.4, 0.15, 0.08), (2, 0.25, 0.25)])
    y *= np.minimum(1, t / 0.004)
    return y / np.abs(y).max() * 0.22


def clink(n_hits=6, spread=0.8):
    out = np.zeros(int((spread + 0.4) * SR))
    for _ in range(n_hits):
        st = int(rng.uniform(0, spread) * SR); f = rng.uniform(2800, 5200)
        n = int(0.25 * SR); t = np.arange(n) / SR
        h = (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 1.48 * t)) * np.exp(-t / 0.05)
        out[st:st + n] += h * rng.uniform(0.3, 1)
    return out / np.abs(out).max() * 0.18


def thud(d=0.5):
    n = int(d * SR); t = np.arange(n) / SR
    f = 90 * np.exp(-t * 6) + 45
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.12) + lp(rng.standard_normal(n), 400) * np.exp(-t / 0.03) * 0.6
    return y / np.abs(y).max() * 0.4


def tear(d=1.0):
    n = int(d * SR); t = np.arange(n) / SR
    grains = (rng.random(n) < 0.02) * rng.standard_normal(n)
    y = bp(rng.standard_normal(n) * 0.4 + grains * 6, 1200, 6000) * np.minimum(1, t / 0.05) * np.exp(-((t - 0.35) ** 2) / 0.08)
    return y / np.abs(y).max() * 0.3


def clang(d=1.8):
    n = int(d * SR); t = np.arange(n) / SR
    y = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t / dc) for f, a, dc in [(110, 1, 0.5), (233, 0.6, 0.35), (391, 0.4, 0.25), (587, 0.25, 0.15)])
    return y / np.abs(y).max() * 0.3


def chirp():
    out = np.zeros(int(0.6 * SR))
    for k in range(3):
        n = int(0.08 * SR); t = np.arange(n) / SR
        f = 3800 + 1400 * np.sin(np.pi * t / 0.08)
        out[int(k * 0.14 * SR):int(k * 0.14 * SR) + n] += np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / 0.08)
    return out * 0.08


def tick(n=6, every=0.5):
    # a quiet clock: alternating tick/tock clicks
    out = np.zeros(int((n * every + 0.2) * SR))
    for k in range(n):
        m = int(0.03 * SR); t = np.arange(m) / SR; f = 2600 if k % 2 == 0 else 2100
        c = (np.sin(2 * np.pi * f * t) + 0.4 * bp(rng.standard_normal(m), 1500, 6000)) * np.exp(-t / 0.006)
        i = int(k * every * SR); out[i:i + m] += c
    return out / np.abs(out).max() * 0.25


def buzz(pulses=2):
    # a phone vibrating on a nightstand: two 0.45 s rattles
    out = np.zeros(int((pulses * 0.75 + 0.2) * SR))
    for k in range(pulses):
        m = int(0.45 * SR); t = np.arange(m) / SR
        y = np.sign(np.sin(2 * np.pi * 165 * t)) * (0.6 + 0.4 * np.sin(2 * np.pi * 23 * t)) * np.minimum(1, t / 0.02) * np.minimum(1, (0.45 - t) / 0.03)
        y = lp(y, 1800) + 0.15 * bp(rng.standard_normal(m), 2000, 5000) * (0.6 + 0.4 * np.sin(2 * np.pi * 23 * t))
        i = int(k * 0.75 * SR); out[i:i + m] += y
    return out / np.abs(out).max() * 0.3


HOOK = set()   # set by --hook: sound cue at 0:00 (owner rule 2026-12-06: the hook is audio and animation)


def hook_events():
    ev = []
    if 'tick' in HOOK: ev.append((0.0, tick(8, 0.5), 0.55))
    if 'buzz' in HOOK: ev.append((0.15 if 'tick' not in HOOK else 1.2, buzz(), 0.6))
    return ev


def norm(s):
    return re.sub(r"\s+", " ", re.sub(r"[“”‘’\"']", "", s)).lower()


def card_times(T):
    out = []
    for b in T["beats"]:
        for c in b.get("cards", []):
            head = norm(c["text"])[:22]
            s0 = next((s for s in b["sentences"] if head in norm(s["text"])), b["sentences"][0])
            out.append(s0["start"] - 0.25)
    return sorted(out)


def ep001_events(T):
    B = {b["id"]: b for b in T["beats"]}
    sent = lambda bid, i, off=0: B[bid]["sentences"][i]["start"] + off
    ev = []
    scenes = []
    for b in T["beats"]:
        if not scenes or scenes[-1][0] != b["scene"]:
            scenes.append((b["scene"], b["start"]))
    for name, st in scenes[1:]:
        ev.append((st - 0.95, whoosh(), 0.55))
    for t in card_times(T):
        ev.append((t + 0.1, chime(rng.choice([784, 880, 988])), 0.6))
    ev.append((B["b04"]["start"] - 0.45 + 1.2, clink(14, 2.5), 0.8))  # title coins
    for t in [sent('b05', 2, 0.2), sent('b05', 2, 1.6), sent('b05', 3, 0.3), sent('b05', 4, 0.3), sent('b05', 5, 0.3), sent('b05', 5, 1.4), sent('b05', 5, 2.4)]:
        ev.append((t + 0.55, thud(), 0.5))
    ev.append((sent('b13', 3, 1.0), tear(), 0.9))
    ev.append((sent('b16', 2, 0.6) + 0.6, clang(), 0.55))
    ev.append((B["b12"]["start"] + 0.3, clink(10, 2.2), 0.5))  # mountain grows
    for k in range(6):
        ev.append((B["b32"]["start"] + 2 + k * 4.3, chirp(), 0.6))
    return ev


def short_events(T):
    B = {b["id"]: b for b in T["beats"]}
    sent = lambda bid, i, off=0: B[bid]["sentences"][i]["start"] + off
    ev = [(B[k]["start"] - 0.6, whoosh(0.8), 0.5) for k in ("h2", "h3", "h4", "h5", "h6")]
    ev += [(t + 0.1, chime(880), 0.6) for t in card_times(T)]
    ev += [(sent("h2", 2, 0.1), clink(16, 2.0), 0.7), (B["h3"]["start"] - 0.25 + 0.4, tear(), 0.9), (sent("h4", 1, 0.2), thud(), 0.6), (0.3, chime(660), 0.5)]
    return ev


def shortn_events(T):
    # generic Short: a soft whoosh into each beat after the first, a chime on each scripture card, a chime at the open
    ev = [(b["start"] - 0.6, whoosh(0.8), 0.45) for b in T["beats"][1:]]
    ev += [(t + 0.1, chime(880), 0.6) for t in card_times(T)] + [(0.3, chime(660), 0.5)]
    return ev


def ep002_events(T):
    # quieter than ep001: a soft whoosh into each scene, a chime on each scripture card, birdsong in the birds scene
    B = {b["id"]: b for b in T["beats"]}
    ev, prev = [], None
    for b in T["beats"]:
        if prev is not None and b["scene"] != prev:
            ev.append((b["start"] - 0.95, whoosh(), 0.45))
        prev = b["scene"]
    ev += [(t + 0.1, chime(rng.choice([784, 880, 988])), 0.55) for t in card_times(T)]
    ev += [(B["b07"]["start"] + 0.4 + k * 3.1, chirp(), 0.5) for k in range(5)]
    return ev


def ep003_events(T):
    # like ep002: a soft whoosh into each scene and a chime on each scripture card; no other effects (a quiet, prayerful episode)
    ev, prev = [], None
    for b in T["beats"]:
        if prev is not None and b["scene"] != prev:
            ev.append((b["start"] - 0.95, whoosh(), 0.4))
        prev = b["scene"]
    ev += [(t + 0.1, chime(rng.choice([784, 880, 988])), 0.5) for t in card_times(T)]
    return ev


def versen_events(T):
    # Verse Shorts batch 2: as shortn, but each whoosh ends 0.1 s before the beat's first word, so it never masks it
    # (v005: the 0.8 s whoosh covered r5's opening "Not", and speech recognition heard "But it's all fine").
    ev = [(b["start"] - 0.9, whoosh(0.8), 0.45) for b in T["beats"][1:]]
    ev += [(t + 0.1, chime(880), 0.6) for t in card_times(T)] + [(0.3, chime(660), 0.5)]
    return ev


def versen2_events(T):
    # Verse Shorts v007+: as versen, but the whoosh sits inside the silence between beats (it starts after the previous
    # beat's last word and ends 0.1 s before the next beat's first): with the 0.45 s gaps of --tight narration, versen's
    # 0.8 s whoosh covered the previous beat's last word (v008: ASR heard "outside of the cow" for "camp").
    B = T["beats"]; ev = []
    for p, b in zip(B, B[1:]):
        d = max(0.2, min(0.8, b["start"] - p["end"] - 0.15)); ev.append((b["start"] - 0.1 - d, whoosh(d), 0.45))
    ev += [(t + 0.1, chime(880), 0.6) for t in card_times(T)] + [(0.3, chime(660), 0.5)]
    return ev


def race_events(T):
    # race001 bar chart race: a soft chime at 0:00 (hook), a light whoosh + high chime on each narrated overtake
    # ("race_sfx" in the timings copy written by episodes/race001/build_race.py), kept clear of the first word.
    # v2: each change of the spotlight leader ("race_lead_changes", the renderer's debounced #1) gets a soft whoosh into
    # a low impact as the NEW LEADER ribbon lands; an overtake cue within 0.7 s of one keeps only its chime.
    ev = [(0.3, chime(660), 0.45)]
    lcs = [e["t"] for e in T.get("race_lead_changes", []) if isinstance(e, dict)]
    last = -9
    for t in lcs:
        if t - last < 0.6: continue      # rapid early swaps: one cue
        ev.append((t - 0.3, whoosh(0.55), 0.32)); ev.append((t + 0.18, thud(0.45), 0.42)); last = t
    for e in T.get("race_sfx", []):
        near = any(abs(e["t"] - t) < 0.7 for t in lcs)
        if not near: ev.append((e["t"] - 0.35, whoosh(0.5), 0.3))
        ev.append((e["t"], chime(988), 0.35))
    return ev


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("episode")
    ap.add_argument("--timings", default="narration_timings.json"); ap.add_argument("--narration", default="narration.wav")
    ap.add_argument("--music", default="music.wav"); ap.add_argument("--out", default="mix.wav")
    ap.add_argument("--events", default="ep001"); ap.add_argument("--music_db", type=float, default=-17)
    ap.add_argument("--hook", default="", help="tick, buzz or tick,buzz: a sound cue at 0:00")
    a = ap.parse_args()
    build = ROOT / a.episode / "build"
    T = json.loads((build / a.timings).read_text())
    n = int((T["duration"] + 1) * SR)
    sfx = np.zeros(n)
    HOOK.update(a.hook.split(',') if a.hook else [])
    events = globals()[f"{a.events}_events"](T) + hook_events()
    for t, clip, g in events:
        i = int(max(0, t) * SR); j = min(n, i + len(clip)); sfx[i:j] += clip[: j - i] * g
    stereo = np.stack([sfx, sfx], 1) * 0.9
    sf.write(build / "sfx.wav", stereo, SR)
    # mix: narration centred, music ducked under voice (sidechain), sfx
    fc = (f"[0:a]aresample={SR},aformat=channel_layouts=stereo,highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120,volume=1.0[v];"
          f"[v]asplit=2[v1][vsc];"
          f"[1:a]aresample={SR},aformat=channel_layouts=stereo,volume={a.music_db}dB[m];"
          f"[m][vsc]sidechaincompress=threshold=0.03:ratio=5:attack=40:release=600:makeup=1[md];"
          f"[2:a]aformat=channel_layouts=stereo[s];"
          f"[v1][md][s]amix=inputs=3:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11[out]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(build / a.narration), "-i", str(build / a.music), "-i", str(build / "sfx.wav"),
                    "-filter_complex", fc, "-map", "[out]", "-ar", str(SR), str(build / a.out)], check=True)
    print("mix ->", build / a.out, f"{len(events)} sfx events")


if __name__ == "__main__":
    main()
