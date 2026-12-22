"""Mohar: the opening's paper and wax at photographic finish.

The wax seal is Amit's own blank seal from the Heirloom master set (made by him, kept for reuse in future invitations,
/mnt/project-files/heirloom-artwork/heirloom-07-wax-seal-blank.png), recoloured from gold to vermilion here, with a
lotus pressed into it by lighting a height map. The envelope and card keep their shapes and fold shading from
mohar_paint.py and take the fibres of the Heirloom handmade-paper texture (heirloom-01).
Run straight after mohar_paint.py vector (the paper texture is laid over that output, so run it once per repaint):  python3 -I scripts/art/mohar_real.py
"""
import os, subprocess, sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '..', 'public', 'engine', 'templates', 'mohar-wedding-001', 'assets')
ART = os.environ.get('HEIRLOOM_ART', '/mnt/project-files/heirloom-artwork')
TMP = '/tmp/mohar-real'; os.makedirs(TMP, exist_ok=True)

def arr(im): return np.asarray(im, dtype=np.float32) / 255.0
def img(a): return Image.fromarray(np.clip(a * 255 + .5, 0, 255).astype(np.uint8))

def ramp(t, stops):
    # t in 0..1 → colour along stops [(pos, (r,g,b)), ...]
    t = np.clip(t, 0, 1); out = np.zeros(t.shape + (3,), np.float32)
    for (p0, c0), (p1, c1) in zip(stops, stops[1:]):
        m = (t >= p0) & (t <= p1); k = ((t - p0) / max(p1 - p0, 1e-6))[m][:, None]
        out[m] = np.array(c0, np.float32) / 255 * (1 - k) + np.array(c1, np.float32) / 255 * k
    return out

def lotus_height(n):
    # the lotus mark, drawn in white on black at n x n, blurred into a soft raised height map
    s = n / 100
    svg = (f"<svg xmlns='http://www.w3.org/2000/svg' width='{n}' height='{n}' viewBox='0 0 100 100'><rect width='100' height='100' fill='black'/>"
           "<g transform='translate(50 53) scale(1.15)' fill='white' stroke='white' stroke-width='1.4' stroke-linejoin='round'>"
           "<path d='M0 9 Q-8 -2 0 -19 Q8 -2 0 9Z'/>"
           "<path d='M-2.5 9 Q-17 5 -20 -9 Q-9 -7 -2.5 7Z'/><path d='M2.5 9 Q17 5 20 -9 Q9 -7 2.5 7Z'/>"
           "<path d='M-5 11 Q-25 13 -27 2 Q-16 4 -5 9Z'/><path d='M5 11 Q25 13 27 2 Q16 4 5 9Z'/>"
           "<rect x='-17' y='15' width='34' height='2.6' rx='1.3'/></g>"
           "<circle cx='50' cy='50' r='36' fill='none' stroke='white' stroke-width='1.1' stroke-dasharray='0.8 2.2'/></svg>")
    p = f'{TMP}/lotus.svg'; open(p, 'w').write(svg)
    subprocess.run(['node', '/tmp/fc/rr.mjs', p, f'{TMP}/lotus.png'], check=True)
    h = arr(Image.open(f'{TMP}/lotus.png').convert('L'))
    return ndimage.gaussian_filter(h, n / 170) * .85 + ndimage.gaussian_filter(h, n / 70) * .35

