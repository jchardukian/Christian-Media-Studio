#!/usr/bin/env python3
"""One-off: seed library/assets.json from the ep001 v6 assets (hand-classified). Safe to re-run: keeps usage history."""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]; A = 'episodes/ep001/ai'
import sys; sys.path.insert(0, str(ROOT / A)); from shots import SHOTS, ANCIENT
ERA = {s[0]: ('ancient' if s[4] and ANCIENT in s[4] else 'modern') for s in SHOTS}; ERA.update(k2='ancient', r3='ancient', n7='modern')
LIB = ROOT / 'library/assets.json'
# id: (class, era, tags, characters, note)
#   class: character  = reference sheet; reuse freely (consistency, not a visible repeat)
#          place      = establishing plate / environment; reuse with a different crop, move or grade
#          ambient    = motif or B-roll with no main character acting; reuse under the cooldown rule
#          figure     = a recurring Bible figure in a generic pose (teaching, praying); reuse under cooldown, sparingly
#          story      = a moment tied to ep001's story; do not reuse on screen, only as an edit reference for pose/look
T = {
 'R_anna': ('character', 'modern', ['woman', 'protagonist'], ['anna'], 'Anna: wavy dark-brown hair, oatmeal knit sweater'),
 'R_leah_s2': ('character', 'both', ['woman', 'man'], ['leah', 'servant2'], 'Leah (curly hair, blue blouse) and the bald bearded fellow servant'),
 'R_king_servant': ('character', 'ancient', ['king', 'servant'], ['king', 'servant'], 'parable king (crimson/gold) and thin servant (linen tunic)'),
 'R_peter_jesus': ('character', 'ancient', ['jesus', 'peter', 'disciple'], ['jesus', 'peter'], 'Jesus is shown from behind or at a distance only'),
 't1': ('place', 'ancient', ['night', 'stars', 'galilee', 'hills', 'gold', 'wealth', 'debt'], [], 'title plate; coin mountain is debt-specific'),
 'n2': ('ambient', 'modern', ['night', 'bedroom', 'lonely', 'grief', 'insomnia', 'empty chair'], [], ''),
 'p5': ('ambient', 'ancient', ['counting', 'tally', 'limits', 'breaking'], [], 'clay tablet of tally marks cracking'),
 'r4': ('ambient', 'ancient', ['forgiveness', 'debt cancelled', 'release', 'freedom', 'light'], [], 'torn scroll falling through a sunbeam (clip)'),
 'x5': ('ambient', 'ancient', ['money', 'coins', 'small debt', 'wages'], [], ''),
 'x6': ('ambient', 'ancient', ['money', 'scale', 'comparison', 'debt', 'grace'], [], ''),
 'h1': ('figure', 'ancient', ['paul', 'letter', 'epistle', 'writing', 'lamp', 'night'], ['paul'], 'Paul writing a letter (clip); any epistle episode'),
 'cr2': ('ambient', 'ancient', ['cross', 'crucifixion', 'golgotha', 'storm', 'easter', 'sacrifice'], [], 'three crosses, distant (clip)'),
 'cr3': ('ambient', 'ancient', ['crucifixion', 'soldiers', 'roman', 'casting lots'], [], 'seen from behind at a distance'),
 'cr4': ('ambient', 'ancient', ['scripture', 'manuscripts', 'scrolls', 'study', 'candle'], [], ''),
 'cr7': ('ambient', 'ancient', ['villagers', 'ordinary people', 'first century'], [], ''),
 'cr8': ('ambient', 'modern', ['church', 'denominations', 'unity', 'sunset'], [], ''),
 'cr10': ('ambient', 'any', ['hands', 'reconciliation', 'reaching', 'connection'], [], ''),
 'cr11': ('ambient', 'modern', ['lake', 'dawn', 'peace', 'mist', 'rest'], [], 'clip; a couple on the dock is small in frame'),
 's2': ('ambient', 'modern', ['burden', 'stones', 'grudge', 'night', 'hands'], [], 'clip; hands only, no face'),
 'p1': ('figure', 'ancient', ['jesus', 'peter', 'galilee', 'hillside', 'question', 'teaching'], ['jesus', 'peter'], 'clip; Jesus from behind'),
 'p6': ('figure', 'ancient', ['jesus', 'disciples', 'teaching', 'hillside', 'golden hour'], ['jesus'], 'clip; Jesus teaching a group, generic'),
 'x4': ('figure', 'ancient', ['jesus', 'hillside', 'evening', 'cross foreshadow'], ['jesus'], 'Jesus at a distance'),
 'st2b': ('figure', 'ancient', ['jesus', 'gethsemane', 'olive grove', 'prayer', 'night'], ['jesus'], 'Jesus praying, from behind'),
 'p2': ('figure', 'ancient', ['peter', 'galilee', 'disciples', 'sea'], ['peter'], 'clip'),
 'p3': ('figure', 'ancient', ['peter', 'close-up', 'thinking'], ['peter'], ''),
 'x8': ('figure', 'modern', ['prayer', 'bedroom', 'night', 'kneeling'], ['anna'], 'clip; Anna praying (generic)'),
 'st1': ('figure', 'modern', ['journaling', 'writing', 'morning', 'kitchen', 'reflection'], ['anna'], 'clip; Anna journaling (generic)'),
 'e1': ('figure', 'modern', ['sunrise', 'hope', 'freedom', 'hilltop', 'ending'], ['anna'], 'clip; small figure, wide'),
 'st4b': ('figure', 'modern', ['stream', 'letting go', 'stone', 'woods'], ['anna'], 'clip; first 2.4 s only'),
 'rs6': ('figure', 'modern', ['walking', 'river path', 'peace', 'morning'], ['anna'], 'clip'),
 'n9': ('figure', 'modern', ['church', 'prayer', 'afternoon light'], ['anna'], ''),
}
lib = json.loads(LIB.read_text()) if LIB.exists() else {'assets': {}}
img = ROOT / A / 'img'; clip = ROOT / A / 'clip'
for p in sorted(img.glob('*.png')):
    sid = p.stem
    if sid.startswith('v_'): continue                       # Short-only verticals are added below
    cls, era, tags, chars, note = T.get(sid, ('story', ERA.get(sid, 'modern'), [], [], 'ep001 story moment'))
    a = lib['assets'].get(sid, {})
    c = clip / f'{sid}.mp4'
    a.update({'class': cls, 'era': era, 'tags': tags, 'characters': chars, 'note': note, 'aspect': '16:9',
              'image': str(p.relative_to(ROOT)), 'clip': str(c.relative_to(ROOT)) if c.exists() else None, 'origin': 'ep001'})
    a.setdefault('used_in', ['ep001']); lib['assets'][sid] = a
