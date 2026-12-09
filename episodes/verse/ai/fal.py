"""fal.ai client for the Verse in Context Shorts (v001-v003) with a hard cap and a ledger. Key is injected by the session proxy (hosts fal.run, queue.fal.run)."""
import base64, json, pathlib, sys, threading, time, urllib.request, urllib.error
HERE = pathlib.Path(__file__).resolve().parent
LEDGER = HERE / "ledger.json"; CAP = 17.99   # owner: v001-v003 ($3.27), batch 2 "up to $5" ($4.72); proven-topic Shorts v007-v010 approved at about $9.60 ("Yes budget is okay go ahead", 2026-12-09) -> $7.99 + $10.00; hard cap
PRICE = {'image': 0.08, 'std': 0.21, 'pro': 0.35}
EP = {'t2i': 'fal-ai/nano-banana-2', 'edit': 'fal-ai/nano-banana-2/edit',
      'std': 'fal-ai/kling-video/v2.5-turbo/standard/image-to-video', 'pro': 'fal-ai/kling-video/v2.5-turbo/pro/image-to-video'}
H = {'Content-Type': 'application/json', 'Authorization': 'Key proxy-injected'}
_lock = threading.Lock()
def _ledger(): return json.loads(LEDGER.read_text()) if LEDGER.exists() else {'cap': CAP, 'total': 0.0, 'reserved': 0.0, 'items': []}
def reserve(cost):
    with _lock:
        L = _ledger()
        if L['total'] + L.get('reserved', 0) + cost > CAP + 1e-9: raise SystemExit(f'CAP: ${L["total"]:.2f}+reserved ${L.get("reserved",0):.2f}+${cost:.2f} > ${CAP:.2f}')
        L['reserved'] = round(L.get('reserved', 0) + cost, 2); LEDGER.write_text(json.dumps(L, indent=1))
def commit(cost, item):
    with _lock:
        L = _ledger(); L['reserved'] = round(L.get('reserved', 0) - cost, 2); L['total'] = round(L['total'] + cost, 2)
        item.update(cost=cost, time=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())); L['items'].append(item); LEDGER.write_text(json.dumps(L, indent=1))
def _req(url, body=None, timeout=300):
    r = urllib.request.Request(url, data=json.dumps(body).encode() if body is not None else None, headers=H)
    try:
        with urllib.request.urlopen(r, timeout=timeout) as f: return json.load(f)
    except urllib.error.HTTPError as e:   # keep fal's reason (e.g. a 403 body) in the error and the ledger
        raise RuntimeError(f'HTTP {e.code} {url.split("?")[0]}: {e.read()[:300].decode("utf-8", "replace")}') from None
def queue(ep, body, timeout=1800):
    sub = _req('https://queue.fal.run/' + ep, body, 120); t0 = time.time()
    while time.time() - t0 < timeout:
        time.sleep(8)
        st = _req(sub['status_url'], None, 60)
        if st.get('status') == 'COMPLETED': return _req(sub['response_url'], None, 120), sub['request_id']
    raise RuntimeError('queue timeout ' + sub['request_id'])
def uri(p):
    p = pathlib.Path(p); return ('data:image/png;base64,' if p.suffix == '.png' else 'data:image/jpeg;base64,') + base64.b64encode(p.read_bytes()).decode()
def image(out, prompt, refs=(), ar='16:9', tag=''):
    reserve(PRICE['image'])
    try:
        ep = EP['edit'] if refs else EP['t2i']
        body = {'prompt': prompt, 'aspect_ratio': ar, 'output_format': 'png', 'num_images': 1}
        if refs: body['image_urls'] = [uri(r) for r in refs]
        res, rid = queue(ep, body, 600)
        urllib.request.urlretrieve(res['images'][0]['url'], out)
    except BaseException as e:
        commit(PRICE['image'], {'kind': 'image', 'out': pathlib.Path(out).name, 'tag': tag, 'error': str(e)[:200], 'note': 'counted conservatively'}); raise
    commit(PRICE['image'], {'kind': 'image', 'endpoint': ep, 'out': pathlib.Path(out).name, 'tag': tag, 'request_id': rid, 'refs': [pathlib.Path(r).name for r in refs]})
def video(out, start_img, prompt, tier='std', tag=''):
    reserve(PRICE[tier])
    try:
        res, rid = queue(EP[tier], {'prompt': prompt, 'image_url': uri(start_img), 'duration': '5',
                                    'negative_prompt': 'blur, distortion, morphing face, extra fingers, text, subtitles, fast motion, camera shake'})
        urllib.request.urlretrieve(res['video']['url'], out)
    except BaseException as e:
        commit(PRICE[tier], {'kind': tier, 'out': pathlib.Path(out).name, 'tag': tag, 'error': str(e)[:200], 'note': 'counted conservatively'}); raise
    commit(PRICE[tier], {'kind': tier, 'endpoint': EP[tier], 'out': pathlib.Path(out).name, 'tag': tag, 'request_id': rid})
