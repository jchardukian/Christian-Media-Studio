#!/usr/bin/env python3
"""Caption words for a verse Short: aligned words (tools/align_words.py) + gold highlights. usage: words.py N
VSUF=_h (opt-in, hook re-edits 2026-12-22): read/write build/v00N_h_words.json / _extra.json instead (same highlights)."""
import json, os, re, sys, pathlib
B = pathlib.Path(__file__).resolve().parents[1] / 'build'; n = sys.argv[1]
HL = {'1': r'^(exiles|babylon|seventy|plural|people|hope|future|heart)', '2': r'^(judge|judged|hypocrite|beam|speck|fruits|humbly|harsh)',
      '3': r'^(prisoner|content|contentment|christ|strength|strengthens|harder)',
      '4': r'^(brother|alone|witnesses|prayer|agree|win)$', '5': r'^(suffering|groan|spirit|weaknesses|good|grieving|christ)$',
      '6': r'^(loud|war|raged|wars|stop|comfort|frightened|armies)$',
      '7': r'^(giant|brother|eliab|anger|pride|keeper|saul|lion|bear|deliver|delivered|carried)$',
      '8': r'^(touched|unclean|alone|outside|compassion|clean|immediately|distance)$',
      '9': r'^(twelve|giants|terrified|ready|grasshoppers|caleb|joshua|lord|fear|fully|decades|size)$',
      '10': r'^(five|excuses|four|fifth|angry|one|two|three|signs|anger|aaron)$',
      '11': r'^(directions|scholars|anyone|worship|bethlehem|joy|answer|court|strangers)$',
      '12': r'^(die|carmel|jezebel|enough|lecture|angel|touched|eat|bread|twice|forty)$',
      '13': r'^(borrowed|float|sank|alas|master|stick|iron|king|army|cared)$',
      '14': r'^(names|naaman|leper|girl|messenger|seven|rage|servants|clean|named|right)$',
      '15': r'^(shepherds|night|shift|angel|glory|terrified|afraid|joy|savior|sign|baby|trough|army|haste|first)$',
      '16': r'^(forty|days|years|fear|twelve|ten|giants|egypt|two|caleb|joshua|eighty-five|forty-five|faith|hill)$',
      '17': r'^(elijah|only|seven|thousand|fire|carmel|jezebel|die|angel|forty|twice|hundred|elisha|alone)$',
      '18': r'^(manger|luke|shepherds|matthew|wise|herod|star|bethlehem|house|young|child|two|months|three|gifts)$',
      '19': r"^(jonah|fish|rescued|raging|prayed|answered|past|tense|still|pit|salvation|dry|rescue|sinking|caught)$",
      '20': r"^(pharaoh's|magicians|copied|miracle|rod|swallowed|serpent|enchantments|serpents|hardened|third|plague|finger)$",
      '21': r"^(hometown|cliff|nazareth|isaiah|spirit|today|fulfilled|amazed|joseph's|prophet|wrath|brow|middle|capernaum|teaching)$",
      '22': r"^(cry|cross|psalm|darkness|sixth|ninth|eloi|forsaken|elijah|vinegar|22|david|heard|praise|whole)$",
      '23': r"^(healing|openly|town|touched|healed|strictly|warned|nothing|proclaim|outside|desert|law|camp|traded|places|everywhere|found)$",
      '28': r"^(wind|tore|mountains|earthquake|fire|carmel|answered|still|small|voice|hebrew|whisper|silence|quiet|mantle)$",
      '29': r"^(twelve-year-old|died|dead|asleep|ridiculed|hand|girl|up|immediately|rose|walked)$",
      '30': r"^(eye|really|bible|jesus|next|tooth|resist|evil|strikes|cheek|other|scholars|limited|court|further)$",
      '31': r"^(money|root|evil|isn’t|bible|paul|actually|love|godliness|contentment|gain)$",
      '32': r"^(four|hundred|fifty|baal|morning|nothing|mocked|aloud|god|soaked|water|once|fire|fell|consumed)$",
      '33': r"^(four|roof|paralyzed|forgiven|scribes|thought|forgive|god|alone|arise|mat|immediately|out)$",
      '34': r"^(storm|swamping|asleep|woke|care|dying|peace|still|ceased|calm|wind|sea|obey)$",
      '35': r"^(chief|tax|collector|all|murmured|sinner|zacchaeus|half|poor|seek|save|lost)$",
      '36': r"^(god|helps|themselves|isn’t|bible|proverb|franklin|sinners|healthy|physician|sick|work|can’t)$",
      '37': r"^(soldiers|night|torches|weapons|arrest|backward|fell|ground|why|glimpse|himself|seek|go)$",
      '38': r"^(twelve|years|clothes|crowd|healed|touched|multitude|pressing|trembling|everything|daughter|faith|well)$",
      '39': r"^(fifty|abraham|before|existence|am|stones|throw|why|god’s|name|moses)$",
      '40': r"^(little|children|rebuked|indignation|allow|forbid|kingdom|such|arms|blessed)$"}[n]
V = f'v{int(n):03d}' + os.environ.get('VSUF', '')
W = json.load(open(B / f'{V}_words.json'))
QS = '.,!?:;\'"' + ('‘’“”' if os.environ.get('VSUF') else '')   # _h: captions use curly quotes (2026-12-22)
for w in W: w['hl'] = bool(re.search(HL, w['w'].lower().strip(QS)))
json.dump({'words': W}, open(B / f'{V}_extra.json', 'w'))
print(n, len(W), 'words,', sum(w['hl'] for w in W), 'highlighted')
