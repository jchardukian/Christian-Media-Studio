#!/usr/bin/env python3
"""ep006 spin-off Shorts (9:16, 1080x1920, 30 fps), $0: owned footage only.

  short 1  "8 Lives in Genesis 5 End With 'Then He Died.' Enoch's Doesn't"  (short1.json)
  short 2  "Moses Never Died? The Bible Says He Did"                        (short2.json)

Modelled on the Verse in Context forward-only re-cuts (episodes/verse/ai: build_track.py build_edit, finish.sh LIVE_END +
END_DRIFT, verse_common.js, endcard.js): every clip plays forward at 0.85-1x with hard cuts (no ping-pong, no loop, no
freeze padding), a gentle push-in on each clip, the p000 pillars master cropped below its header and scaled to fill, and
'x' slots under an opaque code-drawn panel of the overlay (ai/short_panels.js + ai/shortN_overlay.js).

usage: shorts.py N words|track|finish|all
  (narration, music and mix are made first:
   tools/narrate.py episodes/ep006 --script shortN.json --out shortN_narration --speed 1.13 --tight --phon "Methuselah=..."
   tools/align_words.py ... ; tools/music.py ... ; tools/sfx_mix.py --events ep006s ... ; see publish.md)
"""
import json, pathlib, re, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent; EP = HERE.parent; ROOT = EP.parents[1]
B = EP / 'build'; OUT = HERE / 'out' / 'shorts'; OUT.mkdir(parents=True, exist_ok=True)
CLIP = ROOT / 'episodes/verse/ai/clip'; PILLAR = ROOT / 'deliverables/review/videos/pillars_p000_v2.mp4'
VAI = ROOT / 'episodes/verse/ai'
W, H, FPS = 1080, 1920, 30
MINSPEED = 0.85                       # verse forward-only rule: a clip may be slowed to 0.85x, never reversed or looped
def run(*a, **k): subprocess.run([str(x) for x in a], check=True, **k)
def dur(p): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(p)]))

n = sys.argv[1]; step = sys.argv[2] if len(sys.argv) > 2 else 'all'
T = json.load(open(B / f'short{n}_narration_timings.json')); END = T['duration']
SB = {b['id']: b for b in T['beats']}
def s(bid, i=0, off=0.0): return round(SB[bid]['sentences'][i]['start'] + off, 3)
def e(bid, i=-1, off=0.0): return round(SB[bid]['sentences'][i]['end'] + off, 3)

# ---- picture plans: (start, kind, source, opts); a shot runs to the next one's start, the last to the end.
#  kinds: 'v' clip episodes/verse/ai/clip/ID.mp4 (opts: ss = in point, m = mirror, use = usable seconds); 'p' p000 pillars from ss;
#         'x' plain dark frame under an opaque panel drawn by the overlay.
if n == '1':
    CUTS = {'list': s('h2', 0, -0.2), 'pillarE': s('h3', 0, 0.5), 'dissolve': s('h3', 1, 1.45), 'heb': s('h4', 0, -0.15),
            'pillarM': s('h5', 0, -0.2), 'walk': s('h6', 0, 0.25)}
    SHOTS = [(0.0, 'v', 'g5', {}),                       # old man walking the hills (Enoch stand-in), hook title over it
             (CUTS['list'], 'x', 'list', {}),            # Genesis 5 list: "THEN HE DIED" stamps
             (CUTS['pillarE'], 'p', 'enoch', {'ss': 5.95, 'use': 1.9}),   # pillar glide onto ENOCH 365 (5.95-7.85 s: Enoch's pillar only) "GOD TOOK HIM"
             (CUTS['dissolve'], 'x', 'dissolve', {}),    # "he was not found": the portrait dissolves into light
             (CUTS['heb'], 'v', 'w2', {}),               # a scribe reading a scroll: "Hebrews says"
             (CUTS['pillarM'], 'p', 'methuselah', {'ss': 17.5}),   # Methuselah's pillar rises to 969
             (CUTS['walk'], 'v', 'r8', {})]              # a man walking into the sunrise; end card over it
    HL = r'^(eight|genesis|died|enoch|walked|god|took|taken|death|methuselah|longest|walk|nine|hundred|thirty|sixty-nine|years)$'
