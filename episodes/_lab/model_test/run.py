#!/usr/bin/env python3
"""Cheaper video model test (owner: 'open to seeing the cheaper option ... if quality is still high and consistent').
Same start image and prompt as the ep001 Kling Standard clip c4 (two men, a grab: hardest case for faces/hands)."""
import sys, pathlib, urllib.request
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'ep001/ai'))
import os; os.chdir(pathlib.Path(__file__).resolve().parents[2] / 'ep001/ai')
import fal
from shots import SHOTS
c4 = [s for s in SHOTS if s[0] == 'c4'][0]; prompt = c4[5]; img = 'img/c4.png'
OUT = pathlib.Path(__file__).resolve().parent
NEG = 'blur, distortion, morphing face, extra fingers, text, subtitles, fast motion, camera shake'
TESTS = {
 'ltx': ('fal-ai/ltxv-13b-098-distilled/image-to-video', 0.10, {'prompt': prompt, 'image_url': fal.uri(img), 'negative_prompt': NEG, 'resolution': '720p', 'num_frames': 121, 'enable_prompt_expansion': False}),
 'h3turbo': ('minimax/h3-max-turbo/image-to-video', 0.20, {'prompt': prompt, 'image_url': fal.uri(img), 'duration': 5, 'resolution': '768P', 'prompt_expansion_mode': 'disabled'}),
}
for k, (ep, cost, body) in TESTS.items():
    out = OUT / f'c4_{k}.mp4'
    if out.exists(): print('skip', k); continue
    fal.reserve(cost)
    try: res, rid = fal.queue(ep, body); urllib.request.urlretrieve(res['video']['url'], out)
    except BaseException as e: fal.commit(cost, {'kind': 'test', 'endpoint': ep, 'out': out.name, 'error': str(e)[:200], 'note': 'model test; counted conservatively'}); print('ERR', k, e); continue
    fal.commit(cost, {'kind': 'test', 'endpoint': ep, 'out': out.name, 'request_id': rid, 'note': 'cheaper-model test'}); print('ok', k)
