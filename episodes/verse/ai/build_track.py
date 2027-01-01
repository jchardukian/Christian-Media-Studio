#!/usr/bin/env python3
"""Assemble a verse Short's picture (1080x1920), adapted from ep004's build_track.py + build_short_n.py: clips at 1x with
one smooth camera drift, ping-pong (forward then backward) where a slot is longer than a clip, PPLOOP = ping-pong twice,
QC trims (CLIPMAX), 0.4 s dissolves between shots. usage: build_track.py N   (N = 1 to 8)
v007/v008 (2026-12-09, opt-in through shots.EDIT): a forward-only edit with hard cuts instead (edit_plan / build_edit): no
ping-pong, no loop, no held picture, no last-frame tail; a clip may be slowed (frame-blended) but never reversed.
VSUF=_h (opt-in, hook re-edits 2026-12-22): plan on build/v00N_h_narration_timings.json with the re-timed shot list
shots.VARIANT[(N, "_h")] and write out/vN_h_track.mp4; without VSUF every Short builds exactly as before.
VSUF=_s (opt-in, ~20 s cuts of v012/v013, 2026-12-23): an EDIT Short with shots.VARIANT[(N, "_s")] builds that forward-only
edit list (build_edit, same rules) on build/v01N_s_narration_timings.json; its intermediates and out/vN_s_track.mp4 carry the
suffix, so EDIT[N] and its files are untouched.
VSUF=_f (opt-in, first-frame re-edits v030-v032, 2026-12-25): the same mechanism with shots.VARIANT[(N, "_f")] and MOVE_EP
(N_f, clip, clip start) punch-ins on the opener."""
import json, os, pathlib, subprocess, sys
import shots
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[2]
B = ROOT / 'episodes/verse/build'; OUT = HERE / 'out'; OUT.mkdir(exist_ok=True)
FPS, XF, W, H = 30, 0.4, 1080, 1920
VSUF = os.environ.get('VSUF', '')
TIM = lambda n: B / f'v{int(n):03d}{VSUF}_narration_timings.json'
def run(*a): subprocess.run([str(x) for x in a], check=True)
def dur(p): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(p)]))

byid = {s[0]: s for v in shots.ALL.values() for s in v}
base = lambda sid: sid.split('@')[0]
NOPP = {'a1', 'f2', 'h1b', 'h1b@tail', 'h3', 'k1', 'k3b'}   # a1: the exiles take small steps toward the gate; f2: the army marches;
                                     # v007 h1b/h3 and v008 k1/k3b: one-way actions (gesture, head shake, plea, the touch); never played backward
PPLOOP = {'a2', 'a3', 'b4', 'c2', 'c4', 'd2', 'd3', 'd4', 'e4', 'f3', 'f4', 'h4', 'k2', 'k4'}   # ping-pong twice: slots of 8-20 s (mostly under scripture cards)
CLIPFIRST = {'b1'}                   # hook shot: clip first, so the short last-frame hold falls after 10 s
CLIPMAX, CLIPSTART = {}, {'h1b@tail': 1.44}   # d3 take 1 grew a third arm from ~2.7 s (was trimmed to 2.3 s); retaken 2026-12-08, take 2 clean for all 5 s
                                     # h1b@tail: h1b's last 3.6 s (David glances back at Eliab, then turns to the soldiers)
