# Swarn Sutra (golden thread) — envelope, liner, gold seal and card for swarn-sutra-wedding-001.
# Built from NYOTLY's own library pieces (ivory-floral-wedding envelope flaps, paper, gold foil, wax seal; royal-mirror-garden divider)
# plus procedural drawing. Output: public/engine/templates/swarn-sutra-wedding-001/assets/*.webp
import numpy as np, math
from PIL import Image, ImageDraw, ImageFilter, ImageChops
L = 'public/library/'; O = 'public/engine/templates/swarn-sutra-wedding-001/assets/'
W, H = 1000, 1400
def ld(p): return Image.open(L + p).convert('RGBA')
foil = ld('ivory-floral-wedding/textures/ivory-gold-foil-v1.webp').convert('RGB')
paper = ld('ivory-floral-wedding/paper/ivory-paper-v1.webp').convert('RGB')
def tile(img, w, h):
    out = Image.new('RGB', (w, h)); iw, ih = img.size
    for y in range(0, h, ih):
        for x in range(0, w, iw): out.paste(img, (x, y))
    return out
def champagne(im):   # ivory → warm champagne ivory
    a = np.asarray(im.convert('RGBA')).astype(float); rgb = a[..., :3]
    rgb = rgb * np.array([1.0, .965, .905]) ; a[..., :3] = np.clip(rgb, 0, 255); return Image.fromarray(a.astype('uint8'))
def gold_map(gray, lo=(70, 44, 12), mid=(196, 150, 70), hi=(255, 240, 190)):
    g = np.asarray(gray).astype(float) / 255; g = g[..., None]
    lo, mid, hi = map(np.array, (lo, mid, hi))
    out = np.where(g < .55, lo + (mid - lo) * (g / .55), mid + (hi - mid) * ((g - .55) / .45))
    return Image.fromarray(np.clip(out, 0, 255).astype('uint8'))
def save(im, name, q=90, small=None):
    im.save(O + name + '.webp', quality=q, method=6)
    if small: im.resize((small, round(im.height * small / im.width)), Image.LANCZOS).save(O + name + '-800.webp', quality=q, method=6)

