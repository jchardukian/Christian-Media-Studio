#!/usr/bin/env python3
"""Asset library for The Bible, Lived: find reusable shots, check the no-repetition rules, record use.
  lib.py find TAG [TAG...] [--era ancient|modern] [--for epNNN]   reusable assets matching all tags (cooldown checked)
  lib.py check epNNN ID [ID...]                                      check a planned reuse list against the rules
  lib.py use epNNN ID [ID...]                                        record that an episode used these assets
  lib.py add ID --image PATH [--clip PATH] --class C --era E --tags a,b [--chars x,y] --origin epNNN
Rules (assets.json 'rules'): 'story' assets are never reused on screen; anything else waits cooldown_episodes
episodes between uses; at most max_reused_shots_per_episode reused shots per episode; vary each reuse."""
import json, pathlib, re, sys
LIB = pathlib.Path(__file__).resolve().parent / 'assets.json'
D = json.loads(LIB.read_text()); A, R = D['assets'], D['rules']
num = lambda ep: int(re.sub(r'\D', '', ep.split('-')[0]) or 0)
def blocked(a, ep):
    if a['class'] in R['never_reuse_classes']: return 'story moment: on-screen reuse not allowed'
    if a['class'] == 'character': return None
    last = max([num(u) for u in a['used_in']] or [-99])
    if num(ep) - last <= R['cooldown_episodes'] and num(ep) != last: return f'cooldown: last used in ep{last:03d}'
    return None
def save(): LIB.write_text(json.dumps(D, indent=1))
cmd, args = sys.argv[1], sys.argv[2:]
opt = lambda k, d=None: args[args.index(k) + 1] if k in args else d
if cmd == 'find':
    tags = [t for t in args if not t.startswith('--') and t not in (opt('--era'), opt('--for'))]; ep = opt('--for', 'ep999')
    for k, a in sorted(A.items()):
        if a['class'] == 'story' or (opt('--era') and a['era'] not in (opt('--era'), 'any', 'both')): continue
        if all(any(t in x for x in a['tags'] + a['characters']) for t in tags):
            b = blocked(a, ep); print(f"{k:12} {a['class']:9} {'clip' if a['clip'] else 'still':5} {'BLOCKED ' + b if b else 'ok':40} {', '.join(a['tags'])}")
elif cmd in ('check', 'use'):
    ep, ids = args[0], args[1:]; bad = [(i, blocked(A[i], ep)) for i in ids if i in A and blocked(A[i], ep)]
    reused = [i for i in ids if i in A and A[i]['class'] != 'character']
    if len(reused) > R['max_reused_shots_per_episode']: bad.append(('*', f"{len(reused)} reused shots > {R['max_reused_shots_per_episode']}"))
    bad += [(i, 'unknown id') for i in ids if i not in A]
    for i, why in bad: print('NO ', i, why)
    if bad: sys.exit(1)
    if cmd == 'use':
        for i in ids: A[i]['used_in'].append(ep) if ep not in A[i]['used_in'] else None
        save(); print('recorded', len(ids), 'for', ep)
    else: print('ok')
elif cmd == 'add':
    i = args[0]; A[i] = {'class': opt('--class'), 'era': opt('--era'), 'tags': opt('--tags', '').split(','), 'characters': [c for c in opt('--chars', '').split(',') if c],
        'note': opt('--note', ''), 'aspect': opt('--aspect', '16:9'), 'image': opt('--image'), 'clip': opt('--clip'), 'origin': opt('--origin'), 'used_in': [opt('--origin')]}
    save(); print('added', i)