else:
    CUTS = {'grave': s('h2', 0, -0.2), 'mount': s('h3', 0, -0.17), 'elijah': s('h3', 0, 2.65), 'verdict': s('h4', 0, -0.2),
            'pillar': e('h4', 1, 0.1), 'x6': s('h4', 2, 2.04), 'x7': s('h5', 0, -0.03), 'walk': s('h5', 1, -0.05)}
    SHOTS = [(0.0, 'v', 'x2', {}),                       # Moses, close, from frame 0, hook title over it
             (CUTS['grave'], 'v', 'x5', {}),             # Moses seated: DEU 34:6 card
             (CUTS['mount'], 'v', 'm1', {}),             # Jesus walking with disciples
             (CUTS['elijah'], 'v', 'r1', {}),            # Elijah close-up: MAT 17:3 label
             (CUTS['verdict'], 'x', 'verdict', {}),      # claim -> verse -> verdict (DEU 34:5)
             (CUTS['pillar'], 'p', 'moses', {'ss': 0.0, 'use': 1.85}),    # Moses 120 YEARS (0-1.85 s: Moses' pillar only), DEUTERONOMY 34:7
             (CUTS['x6'], 'v', 'x6', {}),
             (CUTS['x7'], 'v', 'x7', {}),
             (CUTS['walk'], 'v', 'r8', {})]              # Elijah from behind into the sunrise: "who was taken"; end card
    HL = r'^(moses|never|died|grave|tomb|elijah|jesus|plainly|moab|hundred|twenty|mystery|death|taken|dying)$'
OFF = round(T['beats'][-1]['start'] - 0.35, 3)          # end card dissolves in here (as verse finish.sh)
LAST_MOVE = (1.0, 1.07)                                  # END_DRIFT-like slow push-in on the shot under the end card

def plan():
    out = []
    for i, (t, kind, src, o) in enumerate(SHOTS):
        t1 = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
        out.append((i, t, t1, kind, src, o))
    return out

def fill(fg_src_w, fg_src_h):
    return f'scale={2*W}:{2*H}:force_original_aspect_ratio=increase:flags=lanczos,crop={2*W}:{2*H},setsar=1'

