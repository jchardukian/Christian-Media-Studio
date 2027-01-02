"""fal.ai client for the Verse in Context Shorts (v001-v003) with a hard cap and a ledger. Key is injected by the session proxy (hosts fal.run, queue.fal.run)."""
import base64, json, pathlib, sys, threading, time, urllib.request, urllib.error
HERE = pathlib.Path(__file__).resolve().parent
LEDGER = HERE / "ledger.json"; CAP = 76.37   # Lowered to the spend total 2027-01-01: the Jesus question-title batch v037-v040 used $5.38 of its $7.00 cap (v037 $1.45, v038 $1.53, v039 $1.16, v040 $1.24; 20 pictures $1.60 incl. 2 retakes, 18 clips $3.78, no clip retakes); new paid calls need a new owner approval. Earlier: 2027-01-01 owner approved the ~20 s Jesus question-title batch v037-v040: "Ok build them, $7 cap" -> hard cap $7.00 incl. retakes: 70.99 + 7.00 = 77.99; lowered to the spend total after the build. Earlier: Lowered to the spend total 2026-12-26: the Jesus batch v033-v036 used $6.04 of its $10.00 cap (v033 $1.45, v034 $1.45, v035 $1.61, v036 $1.53; 23 pictures $1.84 incl. 3 retakes/re-frames, 20 clips $4.20, no clip retakes); new paid calls need a new owner approval. Earlier: 2026-12-26 owner approved Jesus batch v033–v036, hard cap $10.00 incl. retakes -> 64.95 + 10.00 = 74.95; lowered to the spend total after the build. Earlier: Lowered to the spend total 2026-12-23: the v029-v032 batch used $6.23 of its $10.00 cap (v029 $1.40, v030 $1.53, v031 $1.77, v032 $1.53; 28 pictures $2.24 incl. 9 retakes/re-frames, 19 clips $3.99, no clip retakes); new paid calls need a new owner approval. Earlier: 2026-12-23 owner approved 4 new-format Shorts (v029–v032), hard cap $10.00 incl. retakes -> 58.72 + 10.00 = 68.72; lowered to the spend total after the build. Earlier: Equal to the spend total 2026-12-19: v028 used its full $3.11 cap (10 pictures $0.80 incl. el4/el7 retakes; 8 clips $1.89; el1/el6 clip retakes $0.42); new paid calls need a new owner approval. Earlier: 2026-12-19 owner approved v028 Elijah Part 2: hard cap $3.11 incl. retakes (planned $2.53) -> 55.61 + 3.11 = 58.72; lowered to the spend total after the build. Earlier: Lowered to the spend total 2026-12-18: v023 used $3.03 of its $3.11 cap (9 pictures $0.72 incl. the k8 retake; 8 clips $1.89; 2 k1 clip retakes $0.42); new paid calls need a new owner approval. Earlier: 2026-12-18 owner approved v023 Leper Part 2: hard cap $3.11 incl. retakes (planned $2.53) -> 52.58 + 3.11 = 55.69; lowered to the spend total after the build. Earlier: Lowered to the spend total 2026-12-17: skit s001 used $4.61 of its $6.00; new paid calls need a new owner approval. 2026-12-17 owner: "Test the $6 skit idea on something that could go viral" -> one AI talking skit Short, hard cap $6.00 incl. retries -> 47.97 + 6.00 = 53.97. Earlier: Lowered to the spend total 2026-12-16: the v020-v022 batch used $7.83 of its $9.00 cap (v020 $2.98, v021 $2.32, v022 $2.53); new paid calls need a new owner approval. Earlier: 2026-12-16 owner: "If you think they'll perform well and would be smart you can make them" -> 3 story Shorts (v020 Aaron's staff, v021 Nazareth cliff, v022 cry from the cross) hard cap $9 incl. retries -> 40.14 + 9.00 = 49.14. Earlier: lowered to the spend total 2026-12-15 (Jonah used $2.32, race009 $0.32): new paid calls need a new owner approval. Earlier: 2026-12-14 owner: "Yes to race008, Jonah and the prophet portraits" -> race009 prophet portraits up to $0.32 (4 x $0.08) + Jonah story Short up to $2.40 -> 37.50 + 2.72 = 40.22; use FAL_CAP per batch (race009: 37.82; Jonah: the rest). Earlier: race005 NT portraits (2026-12-14): owner approved about $0.72 = exactly 9 images x $0.08, no redos -> 36.78 + 0.72 = 37.50; all 9 made, $0.72 used, so CAP equals the spend total 37.50 (new paid calls need a new approval). Earlier: v015 (Luke 2 shepherds, Christmas Day Short): owner approved up to $3.00 ("Whichever you recommend I'm fine with and approve", 2026-12-11) -> run under 36.88; it used $2.90, so CAP is lowered to the spend total 36.78 (new paid calls need a new approval). Earlier: race002 women portraits: owner "Approved for all faces if it's under a dollar" (2026-12-11) -> at most 12 x $0.08 = $0.96 -> 33.88. Earlier: race001 portraits: owner approved "$3.50" (2026-12-11); 32 images used $2.56, so CAP is set to the spend total 32.92 (new paid calls need a new approval). Earlier: owner: v001-v003 ($3.27), batch 2 "up to $5" ($4.72); proven-topic Shorts v007-v010 approved at about $9.60 ("Yes budget is okay go ahead", 2026-12-09) -> $7.99 + $10.00; plus "Yes the extra $2.50 is okay" (2026-12-09, after $2.94 of clips were lost to a full disk) -> $20.49; plus Christmas Short + Elijah/Elisha 3 Shorts ("yes and yes", 2026-12-10, about $9.60) -> $30.59; v011-v014 used $10.02 of it, so CAP is lowered to the spend total $30.36 (2026-12-10): any new paid call needs a new owner approval; hard cap
PRICE = {'image': 0.08, 'std': 0.21, 'std10': 0.42, 'pro': 0.35, 'avatar_s': 0.0562}   # avatar_s: talking-avatar Standard, per output second (fal model page, read 2026-12-17)   # std10: Kling 2.5 Turbo Standard, 10 s ($0.21 per 5 s)
import os
if os.environ.get('FAL_CAP'): CAP = min(CAP, float(os.environ['FAL_CAP']))   # opt-in lower cap for one batch (v007/v008: $12.99)
EP = {'t2i': 'fal-ai/nano-banana-2', 'edit': 'fal-ai/nano-banana-2/edit',
      'std': 'fal-ai/kling-video/v2.5-turbo/standard/image-to-video', 'std10': 'fal-ai/kling-video/v2.5-turbo/standard/image-to-video', 'pro': 'fal-ai/kling-video/v2.5-turbo/pro/image-to-video',
      'avatar': 'fal-ai/kling-video/ai-avatar/v2/standard'}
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
def _fetch(url, out):   # download to a temp name, then rename: a full disk never leaves a 0-byte or truncated file behind
    tmp = str(out) + '.part'
    try: urllib.request.urlretrieve(url, tmp); pathlib.Path(tmp).replace(out)
    except BaseException: pathlib.Path(tmp).unlink(missing_ok=True); raise
