#!/bin/bash
# ep006 narration: Kokoro bm_george at 1.0 (house long-form setting) with TTS-only name fixes (script spelling unchanged)
cd "$(dirname "$0")/../../.."
nice python3 tools/narrate.py episodes/ep006 --speed 1.0 --say "LORD’s=Lord's" \
  --phon "Melchizedek=mɛlkˈɪzədˌɛk" --phon "Methuselah=məθjˈuːzələ" --phon "Lamech=lˈeɪmɛk" \
  --phon "Mahalalel=məhˈeɪləlˌɛl" --phon "Jehoram=dʒəhˈɔːɹəm" "$@"