def red_seal():
    src = Image.open(os.path.join(ART, 'heirloom-07-wax-seal-blank.png')).convert('RGBA')
    a = arr(src); rgb, al = a[..., :3], a[..., 3]
    n = a.shape[0]
    lum = rgb @ np.array([.3, .55, .15], np.float32)
    lo, hi = np.percentile(lum[al > .5], [2, 99.5]); t = np.clip((lum - lo) / (hi - lo), 0, 1)
    col = ramp(t ** 1.15, [(0, (58, 4, 14)), (.35, (120, 10, 28)), (.62, (172, 20, 42)), (.85, (214, 60, 72)), (1, (255, 196, 190))])
    # the lotus, pressed in: lit from the top left, darker in the hollows
    H = lotus_height(n); H = np.roll(H, 0, axis=0)
    gy, gx = np.gradient(H)
    k = 24.0
    shade = 1 + k * (gx + gy) / np.sqrt(3)            # facing the light → brighter
    hollow = 1 - .30 * H                              # pressed in → a little darker
    spec = np.clip(k * (gx + gy), 0, None) ** 2 * .9   # glints on the lit rims
    inner = np.zeros((n, n), np.float32); yy, xx = np.mgrid[0:n, 0:n]
    inner[(xx - n / 2) ** 2 + (yy - n / 2) ** 2 < (n * .335) ** 2] = 1
    inner = ndimage.gaussian_filter(inner, n / 200)
    f = 1 + inner * ((shade * hollow) - 1)
    col = col * f[..., None] + (inner * spec)[..., None] * np.array([1, .8, .78], np.float32)
    col = np.clip(col, 0, 1)
    out = np.dstack([col, al])
    im = img(out); im.save(f'{TMP}/seal-full.png')
    return im

def crack_masks(n, cx, cy, r, seed=7):
    # a jagged split down the middle of the seal, as two masks for the halves
    rng = np.random.default_rng(seed)
    ys = np.linspace(cy - r * 1.25, cy + r * 1.25, 11); xs = cx + rng.uniform(-r * .12, r * .12, len(ys)); xs[0] = xs[-1] = cx
    yy = np.arange(n[1])[:, None]; xx = np.arange(n[0])[None, :]
    line = np.interp(yy[:, 0], ys, xs)[:, None]
    left = (xx < line).astype(np.float32)
    return left, 1 - left

