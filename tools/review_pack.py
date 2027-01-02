"""Build a small, git-friendly review pack for reviewers who cannot download the full videos.

Outputs (deliverables/review/):
  manifest.md / manifest.json  - path, size, SHA256, duration, resolution of every deliverable
  sheet_longform.jpg           - 48 evenly spaced frames, timestamped
  sheet_short.jpg              - 16 evenly spaced frames, timestamped
  feed_mockup.jpg              - thumbnails at feed size, light and dark (neutral, unbranded layout)
  motion_*.mp4                 - short low-res excerpts of key scenes (motion check)

usage: python3 tools/review_pack.py episodes/ep001 [--out DIR --videos DIR --timings FILE --thumbs DIR]
"""
import hashlib, json, pathlib, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "deliverables" / "review"


def probe(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=width,height,codec_type",
                        "-of", "json", str(p)], capture_output=True, text=True)
    j = json.loads(r.stdout or "{}")
    v = next((s for s in j.get("streams", []) if s.get("codec_type") == "video"), {})
    d = float(j.get("format", {}).get("duration", 0) or 0)
    return d, v.get("width"), v.get("height")


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def ff(*a):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *map(str, a)], check=True)


def sheet(video, out, n, cols, w):
    d, vw, vh = probe(video)
    h = int(w * vh / vw) // 2 * 2
    step = d / n
    fonts = sorted((ROOT / "assets/fonts").glob("Nunito*.ttf"))
    font = ""  # default fontconfig font (bracketed variable-font filenames break drawtext parsing)
    ff("-i", video, "-vf",
       f"fps=1/{step:.4f},scale={w}:{h},drawtext={font}text='%{{pts\\:hms}}':x=6:y=6:fontsize={max(12, w // 16)}:fontcolor=white:box=1:boxcolor=black@0.55,"
       f"tile={cols}x{(n + cols - 1) // cols}", "-frames:v", "1", "-q:v", "3", out)


def main():
    global OUT
    ep = pathlib.Path(sys.argv[1])
    # optional: --out DIR --timings FILE --videos DIR (to build a "before" pack from archived files)
    a = dict(zip(sys.argv[2::2], sys.argv[3::2]))
    OUT = pathlib.Path(a.get("--out", OUT)); vdir = pathlib.Path(a.get("--videos", ROOT / "deliverables"))
    tim = pathlib.Path(a.get("--timings", ep / "build/narration_timings.json"))
    OUT.mkdir(parents=True, exist_ok=True)
    files = sorted([*ROOT.glob("deliverables/*.mp4"), *ROOT.glob("deliverables/thumbnails/*.jpg"), *ROOT.glob("deliverables/voice-samples/*.mp3")])
    rows = []
    for p in files:
        d, w, h = probe(p)
        rows.append({"path": str(p.relative_to(ROOT)), "bytes": p.stat().st_size, "sha256": sha(p),
                     "duration_s": round(d, 2) if d else None, "resolution": f"{w}x{h}" if w else None,
                     "in_git": not p.suffix == ".mp4"})
    (OUT / "manifest.json").write_text(json.dumps(rows, indent=1))
    md = ["# Deliverables manifest", "", "Full videos are not in git (size). Verify any copy you receive against the SHA256 here.", "",
          "| Path | Size | Duration | Resolution | In git | SHA256 |", "|---|---|---|---|---|---|"]
    for r in rows:
        md.append(f"| `{r['path']}` | {r['bytes'] / 1e6:.1f} MB | {r['duration_s'] or ''} | {r['resolution'] or ''} | {'yes' if r['in_git'] else 'no'} | `{r['sha256']}` |")
    (OUT / "manifest.md").write_text("\n".join(md) + "\n")

    lf, sh = vdir / "longform.mp4", vdir / "short.mp4"
    if lf.exists():
        sheet(lf, OUT / "sheet_longform.jpg", 48, 8, 320)
    if sh.exists():
        sheet(sh, OUT / "sheet_short.jpg", 16, 8, 200)

    # neutral feed mockup: thumbnails at typical feed width with titles, on light and dark backgrounds
    thumbs = sorted(pathlib.Path(a.get("--thumbs", ROOT / "deliverables/thumbnails")).glob("*.jpg"))
    if thumbs:
        args, chains = [], []
        for i, t in enumerate(thumbs):
            args += ["-i", t]
            chains.append(f"[{i}]scale=360:202,split[x{i}][y{i}];[x{i}]pad=384:226:12:12:color=0xf9f9f9[l{i}];[y{i}]pad=384:226:12:12:color=0x0f0f0f[d{i}]")
        n = len(thumbs)
        fc = ";".join(chains) + ";" + "".join(f"[l{i}]" for i in range(n)) + f"hstack={n},pad=iw+24:ih+24:12:12:color=0xf9f9f9[L];" \
             + "".join(f"[d{i}]" for i in range(n)) + f"hstack={n},pad=iw+24:ih+24:12:12:color=0x0f0f0f[D];[L][D]vstack[out]"
        ff(*args, "-filter_complex", fc, "-map", "[out]", "-q:v", "3", OUT / "feed_mockup.jpg")

    # motion samples (low-res) of key scenes, from beat timings
    T = json.loads(tim.read_text())
    start = {}
    for b in T["beats"]:
        start.setdefault(b["scene"], b["start"])
    # (clip name, scene, offset into scene, seconds): offsets land on the acted beats so before/after clips match frame for frame
    for name, scene, off, dur in [("anna_night", "night", 26, 14), ("king_servant", "king", 2, 14), ("release", "release", 8, 14), ("choke", "choke", 6, 14), ("debt_math", "math", 16, 14)]:
        if lf.exists() and scene in start:
            ff("-ss", f"{max(0, start[scene] + off):.2f}", "-t", dur, "-i", lf, "-vf", "scale=640:-2", "-c:v", "libx264", "-crf", 28,
               "-preset", "veryfast", "-an", "-movflags", "+faststart", OUT / f"motion_{name}.mp4")
    if sh.exists():
        ff("-t", 8, "-i", sh, "-vf", "scale=360:-2", "-c:v", "libx264", "-crf", 28, "-preset", "veryfast", "-an", "-movflags", "+faststart", OUT / "motion_short_opening.mp4")
        d = probe(sh)[0]
        ff("-ss", f"{d - 8:.2f}", "-i", sh, "-vf", "scale=360:-2", "-c:v", "libx264", "-crf", 28, "-preset", "veryfast", "-an", "-movflags", "+faststart", OUT / "motion_short_ending.mp4")
    print("review pack ->", OUT)


if __name__ == "__main__":
    main()