XFD = {'f2': 1 / 30}                 # v006: hard cut (one frame) from the still lake to the army, on "loud" (review)
SPEED = {'k3b': 0.85}                 # v008 k3b (the touch) is forward only for ~5.9 s: slowed to 0.85x rather than reversed (script)
STILLMAX = 5.0
CLIPMOVE = ('gentle', 1.04, 1.07, .5, .5, .5, .5)                  # starts slightly in: hides edge artifacts
# opt-in per-Short framing (2026-12-13): (short, clip) -> move, for one re-cut only (other Shorts keep MOVE / CLIPMOVE).
# v016: 'Twelve scouts' must not show a countable crowd of more than twelve men, so j2 is framed tight on a few walkers.
MOVE_EP = {('16', 'j2'): ('gentle', 1.75, 1.85, .5, .62, .5, .58),
           ('20', 'q4'): ('gentle', 1.10, 1.12, .5, .45, .5, .45),   # v020: light floor band in the bottom ~8% of q4 / ~3% of q7 framed out
           ('20', 'q7'): ('gentle', 1.07, 1.09, .5, .46, .5, .46),
           ('28', 'el6'): ('gentle', 1.25, 1.32, .5, .60, .5, .60),   # v028 el6: framed low so a shooting star across the top of the take-2 sky is never on screen; visible push-in
           # opt-in per shot (short+VSUF, clip, clip start s), 2026-12-23: v013_s's first t7 shot (clip 0-1.20 s) is framed wide so
           # the floating iron head (x ~0.63-0.70) stays on screen under "made the iron float"; the staff's ax head grows only
           # from ~1.8 s, so MOVE['t7'] (the 1.5x push-in) still frames the later t7 shot as in v013
           ('13_s', 't7', 0.0): ('gentle', 1.08, 1.14, .55, .60, .58, .62),
           # first-frame re-edits (VSUF=_f, 2026-12-25): v030_f opens punched in on the angry man's face and raised fist (ey1),
           # face at ~0.4 of the frame height so the hook title (y 1250) sits on his chest, not his face
           ('30_f', 'ey1', 0.0): ('gentle', 1.60, 1.68, .55, .43, .55, .43),
           # v032_f opens on ca2 (Elijah shouting, hand cupped to his mouth) as a face close-up; its later segment keeps CLIPMOVE
           ('32_f', 'ca2', 0.0): ('gentle', 1.88, 1.95, .53, .47, .53, .47),
           # v031_f: mo1 (coins spilling) framed on the man's face and hands rather than the whole table
           ('31_f', 'mo1', 0.0): ('gentle', 1.45, 1.50, .5, .40, .5, .40),
           # v033-v036 (2026-12-26): the dedicated close-up openers framed a little tighter and lower in the clip, so the face
           # sits above the hook title (y 1250) instead of behind it (rf1 eyes ~0.43 -> ~0.37 of the frame; zc1 ~0.55 -> ~0.44)
           ('33', 'rf1'): ('gentle', 1.12, 1.15, .5, .56, .5, .56),
           ('35', 'zc1'): ('gentle', 1.25, 1.28, .5, .62, .5, .62),
           # v037 (2027-01-01): ar1 came back as a medium shot of the marching soldier; punched in on his face and torch with the
           # armed crowd still behind him, face at ~0.38 of the frame height so the hook title (y 1250) sits on his chest
           ('37', 'ar1'): ('gentle', 1.45, 1.52, .5, .49, .5, .49),
           # v038 wt5: a dark-haired head (reads as a boy, not the woman in her head-covering) fills the bottom ~15% of the clip;
           # framed high so it stays out and Jesus looks down at the kneeling woman off-frame (wt4)
           ('38', 'wt5'): ('gentle', 1.33, 1.36, .5, .36, .5, .36)}
MOVE = {'c4': ('gentle', 1.07, 1.10, .5, .47, .5, .47), 'g4': ('gentle', 1.25, 1.28, .5, .42, .5, .42),
        'x2': ('gentle', 1.10, 1.13, .56, .5, .56, .5),
        't7': ('gentle', 1.50, 1.53, .35, .62, .35, .62),   # v013 t7: Elisha's staff grows an ax head from ~1.8 s (top right); the push-in on the young prophet keeps it out   # x2: framed right, keeps a brief glow at the left edge (the bush off frame) out   # g4: keeps the legs (trousers at the clip's end) out of frame            # c4: QC, painted paper wash on the bottom 2.6% of the frame
        'n7': ('gentle', 1.12, 1.14, .5, .56, .5, .56)}   # v015 n7: a bright star drifts in at the very top from ~1.5 s (Luke 2 has no star); framed low, it stays out

def src(sid):
    b = base(sid); k = byid[b][2]
    if k.startswith('reuse:'):
        e, r = k.split(':')[1].split('.', 1); lib = ROOT / 'episodes' / e / 'ai'
        return lib / 'img' / f'{r}.png', lib / 'clip' / f'{r}.mp4', True
    return HERE / 'img' / f'{b}.png', HERE / 'clip' / f'{b}.mp4', False

