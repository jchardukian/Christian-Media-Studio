"""Skit s001 voices. Characters: ElevenLabs (premade voices, expressive model with audio tags; key injected by the session proxy),
two takes each (a/b), takes in ai/vo, the chosen take trimmed and padded to build/vo/<line>.wav. Narrator: Kokoro bm_george (channel voice, owner rule).
usage (from this folder): python3 voices.py eleven a|b [line ...]  |  python3 voices.py prep  |  python3 voices.py narrator"""
import json, sys, subprocess, urllib.request, pathlib
import numpy as np, soundfile as sf
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[3]; VO = HERE.parent / 'build/vo'; TAKES = HERE / 'vo'   # takes (mp3) are kept in ai/vo; trimmed wavs go to build/vo
V = {'PHA': 'pNInz6obpgDQGcFmaJgB', 'GK': 'pqHfZKP75CvOlQylNhV4', 'TC': 'iP95p4xoKVk53GoZ742B'}   # premade: Adam, Bill, Chris
LINES = json.loads((HERE.parent / 'script.json').read_text())['beats']
PICK = {'p1': 'a', 'g1': 'b', 'p2': 'a', 'g2': 'a', 't1': 'b', 'g3': 'a', 'p3': 'a', 'g4': 'b'}   # chosen takes
MIN_DUR = {'g1': 2.3, 'g3': 2.3}   # very short lines padded with silence so the talking shot holds a beat
def eleven(take, ids):
    for L in LINES:
        if L['who'] == 'NARRATOR' or (ids and L['id'] not in ids): continue
        body = {'text': L['tts'], 'model_id': 'eleven_v3', 'voice_settings': {'stability': 0.5, 'similarity_boost': 0.8}}
        r = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{V[L['who']]}?output_format=mp3_44100_128",
                                   json.dumps(body).encode(), {'Content-Type': 'application/json'})
        (TAKES / f"{L['id']}_{take}.mp3").write_bytes(urllib.request.urlopen(r, timeout=120).read()); print(L['id'], take)
def prep():   # trim silence, 0.15 s lead-in, 0.35 s tail
    for k, t in PICK.items():
        af = 'silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse,adelay=150,apad=pad_dur=0.35'
        if k in MIN_DUR: af += f',apad=whole_dur={MIN_DUR[k]}'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(TAKES / f'{k}_{t}.mp3'), '-af', af, '-ar', '44100', '-ac', '1', str(VO / f'{k}.wav')], check=True)
def narrator():
    sys.path.insert(0, str(ROOT / 'tools')); import narrate, scripture
    from kokoro_onnx import Kokoro
    k = Kokoro(str(ROOT / '.cache/kokoro-v1.0.onnx'), str(ROOT / '.cache/voices-v1.0.bin'))
    for L in LINES:
        if L['who'] != 'NARRATOR': continue
        for key, s in ([(L['id'] + 'yt', L['text']), (L['id'] + 'tt', L['tiktok_text'])] if 'tiktok_text' in L else [(L['id'], scripture.resolve(L['text'])[0])]):
            a, sr = k.create(narrate.tts_text(s), voice='bm_george', speed=1.08, lang='en-gb')
            nz = np.where(np.abs(a) > 0.004)[0]; a = a[max(0, nz[0] - 240): nz[-1] + 600]
            sf.write(VO / f'{key}.wav', a, sr); print(key, round(len(a) / sr, 2))
if __name__ == '__main__':
    {'eleven': lambda: eleven(sys.argv[2], sys.argv[3:]), 'prep': prep, 'narrator': narrator}[sys.argv[1]]()
