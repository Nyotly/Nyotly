"""Make an occasion-selector thumbnail from a photo: square crop + optimised WebP (192 & 384 px).
usage: python3 scripts/art/occasion_thumb.py <slug> <source-image> [focus 0..1, vertical position of the crop, default 0.4]
Output: public/img/occasions/thumb/<slug>-192.webp and -384.webp (the original stays outside the website)."""
import sys, pathlib
from PIL import Image
slug, src = sys.argv[1], sys.argv[2]
focus = float(sys.argv[3]) if len(sys.argv) > 3 else 0.4
out = pathlib.Path(__file__).resolve().parents[2] / 'public/img/occasions/thumb'
out.mkdir(parents=True, exist_ok=True)
im = Image.open(src).convert('RGB')
w, h = im.size; side = min(w, h)
left = (w - side) // 2; top = int((h - side) * focus)
crop = im.crop((left, top, left + side, top + side))
for s in (192, 384):
    crop.resize((s, s), Image.LANCZOS).save(out / f'{slug}-{s}.webp', quality=82, method=6)
print('written', slug, [f'{slug}-{s}.webp' for s in (192, 384)])
