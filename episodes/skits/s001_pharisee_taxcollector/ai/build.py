"""Skit s001: words + timings, voice/music/SFX mix, picture edit, caption overlay, end card, masters (YouTube + TikTok). $0 (local).
usage (from this folder): python3 build.py words|audio|picture|overlay|finish|all"""
import json, re, sys, difflib, subprocess, pathlib
import numpy as np, soundfile as sf, librosa
HERE = pathlib.Path(__file__).resolve().parent; EP = HERE.parent; ROOT = HERE.parents[3]; B = EP / 'build'; VO = B / 'vo'; CLIP = HERE / 'clip'
sys.path.insert(0, str(ROOT / 'tools')); import scripture
S = json.loads((EP / 'script.json').read_text()); BEATS = S['beats']
SR = 48000; SLAP, CHIMES = 0.30, [24.85, 44.05]   # slap lands at 0.30 s (hook clip); chimes: gate opens, Luke 18:14 card
REF = 'Luke 18:9–14'
OUT = {'yt': ROOT / 'deliverables/review/videos/skit_s001_pharisee_taxcollector.mp4', 'tt': ROOT / 'deliverables/review/videos/skit_s001_pharisee_taxcollector_tt.mp4'}
HL = r"^(fast|twice|tithes|gate|reason|tax|collector|merciful|sinner|him|fasted|tithed|mercy|good|justified|exalts|humbled|humbles|exalted)$"
# picture edit: (clip, source in-point, length, punch-in zoom). Talking shots ('t_*') are cut in sync with their line (in-point = time - T).
EDL = [('c_hook', 2.3, 1.6, 1.0), ('t_p1', None, 2.7, 1.0), ('c_gk', 1.0, 1.7, 1.0), ('t_g1', None, 1.5, 1.0),
       ('t_p2', None, 3.8, 1.0), ('t_p2', None, 3.8, 1.22), ('c_wide', 0.5, 2.0, 1.0), ('c_tc', 0.0, 1.5, 1.0),
       ('t_g2', None, 3.1, 1.0), ('t_t1', None, 3.0, 1.0), ('c_gate', 0.0, 2.5, 1.0), ('t_g3', None, 1.3, 1.0), ('c_gate', 2.5, 1.8, 1.0),
       ('t_p3', None, 4.0, 1.0), ('t_g4', None, 3.5, 1.0), ('c_pha', 0.5, 2.8, 1.0),
       ('c_gate', 4.3, 4.0, 1.0), ('c_tc', 1.5, 3.5, 1.0), ('c_pha', 3.3, 1.7, 1.0), ('c_gk', 2.7, 2.3, 1.0), ('c_gate', 8.3, 1.7, 1.0),
       ('c_wide', 2.6, 2.4, 1.0), ('c_hook', 3.9, 1.12, 1.0)]
def dur(p): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(p)]))
def text_of(b, v='yt'): return scripture.resolve(b['tiktok_text'] if v == 'tt' and 'tiktok_text' in b else b['text'])[0]
def wav_of(b, v='yt'): return VO / (b['id'] + (v if 'tiktok_text' in b else '') + '.wav')
def total(v='yt'): b = BEATS[-1]; return round(b['T'] + dur(wav_of(b, v)) + 0.9, 3)

def words():
    from faster_whisper import WhisperModel
    m = WhisperModel('small.en', device='cpu', compute_type='int8'); key = lambda w: re.sub(r'[^a-z0-9]', '', w.lower())
    W, beats = [], []
    for b in BEATS:
        y, _ = librosa.load(wav_of(b), sr=16000); onset = np.argmax(np.abs(y) > 0.02) / 16000
        hyp = [w for s in m.transcribe(y, word_timestamps=True, beam_size=5)[0] for w in s.words]
        sw = text_of(b).replace('—', ' ').split(); A = [key(w) for w in sw]; Bk = [key(w.word) for w in hyp]
        sh = max(0.0, onset - hyp[0].start); times = [None] * len(sw)
        for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(a=A, b=Bk, autojunk=False).get_opcodes():
            if tag == 'equal':
                for k in range(i2 - i1): times[i1 + k] = (hyp[j1 + k].start, hyp[j1 + k].end)
            elif j2 > j1:
                s0, e0 = hyp[j1].start, hyp[j2 - 1].end
                for k in range(i2 - i1): times[i1 + k] = (s0 + (e0 - s0) * k / (i2 - i1), s0 + (e0 - s0) * (k + 1) / (i2 - i1))
        for i in range(len(times)):
            if times[i] is None:
                prev = next((times[j] for j in range(i - 1, -1, -1) if times[j]), (onset - sh, onset - sh))
                times[i] = (prev[1], prev[1] + 0.3)
        ws = [{'w': w.strip('‘’“”').replace('’', "'"), 's': round(b['T'] + a + sh, 3), 'e': round(b['T'] + e + sh, 3)} for w, (a, e) in zip(sw, times)]
        for w in ws: w['hl'] = bool(re.search(HL, w['w'].lower().strip('.,!?:;\'"')))
        W += ws
        cards = [dict(c, display_text=c['text']) for c in b.get('cards', [])]
        beats.append({'id': b['id'], 'scene': b['scene'], 'kind': 'scripture' if cards else 'dialogue', 'start': ws[0]['s'], 'end': ws[-1]['e'],
                      'sentences': [{'text': text_of(b), 'start': ws[0]['s'], 'end': ws[-1]['e']}], 'quotes': [], 'cards': cards})
        print(b['id'], ' '.join(f"{w['w']}@{w['s']:.2f}" for w in ws))
    (B / 'timings.json').write_text(json.dumps({'voice': 'mixed', 'duration': total(), 'beats': beats}, indent=1, ensure_ascii=False))
    (B / 'extra.json').write_text(json.dumps({'words': W}))

