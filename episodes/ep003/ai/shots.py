"""ep003 shot list (unanswered prayer, ~5.5 min). Times are seconds on build/narration_timings.json.
kind: 'still' = one image, smooth drift (<= 5 s); 'still2' = wide then punch-in; 'clip' = image then a 5 s Kling Standard clip;
'reuse:ID' = a library asset (generic only, varied by mirror/crop/grade). Hook rule: first 10 s all clips; no still run > 5 s."""

STYLE = ("Warm hand-painted 2D storybook illustration, gouache and soft watercolour texture, clean confident shapes, "
         "expressive but natural faces, gentle rim light, rich warm palette. Cinematic composition, 16:9, full-bleed, "
         "one single continuous painting, no borders, no panels. Not photorealistic, not 3D render. "
         "No text, no letters, no numbers, no logos, no captions anywhere in the image.")
ANCIENT = " First-century Judea setting, historically plausible clothing and architecture, no modern objects."
OLDTEST = " Ancient Israel around 1000 BC, historically plausible clothing and architecture, no modern objects."
MODERN = " Present-day American suburban setting."
ELENA = ("Elena (the woman in the reference sheet: mid-fifties, warm olive skin, shoulder-length dark-brown hair with silver "
         "streaks, kind brown eyes, a small gold cross necklace; exactly one Elena in the image)")
CARDI, ROBE = " She wears a dusty-rose cardigan over a cream top.", " She wears a navy dressing gown over pyjamas."
DANIEL = ("Daniel, Elena's son (the young man in the reference sheet: late twenties, olive skin, short dark curly hair, light "
          "stubble, green flannel shirt)")
BOY = "young Daniel (the eight-year-old boy in the reference sheet: dark curly hair, red striped T-shirt under denim overalls)"
FRIENDS = ("Elena's two church friends (from the reference sheet: Ruth, an older Black woman with short grey natural hair and a "
           "mustard sweater; and Grace, a woman in her forties with a long auburn braid and round glasses)")
JESUS = ("Jesus (from the reference sheet: long dark hair, cream robe, terracotta mantle), shown reverently from behind or "
         "at a distance with his face not visible")
R_E, R_F, R_J = 'R_elena.png', 'R_friends.png', 'R_peter_jesus.png'
SHEET = STYLE.replace('Cinematic composition, 16:9, full-bleed, one single continuous painting, no borders, no panels. ', '')

REFS = {
 R_E: (SHEET + " Character reference sheet on a plain cream background, present-day characters, head-to-knee, front and "
       "three-quarter views. (1) ELENA: a mother in her mid-fifties, warm olive skin, shoulder-length dark-brown hair with "
       "silver streaks, kind tired brown eyes, small gold cross necklace; shown once in a dusty-rose cardigan over a cream top "
       "and once in a navy dressing gown over pyjamas. (2) DANIEL, her adult son: late twenties, olive skin, short dark curly "
       "hair, light stubble, green flannel shirt, jeans; gentle, ordinary expression. (3) YOUNG DANIEL: the same boy at eight, "
       "dark curly hair, red striped T-shirt, smiling.", []),
 R_F: (SHEET + " Character reference sheet on a plain cream background, two present-day women, head-to-knee, front and "
       "three-quarter views. (1) RUTH: about seventy, Black, short grey natural hair, warm smile, mustard-yellow sweater, "
       "reading glasses on a chain. (2) GRACE: early forties, fair skin with freckles, long auburn braid, round glasses, "
       "olive-green jacket.", []),
}
S = lambda sid, t, kind, refs, ip, cp=None: (sid, t, kind, refs, ip, cp)
SHOTS = []