# ── liner: deep maroon with a staggered golden buti ──
def liner(w, h):
    base = Image.new('RGB', (w, h), (92, 18, 32)); d = ImageDraw.Draw(base)
    yy, xx = np.mgrid[0:h, 0:w]; shade = 1 - .35 * ((xx - w / 2) ** 2 / (w * w) + (yy - h * .3) ** 2 / (h * h))
    base = Image.fromarray(np.clip(np.asarray(base).astype(float) * shade[..., None], 0, 255).astype('uint8'))
    m = Image.new('L', (w, h), 0); md = ImageDraw.Draw(m); s = 70
    for j, y in enumerate(range(-s, h + s, s)):
        for x in range(-s, w + s, s):
            cx = x + (s // 2 if j % 2 else 0); cy = y
            # buti: a small paisley drop with a dot, plus a tiny four-petal flower between
            md.ellipse((cx - 7, cy - 4, cx + 7, cy + 12), fill=230); md.polygon([(cx - 6, cy), (cx + 3, cy - 16), (cx + 6, cy + 2)], fill=230)
            md.ellipse((cx - 2, cy + 2, cx + 2, cy + 6), fill=0)
            fx, fy = cx + s // 2, cy + s // 2
            for a in range(4):
                ax, ay = math.cos(a * math.pi / 2) * 5, math.sin(a * math.pi / 2) * 5; md.ellipse((fx + ax - 3, fy + ay - 3, fx + ax + 3, fy + ay + 3), fill=170)
    gold = tile(foil.resize((600, 600)), w, h)
    base.paste(gold, (0, 0), m.filter(ImageFilter.GaussianBlur(.6)))
    return base
lin = liner(W, H); save(lin, 'liner', 86)

# ── envelope pocket (left, right, bottom flaps over the liner-less back) ──
def fitw(im, w): return im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
def fith(im, h): return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
fl = champagne(fith(ld('ivory-floral-wedding/envelope/ivory-flap-left-v1.webp'), H)); fr = champagne(fith(ld('ivory-floral-wedding/envelope/ivory-flap-right-v1.webp'), H))
fb = champagne(fitw(ld('ivory-floral-wedding/envelope/ivory-flap-bottom-v1.webp'), W)); ft = champagne(ld('ivory-floral-wedding/envelope/ivory-flap-top-v1.webp').resize((W, 700), Image.LANCZOS))
def shadow(im, r=14, a=.35, dy=6):
    al = im.split()[3].filter(ImageFilter.GaussianBlur(r)); sh = Image.new('RGBA', im.size, (40, 20, 10, 0)); sh.putalpha(al.point(lambda v: int(v * a))); return sh, dy
pocket = Image.new('RGBA', (W, H), (0, 0, 0, 0))
back = champagne(ld('ivory-floral-wedding/envelope/ivory-envelope-back-v1.webp').resize((W, H), Image.LANCZOS)); WY = int(H * .47)
bm = Image.new('L', (W, H), 0); ImageDraw.Draw(bm).rectangle((0, WY, W, H), fill=255); back.putalpha(ImageChops.multiply(back.split()[3], bm)); pocket.alpha_composite(back)
for im, x, y in ((fl, 0, 0), (fr, W - fr.width, 0), (fb, 0, H - fb.height)):
    sh, dy = shadow(im); pocket.alpha_composite(sh, (x, y - dy if im is fb else y)); pocket.alpha_composite(im, (x, y))
save(pocket, 'pocket', 88)
# back of the envelope interior (seen through the opening): the liner, clipped to the envelope
save(lin, 'inside', 84)
# top flap: outer face, and inner face (liner with a gold edge) — same silhouette
save(ft, 'flap', 88)
a = ft.split()[3]; inner = Image.new('RGBA', ft.size); inner.paste(lin.crop((0, 0, ft.width, ft.height)), (0, 0)); inner.putalpha(a)
edge = ImageChops.subtract(a, a.filter(ImageFilter.MinFilter(9))); g = tile(foil.resize((500, 500)), ft.width, ft.height).convert('RGBA'); g.putalpha(edge)
inner.alpha_composite(g); inner = inner.transpose(Image.FLIP_TOP_BOTTOM); save(inner, 'flapin', 86)
print('flap', ft.size, 'pocket tops', fb.height, fl.width)

# ── gold wax seal with a smooth domed centre for the monogram ──
seal = ld('ivory-floral-wedding/wax-seal/ivory-wax-seal-v1.webp'); S = 700; seal = seal.resize((S, round(seal.height * S / seal.width)), Image.LANCZOS)
al = seal.split()[3].point(lambda v: 0 if v < 40 else v); gray = seal.convert('L'); gray = Image.fromarray(np.clip((np.asarray(gray).astype(float) - 120) * 1.9, 0, 255).astype('uint8'))
gs = gold_map(gray).convert('RGBA'); gs.putalpha(al)
cx, cy = S / 2, seal.height / 2; R = S * .27
yy, xx = np.mgrid[0:seal.height, 0:S]; rr = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / R
dome = np.clip(1 - rr ** 2, 0, 1); light = np.clip(.62 + .38 * dome - .25 * ((xx - cx + R * .4) ** 2 + (yy - cy + R * .45) ** 2) ** .5 / R * .5, 0, 1)
dg = gold_map(Image.fromarray((light * 255).astype('uint8'))).convert('RGBA'); dm = Image.fromarray((np.clip((1.02 - rr) * 40, 0, 1) * 255).astype('uint8'))
gs.paste(dg, (0, 0), dm)
ring = Image.new('L', gs.size, 0); ImageDraw.Draw(ring).ellipse((cx - R - 3, cy - R - 3, cx + R + 3, cy + R + 3), outline=255, width=5)
rim = Image.new('RGBA', gs.size, (120, 80, 22, 255)); rim.putalpha(ring.filter(ImageFilter.GaussianBlur(1.5)).point(lambda v: int(v * .8))); gs.alpha_composite(rim)
save(gs, 'seal', 90)
print('seal', gs.size, 'R', R)

# ── the card: heavy cotton ivory, double gold-foil border, lotus finials ──
CW, CH = 1000, 1400
card = champagne(paper.resize((CW, round(paper.height * CW / paper.width)), Image.LANCZOS).crop((0, 0, CW, CH)).convert('RGBA'))
noise = Image.effect_noise((CW, CH), 18).convert('L'); card = Image.blend(card, Image.merge('RGBA', (noise, noise, noise, Image.new('L', (CW, CH), 255))), .04)
m = Image.new('L', (CW, CH), 0); d = ImageDraw.Draw(m)
d.rounded_rectangle((44, 44, CW - 44, CH - 44), 26, outline=255, width=5); d.rounded_rectangle((64, 64, CW - 64, CH - 64), 18, outline=255, width=2)
for (x, y) in ((64, 64), (CW - 64, 64), (64, CH - 64), (CW - 64, CH - 64)):
    d.ellipse((x - 12, y - 12, x + 12, y + 12), outline=255, width=3); d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=255)
