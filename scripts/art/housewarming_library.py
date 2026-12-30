"""NYOTLY housewarming artwork library: builds public/assets/nyotly-housewarming/ from the owner's untouched sheets, with the same tools as the birthday library.
Run: python3 -I scripts/art/housewarming_library.py [sheet-key ...]   (numpy, scipy, Pillow). No key = every sheet; the catalogue is always complete.
Scenes are cut with their own rounded corners left transparent, so nothing of the sheet around them shows."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
import birthday_library as B
R = B.ROOT; N = 'nyotly-housewarming'
B.LIB.update(name='NYOTLY housewarming artwork', script='scripts/art/housewarming_library.py', tag='housewarming')
B.REFS, B.ORIG, B.MASK, B.OUT = R/f'design-library/{N}/reference-pieces', R/f'design-library/originals/{N}', R/f'design-library/{N}/masks', R/f'public/assets/{N}'
for x in (B.P, B.PATCH, B.BLIND, B.ROWS, B.SHEETS, B.CATS, B.CAT): x.clear()
SCENES = []
def scene(sheet, id, name, cat, b, tags, radius=0, **o): SCENES.append((sheet, id, name, cat, b, tags.split(), {**o, 'photo': 1, 'radius': radius}))
def smooth_fill(c, hole):   # paint a small hole from what surrounds it, then give it back the grain of the wall
    _, (y, x) = nd.distance_transform_edt(hole, return_indices=True); f = c[y, x]; keep = f.copy()
    for s in (18, 9, 4, 2): f = np.where(hole[..., None], nd.gaussian_filter(f, (s * 2, s, 0)), c)
    rng = np.random.default_rng(1); g = nd.gaussian_filter(rng.normal(0, 1, c.shape[:2]), (1.6, .8)); g /= g.std(); return np.where(hole[..., None], f + g[..., None] * 3.2, c)
def cut_scene(sheet, id, _, cat, b, __, o):
    c = np.array(Image.open(B.ORIG/f'{B.SHEETS[sheet][0]}.png').convert('RGB')).astype(float); x0, y0, x1, y1 = b
    if o.get('repair'): c = o['repair'](c)
    im = Image.fromarray(c.clip(0, 255).round().astype('uint8')[y0:y1, x0:x1]); w, h = im.size
    if o['radius']:
        a = Image.new('L', (w * 4, h * 4)); ImageDraw.Draw(a).rounded_rectangle((0, 0, w * 4 - 1, h * 4 - 1), o['radius'] * 4, fill=255); im = im.convert('RGBA'); im.putalpha(a.resize((w, h), Image.BOX))
    if o.get('fade'):   # painted straight onto white: the white around it becomes transparent, softly where the wall fades out
        v = c[y0:y1, x0:x1]; dist = 255 - v.min(-1); l, _ = nd.label(nd.gaussian_filter(dist, .7) < 14); rim = set(np.unique(np.r_[l[0], l[-1], l[:, 0], l[:, -1]])) - {0}; out = np.isin(l, list(rim))
        q = np.clip(dist / 60, 0, 1); near = nd.gaussian_filter(nd.binary_dilation(out, iterations=9).astype(float), 3); a = np.where(out, 0, 1 - near * (1 - q)); col = np.clip((v - 255 * (1 - a[..., None])) / np.maximum(a, .15)[..., None], 0, 255)
        for g0, h0, g1, h1 in o.get('clear', ()): a[h0 - y0:h1 - y0, g0 - x0:g1 - x0] = 0
        for g0, h0, g1, h1 in o.get('gaps', ()): t = np.s_[h0 - y0:h1 - y0, g0 - x0:g1 - x0]; a[t] = np.minimum(a[t], np.clip((v[t].max(-1) - v[t].min(-1) - 22) / 50, 0, 1))
        l, n = nd.label(a > .1); z = np.bincount(l.ravel()); z[0] = 0; a = a * nd.binary_dilation(np.isin(l, np.nonzero(z > 900)[0]), iterations=2)
        im = Image.fromarray(np.dstack([col, a * 255]).round().astype('uint8'), 'RGBA'); im = im.crop(im.getchannel('A').point(lambda t: 255 * (t > 12)).getbbox())
    d = B.OUT/B.CAT[cat]; d.mkdir(parents=True, exist_ok=True); im.save(d/f'{id}.webp', quality=92, method=6)
box, row = B.box, B.row
exec((Path(__file__).parent/'housewarming_pieces.py').read_text())
if __name__ == '__main__':
    for k in sys.argv[1:] or list(B.SHEETS):
        if any(p[0] == k for p in B.P): B.build(k)
        for s in SCENES:
            if s[0] == k: cut_scene(*s)
        print('cut', k, flush=True)
    B.P.extend(SCENES)
    if all((B.OUT/B.CAT[p[3]]/f'{p[1]}.webp').exists() for p in B.P): B.catalogue()