def refetch(tag_or_out):   # usage: python3 -c "import fal; fal.refetch('g1')"  (free: re-downloads a finished job's result)
    for it in reversed(_ledger()['items']):
        if it.get('result_url') and tag_or_out in (it.get('tag'), it.get('out')):
            d = HERE / ('clip' if it['kind'] != 'image' else 'img') / it['out']; _fetch(it['result_url'], d); return str(d)
    raise SystemExit('no stored result URL for ' + tag_or_out)
def uri(p):
    p = pathlib.Path(p); return ('data:image/png;base64,' if p.suffix == '.png' else 'data:image/jpeg;base64,') + base64.b64encode(p.read_bytes()).decode()
def image(out, prompt, refs=(), ar='16:9', tag=''):
    reserve(PRICE['image'])
    try:
        ep = EP['edit'] if refs else EP['t2i']
        body = {'prompt': prompt, 'aspect_ratio': ar, 'output_format': 'png', 'num_images': 1}
        if refs: body['image_urls'] = [uri(r) for r in refs]
        res, rid = queue(ep, body, 600)
        res_url = res['images'][0]['url']; _fetch(res_url, out)
    except BaseException as e:
        commit(PRICE['image'], {'kind': 'image', 'out': pathlib.Path(out).name, 'tag': tag, 'error': str(e)[:200], 'note': 'counted conservatively',
                                **({'request_id': rid, 'result_url': res_url} if 'res_url' in locals() else {})}); raise
    commit(PRICE['image'], {'kind': 'image', 'endpoint': ep, 'out': pathlib.Path(out).name, 'tag': tag, 'request_id': rid, 'refs': [pathlib.Path(r).name for r in refs]})
