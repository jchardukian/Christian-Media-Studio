#!/usr/bin/env python3
"""QC of an ep006 spin-off Short -> episodes/ep006/qc_shortN.json + contact sheet episodes/ep006/shortN_contact.jpg.
Checks: decode errors; freezedetect (n=-60dB:d=1); loudness/true peak (ebur128); scripture gate; chime count (sfx_mix
--count_only); ASR of the final audio (short_asr.py, faster-whisper); and a motion audit by the method of
episodes/verse/ai/audit_motion.py (its edit-mode frame checks, run here on the finished video, overlay included, since the
graphics panels are part of the picture): every shot in the plan is a moving clip, the pillars footage or an animated
panel (no still picture kinds), clip speed 0.85-1 forward only; frozen runs >= 0.3 s (mean |frame diff| < 0.08 on a
72x128 grey proxy); frames repeating an earlier frame (reversed/looped footage); the longest low-motion run (< 0.15),
reported for the first 10 s and after. usage: short_qc.py N"""
import json, pathlib, re, subprocess, sys, hashlib
import numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = pathlib.Path(__file__).resolve().parent; EP = HERE.parent; ROOT = EP.parents[1]
n = sys.argv[1]; V = ROOT / f'deliverables/review/videos/ep006_short{n}_v1.mp4'
def sh(*a, **k): return subprocess.run([str(x) for x in a], capture_output=True, text=True, **k)
dur = float(sh('ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', V).stdout)
st = json.loads(sh('ffprobe', '-v', 'error', '-show_entries', 'stream=codec_name,width,height,r_frame_rate,sample_rate', '-of', 'json', V).stdout)['streams']
dec = [l for l in sh('ffmpeg', '-v', 'error', '-i', V, '-f', 'null', '-').stderr.splitlines() if l.strip()]
fz = sh('ffmpeg', '-i', V, '-vf', 'freezedetect=n=-60dB:d=1', '-map', '0:v', '-f', 'null', '-').stderr
freezes = re.findall(r'freeze_start: ([\d.]+)', fz)
eb = sh('ffmpeg', '-i', V, '-af', 'ebur128=peak=true', '-f', 'null', '-').stderr.split('Summary:')[-1]
I = float(re.search(r'I:\s+(-?[\d.]+) LUFS', eb).group(1)); TP = float(re.search(r'Peak:\s+(-?[\d.]+) dBFS', eb).group(1))
gate = sh('python3', 'tools/scripture.py', f'episodes/ep006/short{n}.json', cwd=ROOT).stdout.strip()
ch = sh('python3', 'tools/sfx_mix.py', 'episodes/ep006', '--events', 'ep006s', '--timings', f'short{n}_narration_timings.json', '--max_chimes', '2', '--count_only', cwd=ROOT).stdout.strip()
# ASR of the final audio (narration + music + sfx)
wav = HERE / 'out' / 'shorts' / f'final{n}.wav'; sh('ffmpeg', '-v', 'error', '-y', '-i', V, '-ac', '1', '-ar', '16000', wav)
asr = json.loads(sh('python3', HERE / 'short_asr.py', n, wav).stdout)
# motion
plan = json.load(open(HERE / 'out' / 'shorts' / f's{n}_plan.json')); bad = []
for p in plan:
    if p['kind'] not in ('v', 'p', 'x'): bad.append(f"shot {p['i']}: kind {p['kind']}")
    m = re.search(r'at ([\d.]+)x', p['how'])
    if m and not 0.85 - 1e-3 <= float(m.group(1)) <= 1.0: bad.append(f"shot {p['i']}: speed {m.group(1)}")
raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', str(V), '-vf', 'scale=72:128,format=gray', '-f', 'rawvideo', '-'])
F = np.frombuffer(raw, np.uint8).reshape(-1, 128, 72).astype(np.float32); nf = len(F)
d = np.abs(np.diff(F, axis=0)).mean((1, 2))
def runs(th, lo=0, hi=None):
    hi = hi or len(d); out, r0 = [], None
    for k in range(lo, hi):
        if d[k] < th: r0 = k if r0 is None else r0
        else:
            if r0 is not None: out.append((r0 / 30, k / 30))
            r0 = None
    if r0 is not None: out.append((r0 / 30, hi / 30))
    return out