def segs(sid, d):
    """[(kind, seconds)] for a shot of length d: still hold, clip (pp / loop), last-frame tail."""
    img, clip, _ = src(sid)
    cd0 = min(dur(clip) - CLIPSTART.get(sid, 0.0), CLIPMAX.get(sid, 99)) / SPEED.get(sid, 1.0); pp = sid not in NOPP and d > cd0 + 0.04
    cd = min((4 if sid in PPLOOP else 2) * cd0 if pp else cd0, d); hold = max(0.0, d - cd)
    tail = hold / 2 if hold > STILLMAX else 0.0; hold -= tail
    if sid in CLIPFIRST: tail, hold = tail + hold, 0.0
    return cd0, pp, cd, hold, tail

def plan(n):
    """Shots in order; each runs from its cut time to the next cut (+XF for the 0.4 s dissolve); the last runs to the end."""
    T = json.load(open(TIM(n))); END = T['duration']
    sh = getattr(shots, 'VARIANT', {}).get((n, VSUF)) or shots.SEQ.get(n, shots.ALL[n]); cuts = [0.0] + [s[1] for s in sh[1:]]
    return [(s[0], cuts[i], (cuts[i + 1] + XFD.get(sh[i + 1][0], XF)) if i + 1 < len(sh) else END) for i, s in enumerate(sh)]

def shot_video(sid, d, out):
    img, clip, flip = src(sid); n = round(d * FPS); tmp = OUT / 'tmp'; tmp.mkdir(exist_ok=True); parts = []
    vf = f'scale={2*W}:{2*H}:force_original_aspect_ratio=increase:flags=lanczos,crop={2*W}:{2*H},setsar=1,fps=30' + (',hflip' if flip else '')
    cd0, pp, cd, hold, tail = segs(sid, d); ss = CLIPSTART.get(sid, 0.0)
    if sid in SPEED:                 # slowed clip: frame-blended to 30 fps so the slow-down doesn't judder
        run('ffmpeg', '-v', 'error', '-y', '-ss', f'{ss:.3f}', '-i', clip, '-vf', f'setpts=PTS/{SPEED[sid]},framerate=fps=30', '-an', '-c:v', 'libx264', '-crf', '14', '-pix_fmt', 'yuv420p', tmp / f'{sid}_sp.mp4')
        clip, ss = tmp / f'{sid}_sp.mp4', 0.0
    if hold > 0.04:
        run('ffmpeg', '-v', 'error', '-y', '-loop', '1', '-t', f'{hold:.3f}', '-i', img, '-vf', vf, '-c:v', 'libx264', '-crf', '14', '-pix_fmt', 'yuv420p', tmp / f'{sid}_h.mp4'); parts.append(tmp / f'{sid}_h.mp4')
    if pp:
        run('ffmpeg', '-v', 'error', '-y', '-ss', f'{ss:.3f}', '-t', f'{cd0:.3f}', '-i', clip, '-filter_complex', '[0:v]fps=30,split[f][r];[r]reverse,trim=start_frame=1[rv];[f][rv]concat=n=2:v=1[o]', '-map', '[o]', '-an', '-c:v', 'libx264', '-crf', '14', '-pix_fmt', 'yuv420p', tmp / f'{sid}_pp.mp4')
        clip, ss = tmp / f'{sid}_pp.mp4', 0.0
        if sid in PPLOOP:
            (tmp / f'{sid}_pp2.txt').write_text(f"file '{sid}_pp.mp4'\nfile '{sid}_pp.mp4'\n")
            run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', tmp / f'{sid}_pp2.txt', '-c', 'copy', tmp / f'{sid}_pp2.mp4'); clip = tmp / f'{sid}_pp2.mp4'
    run('ffmpeg', '-v', 'error', '-y', '-ss', f'{ss:.3f}', '-t', f'{cd:.3f}', '-i', clip, '-vf', vf, '-an', '-c:v', 'libx264', '-crf', '14', '-pix_fmt', 'yuv420p', tmp / f'{sid}_c.mp4'); parts.append(tmp / f'{sid}_c.mp4')
    if tail > 0.04:
        run('ffmpeg', '-v', 'error', '-y', '-sseof', '-0.1', '-i', tmp / f'{sid}_c.mp4', '-frames:v', '1', '-update', '1', tmp / f'{sid}_last.png')
        run('ffmpeg', '-v', 'error', '-y', '-loop', '1', '-t', f'{tail:.3f}', '-i', tmp / f'{sid}_last.png', '-vf', 'fps=30,setsar=1', '-c:v', 'libx264', '-crf', '14', '-pix_fmt', 'yuv420p', tmp / f'{sid}_t.mp4'); parts.append(tmp / f'{sid}_t.mp4')
    (tmp / f'{sid}.txt').write_text(''.join(f"file '{p.name}'\n" for p in parts))
    run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', tmp / f'{sid}.txt', '-c', 'copy', tmp / f'{sid}_raw.mp4')
    _, z0, z1, x0, y0, x1, y1 = MOVE.get(sid, CLIPMOVE)
    p = f'(0.5-0.5*cos(PI*on/{max(1, n - 1)}))'
    z = f'({z0}+({z1}-{z0})*{p})'; cx = f'({x0}+({x1}-{x0})*{p})'; cy = f'({y0}+({y1}-{y0})*{p})'
    zp = f"zoompan=z='{z}':x='max(0,min(iw-iw/zoom,{cx}*iw-iw/zoom/2))':y='max(0,min(ih-ih/zoom,{cy}*ih-ih/zoom/2))':d=1:s={W}x{H}:fps={FPS}"
    run('ffmpeg', '-v', 'error', '-y', '-i', tmp / f'{sid}_raw.mp4', '-vf', f'{zp},tpad=stop_mode=clone:stop_duration=2,setsar=1', '-frames:v', n, '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', out)

