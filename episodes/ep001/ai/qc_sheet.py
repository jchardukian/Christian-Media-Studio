import sys
from PIL import Image, ImageDraw, ImageFont
ids = sys.argv[2:]; out = sys.argv[1]; w, h, cols = 480, 270, 4
rows = (len(ids) + cols - 1) // cols; sh = Image.new('RGB', (w * cols, h * rows), 'black'); d = ImageDraw.Draw(sh)
f = ImageFont.truetype('/home/user/Christian-Media-Studio/assets/fonts/Nunito[wght].ttf', 22)
for i, s in enumerate(ids):
    try: im = Image.open(f'img/{s}.png').convert('RGB').resize((w, h))
    except Exception: continue
    x, y = (i % cols) * w, (i // cols) * h; sh.paste(im, (x, y)); d.rectangle([x, y, x + 70, y + 30], fill='black'); d.text((x + 6, y + 2), s, fill='yellow', font=f)
sh.save(out)