def audio():
    import sfx_mix as X
    T = json.loads((B / 'timings.json').read_text())
    mt = {'duration': T['duration'], 'beats': [{'scene': s, 'start': st} for s, st in (('sgrab', 0.0), ('scontrast', 18.6), ('send', 24.7))]}
    (B / 'music_timings.json').write_text(json.dumps(mt))
    subprocess.run(['python3', str(ROOT / 'tools/music.py'), str(EP.relative_to(ROOT)), '--timings', 'music_timings.json', '--out', 'music.wav'], check=True, cwd=ROOT)
    for v in ('yt', 'tt'):
        L = total(v); n = int((L + 0.5) * SR); voice = np.zeros(n)
        for b in BEATS:
            y, _ = librosa.load(wav_of(b, v), sr=SR); i = int(b['T'] * SR); voice[i:i + len(y)] += y[:n - i]
        sf.write(B / f'voice_{v}.wav', voice, SR)
        sfx = np.zeros(n)
        crack = X.bp(X.rng.standard_normal(int(0.12 * SR)), 900, 5000) * np.exp(-np.arange(int(0.12 * SR)) / SR / 0.018)
        crack = crack / np.abs(crack).max() * 0.5
        for t, c, g in [(SLAP, X.thud(0.45), 1.1), (SLAP, crack, 0.9)] + [(t, X.chime(880 if k else 660), 0.9) for k, t in enumerate(CHIMES)]:
            i = int(t * SR); sfx[i:i + len(c)] += np.asarray(c)[:n - i] * g
        sf.write(B / f'sfx_{v}.wav', np.stack([sfx, sfx], 1), SR)
        fc = (f"[0:a]aformat=channel_layouts=stereo,highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120[v];[v]asplit=2[v1][vsc];"
              f"[1:a]aresample={SR},aformat=channel_layouts=stereo,volume=-15dB[m];[m][vsc]sidechaincompress=threshold=0.03:ratio=5:attack=40:release=600:makeup=1[md];"
              f"[2:a]aformat=channel_layouts=stereo[s];[v1][md][s]amix=inputs=3:normalize=0:duration=first,atrim=0:{L}[out]")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(B / f'voice_{v}.wav'), '-i', str(B / 'music.wav'), '-i', str(B / f'sfx_{v}.wav'),
                        '-filter_complex', fc, '-map', '[out]', '-ar', str(SR), str(B / f'pre_{v}.wav')], check=True)
        r = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(B / f'pre_{v}.wav'), '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
        J = json.loads(r[r.rindex('{'):])
        ln = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={J['input_i']}:measured_TP={J['input_tp']}:measured_LRA={J['input_lra']}:measured_thresh={J['input_thresh']}:offset={J['target_offset']}:linear=true"
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(B / f'pre_{v}.wav'), '-af', ln + ',alimiter=limit=0.83:level=false', '-ar', str(SR), str(B / f'mix_{v}.wav')], check=True)
        print('mix', v, L)