def edit_plan(n):
    """shots.EDIT[n] -> [(clip id, t0, t1, clip in s, speed, cont)]; the last entry runs to the end of the narration."""
    T = json.load(open(TIM(n))); END = T['duration']; E = (VSUF and shots.VARIANT.get((n, VSUF))) or shots.EDIT[n]; out = []
    for i, e in enumerate(E):
        t0, cid, cin, sp = e[:4]; t1 = E[i + 1][0] if i + 1 < len(E) else END
        out.append((cid, t0, t1, cin, sp, len(e) > 4 and e[4]))
    return out

def build_edit(n):
    """Forward-only edit: every frame comes from a clip playing forward (speed <= 1), hard cuts on frame boundaries. A shot
    that runs out of clip frames is an error (never padded with a frozen frame)."""
    tmp = OUT / 'tmp'; tmp.mkdir(exist_ok=True); pl = edit_plan(n); groups = []
    for e in pl:
        if e[5]: groups[-1].append(e)
        else: groups.append([e])
    vf0 = f'scale={2*W}:{2*H}:force_original_aspect_ratio=increase:flags=lanczos,crop={2*W}:{2*H},setsar=1'
    files = []
    for gi, g in enumerate(groups):
        parts = []
        for j, (cid, t0, t1, cin, sp, cont) in enumerate(g):
            nf = round(t1 * FPS) - round(t0 * FPS); clip = src(cid)[1]; part = tmp / f'v{n}{VSUF}_e{gi}_{j}.mp4'
            if sp == 0:              # opt-in end-card hold (v012/v013 2026-12-10): repeat the previous segment's last frame;
                # audit_motion.py allows it only as the last entry, under the blurred live end card (LIVE_END), at most 3 s
                assert cont and j and parts, 'a hold must continue the previous segment of the same shot'
                run('ffmpeg', '-v', 'error', '-y', '-sseof', '-0.2', '-i', parts[-1], '-update', '1', '-frames:v', 1, tmp / f'v{n}{VSUF}_e{gi}_{j}_last.png')
                run('ffmpeg', '-v', 'error', '-y', '-loop', '1', '-i', tmp / f'v{n}{VSUF}_e{gi}_{j}_last.png', '-vf', f'fps={FPS},setsar=1', '-frames:v', nf, '-an', '-c:v', 'libx264', '-crf', '14', '-pix_fmt', 'yuv420p', part)
                print(f'  {cid:4} {t0:6.2f}-{t1:6.2f}  hold of the last frame under the end card', flush=True); parts.append(part); continue
            tf = f'setpts=(PTS-STARTPTS)/{sp},framerate=fps={FPS}' if sp != 1 else f'setpts=PTS-STARTPTS,fps={FPS}'
            run('ffmpeg', '-v', 'error', '-y', '-ss', f'{cin:.3f}', '-i', clip, '-vf', f'{tf},{vf0}', '-frames:v', nf, '-an', '-c:v', 'libx264', '-crf', '14', '-pix_fmt', 'yuv420p', part)
            got = int(subprocess.check_output(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v', '-show_entries', 'stream=nb_read_frames', '-of', 'csv=p=0', str(part)]))
            if got < nf: raise SystemExit(f'{cid} @ {t0:.2f}: clip runs out ({got} of {nf} frames); no freeze padding allowed')
            print(f'  {cid:4} {t0:6.2f}-{t1:6.2f}  clip {cin:.2f}-{cin + (t1 - t0) * sp:.2f} s at {sp}x', flush=True); parts.append(part)
        (tmp / f'v{n}{VSUF}_e{gi}.txt').write_text(''.join(f"file '{p.name}'\n" for p in parts))
        run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', tmp / f'v{n}{VSUF}_e{gi}.txt', '-c', 'copy', tmp / f'v{n}{VSUF}_e{gi}_raw.mp4')
        nfr = sum(round(e[2] * FPS) - round(e[1] * FPS) for e in g)
        _, z0, z1, x0, y0, x1, y1 = MOVE_EP.get((n + VSUF, g[0][0], g[0][3]), MOVE_EP.get((n, g[0][0]), MOVE.get(g[0][0], CLIPMOVE)))
        pz = f'(0.5-0.5*cos(PI*on/{max(1, nfr - 1)}))'
        z = f'({z0}+({z1}-{z0})*{pz})'; cx = f'({x0}+({x1}-{x0})*{pz})'; cy = f'({y0}+({y1}-{y0})*{pz})'
        zp = f"zoompan=z='{z}':x='max(0,min(iw-iw/zoom,{cx}*iw-iw/zoom/2))':y='max(0,min(ih-ih/zoom,{cy}*ih-ih/zoom/2))':d=1:s={W}x{H}:fps={FPS}"
        f = OUT / f'v{n}{VSUF}_shot{gi:02d}_{g[0][0]}.mp4'
        run('ffmpeg', '-v', 'error', '-y', '-i', tmp / f'v{n}{VSUF}_e{gi}_raw.mp4', '-vf', f'{zp},setsar=1', '-frames:v', nfr, '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', f); files.append(f)
    (tmp / f'v{n}{VSUF}_track.txt').write_text(''.join(f"file '{f}'\n" for f in files))
    run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', tmp / f'v{n}{VSUF}_track.txt', '-c', 'copy', OUT / f'v{n}{VSUF}_track.mp4')
    print('track', dur(OUT / f'v{n}{VSUF}_track.mp4'))

if __name__ == '__main__' and sys.argv[1] in shots.EDIT and (not VSUF or (sys.argv[1], VSUF) in shots.VARIANT): build_edit(sys.argv[1])
elif __name__ == '__main__':
    n = sys.argv[1]; pl = plan(n); files = []
    for sid, t0, t1 in pl:
        f = OUT / f'v{n}{VSUF}_shot_{sid}.mp4'; print(sid, f'{t0:.2f}-{t1:.2f}', [round(x, 2) if isinstance(x, float) else x for x in segs(sid, t1 - t0)], flush=True)
        shot_video(sid, t1 - t0, f); files.append(f)
    inp = []; [inp.extend(['-i', f]) for f in files]; fc = []; prev = '[0:v]'
    for i in range(1, len(files)):
        lab = f'[x{i}]' if i < len(files) - 1 else '[vout]'
        fc.append(f'{prev}[{i}:v]xfade=transition=fade:duration={XFD.get(pl[i][0], XF):.4f}:offset={pl[i][1]:.3f}{lab}'); prev = lab
    run('ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', ';'.join(fc), '-map', '[vout]', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', OUT / f'v{n}{VSUF}_track.mp4')
    print('track', dur(OUT / f'v{n}{VSUF}_track.mp4'))
