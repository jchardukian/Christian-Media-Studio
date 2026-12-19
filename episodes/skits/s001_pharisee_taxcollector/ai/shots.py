"""Skit s001 (Luke 18:9-14, the Pharisee and the tax collector at heaven's gate): stills, B-roll and talking shots.
usage (from this folder): FAL_CAP=53.97 python3 shots.py images|clips|talk [ID ...]   (skips outputs that exist; cap + ledger in fal.py)"""
import sys, pathlib, concurrent.futures as cf, json
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / 'episodes/verse/ai')); import fal
IMG, CLIP, VO = HERE / 'img', HERE / 'clip', HERE.parent / 'build/vo'
LOOK = ('Photorealistic cinematic film still, vertical 9:16, shot on 85mm lens, shallow depth of field, warm golden heavenly light, '
        'soft volumetric glow, luminous white clouds underfoot, rich natural skin texture, no text, no captions, no watermark. ')
GATE = 'Behind, out of focus: towering ornate golden gates of heaven glowing with warm light. '
IMAGES = {   # id: (refs, prompt)
 'gk_med': ((), LOOK + GATE + 'Tight close-up portrait, chest up: an ageless angelic gatekeeper seated at a carved wooden desk on the clouds, '
        'calm kind dark eyes, short dark curly hair, clean-shaven, olive skin, white and pale-gold linen robe, large folded white feathered '
        'wings behind his shoulders, a feather quill in his hand over a huge open leather ledger. He looks slightly to the left of the camera, '
        'mouth closed, serene and attentive.'),
 'pha': ((), LOOK + GATE + 'Tight close-up portrait, chest up: a proud first-century Judean Pharisee, about 55, olive skin, a groomed grey-streaked '
        'beard, chin raised, looking down his nose slightly to the right of the camera, mouth closed, a small black leather phylactery box '
        'bound on his forehead with a black strap, a fine cream prayer shawl with blue stripes over a rich deep-blue embroidered robe, '
        'long blue-and-white tassels at its corners, a gold ring on his hand resting on his chest.'),
 'tc_full': ((), LOOK + 'Behind him, far out of focus, a warm golden glow. Tight close-up portrait, chest up: a humble first-century Judean tax collector, '
        'about 35, olive skin, unkempt dark hair and short dark beard, a plain undyed brown wool tunic and rough cloak, head bowed but his face '
        'clearly visible, eyes cast down, brow knotted in grief, a tear on his cheek, his right fist pressed to his chest, mouth closed.'),
 'gkc': (('gk_med',), LOOK + GATE + 'Tight close-up portrait, head and shoulders filling the frame: the same angelic gatekeeper as in the image (same face, '
        'short dark curly hair, olive skin, white and pale-gold linen robe, the tops of his folded white wings visible), looking slightly to the '
        'left of the camera, mouth closed, calm and attentive. His face is large in frame, sharp focus on the eyes.'),
 'tcc': (('tc_full',), LOOK + 'Behind him, far out of focus, a warm golden glow over clouds. Tight close-up portrait, head and shoulders filling the frame: '
        'the same humble tax collector as in the image (same face, unkempt dark hair and short beard, brown tunic and rough cloak), head bowed '
        'but his face clearly visible, eyes cast down, brow knotted in grief, a tear on his cheek, mouth closed. Natural adult proportions. '
        'His face is large in frame, sharp focus.'),
 'hook': (('gkc', 'pha'), LOOK + 'Close-up over the gatekeeper\'s carved desk on the clouds: the proud Pharisee from the second image (same face, '
        'phylactery, deep-blue robe, gold ring) leans in over a huge open leather ledger, his ringed right hand raised high, about to slam down on '
        'the pages, his face indignant; the angelic gatekeeper from the first image sits behind the ledger, quill paused. Golden gates glowing behind.'),
 'wide': (('gk_med', 'pha', 'tcc'), LOOK + 'Wide shot on the clouds before towering open-work golden gates of heaven, warm light streaming: on the right the '
        'angelic gatekeeper from the first image at his carved desk with the big ledger; on the left the proud Pharisee from the second image in his '
        'deep-blue robe, turned half away, pointing back over his shoulder with contempt; far behind him, small and alone on the clouds, the '
        'tax collector from the third image stands with head bowed and fist on his chest.'),
 'gate': (('tcc',), LOOK + 'Low angle from just behind and beside the tax collector from the image (same face, brown tunic and cloak): he lifts his '
        'tear-streaked face toward towering ornate golden gates of heaven that stand slightly open, brilliant warm light pouring through the gap onto him.'),
}
CLIPS = {   # id: (start still, tier, prompt)
 'c_hook': ('hook', 'std', 'The man slams his ringed hand down hard flat on the open book, the pages jump and flutter, he leans forward indignantly. Fast, forceful, then still.'),
 'c_wide': ('wide', 'std', 'The robed man keeps pointing back over his shoulder with contempt; far behind, the humble man stands still with head bowed; slow push-in, light flickering softly.'),
 'c_gk': ('gk_med', 'std', 'The angel slowly lifts his eyes from the ledger and looks past the camera, unimpressed, then lowers the quill; subtle breathing, very slow push-in.'),
 'c_tc': ('tcc', 'std', 'The man stands with head bowed, raises his fist and beats his chest slowly twice, his shoulders shaking as he weeps quietly; very slow push-in.'),
 'c_gate': ('gate', 'std10', 'The great golden gates swing slowly open, brilliant warm light floods over the man, he lifts his head in wonder and steps forward through the gates into the light.'),
 'c_pha': ('pha', 'std', 'The proud man\'s expression slowly collapses: his raised chin drops, his eyes widen in disbelief and his face falls; very slow push-in.'),
}
TALK = {   # id: (still, voice file, prompt)
 'p1': ('pha', 'p1.wav', 'A proud, indignant man speaks forcefully, chin raised, eyebrows lifted, nodding with emphasis.'),
 'g1': ('gkc', 'g1.wav', 'A calm angel speaks quietly, one eyebrow slightly raised, unimpressed.'),
 'p2': ('pha', 'p2.wav', 'A smug, self-satisfied man speaks with contempt, chin raised, a slight sneer, looking down his nose.'),
 'g2': ('gkc', 'g2.wav', 'The angel speaks gently, his face softening with kindness.'),
 't1': ('tcc', 't1.wav', 'A broken man speaks through tears, eyes cast down, his voice cracking, beating his chest with his fist.'),
 'g3': ('gkc', 'g3.wav', 'The angel speaks warmly with a gentle smile.'),
 'p3': ('pha', 'p3.wav', 'The man speaks in shocked disbelief, his face falling, eyes wide, stammering.'),
 'g4': ('gkc', 'g4.wav', 'The angel speaks quietly and firmly, serious and kind, looking straight at him.'),
}
def ji(k):
    out = IMG / f'{k}.png'
    if out.exists(): return 'skip ' + k
    refs, p = IMAGES[k]; fal.image(str(out), p, [str(IMG / f'{r}.png') for r in refs], ar='9:16', tag='s001_' + k); return 'img ' + k
def jc(k):
    out = CLIP / f'{k}.mp4'
    if out.exists(): return 'skip ' + k
    s, tier, p = CLIPS[k]; fal.video(str(out), str(IMG / f'{s}.png'), p, tier, tag='s001_' + k); return 'clip ' + k
def jt(k):
    out = CLIP / f't_{k}.mp4'
    if out.exists(): return 'skip ' + k
    s, a, p = TALK[k]; fal.avatar(str(out), str(IMG / f'{s}.png'), str(VO / a), p, tag='s001_t_' + k); return 'talk ' + k
if __name__ == '__main__':
    fn, D = {'images': (ji, IMAGES), 'clips': (jc, CLIPS), 'talk': (jt, TALK)}[sys.argv[1]]
    ids = sys.argv[2:] or list(D)
    with cf.ThreadPoolExecutor(4) as ex:
        for f in cf.as_completed([ex.submit(fn, k) for k in ids]):
            try: print(f.result(), flush=True)
            except BaseException as e: print('ERR', e, flush=True)
    print(f"ledger total ${json.load(open(fal.LEDGER))['total']:.2f}")