for sid, tags in {'v_hook': ['gold', 'wealth', 'debt', 'night', 'awe'], 'v_free': ['king', 'forgiveness', 'scroll'], 'v_grab': ['conflict', 'market'],
                  'v_contrast': ['money', 'scale', 'comparison'], 'v_end': ['sunrise', 'hope', 'freedom']}.items():
    c = clip / f'{sid}.mp4'
    a = lib['assets'].get(sid, {}); a.update({'class': 'story' if sid in ('v_free', 'v_grab') else 'ambient', 'era': 'modern' if sid == 'v_end' else 'ancient', 'tags': tags,
        'characters': ['anna'] if sid == 'v_end' else [], 'note': 'vertical 9:16', 'aspect': '9:16', 'image': f'{A}/img/{sid}.png',
        'clip': str(c.relative_to(ROOT)) if c.exists() else None, 'origin': 'ep001-short'}); a.setdefault('used_in', ['ep001-short']); lib['assets'][sid] = a
lib['rules'] = {'cooldown_episodes': 4, 'max_reused_shots_per_episode': 6, 'never_reuse_classes': ['story'],
                'vary_on_reuse': 'mirror, different crop/move, or a colour/time-of-day grade'}
LIB.write_text(json.dumps(lib, indent=1))
from collections import Counter
print(Counter(a['class'] for a in lib['assets'].values()), sum(1 for a in lib['assets'].values() if a['clip']), 'with clips')