def picture():
    t, ins, fc = 0.0, [], []
    tstart = {b['id']: b['T'] for b in BEATS}
    for k, (c, src, ln, z) in enumerate(EDL):
        if src is None: src = round(t - tstart[c[2:]], 3)
        assert src >= 0 and src + ln <= dur(CLIP / f'{c}.mp4') + 0.05, (c, src, ln)
        ins += ['-ss', f'{src:.3f}', '-t', f'{ln + 0.1:.3f}', '-i', str(CLIP / f'{c}.mp4')]
        sc = f"scale={int(1080 * z)}:-2:flags=lanczos,crop=1080:1920:(iw-1080)/2:(ih-1920)/2.6" if z != 1 else "scale=1080:1920:flags=lanczos:force_original_aspect_ratio=increase,crop=1080:1920"
        fc.append(f"[{k}:v]fps=30,{sc},setsar=1,trim=duration={ln:.3f},setpts=PTS-STARTPTS[v{k}]"); t += ln
    L = total(); assert 0 <= L - t < 0.8, (t, L)   # the last fraction of a second (under the blurred, drifting end card) holds the last frame
    fc.append(''.join(f'[v{k}]' for k in range(len(EDL))) + f'concat=n={len(EDL)}:v=1:a=0,tpad=stop_mode=clone:stop_duration=1,format=yuv420p[v]')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fc), '-map', '[v]', '-c:v', 'libx264', '-crf', '15', '-preset', 'medium', '-t', str(L), str(B / 'track.mp4')], check=True)
    print('track', t, L)

def overlay():
    js = (ROOT / 'episodes/verse/ai/verse_common.js').read_text() + (HERE / 'overlay.js').read_text()
    (B / '_scenes.js').write_text(js)
    subprocess.run(['node', 'engine/render.js', '--scenes', str(B / '_scenes.js'), '--timings', str(B / 'timings.json'), '--extra', str(B / 'extra.json'),
                    '--w', '1080', '--h', '1920', '--alpha', '1', '--workers', '4', '--out', str(B / 'overlay.mov')], check=True, cwd=ROOT)

def finish():
    T = json.loads((B / 'timings.json').read_text()); OFF = round(T['beats'][-1]['start'] - 0.35, 3)
    spec_tt = B / 'endcard_tt.json'; spec_tt.write_text(json.dumps({'endcard': dict(S['endcard'], lines=['Follow for more', 'Bible stories'])}))
    for v in ('yt', 'tt'):
        L = total(v); ED = round(L - OFF + 0.3, 3); ec = B / f'endcard_{v}_alpha.mov'
        subprocess.run(['node', str(ROOT / 'episodes/verse/ai/endcard.js'), 's001' + v, REF, str(ED)], check=True, capture_output=True,
                       env={**__import__('os').environ, 'ENDCARD_ALPHA': '1', 'ENDCARD_NUM_NUNITO': '1', 'ENDCARD_SPEC': str(EP / 'script.json' if v == 'yt' else spec_tt), 'ENDCARD_OUT': str(ec)})
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(B / 'track.mp4'), '-i', str(B / 'overlay.mov'), '-filter_complex', '[0:v][1:v]overlay=format=auto,format=yuv420p[v]',
                        '-map', '[v]', '-c:v', 'libx264', '-crf', '15', '-t', str(L), str(B / f'main_{v}.mp4')], check=True)
        DZ = f",scale=2160:3840,zoompan=z='1+0.07*on/{round(ED * 30)}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x1920:fps=30"
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(OFF), '-i', str(B / 'track.mp4'), '-i', str(ec), '-filter_complex',
                        f"[0:v]tpad=stop_mode=clone:stop_duration=1,scale=1210:2152,crop=1080:1920,gblur=sigma=18,colorchannelmixer=rr=.42:gg=.42:bb=.42{DZ}[b];[b][1:v]overlay=format=auto,format=yuv420p[v]",
                        '-map', '[v]', '-c:v', 'libx264', '-crf', '16', '-t', str(ED), str(B / f'endcard_{v}.mp4')], check=True)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(B / f'main_{v}.mp4'), '-i', str(B / f'endcard_{v}.mp4'), '-i', str(B / f'mix_{v}.wav'), '-filter_complex',
                        f"[0:v]settb=AVTB,fps=30[a];[1:v]settb=AVTB,fps=30[b];[a][b]xfade=transition=fade:duration=0.5:offset={OFF},format=yuv420p[v]",
                        '-map', '[v]', '-map', '2:a', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-c:a', 'aac', '-b:a', '192k', '-t', str(L),
                        '-movflags', '+faststart', str(OUT[v])], check=True)
        print(v, OUT[v], dur(OUT[v]))

if __name__ == '__main__':
    for st in (['words', 'audio', 'picture', 'overlay', 'finish'] if sys.argv[1] == 'all' else sys.argv[1:]): globals()[st]()