frozen = [r for r in runs(0.08) if r[1] - r[0] >= 0.3]
for a, b in frozen: bad.append(f'frozen {a:.2f}-{b:.2f} s')
rep = 0
for k in range(12, nf):
    mm = np.abs(F[max(0, k - 400):k - 9] - F[k]).mean((1, 2)).min(); r10 = np.abs(F[k - 10] - F[k]).mean()
    if mm < 0.6 and mm < 0.3 * r10: rep += 1
if rep: bad.append(f'{rep} frames repeat an earlier frame')
low_hook = max([b - a for a, b in runs(0.15, 0, 300)] + [0]); low_after = runs(0.15, 300)
la = max(low_after, key=lambda r: r[1] - r[0]) if low_after else (0, 0)
if la[1] - la[0] > 5: bad.append(f'low motion {la[0]:.2f}-{la[1]:.2f} s')
motion = {'method': 'audit_motion.py edit-mode frame checks on the final video (72x128 grey proxy)', 'shots': plan,
          'frozen_runs_ge_0.3s': len(frozen), 'repeated_frames': rep, 'min_frame_change': round(float(d.min()), 3),
          'first_10s_longest_low_motion_s': round(low_hook, 2), 'after_10s_longest_low_motion_s': round(la[1] - la[0], 2),
          'after_10s_longest_low_motion_at': [round(la[0], 2), round(la[1], 2)], 'violations': bad}
# contact sheet: a frame every 2 s plus the last
ts = [t for t in range(0, int(dur) + 1, 2) if t < dur - 0.2] + [round(dur - 0.2, 1)]
tw, th, cols = 270, 480, 6; rows = -(-len(ts) // cols)
sheet = Image.new('RGB', (cols * tw, rows * (th + 30)), '#111'); dr = ImageDraw.Draw(sheet)
f = ImageFont.truetype(str(ROOT / 'assets/fonts/Nunito[wght].ttf'), 22); tmp = HERE / 'out' / 'shorts' / '_cs.png'
for i, t in enumerate(ts):
    sh('ffmpeg', '-v', 'error', '-y', '-ss', t, '-i', V, '-frames:v', 1, tmp)
    x, y = (i % cols) * tw, (i // cols) * (th + 30); sheet.paste(Image.open(tmp).resize((tw, th)), (x, y + 30))
    dr.text((x + 6, y + 3), f'short{n}  {t:.1f} s', fill='#f2c14e', font=f)
cs = EP / f'short{n}_contact.jpg'; sheet.save(cs, quality=88)
qc = {'short': f'ep006-short{n}', 'date': '2026-12-14', 'version': 'v1', 'file': str(V.relative_to(ROOT)),
      'sha256': hashlib.sha256(V.read_bytes()).hexdigest(), 'size_bytes': V.stat().st_size, 'duration_s': round(dur, 3),
      'streams': st, 'decode_errors': len(dec), 'freezes_over_1s': freezes, 'freezedetect': 'n=-60dB:d=1',
      'loudness_lufs': I, 'true_peak_dbtp': TP, 'scripture_gate': gate, 'chimes': ch, 'asr_final_audio': {k: asr[k] for k in ('script_words', 'matched', 'pct', 'differences', 'heard')},
      'motion_audit': motion, 'contact_sheet': str(cs.relative_to(ROOT)), 'cost_usd': 0}
json.dump(qc, open(EP / f'qc_short{n}.json', 'w'), indent=1)
print(json.dumps({k: qc[k] for k in ('duration_s', 'decode_errors', 'freezes_over_1s', 'loudness_lufs', 'true_peak_dbtp', 'scripture_gate', 'chimes')}, indent=1))
print('asr', asr['pct'], asr['differences']); print('motion', {k: v for k, v in motion.items() if k != 'shots'})