def video(out, start_img, prompt, tier='std', tag=''):
    reserve(PRICE[tier])
    try:
        res, rid = queue(EP[tier], {'prompt': prompt, 'image_url': uri(start_img), 'duration': '10' if tier == 'std10' else '5',
                                    'negative_prompt': 'blur, distortion, morphing face, extra fingers, text, subtitles, fast motion, camera shake'})
        res_url = res['video']['url']; _fetch(res_url, out)
    except BaseException as e:   # a finished job keeps its request id and result URL, so a failed download can be fetched again
        commit(PRICE[tier], {'kind': tier, 'out': pathlib.Path(out).name, 'tag': tag, 'error': str(e)[:200], 'note': 'counted conservatively',
                             **({'request_id': rid, 'result_url': res_url} if 'res_url' in locals() else {})}); raise
    commit(PRICE[tier], {'kind': tier, 'endpoint': EP[tier], 'out': pathlib.Path(out).name, 'tag': tag, 'request_id': rid})
def auri(p):
    p = pathlib.Path(p); return {'.mp3': 'data:audio/mpeg;base64,', '.wav': 'data:audio/wav;base64,'}[p.suffix] + base64.b64encode(p.read_bytes()).decode()
def avatar(out, still, audio, prompt='.', tag=''):
    """Talking avatar (skit s001, 2026-12-17): a still + one line of audio -> a lip-synced clip as long as the audio. Billed per
    output second: reserves ceil(audio s + 1) x rate up front, commits ceil(reported duration) x rate (rounded up to the cent)."""
    import math, subprocess
    a = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(audio)]))
    est = math.ceil(math.ceil(a + 1) * PRICE['avatar_s'] * 100) / 100; reserve(est)
    try:
        res, rid = queue(EP['avatar'], {'image_url': uri(still), 'audio_url': auri(audio), 'prompt': prompt})
        res_url = res['video']['url']; _fetch(res_url, out)
        d = float(res.get('duration') or a); cost = math.ceil(math.ceil(d - 1e-6) * PRICE['avatar_s'] * 100) / 100
    except BaseException as e:   # counted at the estimate (commit releases the reservation)
        commit(est, {'kind': 'avatar', 'out': pathlib.Path(out).name, 'tag': tag, 'error': str(e)[:200], 'note': 'counted conservatively',
                     **({'request_id': rid, 'result_url': res_url} if 'res_url' in locals() else {})}); raise
    with _lock:   # release the estimate, then book the real price
        L = _ledger(); L['reserved'] = round(L.get('reserved', 0) - est + cost, 2); LEDGER.write_text(json.dumps(L, indent=1))
    commit(cost, {'kind': 'avatar', 'endpoint': EP['avatar'], 'out': pathlib.Path(out).name, 'tag': tag, 'request_id': rid, 'seconds': d})