def stage_seals(seal):
    # full-stage layers, 1200 x 1800 (the stage is 400 x 600 units, x3): the seal on (200, 330), 44 units across its radius
    W, H = 1200, 1800; cx, cy, r = 600, 990, 132
    d = int(r * 2 * 1254 / 1150)
    s = seal.resize((d, d), Image.LANCZOS)
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    # a soft shadow under the wax
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); a = np.asarray(s)[..., 3].astype(np.float32) / 255
    sha = Image.fromarray((a * 120).astype(np.uint8)); shl = Image.new('RGBA', s.size, (40, 8, 10, 0)); shl.putalpha(sha)
    sh.alpha_composite(shl, (cx - d // 2 + 4, cy - d // 2 + 14)); sh = sh.filter(ImageFilter.GaussianBlur(12))
    layer.alpha_composite(sh); layer.alpha_composite(s, (cx - d // 2, cy - d // 2))
    L = arr(layer); ml, mr = crack_masks((W, H), cx, cy, r)
    for side, m in (('l', ml), ('r', mr)):
        # the broken edge is a touch darker, so the crack reads
        edge = ndimage.gaussian_filter(m, 2.2); rim = np.clip(1 - np.abs(edge - .5) * 2, 0, 1) * (L[..., 3] > .4)
        c = L.copy(); c[..., 3] *= m   # no drawn crack: the seal looks whole until it breaks
        img(c).save(os.path.join(OUT, f'seal-{side}.webp'), quality=84, method=6)
        print('seal', side, os.path.getsize(os.path.join(OUT, f'seal-{side}.webp')))
    # the seal on its own, for the page (RSVP, invite card, closing)
    small = seal.resize((360, 360), Image.LANCZOS); small.save(os.path.join(OUT, 'seal.webp'), quality=86, method=6)
    print('seal.webp', os.path.getsize(os.path.join(OUT, 'seal.webp')))

def paper_fibres(w, h, strength):
    p = Image.open(os.path.join(ART, 'heirloom-01-paper-texture.png')).convert('L')
    tile = Image.new('L', (max(w, 1254), max(h, 1254)))
    for y in range(0, tile.height, 1254):
        for x in range(0, tile.width, 1254): tile.paste(p, (x, y))
    t = arr(tile.crop((0, 0, w, h)))
    t = t - ndimage.gaussian_filter(t, 18)            # keep the fibres, drop the broad tone
    t = t / (np.std(t) + 1e-6)
    return 1 + strength * t

def retexture(name, strength=.055):
    p = os.path.join(OUT, name + '.webp'); im = Image.open(p).convert('RGBA'); a = arr(im)
    f = paper_fibres(im.width, im.height, strength)
    a[..., :3] = np.clip(a[..., :3] * f[..., None], 0, 1)
    img(a).save(p, quality=76, method=6); print(name, os.path.getsize(p))

if __name__ == '__main__' and len(sys.argv) == 1:
    seal = red_seal(); stage_seals(seal)
    for n, s in (('env-pocket', .035), ('env-flap', .035), ('env-flapin', .03), ('card', .025)): retexture(n, s)

# ── page pieces at the same finish ──
def tileable(a, w):
    # cross-fade a texture with itself shifted by half, so it repeats without seams
    h, wd = a.shape; y = np.sin(np.linspace(0, np.pi, h))[:, None]; x = np.sin(np.linspace(0, np.pi, wd))[None, :]
    m = (y * x) ** .5
    return a * m + np.roll(np.roll(a, h // 2, 0), wd // 2, 1) * (1 - m)

def paper_tiles():
    p = arr(Image.open(os.path.join(ART, 'heirloom-01-paper-texture.png')).convert('L').crop((100, 100, 740, 740)))
    t = p - ndimage.gaussian_filter(p, 14); t = t / (np.std(t) + 1e-6); t = tileable(t, 640)
    for name, base, k in (('paper-milk', (251, 246, 238), .028), ('paper-blush', (247, 234, 223), .028), ('paper-red', (164, 16, 38), .07)):
        c = np.array(base, np.float32) / 255 * (1 + k * t)[..., None]
        img(c).save(os.path.join(OUT, name + '.webp'), quality=72, method=6); print(name, os.path.getsize(os.path.join(OUT, name + '.webp')))

def sphere(r, ramp_stops, light=(-.45, -.6, .66)):
    n = int(r * 2 + 4); yy, xx = np.mgrid[0:n, 0:n].astype(np.float32); c = n / 2
    dx, dy = (xx - c) / r, (yy - c) / r; d2 = dx * dx + dy * dy; inside = d2 < 1
    z = np.sqrt(np.clip(1 - d2, 0, 1)); L = np.array(light, np.float32); L /= np.linalg.norm(L)
    diff = np.clip(dx * L[0] + dy * L[1] + z * L[2], 0, 1)
    rv = 2 * diff * z - L[2]; spec = np.clip(rv, 0, 1) ** 28
    col = ramp(diff * .85 + .1, ramp_stops) + spec[..., None] * .9
    a = np.clip((1 - np.sqrt(d2)) * r * 1.2, 0, 1) * inside
    return np.dstack([np.clip(col, 0, 1), a])

GOLD = [(0, (92, 58, 10)), (.4, (168, 112, 26)), (.7, (224, 172, 64)), (1, (255, 236, 170))]
RED = [(0, (70, 4, 14)), (.5, (160, 16, 36)), (1, (240, 110, 110))]

def bead_strand(name, W=1600, H=260, sag=150, seed=3):
    # a string of gold beads hanging between two points, with a small red bead every so often
    rng = np.random.default_rng(seed); can = np.zeros((H, W, 4), np.float32)
    xs = np.linspace(-20, W + 20, 400); ys = 30 + sag * (1 - ((xs - W / 2) / (W / 2 + 20)) ** 2)
    # the thread
    th = Image.new('RGBA', (W, H)); from PIL import ImageDraw; dr = ImageDraw.Draw(th)
    dr.line(list(zip(xs.tolist(), ys.tolist())), fill=(150, 104, 30, 200), width=3)
    can = arr(th)
    seg = np.cumsum(np.r_[0, np.hypot(np.diff(xs), np.diff(ys))]); r = 11; step = r * 2.05
    k = 0
    for s in np.arange(0, seg[-1], step):
        x = np.interp(s, seg, xs); y = np.interp(s, seg, ys); k += 1
        b = sphere(r * (0.78 if k % 7 == 0 else 1), RED if k % 7 == 0 else GOLD)
        bh, bw = b.shape[:2]; x0, y0 = int(x - bw / 2), int(y - bh / 2)
        if x0 < 0 or y0 < 0 or x0 + bw > W or y0 + bh > H: continue
        sub = can[y0:y0 + bh, x0:x0 + bw]; a = b[..., 3:4]
        sub[..., :3] = b[..., :3] * a + sub[..., :3] * (1 - a); sub[..., 3:4] = a + sub[..., 3:4] * (1 - a)
    # a soft shadow under the strand
    sh = ndimage.gaussian_filter(can[..., 3], 5); sh = np.roll(sh, 7, 0) * .35
    out = can.copy(); a = out[..., 3]; out[..., 3] = a + sh * (1 - a); out[..., :3] = out[..., :3] * (a / np.maximum(out[..., 3], 1e-6))[..., None] + np.array([.3, .18, .08]) * (sh * (1 - a) / np.maximum(out[..., 3], 1e-6))[..., None]
    im = img(out); im.save(os.path.join(OUT, name + '.webp'), quality=80, method=6)
    im.resize((W // 2, H // 2), Image.LANCZOS).save(os.path.join(OUT, name + '-800.webp'), quality=80, method=6)
    print(name, os.path.getsize(os.path.join(OUT, name + '.webp')))

def petals():
    # four rose petals, softly lit, for the petals that drift down the page: broad at the top with a small dip, a pale
    # heel where the petal met the flower, deeper colour towards the rim
    specs = ((112, 124, .14, 0, .10), (100, 120, -.2, 1, .14), (124, 110, .06, 2, .08), (92, 118, .26, 0, .12))
    tones = [[(0, (120, 8, 28)), (.55, (190, 26, 52)), (1, (244, 150, 150))], [(0, (156, 22, 70)), (.55, (220, 74, 116)), (1, (252, 196, 206))],
             [(0, (112, 8, 18)), (.55, (172, 20, 38)), (1, (236, 130, 120))]]
    for i, (w, h, bend, tone, dip) in enumerate(specs):
        n = 160; yy, xx = np.mgrid[0:n, 0:n].astype(np.float32); u = (xx - n / 2) / (w / 2); v = (yy - n / 2) / (h / 2)
        u = u - bend * v * v
        top = -np.sqrt(np.clip(1 - u * u, 0, 1)) + dip * np.exp(-(u * 5) ** 2)   # a rounded top with a small dip
        width = np.where(v < 0, 1.0, np.clip(1 - v, 0, 1) ** .8)                 # narrowing to the heel
        inside = (np.abs(u) < width) & (v > top) & (np.abs(u) < 1) & (v < 1)
        width = np.minimum(width, np.sqrt(np.clip(1 - np.minimum(v, 0) ** 2, 0, 1)))
        rim = np.clip(np.minimum(width - np.abs(u), v - top) * 5, 0, 1)
        cup = ndimage.gaussian_filter((rim * inside).astype(np.float32), 4)
        gy, gx = np.gradient(cup); shade = np.clip(1 + 4 * (gx + gy), .78, 1.18)
        t = .32 + .38 * rim + .45 * np.clip((v - .3) / .7, 0, 1) ** 1.5   # deeper at the rim, paler at the heel
        col = ramp(np.clip(t, 0, 1), tones[tone]) * shade[..., None]
        a = ndimage.gaussian_filter(inside.astype(np.float32), 1.2)
        img(np.dstack([np.clip(col, 0, 1), a])).save(os.path.join(OUT, f'petal-{i + 1}.webp'), quality=82, method=6)
    print('petals', sum(os.path.getsize(os.path.join(OUT, f'petal-{i}.webp')) for i in range(1, 5)))

if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'page':
    paper_tiles(); bead_strand('beads'); petals()
if __name__ == '__main__' and sys.argv[1:] == ['petals']: petals()
