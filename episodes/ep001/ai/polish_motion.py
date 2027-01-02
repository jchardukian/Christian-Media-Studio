#!/usr/bin/env python3
"""Targeted long-form motion pass (owner: "use your judgement ... meet in the middle around $3").
Breaks up the longest stretches with no movement; 12 clips + 2 continuations = 14 x $0.21 = $2.94."""
import subprocess, pathlib, concurrent.futures as cf, fal
NOFACE = " Jesus stays seen from behind; his face is never shown and he does not turn toward the camera."
P = {
 't1':   "Stars twinkle slowly; the gold mountain's warm glow gently pulses; a faint breeze moves the grass on the hills. Calm, natural speed.",
 'c2':   "He nervously turns the few coins over in his palm and glances up worriedly; market lamps flicker. Natural speed.",
 'c6':   "The guards push the bald man forward into the cell and the iron door swings shut; the other man keeps watching coldly; torchlight flickers. Natural speed.",
 'n8':   "Leah laughs and clinks glasses with her friends; string lights twinkle; people chat. Natural speed.",
 'x4':   "Slow gentle push-in; wind moves the robes and the grass; clouds drift across the dramatic sky; the crowd listens." + NOFACE,
 'x5':   "Lamplight flickers across the silver coins; a slow gentle push-in. Calm, natural speed.",
 'x6':   "Slow smooth camera rise from the few silver coins up the face of the gold mountain; light glints across the coins. Natural speed.",
 'h2':   "She runs her hand over the heavy ledger, hesitates, then slowly opens the cover; lamp light flickers. Natural speed.",
 'st2b': "Moonlight shifts softly through the olive branches; leaves stir in a light breeze; slow gentle push-in toward the kneeling figure." + NOFACE,
 'cr6':  "Her hair stirs in the morning breeze; the curtain sways gently; the pink dawn light slowly brightens on her face; she breathes calmly, eyes closed. Natural speed.",
 'cr7':  "The older man rests a hand on the younger man's shoulder and speaks gently; the younger man slowly nods; dust drifts in the light. Natural speed.",
 'cr9':  "The two women keep walking slowly in opposite directions; a few leaves blow across the empty road. Natural speed.",
}
EXT = {'t1': "The stars keep twinkling and the golden glow keeps breathing softly; calm night. Natural speed.",
       'cr6': "The dawn light keeps growing warmer; her hair and the curtain move gently in the breeze. Natural speed."}
def one(sid):
    out = pathlib.Path(f'clip/{sid}.mp4')
    if out.exists(): return 'skip ' + sid
    fal.video(str(out), f'img/{sid}.png', P[sid], 'std', tag=sid + '_polish'); return 'clip ' + sid
with cf.ThreadPoolExecutor(5) as ex:
    for f in cf.as_completed([ex.submit(one, k) for k in P]):
        try: print(f.result(), flush=True)
        except BaseException as e: print('ERR', e, flush=True)
for sid, prompt in EXT.items():
    a, b, last, c = (pathlib.Path(x) for x in (f'clip/{sid}_a.mp4', f'clip/{sid}_b.mp4', f'img/{sid}_last.png', f'clip/{sid}.mp4'))
    if b.exists() or not c.exists(): continue
    c.rename(a)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-sseof', '-0.05', '-i', str(a), '-frames:v', '1', str(last)], check=True)
    fal.video(str(b), str(last), prompt, 'std', tag=sid + '_polish_b')
    pathlib.Path(f'clip/{sid}.txt').write_text(f"file '{a.name}'\nfile '{b.name}'\n")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'clip/{sid}.txt', '-c', 'copy', str(c)], check=True); print('extended', sid)
import json; print('ledger', json.load(open('ledger.json'))['total'])
