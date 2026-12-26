"""Procedural sound design + final mix.

All effects are synthesized here (no samples, no licences). Event times come from
narration timings so they stay in sync with the picture.
Mix: narration (priority) + music ducked by sidechain + SFX -> -14 LUFS, -1.5 dBTP.

usage: python3 tools/sfx_mix.py episodes/ep001 [--events ep001] [--max_chimes 3] [--cap_chimes auto|on|off] [--count_only]
Chime cap (2026-12-11): Shorts keep at most 3 chimes (verse/episode Shorts 2 by default); long-forms are not capped.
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


class Chime(np.ndarray):
    """Marks a chime clip, so main() can count and cap chimes whatever events function made it."""


def chime(f=880, d=2.8):
    n = int(d * SR); t = np.arange(n) / SR
    y = sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t / (d * dec)) for m, a, dec in [(1, 1, 0.35), (2.76, 0.35, 0.16), (5.4, 0.15, 0.08), (2, 0.25, 0.25)])
    y *= np.minimum(1, t / 0.004)
    return (y / np.abs(y).max() * 0.22).view(Chime)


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


def card_list(T):
    # [(time, card)] for every scripture card, by time (the card's sentence start - 0.25 s)
    out = []
    for b in T["beats"]:
        for c in b.get("cards", []):
            head = norm(c["text"])[:22]
            s0 = next((s for s in b["sentences"] if head in norm(s["text"])), b["sentences"][0])
            out.append((s0["start"] - 0.25, c))
    return sorted(out, key=lambda x: x[0])


def card_times(T):
    return [t for t, _ in card_list(T)]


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


def wind(d=6.0):
    # whirlwind: band-passed noise swelling and fading, with a slow swirl in its centre frequency
    n = int(d * SR); t = np.arange(n) / SR; x = rng.standard_normal(n)
    lo, hi = bp(x, 150, 600), bp(x, 600, 2400)
    k = np.sin(np.pi * t / d) ** 1.5; sw = 0.5 + 0.5 * np.sin(2 * np.pi * 0.7 * t)
    y = (lo * (1 - sw) + hi * sw) * k
    return y / np.abs(y).max() * 0.35


def ep006_events(T):
    # ep006 (long-form): a soft whoosh into each scene; a light thud as each "then he died" stamp lands on the Genesis 5
    # list (b04 sentences 2-7, b06 sentences 3-4); a wind swell under the whirlwind (2KI 2:11); a thud on each verdict
    # stamp. Chimes: only the two main cards (HEB 11:5, 2KI 2:11), so 2 in the whole video (owner chime rule).
    B = {b["id"]: b for b in T["beats"]}
    ev, prev = [], None
    for b in T["beats"]:
        if prev is not None and b["scene"] != prev:
            ev.append((b["start"] - 0.95, whoosh(), 0.35))
        prev = b["scene"]
    for bid, idx in (("b04", range(2, 8)), ("b06", (3, 4))):
        for i in idx:
            ev.append((B[bid]["sentences"][i]["end"] - 0.45, thud(0.4), 0.38))
    for t, c in card_list(T):
        if c.get("main"):
            ev.append((t + 0.1, chime(880), 0.5))
    ev.append((B["b15"]["sentences"][1]["start"] + 1.0, wind(9.0), 0.55))
    for bid in ("b23", "b25", "b27"):
        s = next(x for x in B[bid]["sentences"] if x["text"].startswith("Verdict"))
        ev.append((s["start"] + 0.35, thud(0.5), 0.5))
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
    ev += [card_chime(t, c) for t, c in card_list(T)] + [(0.3, chime(660), 0.5)]
    return ev


def card_chime(t, c):
    # a card's chime at t + 0.1 (as before). Opt-in per card (v022, 2026-12-16: the main-verse chime masked the beat's
    # first word "At"): "chime_shift" moves it (s, e.g. -0.42 puts its attack in the pause before the beat) and
    # "chime_duck" (s after the attack) fades it smoothly to -12 dB by then, so its tail stays under the next words.
    y = chime(880); s = c.get("chime_shift", 0.0); dk = c.get("chime_duck")
    if dk:
        tt = np.arange(len(y)) / SR
        g = np.where(tt < dk, 1 - 0.75 * (0.5 - 0.5 * np.cos(np.pi * np.minimum(tt, dk) / dk)), 0.25)
        y = (np.asarray(y) * g).view(Chime)
    return (t + 0.1 + s, y, 0.6)


def ep006s_events(T):
    # ep006 spin-off Shorts (2026-12-14): versen2 (whooshes in the gaps, open chime, a chime per card, capped to 2), plus a
    # light thud as each "THEN HE DIED" / verdict stamp lands on screen: 0.4 s before the end of every sentence ending
    # "then he died." and of the DEU 34:5 sentence ("...died there in the land of Moab."). Thuds are not chimes.
    ev = versen2_events(T)
    for b in T["beats"]:
        for s in b["sentences"]:
            if re.search(r"then he died\.?$", s["text"].strip()) or "died there in the land of Moab" in s["text"]:
                ev.append((s["end"] - 0.4, thud(0.4), 0.38))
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


def ark_events(T):
    # pillars p003 (Noah's ark to scale, 2026-12-15): cues listed in the timings copy written for it ("ark_sfx":
    # [{"t": s, "kind": "thud"|"whoosh"|"chime", "f": Hz}]); used by no other video.
    ev = []
    for e in T.get("ark_sfx", []):
        if e["kind"] == "thud": ev.append((e["t"], thud(0.6), e.get("g", 0.55)))
        elif e["kind"] == "whoosh": ev.append((e["t"], whoosh(e.get("d", 0.7)), e.get("g", 0.3)))
        elif e["kind"] == "chime": ev.append((e["t"], chime(e.get("f", 880)), e.get("g", 0.4)))
    return ev


# Chime cap (owner 2026-12-11: "The chime bell is fucking annoying. Maybe 2-3 times max per short"). The events
# functions still make a chime per card / overtake (so the random draws, and every other effect, stay exactly as before);
# cap_chimes() then keeps at most --max_chimes of them. It applies only to Shorts: the Short-only event sets, and any
# set run on a Short's timings (file name starting "short", e.g. ep00N short*_narration_timings.json, raceNNN
# short_timings_sfx.json). Long-form mixes are untouched unless --cap_chimes on is given.
SHORT_SETS = {"short", "shortn", "versen", "versen2", "ep006s"}
CHIME_MIN_GAP = 8.0   # a third chime must be this far from the other kept chimes


def chime_events(ev):
    return sorted((e for e in ev if isinstance(e[1], Chime)), key=lambda e: e[0])


def pick_chimes(T, chimes, max_chimes, race):
    """Which chime events to keep. Verse/episode Shorts: the open chime (t < 1 s) and the chime on the main verse card
    ("main": true, else the last card); a third only on a card marked "climax": true that is >= 8 s from both (so the
    default is 2). Races: the open chime, the last (final, biggest) overtake and one mid-race overtake (the one nearest
    the midpoint between them, >= 8 s from both), i.e. 3 at most."""
    if max_chimes <= 0 or len(chimes) <= max_chimes:
        return list(chimes)
    near = lambda t: min(chimes, key=lambda e: abs(e[0] - t))
    opens = [e for e in chimes if e[0] < 1.0]
    keep = [min(opens, key=lambda e: abs(e[0] - 0.3))] if opens else []   # the open chime is added at 0.3 s
    has = lambda e: any(e is k for k in keep)
    rest = [e for e in chimes if not has(e)]
    if race:
        if rest:
            last = rest[-1]; keep.append(last)
            t0 = keep[0][0] if len(keep) > 1 else 0.0
            mid = [e for e in rest[:-1] if all(abs(e[0] - k[0]) >= CHIME_MIN_GAP for k in keep)]
            if mid and len(keep) < max_chimes:
                keep.append(min(mid, key=lambda e: abs(e[0] - (t0 + last[0]) / 2)))
    else:
        cards = card_list(T)
        if cards:
            main = next((t for t, c in cards if c.get("main")), cards[-1][0])
            m = near(main + 0.1)
            if not has(m): keep.append(m)
            for t, c in cards:
                e = near(t + 0.1)
                if c.get("climax") and not has(e) and len(keep) < min(3, max_chimes) and all(abs(e[0] - k[0]) >= CHIME_MIN_GAP for k in keep):
                    keep.append(e)
        elif rest:
            keep.append(rest[-1])
    return sorted(keep, key=lambda e: e[0])[:max_chimes]


def cap_chimes(T, events, max_chimes, race):
    ch = chime_events(events)
    kept = pick_chimes(T, ch, max_chimes, race)
    drop = {id(e) for e in ch} - {id(e) for e in kept}
    out = [e for e in events if id(e) not in drop]
    if race:   # an overtake cue whose chime is dropped loses its own whoosh too (0.35 s before it), so the race does not
        #        turn into a steady drumbeat; lead-change whoosh + thud pairs are kept
        dropped_t = [e[0] for e in ch if id(e) in drop]
        out = [e for e in out if not (isinstance(e[1], np.ndarray) and not isinstance(e[1], Chime) and e[2] == 0.3
                                      and any(abs(e[0] - (t - 0.35)) < 1e-6 for t in dropped_t))]
    return out, len(ch), len(kept)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("episode")
    ap.add_argument("--timings", default="narration_timings.json"); ap.add_argument("--narration", default="narration.wav")
    ap.add_argument("--music", default="music.wav"); ap.add_argument("--out", default="mix.wav")
    ap.add_argument("--events", default="ep001"); ap.add_argument("--music_db", type=float, default=-17)
    ap.add_argument("--hook", default="", help="tick, buzz or tick,buzz: a sound cue at 0:00")
    ap.add_argument("--max_chimes", type=int, default=3, help="chime cap for Shorts (0 = no cap); see cap_chimes()")
    ap.add_argument("--cap_chimes", default="auto", choices=["auto", "on", "off"],
                    help="auto: cap only Shorts (Short-only event sets, or timings named short*); on/off: force")
    ap.add_argument("--count_only", action="store_true", help="print the chime count before/after the cap, mix nothing")
    ap.add_argument("--voice_lift", action="append", default=[], metavar="T0:T1:DB",
                    help="raise the narration by DB between T0 and T1 s before the mix (v022 2026-12-16: the TTS's near-silent "
                         "'At' at 9.33-9.445 s was lost under the music; +12 dB on that word only)")
    a = ap.parse_args()
    build = ROOT / a.episode / "build"
    T = json.loads((build / a.timings).read_text())
    n = int((T["duration"] + 1) * SR)
    sfx = np.zeros(n)
    HOOK.update(a.hook.split(',') if a.hook else [])
    events = globals()[f"{a.events}_events"](T) + hook_events()
    is_short = a.events in SHORT_SETS or pathlib.Path(a.timings).name.startswith("short")
    capped = a.cap_chimes == "on" or (a.cap_chimes == "auto" and is_short)
    n_before = len(chime_events(events))
    if capped:
        events, n_before, n_after = cap_chimes(T, events, a.max_chimes, a.events == "race")
    else:
        n_after = n_before
    print(f"chimes: {n_before} -> {n_after}" + ("" if capped else " (no cap: not a Short)"),
          "at", ", ".join(f"{e[0]:.2f}" for e in chime_events(events)))
    if a.count_only:
        return
    for t, clip, g in events:
        i = int(max(0, t) * SR); j = min(n, i + len(clip)); sfx[i:j] += clip[: j - i] * g
    stereo = np.stack([sfx, sfx], 1) * 0.9
    sf.write(build / "sfx.wav", stereo, SR)
    # mix: narration centred, music ducked under voice (sidechain), sfx
    lift = "".join(f"volume='if(between(t,{t0},{t1}),{10 ** (float(db) / 20):.4f},1)':eval=frame,"
                   for t0, t1, db in (s.split(":") for s in a.voice_lift))
    fc = (f"[0:a]aresample={SR},aformat=channel_layouts=stereo,{lift}highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120,volume=1.0[v];"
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