def shot(i, t0, t1, kind, src, o):
    nf = round(t1 * FPS) - round(t0 * FPS); d = nf / FPS; out = OUT / f's{n}_{i:02d}_{src}.mp4'
    enc = ['-frames:v', nf, '-an', '-c:v', 'libx264', '-preset', 'medium', '-crf', '15', '-pix_fmt', 'yuv420p', '-r', FPS]
    if kind == 'x':
        run('ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'color=c=0x0b1022:s={W}x{H}:r={FPS}', *enc, out)
        return out, f'panel {d:.2f} s'
    path = PILLAR if kind == 'p' else CLIP / f'{src}.mp4'; ss = o.get('ss', 0.0)
    L = min(dur(path) - ss - 0.06, o.get('use', 99)); sp = min(1.0, L / d)
    if sp < MINSPEED - 1e-6: raise SystemExit(f'shot {i} {src}: {d:.2f} s needs {sp:.3f}x of a {L:.2f} s source (min {MINSPEED}); no freeze/loop allowed')
    # slowed clips are frame-blended to 30 fps (as verse SPEED); the pillars' fast camera ghosts when blended, so they
    # repeat frames instead (at >= 0.85x, one repeat in ~7 frames)
    tf = (f'setpts=(PTS-STARTPTS)/{sp:.5f},' + ('fps=' if kind == 'p' else 'framerate=fps=') + str(FPS)) if sp < 0.999 else f'setpts=PTS-STARTPTS,fps={FPS}'
    if kind == 'p':                  # header (title text) cropped off; scaled to fill the frame
        base = 'crop=1080:1400:0:520,scale=1482:1920:flags=lanczos,crop=1080:1920,scale=2160:3840:flags=lanczos,setsar=1'
        z0, z1 = 1.0, 1.03
    else:
        base = fill(716, 1284) + (',hflip' if o.get('m') else '')
        z0, z1 = 1.04, 1.07          # starts slightly in (hides clip edge artifacts), as verse CLIPMOVE
    if i == len(SHOTS) - 1: z0, z1 = z0, z1 + 0.03
    p = f'(0.5-0.5*cos(PI*on/{max(1, nf - 1)}))'; z = f'({z0}+({z1}-{z0})*{p})'
    zp = f"zoompan=z='{z}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s={W}x{H}:fps={FPS}"
    run('ffmpeg', '-v', 'error', '-y', '-ss', f'{ss:.3f}', '-i', path, '-vf', f'{tf},{base},{zp},setsar=1', *enc, out)
    got = int(subprocess.check_output(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v', '-show_entries', 'stream=nb_read_frames', '-of', 'csv=p=0', str(out)]))
    if got < nf: raise SystemExit(f'shot {i} {src}: source ran out ({got} of {nf} frames)')
    return out, f'{"pillars" if kind == "p" else "clip"} {ss:.2f}-{ss + d * sp:.2f} s at {sp:.3f}x'

def words():
    Wd = json.load(open(B / f'short{n}_words.json'))
    for w in Wd: w['hl'] = bool(re.search(HL, w['w'].lower().strip('.,!?:;\'"“”’‘')))
    json.dump({'words': Wd, 'cuts': CUTS, 'off': OFF}, open(B / f'short{n}_extra.json', 'w'))
    print(n, len(Wd), 'words,', sum(w['hl'] for w in Wd), 'highlighted; cuts', CUTS)

def track():
    files, log = [], []
    for i, t0, t1, kind, src, o in plan():
        f, how = shot(i, t0, t1, kind, src, o); files.append(f); log.append((i, t0, t1, kind, src, how))
        print(f'{i:2d} {t0:6.2f}-{t1:6.2f} {kind} {src:10} {how}', flush=True)
    (OUT / f's{n}_track.txt').write_text(''.join(f"file '{f}'\n" for f in files))
    run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', OUT / f's{n}_track.txt', '-c', 'copy', OUT / f's{n}_track.mp4')
    json.dump([dict(i=i, t0=t0, t1=t1, kind=k, src=sr, how=h) for i, t0, t1, k, sr, h in log], open(OUT / f's{n}_plan.json', 'w'), indent=1)
    print('track', dur(OUT / f's{n}_track.mp4'), 'expected', END)

def finish():
    v = f'short{n}'
    (OUT / f'_{v}_scenes.js').write_text((VAI / 'verse_common.js').read_text() + (HERE / 'short_panels.js').read_text() + (HERE / f'{v}_overlay.js').read_text())
    ov = OUT / f'{v}_overlay.mov'
    with open(HERE / f'{v}_overlay.log', 'w') as lg:
        run('node', 'engine/render.js', '--scenes', f'../episodes/ep006/ai/out/shorts/_{v}_scenes.js', '--timings', f'episodes/ep006/build/{v}_narration_timings.json',
            '--extra', f'episodes/ep006/build/{v}_extra.json', '--w', W, '--h', H, '--alpha', 1, '--workers', 4, '--out', ov, cwd=ROOT, stdout=lg, stderr=subprocess.STDOUT)
    L = dur(B / f'{v}_mix.wav'); ED = round(L - OFF + 0.3, 3); trk = OUT / f's{n}_track.mp4'
    run('ffmpeg', '-v', 'error', '-y', '-i', trk, '-i', ov, '-filter_complex', '[0:v][1:v]overlay=format=auto,format=yuv420p[v]', '-map', '[v]', '-c:v', 'libx264', '-crf', '15', '-preset', 'medium', '-t', L, OUT / f'{v}_main.mp4')
    # end card (verse LIVE_END + END_DRIFT): the card's text over the live end of the track, blurred and dimmed, slow push-in
    ec = OUT / f'endcard_{v}_alpha.mov'
    run('node', VAI / 'endcard.js', f'e6{n}', 'Genesis 5' if n == '1' else 'Deuteronomy 34', ED, stdout=subprocess.DEVNULL,
        env={**__import__('os').environ, 'ENDCARD_ALPHA': '1', 'ENDCARD_SPEC': str(EP / f'{v}.json'), 'ENDCARD_OUT': str(ec)})
    dz = f",scale=2160:3840,zoompan=z='1+0.07*on/{round(ED * 30)}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x1920:fps=30"
    run('ffmpeg', '-v', 'error', '-y', '-ss', OFF, '-i', trk, '-i', ec, '-filter_complex',
        f'[0:v]scale=1210:2152,crop=1080:1920,gblur=sigma=18,colorchannelmixer=rr=.42:gg=.42:bb=.42{dz}[b];[b][1:v]overlay=format=auto,format=yuv420p[v]',
        '-map', '[v]', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', '-t', ED, OUT / f'endcard_{v}.mp4')
    final = ROOT / f'deliverables/review/videos/ep006_short{n}_v1.mp4'
    run('ffmpeg', '-v', 'error', '-y', '-i', OUT / f'{v}_main.mp4', '-i', OUT / f'endcard_{v}.mp4', '-i', B / f'{v}_mix.wav', '-filter_complex',
        f'[0:v]settb=AVTB,fps=30[a];[1:v]settb=AVTB,fps=30[b];[a][b]xfade=transition=fade:duration=0.5:offset={OFF},format=yuv420p[v]',
        '-map', '[v]', '-map', '2:a', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', L, '-movflags', '+faststart', final)
    print(final, dur(final))

if step in ('words', 'all'): words()
if step in ('track', 'all'): track()
if step in ('finish', 'all'): finish()
if step == 'plan':
    for p in plan(): print(p)