gl = foil.resize((CH, CH), Image.LANCZOS).crop((0, 0, CW, CH)).convert('RGBA'); gl.putalpha(m); card.alpha_composite(gl)
div = ld('royal-mirror-garden/extras/rmg-x04-divider-lotus-gold-v1.webp'); div = fitw(div, 380)
card.alpha_composite(div, ((CW - div.width) // 2, 74)); card.alpha_composite(div.transpose(Image.FLIP_TOP_BOTTOM), ((CW - div.width) // 2, CH - 74 - div.height))
save(card.convert('RGB'), 'card', 88, small=800)
print('done')

# ── demo gallery: six painted scenes composed from the royal-mirror-garden library (sample artwork, never presented as photos) ──
R = 'royal-mirror-garden/'
sky = ld(R + 'hero/rmg-011-sky-v1.webp').convert('RGB')
def scene(name, parts, crop_x=.5, tint=None):
    PW, PH = 1200, 1500
    s = sky.resize((round(sky.width * PH / sky.height), PH), Image.LANCZOS); x0 = int((s.width - PW) * crop_x); base = s.crop((x0, 0, x0 + PW, PH)).convert('RGBA')
    for p, w, cx, by in parts:
        im = ld(R + p); im = fitw(im, int(PW * w)); base.alpha_composite(im, (int(PW * cx - im.width / 2), int(PH * by - im.height)))
    yy, xx = np.mgrid[0:PH, 0:PW]; v = 1 - .28 * (((xx - PW / 2) / PW) ** 2 + ((yy - PH * .55) / PH) ** 2) * 2
    a = np.asarray(base).astype(float); a[..., :3] *= v[..., None]
    out = Image.fromarray(np.clip(a, 0, 255).astype('uint8')).convert('RGB'); save(out, name, 84, small=800)
scene('art-mandap', [('hero/rmg-015-mandap-v1.webp', 1.15, .5, 1.02)], .3)
scene('art-pool', [('hero/rmg-013-palace-wall-v1.webp', 1.9, .5, .78), ('hero/rmg-017-reflecting-pool-v1.webp', 1.3, .5, 1.04)], .6)
scene('art-arches', [('hero/rmg-014-arches-cypress-v1.webp', 2.0, .5, 1.0)], .8)
scene('art-lanterns', [('hero/rmg-018-lantern-01-v1.webp', .34, .22, .62), ('hero/rmg-018-lantern-03-v1.webp', .4, .52, .78), ('hero/rmg-018-lantern-02-v1.webp', .32, .82, .58)], .1)
scene('art-palace', [('hero/rmg-x55-hero-panorama-c-v1.webp', 2.4, .5, 1.0)], .45)
scene('art-diyas', [('hero/rmg-017-reflecting-pool-opt-b-v1.webp', 1.5, .5, 1.0), ('hero/rmg-019-diya-01-v1.webp', .3, .3, .97), ('hero/rmg-019-diya-02-v1.webp', .3, .72, .97)], .95)
print('scenes done')
