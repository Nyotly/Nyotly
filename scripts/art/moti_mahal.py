"""Moti Mahal (moti-mahal-blush-wedding-001, moti-mahal-ivory-wedding-001): original artwork for a carved
mother-of-pearl wedding envelope. Drawn from scratch for NYOTLY (no photos, no traced references).

Each motif (lotus, kalka paisley, mango leaf, jaali, scallops, pearls) is drawn as a height map, blurred into soft
relief, then lit like carved paper: diffuse + a sharp pearl specular + a faint nacre shimmer that shifts with the slope.
Two colourways: blush pearl with rose gold (A) and ivory pearl with antique gold (B).

Stage layers are 900 x 1600 (9:16) and drawn in their final place:
  back     the inside of the envelope (jaali liner)
  card     the invitation card: x 40..860, y 50..1550, a cusped Mughal arch frame (text is live, laid over in code)
  pocket   the front of the envelope (side and bottom flaps); transparent above the V (0,0)-(900,0)-(450,700)
  flap     the top flap, tip at (450, 800); includes its soft shadow on the pocket
  flapin   the inside of the flap (seen once it turns past 90 degrees), drawn mirrored so it reads correctly
  ribbonl / ribbonr / bow  a satin ribbon round the card at y 800, split at the centre, and its bow
Other: seal (480 sq, live initials laid over), corner, divider, frame (oval photo frame), paper (seamless 512 tile).
Writes WebP to public/img/moti-mahal/<blush|ivory>/.  Needs numpy + Pillow only."""
import math, os
import numpy as np
from PIL import Image, ImageDraw

ROOT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'img', 'moti-mahal')
W, H = 900, 1600
SS = 2   # supersampling for masks

PAL = {
  'blush': dict(base=(246, 226, 224), shade=(201, 160, 166), hi=(255, 251, 249), iri1=(232, 222, 248), iri2=(252, 226, 210),
                deep=(232, 205, 205), seal=(190, 124, 106), sealhi=(246, 204, 186), sealsh=(122, 70, 60),
                rib=(240, 204, 204), ribsh=(190, 138, 142), ribhi=(255, 242, 240)),
  'ivory': dict(base=(247, 240, 226), shade=(196, 176, 140), hi=(255, 253, 246), iri1=(236, 238, 226), iri2=(250, 236, 214),
                deep=(234, 224, 202), seal=(178, 140, 70), sealhi=(240, 214, 150), sealsh=(112, 82, 36),
                rib=(236, 220, 184), ribsh=(178, 150, 100), ribhi=(255, 248, 230)),
}

# ───────── numpy helpers ─────────
def gk(r):
    s = max(r, .5); n = int(s * 3) + 1
    x = np.arange(-n, n + 1); k = np.exp(-x * x / (2 * s * s)); return k / k.sum()
def blur(a, r, wrap=False):
    if r <= 0: return a
    k = gk(r); n = len(k) // 2
    mode = 'wrap' if wrap else 'reflect'
    p = np.pad(a, ((n, n), (n, n)), mode=mode)
    # separable convolution through cumulative FFT-free sliding (np.convolve per axis via apply_along_axis is slow) → use FFT
    def conv1(arr, axis):
        L = arr.shape[axis]; m = L + len(k) - 1
        f = np.fft.rfft(arr, m, axis=axis) * np.fft.rfft(k, m).reshape([-1 if i == axis else 1 for i in range(2)])
        out = np.fft.irfft(f, m, axis=axis)
        sl = [slice(None)] * 2; sl[axis] = slice(n, n + L); return out[tuple(sl)]
    out = conv1(conv1(p, 0), 1)
    return out[n:-n, n:-n]

def noise(h, w, r, seed, wrap=False):
    g = np.random.default_rng(seed).standard_normal((h, w))
    b = blur(g, r, wrap); return (b - b.mean()) / (b.std() + 1e-9)

class Mask:
    """Draw shapes at 2x, return an antialiased float mask."""
    def __init__(s, w=W, h=H): s.w, s.h = w, h; s.im = Image.new('L', (w * SS, h * SS), 0); s.d = ImageDraw.Draw(s.im)
    def poly(s, pts, v=255): s.d.polygon([(x * SS, y * SS) for x, y in pts], fill=v); return s
    def circle(s, x, y, r, v=255): s.d.ellipse([(x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS], fill=v); return s
    def ellipse(s, x, y, rx, ry, v=255): s.d.ellipse([(x - rx) * SS, (y - ry) * SS, (x + rx) * SS, (y + ry) * SS], fill=v); return s
    def line(s, pts, wd, v=255):
        s.d.line([(x * SS, y * SS) for x, y in pts], fill=v, width=max(1, int(wd * SS)), joint='curve')
        for x, y in (pts[0], pts[-1]): s.circle(x, y, wd / 2, v)
        return s
    def rect(s, x0, y0, x1, y1, r=0, v=255): s.d.rounded_rectangle([x0 * SS, y0 * SS, x1 * SS, y1 * SS], radius=r * SS, fill=v); return s
    def arr(s): return np.asarray(s.im.resize((s.w, s.h), Image.LANCZOS), dtype=np.float32) / 255

# ───────── motif geometry ─────────
def rot(pts, cx, cy, a):
    c, s_ = math.cos(a), math.sin(a)
    return [(cx + (x - cx) * c - (y - cy) * s_, cy + (x - cx) * s_ + (y - cy) * c) for x, y in pts]
def petal(bx, by, ang, ln, wd, tip=1.0, n=40):
    """A lens petal from base (bx,by) pointing at angle ang (0 = up)."""
    L, R = [], []
    for i in range(n + 1):
        t = i / n; w = wd * (math.sin(math.pi * t) ** .75) * (1 - .25 * t) ** tip
        L.append((-w, -ln * t)); R.append((w, -ln * t))
    pts = L + R[::-1]
    c, s_ = math.cos(ang), math.sin(ang)
    return [(bx + x * c - y * s_, by + x * s_ + y * c) for x, y in pts]
def bez(p0, p1, p2, n=30):
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0], (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]) for t in [i / n for i in range(n + 1)]]
def paisley(cx, cy, sz, ang=0, flip=False, n=120):
    """Kalka (buta): a round teardrop body whose pointed tip leans over and curls to one side."""
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        x = sz * math.sin(t) * math.sin(t / 2) ** 1.1
        y = -sz * math.cos(t) * 1.25 + sz * .15
        up = max(0.0, -y / sz)
        x += sz * .95 * up ** 2.4           # the tip leans
        y += sz * .25 * up ** 3             # and droops as it curls
        pts.append((x, y))
    if flip: pts = [(-x, y) for x, y in pts]
    return rot([(cx + x, cy + y) for x, y in pts], cx, cy, ang)
def vine(m, pts, wd, leaf_every=60, leaf_len=46, leaf_w=13, side_flip=1):
    """A stem with alternating mango leaves."""
    m.line(pts, wd); acc = 0; k = 0
    for i in range(1, len(pts)):
        acc += math.dist(pts[i], pts[i - 1])
        if acc >= leaf_every:
            acc = 0; k += 1
            dx, dy = pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]
            a = math.atan2(dx, -dy) + (1 if k % 2 else -1) * 0.9 * side_flip
            m.poly(petal(pts[i][0], pts[i][1], a, leaf_len, leaf_w))
    return m
def bud(m, x, y, s, ang=0):
    m.poly(petal(x, y, ang, s, s * .32))
    for a in (-.5, .5): m.poly(petal(x, y + s * .05, ang + a, s * .55, s * .16))
    return m
def lotus(m, cx, cy, s, back=None, h=1.0):
    """Front view lotus, base at (cx,cy), size s. Draws on mask m (front) and back (behind)."""
    tgt = back or m
    for a in (-.75, -.38, .38, .75):
        tgt.poly(petal(cx, cy, a, s * 1.0, s * .26), int(200 * h))
    for a in (-1.18, 1.18):
        m.poly(petal(cx, cy + s * .05, a, s * .72, s * .22), int(230 * h))
    for a in (-.55, .55):
        m.poly(petal(cx, cy, a, s * .95, s * .27), int(245 * h))
    m.poly(petal(cx, cy, 0, s * 1.1, s * .3), 255)
    m.ellipse(cx, cy + s * .04, s * .5, s * .1, int(230 * h))

def lotus_h(cx, cy, s, w=W, hh=H):
    """Relief of one lotus: layered petals, each a soft pillow, with a central groove per petal."""
    out = np.zeros((hh, w), np.float32)
    layers = [((-.75, -.38, .38, .75), 1.0, .26, .55, 0), ((-1.18, 1.18), .72, .22, .7, s * .05), ((-.55, .55), .95, .27, .85, 0), ((0,), 1.1, .3, 1.0, 0)]
    for angs, ln, wd, ht, dy in layers:
        m = Mask(w, hh); g = Mask(w, hh)
        for a in angs:
            m.poly(petal(cx, cy + dy, a, s * ln, s * wd))
            tipx = cx + math.sin(a) * s * ln * .8; tipy = cy + dy - math.cos(a) * s * ln * .8
            g.line([(cx + math.sin(a) * s * ln * .12, cy + dy - math.cos(a) * s * ln * .12), (tipx, tipy)], max(2, s * .02))
        a = m.arr(); gg = g.arr()
        p = blur(a, s * .06) * .7 + blur(a, s * .02) * .3
        out = np.maximum(out, (p - blur(gg, s * .012) * .25) * ht)
    m = Mask(w, hh); m.ellipse(cx, cy + s * .04, s * .5, s * .1)
    out = np.maximum(out, blur(m.arr(), s * .03) * .75)
    return out

def pillow(m, r1, r2=None, k=.7):
    a = m.arr(); r2 = r2 or r1 / 3
    return blur(a, r1) * k + blur(a, r2) * (1 - k)

def pearls_along(m, pts, r, step):
    acc = 0; last = pts[0]; m.circle(*last, r)
    for p in pts[1:]:
        acc += math.dist(p, last); last = p
        if acc >= step: m.circle(*p, r); acc = 0
    return m

# ───────── shading ─────────
def shade(h, pal, k=60.0, spec=48, alpha=None, metal=False, base=None, nacre=True, seed=1, wrap=False):
    hh, ww = h.shape
    gy, gx = np.gradient(h * k)
    nx, ny, nz = -gx, -gy, np.ones_like(h); n = np.sqrt(nx * nx + ny * ny + 1); nx, ny, nz = nx / n, ny / n, nz / n
    L = np.array([-.42, -.62, .66]); L = L / np.linalg.norm(L)
    dif = np.clip(nx * L[0] + ny * L[1] + nz * L[2], 0, 1)
    Hv = L + np.array([0, 0, 1.]); Hv = Hv / np.linalg.norm(Hv)
    sp = np.clip(nx * Hv[0] + ny * Hv[1] + nz * Hv[2], 0, 1) ** spec
    cav = np.clip(blur(h, 9, wrap) - h, 0, None); ao = 1 - np.clip(cav * 2.2, 0, .45)
    flat = L[2]   # diffuse of a flat surface → 1.0 relative brightness
    rel = dif / flat
    if metal:
        b = np.array(pal['seal'], float); hi = np.array(pal['sealhi'], float); sh = np.array(pal['sealsh'], float)
    else:
        b = np.array(base or pal['base'], float); hi = np.array(pal['hi'], float); sh = np.array(pal['shade'], float)
    t = np.clip(rel, 0, 1.25)[..., None]
    col = np.where(t < 1, sh + (b - sh) * t, b + (hi - b) * (t - 1) * 4)
    if nacre and not metal:
        ang = np.arctan2(ny, nx); slope = np.clip(np.sqrt(nx * nx + ny * ny) * 3, 0, 1)
        nz_ = noise(hh, ww, 26, seed, wrap) * .5 + noise(hh, ww, 6, seed + 1, wrap) * .2
        w1 = np.clip(.5 + .5 * np.cos(ang * 2 + nz_ * 2.2), 0, 1)[..., None] * (.18 + slope[..., None] * .5)
        tint = np.array(pal['iri1'], float) * w1 + np.array(pal['iri2'], float) * (1 - w1)
        col = col * (1 - .3 * (.4 + slope[..., None] * .6)) + tint * (.3 * (.4 + slope[..., None] * .6))
        col += (noise(hh, ww, 1.2, seed + 2, wrap) * 1.6)[..., None]   # paper grain
    col = col * ao[..., None]
    col = col + sp[..., None] * (np.array([255, 255, 255.]) - col) * (.85 if metal else .55)
    rgb = np.clip(col, 0, 255).astype(np.uint8)
    if alpha is None: return Image.fromarray(rgb, 'RGB')
    a = (np.clip(alpha, 0, 1) * 255).astype(np.uint8)
    return Image.fromarray(np.dstack([rgb, a]), 'RGBA')

def drop(alpha, dx, dy, r, op):
    s = np.zeros_like(alpha); s[max(dy, 0):, max(dx, 0):] = alpha[:alpha.shape[0] - max(dy, 0), :alpha.shape[1] - max(dx, 0)]
    return blur(s, r) * op

def comp(top_rgba, shadow, col=(70, 40, 40)):
    """Put a soft shadow under an RGBA image (premultiplied over)."""
    t = np.asarray(top_rgba, float) / 255; a = t[..., 3:4]
    sa = np.clip(shadow, 0, 1)[..., None] * (1 - a)
    rgb = t[..., :3] * a + np.array(col, float) / 255 * sa
    outa = a + sa
    rgb = np.where(outa > 0, rgb / np.maximum(outa, 1e-6), 0)
    return Image.fromarray(np.dstack([(rgb * 255).clip(0, 255), (outa * 255).clip(0, 255)]).astype(np.uint8), 'RGBA')

def save(im, theme, name, q=84):
    d = os.path.join(ROOT, theme); os.makedirs(d, exist_ok=True)
    p = os.path.join(d, name + '.webp'); im.save(p, 'WEBP', quality=q, method=6); print(theme, name, os.path.getsize(p) // 1024, 'KB')

# ───────── pieces ─────────
def jaali(w, h, cell, wrap=False, line=5):
    """A lattice of eight-point stars and lozenges (low relief)."""
    m = Mask(w, h)
    for y in range(-cell, h + cell, cell):
        for x in range(-cell, w + cell, cell):
            cx, cy = x + cell / 2, y + cell / 2
            star = []
            for i in range(16):
                r = cell * (.36 if i % 2 == 0 else .2); a = math.pi * i / 8
                star.append((cx + r * math.cos(a), cy + r * math.sin(a)))
            m.line(star + [star[0]], line)
            m.circle(x, y, cell * .07)
    return m

def back_layer(pal, seed):
    m = jaali(W, H, 110, line=4)
    h = pillow(m, 3, 1, .6) * .35 + noise(H, W, 60, seed) * .02
    return shade(h, pal, k=40, base=pal['deep'], seed=seed)

def card_layer(pal, seed):
    x0, y0, x1, y1 = 40, 50, 860, 1550
    body = Mask().rect(x0, y0, x1, y1, 26).arr()
    h = body * .15
    # raised outer band and an inner rule
    band = Mask().rect(x0 + 22, y0 + 22, x1 - 22, y1 - 22, 18); band.rect(x0 + 48, y0 + 48, x1 - 48, y1 - 48, 12, v=0)
    h += pillow(band, 6, 2) * .5
    # the cusped Mughal arch
    cx = 450; ax0, ax1, ay, top = 110, 790, 470, 170
    arch = []
    for i in range(121):
        t = i / 120; a = math.pi * t
        x = cx - (cx - ax0) * math.cos(a); y = ay - (ay - top) * math.sin(a) ** .85
        y -= 18 * abs(math.sin(a * 7)) * (1 - abs(math.cos(a)))   # cusps
        arch.append((x, y))
    path = [(ax0, 1420)] + arch + [(ax1, 1420)]
    rule = Mask().line(path, 7); h += pillow(rule, 3, 1) * .45
    pearl = pearls_along(Mask(), [(ax0 - 26, 1420)] + [(x - (x - cx) * .0 + (x - cx) * .06, y - 26) for x, y in arch] + [(ax1 + 26, 1420)], 6.5, 22)
    h += blur(pearl.arr(), 3.2) * 1.0
    h += lotus_h(cx, 210, 120) * .9
    # paisleys in the four corners, leaves between
    for (px, py, ang, fl) in ((150, 1420, -.4, False), (750, 1420, .4, True)):
        pm = Mask().poly(paisley(px, py, 46, ang, fl)); h += pillow(pm, 10, 3) * .8
        inner = Mask().line(paisley(px, py, 28, ang, fl) + paisley(px, py, 28, ang, fl)[:1], 4); h -= blur(inner.arr(), 2) * .18
    for (px, py) in ((140, 160), (760, 160)):
        lm = Mask()
        for a in (-.9, -.3, .3, .9): lm.poly(petal(px, py + 40, a + (0 if px < 450 else 0), 58, 14))
        h += pillow(lm, 6, 2) * .6
    # a thin bottom garland
    garl = bez((200, 1480), (450, 1520), (700, 1480)); h += blur(pearls_along(Mask(), garl, 5.5, 18).arr(), 2.8) * .8
    a = body
    img = shade(h, pal, k=66, alpha=a, seed=seed)
    return comp(img, drop(a, 0, 14, 22, .32), (90, 50, 50))

def pocket_layer(pal, seed):
    V = [(-2, -2), (902, -2), (450, 700)]
    full = Mask().rect(0, 0, W, H).poly(V, 0).arr()
    left = Mask().poly([(0, 0), (450, 860), (0, 1600)])
    right = Mask().poly([(900, 0), (450, 860), (900, 1600)])
    bottom_pts = bez((0, 1600), (440, 760), (450, 900)) + bez((450, 900), (460, 760), (900, 1600))[1:]
    bottom = Mask().poly(bottom_pts)
    h = (pillow(left, 18, 4, .5) + pillow(right, 18, 4, .5)) * .35
    bm = bottom.arr(); h = np.maximum(h, blur(bm, 16) * .62 + blur(bm, 3) * .1)
    # side flaps: sweeping mango leaves and a paisley each
    for side in (1, -1):
        cx = 450 + side * -300
        lm = Mask()
        x0 = 450 - side * 420
        vine(lm, bez((x0, 1500), (x0 + side * 170, 1050), (x0 + side * 40, 700)), 7, 62, 50, 14, side)
        vine(lm, bez((x0, 980), (x0 + side * 150, 820), (x0 + side * 90, 380)), 6, 56, 44, 12, -side)
        bud(lm, x0 + side * 40, 700, 70, side * .25); bud(lm, x0 + side * 90, 380, 62, side * .2)
        h += pillow(lm, 7, 2.5) * .5 * (1 - blur(bm, 4))
        pm = Mask().poly(paisley(450 + side * -330, 560, 52, side * -.5, side < 0))
        h += pillow(pm, 11, 3) * .55 * (1 - bm)
        sc = pearls_along(Mask(), [(450 + side * -440 + side * (i * 0), 120 + i * 9.6) for i in range(150)], 5, 26)
        h += blur(sc.arr(), 2.6) * .5 * (1 - bm)
    # bottom flap: a big lotus over water lines, two paisleys and a scalloped edge
    h += lotus_h(450, 1260, 170) * .85 * blur(bm, 2)
    for side in (1, -1):
        pm = Mask().poly(paisley(450 + side * 230, 1330, 48, side * .5, side > 0)); h += pillow(pm, 10, 3) * .6 * blur(bm, 2)
    wl = Mask()
    for k in range(5):
        y = 1380 + k * 34; wl.line([(x, y + 7 * math.sin(x / 40 + k)) for x in range(130 + k * 30, 771 - k * 30, 8)], 5)
    h += pillow(wl, 3, 1) * .3 * blur(bm, 2)
    edge = pearls_along(Mask(), bottom_pts[3:-3], 6, 21); h += blur(edge.arr(), 3) * .7
    img = shade(h, pal, k=68, alpha=full, seed=seed)
    return img

def flap_shape():
    return [(0, 0)] + bez((0, 0), (150, 520), (450, 800))[1:] + bez((450, 800), (750, 520), (900, 0))[1:]

def flap_layer(pal, seed):
    fm = Mask().poly(flap_shape()); a = fm.arr()
    h = blur(a, 14) * .5 + blur(a, 3) * .15
    rim = Mask().line(bez((10, 10), (160, 510), (450, 776)) + bez((450, 776), (740, 510), (890, 10))[1:], 10)
    h += pillow(rim, 4, 1.5) * .35
    h += blur(pearls_along(Mask(), bez((40, 40), (180, 500), (450, 744)) + bez((450, 744), (720, 500), (860, 40))[1:], 6, 22).arr(), 3) * .7
    h += lotus_h(450, 640, 190) * .9
    for side in (1, -1):
        pm = Mask().poly(paisley(450 + side * 200, 300, 54, side * .7, side > 0)); h += pillow(pm, 11, 3) * .65
        lm = Mask()
        for k, (dx, dy, ang, ln) in enumerate(((260, 120, 1.25, 120), (330, 200, 1.0, 110), (120, 120, 1.6, 100))):
            lm.poly(petal(450 + side * dx * .9, dy + 60, side * ang, ln, 24))
        h += pillow(lm, 8, 2.5) * .45
    vm = Mask()
    for side in (1, -1):
        vine(vm, bez((450 + side * 60, 560), (450 + side * 230, 470), (450 + side * 330, 150)), 6, 58, 40, 12, side)
        bud(vm, 450 + side * 330, 150, 60, side * .35)
        vine(vm, bez((450 + side * 90, 690), (450 + side * 200, 640), (450 + side * 250, 520)), 5, 50, 34, 10, side)
    h += pillow(vm, 6, 2) * .5
    h *= blur(a, 2)
    img = shade(h, pal, k=70, alpha=a, seed=seed)
    return comp(img, drop(a, 0, 18, 24, .38), (80, 45, 45)), a

def flapin_layer(pal, seed, a):
    m = jaali(W, H, 90, line=3)
    h = (pillow(m, 3, 1, .6) * .3 + blur(a, 10) * .3) * blur(a, 2)
    img = shade(h, pal, k=40, alpha=a, base=pal['deep'], seed=seed)
    return img.transpose(Image.FLIP_TOP_BOTTOM)

def ribbon_layers(pal, seed):
    y, bh = 800, 64
    yy = np.arange(H)[:, None].repeat(W, 1).astype(np.float32)
    band = Mask().rect(40, y - bh / 2, 860, y + bh / 2).arr()
    cyl = np.clip(1 - ((yy - y) / (bh / 2)) ** 2, 0, 1) ** .5
    sheen = 1 + .05 * np.sin(np.arange(W)[None, :] / 23.0) * cyl
    hb = band * cyl * .55 * sheen
    rp = dict(pal); rp.update(base=pal['rib'], shade=pal['ribsh'], hi=pal['ribhi'])
    def satin(h, a, s): return shade(h, rp, k=70, spec=24, alpha=a, nacre=False, seed=s)
    xs = np.arange(W)[None, :]
    al = band * (xs < 451); ar = band * (xs >= 449)
    shb = drop(band, 0, 8, 8, .35)
    left = comp(satin(hb, al, seed), shb * (xs < 451), (90, 50, 50)); right = comp(satin(hb, ar, seed + 1), shb * (xs >= 449), (90, 50, 50))
    # the bow: two loops, a knot and two tails
    bm = Mask(); hm = Mask()
    for s in (1, -1):
        loop = [(450 + s * (math.cos(t) * 120 + 125), y - 6 + math.sin(t) * 62 - math.cos(t) * 10) for t in [i / 60 * 2 * math.pi for i in range(61)]]
        bm.poly(loop); hm.poly([(450 + s * (math.cos(t) * 52 + 128), y - 8 + math.sin(t) * 18) for t in [i / 40 * 2 * math.pi for i in range(41)]])
        tail = [(450 + s * 10, y + 10), (450 + s * 70, y + 210), (450 + s * 112, y + 236), (450 + s * 96, y + 190), (450 + s * 40, y + 12)]
        bm.poly(tail)
    bm.ellipse(450, y, 40, 46)
    a = bm.arr(); hole = hm.arr()
    hbow = blur(a, 22) * .8 + blur(a, 5) * .25 - blur(hole, 10) * .5 + blur(hole, 30) * .2
    kn = Mask().ellipse(450, y, 40, 46).arr(); hbow = np.maximum(hbow, blur(kn, 9) * 1.0)
    bow = comp(satin(hbow, a, seed + 2), drop(a, 0, 12, 12, .4), (90, 50, 50))
    return left, right, bow

def seal_layer(pal, seed):
    S = 480; c = S / 2
    rng = np.random.default_rng(seed)
    blob = []
    for i in range(120):
        t = 2 * math.pi * i / 120
        r = 200 + 9 * math.sin(t * 5 + 1) + 6 * math.sin(t * 11) + rng.normal(0, 1.6)
        blob.append((c + r * math.cos(t), c + r * math.sin(t)))
    m = Mask(S, S).poly(blob); a = m.arr()
    h = blur(a, 20) * .9 + blur(a, 4) * .2
    ring = Mask(S, S); ring.circle(c, c, 160); ring.circle(c, c, 146, v=0)
    h += pillow(ring, 3, 1) * .35
    inner = Mask(S, S).circle(c, c, 140).arr(); h -= blur(inner, 6) * .25   # the pressed well where the initials sit
    petals = Mask(S, S)
    for k in range(16):
        t = 2 * math.pi * k / 16; petals.poly(petal(c + math.cos(t) * 158, c + math.sin(t) * 158, t + math.pi / 2, 28, 9))
    h += pillow(petals, 2.5, 1) * .22
    for k in range(32):
        t = 2 * math.pi * (k + .5) / 32; pm = Mask(S, S).circle(c + math.cos(t) * 176, c + math.sin(t) * 176, 5); h += blur(pm.arr(), 2.5) * .3
    h += noise(S, S, 14, seed) * .004
    img = shade(h * blur(a, 1.5), pal, k=80, spec=22, alpha=a, metal=True, seed=seed)
    return comp(img, drop(a, 0, 10, 12, .45), (60, 30, 25))

def corner_layer(pal, seed):
    S = 520
    m = Mask(S, S); h = np.zeros((S, S), np.float32)
    h += lotus_h(150, 170, 95, S, S) * .9
    for i, (x, y, a, ln) in enumerate(((60, 300, .25, 120), (60, 430, .1, 90), (250, 70, 1.35, 120), (380, 60, 1.5, 90))):
        lm = Mask(S, S).poly(petal(x, y, a, ln, 22)); h += pillow(lm, 7, 2) * .5
    pm = Mask(S, S).poly(paisley(260, 260, 40, -.8)); h += pillow(pm, 9, 3) * .6
    arc = pearls_along(Mask(S, S), [(12 + 330 * math.sin(t), 12 + 330 * math.cos(t)) for t in [i / 200 * math.pi / 2 for i in range(201)]], 5.5, 20)
    h += blur(arc.arr(), 2.8) * .8
    a = np.clip(blur((h > .05).astype(np.float32), 2) * 1.4, 0, 1)
    img = shade(h, pal, k=60, alpha=a, seed=seed)
    return comp(img, drop(a, 0, 6, 8, .3), (90, 50, 50))

def divider_layer(pal, seed):
    w, hh = 900, 170
    h = np.zeros((hh, w), np.float32)
    h += lotus_h(450, 128, 70, w, hh) * .9
    for s in (1, -1):
        pts = [(450 + s * (70 + i * 3.4), 98 + 18 * math.sin(i / 22) * (1 - i / 115)) for i in range(116)]
        h += blur(pearls_along(Mask(w, hh), pts, 6.5 - 0, 19).arr(), 3.2) * 1.0
        pm = Mask(w, hh).poly(paisley(450 + s * 430, 96, 14, s * 1.3, s > 0)); h += pillow(pm, 4, 1.5) * .7
    a = np.clip(blur((h > .05).astype(np.float32), 1.5) * 1.4, 0, 1)
    img = shade(h, pal, k=55, alpha=a, seed=seed)
    return comp(img, drop(a, 0, 5, 6, .28), (90, 50, 50))

def frame_layer(pal, seed):
    S = 620; c = S / 2
    out = Mask(S, S).ellipse(c, c, 290, 300); out.ellipse(c, c, 222, 232, v=0)
    h = pillow(out, 12, 3) * .6
    h += blur(pearls_along(Mask(S, S), [(c + 258 * math.cos(t), c + 268 * math.sin(t)) for t in [i / 400 * 2 * math.pi for i in range(401)]], 7, 24).arr(), 3.4) * .9
    h += lotus_h(c, 60, 60, S, S) * .9
    for s in (1, -1):
        lm = Mask(S, S)
        for k in range(3): lm.poly(petal(c + s * (40 + k * 34), S - 40 - k * 6, s * (1.2 + k * .15), 50, 12))
        h += pillow(lm, 5, 2) * .6
    a = np.clip(blur((h > .04).astype(np.float32), 1.5) * 1.4, 0, 1)
    img = shade(h, pal, k=55, alpha=a, seed=seed)
    return comp(img, drop(a, 0, 8, 10, .35), (90, 50, 50))

def paper_tile(pal, seed):
    S = 512
    m = jaali(S, S, 128, line=3)
    h = blur(m.arr(), 2.5, wrap=True) * .07 + noise(S, S, 30, seed, wrap=True) * .01
    return shade(h, pal, k=30, seed=seed, wrap=True)

def main():
    import sys
    only = sys.argv[1:] or ['blush', 'ivory']
    for th in only:
        pal = PAL[th]; sd = 7 if th == 'blush' else 11
        save(back_layer(pal, sd), th, 'back', 80)
        save(card_layer(pal, sd + 1), th, 'card', 84)
        save(pocket_layer(pal, sd + 2), th, 'pocket', 84)
        fl, a = flap_layer(pal, sd + 3); save(fl, th, 'flap', 84)
        save(flapin_layer(pal, sd + 4, a), th, 'flapin', 78)
        l, r, b = ribbon_layers(pal, sd + 5); save(l, th, 'ribbonl', 84); save(r, th, 'ribbonr', 84); save(b, th, 'bow', 86)
        save(seal_layer(pal, sd + 6), th, 'seal', 88)
        save(corner_layer(pal, sd + 7), th, 'corner', 86)
        save(divider_layer(pal, sd + 8), th, 'divider', 86)
        save(frame_layer(pal, sd + 9), th, 'frame', 86)
        save(paper_tile(pal, sd + 10), th, 'paper', 80)

if __name__ == '__main__':
    main()


# ───────── v2 extras: bow in pieces, scratch foil, cameo portraits, carved gallery tiles, petals ─────────
def bow_pieces(pal, seed):
    """The bow split so it can untie: left loop, right loop, knot, left tail, right tail (full stage, final place)."""
    y = 800
    rp = dict(pal); rp.update(base=pal['rib'], shade=pal['ribsh'], hi=pal['ribhi'])
    def satin(h, a, s): return shade(h, rp, k=70, spec=24, alpha=a, nacre=False, seed=s)
    out = {}
    for s, nm in ((-1, 'l'), (1, 'r')):
        bm = Mask(); hm = Mask()
        bm.poly([(450 + s * (math.cos(t) * 120 + 125), y - 6 + math.sin(t) * 62 - math.cos(t) * 10) for t in [i / 60 * 2 * math.pi for i in range(61)]])
        hm.poly([(450 + s * (math.cos(t) * 52 + 128), y - 8 + math.sin(t) * 18) for t in [i / 40 * 2 * math.pi for i in range(41)]])
        a = bm.arr(); hole = hm.arr()
        hh = blur(a, 22) * .8 + blur(a, 5) * .25 - blur(hole, 10) * .5 + blur(hole, 30) * .2
        out['loop' + nm] = comp(satin(hh, a, seed + 3 + (s > 0)), drop(a, 0, 12, 12, .4), (90, 50, 50))
        tm = Mask().poly([(450 + s * 10, y + 10), (450 + s * 70, y + 210), (450 + s * 112, y + 236), (450 + s * 96, y + 190), (450 + s * 40, y + 12)])
        a = tm.arr(); hh = blur(a, 10) * .6 + blur(a, 3) * .3
        out['tail' + nm] = comp(satin(hh, a, seed + 5 + (s > 0)), drop(a, 0, 10, 10, .35), (90, 50, 50))
    km = Mask().ellipse(450, y, 40, 46); a = km.arr()
    hh = blur(a, 9) * 1.0 + noise(H, W, 3, seed) * .003
    fold = Mask().line([(430, y - 30), (452, y), (432, y + 32)], 4).arr(); hh -= blur(fold, 2.5) * .2 * a
    out['knot'] = comp(satin(hh, a, seed + 7), drop(a, 0, 8, 8, .4), (90, 50, 50))
    return out

def foil(pal, seed):
    w, hh = 800, 320
    brushed = blur(np.random.default_rng(seed).standard_normal((hh, w)), 0) ; brushed = blur(brushed, 1)
    brushed = np.repeat(blur(np.random.default_rng(seed + 1).standard_normal((hh, 1)), 1.2), w, 1) * .5 + brushed * .15
    h = noise(hh, w, 18, seed) * .02 + brushed * .004
    flake = (np.random.default_rng(seed + 2).random((hh, w)) > .9965).astype(np.float32); h += blur(flake, 1.2) * .5
    return shade(h, pal, k=120, spec=18, metal=True, seed=seed)

def cameo(pal, seed, who):
    """A carved pearl cameo: a bride (facing right, jasmine gajra and dupatta) or a groom (facing left, safa with kalgi)."""
    w, hh = 800, 1000
    plate = Mask(w, hh).ellipse(400, 500, 330, 430); pa = plate.arr()
    h = blur(pa, 40) * .35 + blur(pa, 6) * .1
    rim = Mask(w, hh); rim.ellipse(400, 500, 330, 430); rim.ellipse(400, 500, 300, 400, v=0); h += pillow(rim, 6, 2) * .3
    h += blur(pearls_along(Mask(w, hh), [(400 + 315 * math.cos(t), 500 + 415 * math.sin(t)) for t in [i / 500 * 2 * math.pi for i in range(501)]], 8, 26).arr(), 3.6) * .8
    prof = [(520, 300), (543, 350), (548, 405), (560, 440), (588, 478), (566, 492), (568, 512), (556, 524), (565, 540), (548, 556), (550, 590), (526, 612), (478, 624),
            (472, 660), (486, 760), (560, 860), (650, 940), (640, 1000), (160, 1000), (170, 920), (300, 840), (336, 760), (344, 650), (300, 572), (262, 470), (282, 360), (360, 280), (450, 262)]
    if who == 'groom': prof = [(800 - x, y) for x, y in prof]
    fx = (lambda x: x) if who == 'bride' else (lambda x: 800 - x)
    face = Mask(w, hh).poly(prof); fa = face.arr() * pa
    h += blur(fa, 14) * .55 + blur(fa, 4) * .2
    # eye, brow, lips: faint carved lines
    det = Mask(w, hh)
    det.line([(fx(500), 418), (fx(522), 414), (fx(536), 420)], 4); det.line([(fx(492), 396), (fx(520), 388), (fx(540), 398)], 4); det.line([(fx(540), 532), (fx(560), 532)], 3)
    h -= blur(det.arr(), 2) * .12
    if who == 'bride':
        bun = Mask(w, hh).circle(fx(262), 470, 78); h += pillow(bun, 12, 4) * .45
        g = Mask(w, hh)
        for k in range(22): t = 2 * math.pi * k / 22; g.circle(fx(262 + 86 * math.cos(t)), 470 + 86 * math.sin(t), 11)
        h += blur(g.arr(), 4) * .55
        dup = Mask(w, hh).line(bez((fx(470), 262), (fx(200), 300), (fx(190), 700)) + bez((fx(190), 700), (fx(180), 860), (fx(240), 1000))[1:], 46); h += pillow(dup, 10, 3) * .35
        h += blur(pearls_along(Mask(w, hh), bez((fx(200), 300), (fx(160), 650), (fx(215), 1000)), 6, 20).arr(), 3) * .5
        jh = Mask(w, hh); jh.circle(fx(450), 520, 12); jh.poly([(fx(436), 534), (fx(464), 534), (fx(472), 570), (fx(428), 570)]); h += pillow(jh, 4, 1.5) * .5
        tk = Mask(w, hh).line([(fx(470), 266), (fx(520), 300)], 4); tk.circle(fx(528), 316, 13); h += pillow(tk, 4, 1.5) * .45
        nk = pearls_along(Mask(w, hh), bez((fx(470), 700), (fx(420), 800), (fx(330), 800)), 8, 24); h += blur(nk.arr(), 3.5) * .6
    else:
        safa = Mask(w, hh).poly([(fx(560), 360), (fx(570), 280), (fx(520), 210), (fx(420), 190), (fx(300), 230), (fx(250), 330), (fx(262), 420), (fx(300), 400), (fx(420), 330)])
        h += pillow(safa, 14, 4) * .55
        folds = Mask(w, hh)
        for k in range(4): folds.line(bez((fx(270), 400 - k * 40), (fx(400), 300 - k * 40), (fx(565), 330 - k * 25)), 5)
        h -= blur(folds.arr(), 3) * .12
        kal = Mask(w, hh).poly(petal(fx(470), 210, (-.5 if who == 'bride' else .5) * (1 if fx(1) == 1 else -1), 150, 26)); h += pillow(kal, 7, 2) * .4
        brooch = Mask(w, hh).circle(fx(470), 222, 22); h += pillow(brooch, 5, 2) * .6
        tail = Mask(w, hh).line(bez((fx(262), 400), (fx(200), 520), (fx(230), 640)), 40); h += pillow(tail, 10, 3) * .3
        col = Mask(w, hh).poly([(fx(472), 660), (fx(486), 740), (fx(340), 760), (fx(344), 660)]); h += pillow(col, 6, 2) * .25
        bt = Mask(w, hh)
        for k in range(4): bt.circle(fx(470 + k * 4), 800 + k * 50, 9)
        h += blur(bt.arr(), 3) * .5
    a = np.clip(blur(pa, 1.2) * 1.05, 0, 1)
    return shade(h * blur(pa, 2), pal, k=60, alpha=None, seed=seed).convert('RGB'), a

def tile(pal, seed, kind):
    w, hh = 1600, 1200
    sc = 1.0
    frame = Mask(w, hh); frame.rect(30, 30, w - 30, hh - 30, 30); frame.rect(70, 70, w - 70, hh - 70, 20, v=0)
    h = pillow(frame, 6, 2) * .35 + noise(hh, w, 80, seed) * .02
    if kind == 'pond':
        for (x, y, s) in ((800, 760, 260), (420, 860, 160), (1180, 840, 180)):
            h += lotus_h(x, y, s, w, hh) * .9
        wl = Mask(w, hh)
        for k in range(6):
            yy = 880 + k * 46; wl.line([(x, yy + 9 * math.sin(x / 55 + k)) for x in range(140, 1461, 10)], 6)
        h += pillow(wl, 3, 1) * .3
        moon = Mask(w, hh).circle(1250, 300, 110); h += pillow(moon, 20, 4) * .4
    elif kind == 'rings':
        for cx in (690, 910):
            r = Mask(w, hh); r.circle(cx, 600, 230); r.circle(cx, 600, 180, v=0); h += blur(r.arr(), 16) * .8 + blur(r.arr(), 4) * .25
        g = Mask(w, hh).circle(690, 370, 40); h += pillow(g, 10, 3) * .9
        h += blur(pearls_along(Mask(w, hh), bez((300, 1000), (800, 900), (1300, 1000)), 9, 28).arr(), 4) * .8
        for s in (1, -1):
            lm = Mask(w, hh)
            for k in range(4): lm.poly(petal(800 + s * (420 + k * 60), 300 + k * 90, s * (1.6 - k * .2), 110, 26))
            h += pillow(lm, 8, 3) * .45
    elif kind == 'mandap':
        arch = []
        for i in range(121):
            t = i / 120; a = math.pi * t
            x = 800 - 420 * math.cos(a); y = 640 - 430 * math.sin(a) ** .85 - 26 * abs(math.sin(a * 7)) * (1 - abs(math.cos(a)))
            arch.append((x, y))
        am = Mask(w, hh).line([(380, 1100)] + arch + [(1220, 1100)], 34); h += pillow(am, 10, 3) * .55
        h += blur(pearls_along(Mask(w, hh), [(x, y + 40) for x, y in arch[8:-8]], 8, 26).arr(), 3.6) * .8
        h += lotus_h(800, 230, 120, w, hh) * .9
        tor = Mask(w, hh)
        for k in range(9): tor.poly(petal(560 + k * 60, 420, math.pi, 90, 20))
        h += pillow(tor, 6, 2) * .5
        for k in range(5):
            x = 560 + k * 120; d = Mask(w, hh); d.ellipse(x, 1000, 46, 20); d.poly(petal(x, 990, 0, 60, 14)); h += pillow(d, 6, 2) * .7
    else:   # jaali window with a moon
        win = Mask(w, hh).rect(470, 170, 1130, 1050, 300); wa = win.arr()
        jl = jaali(w, hh, 120, line=7); h += pillow(jl, 4, 1.5) * .5 * wa
        rim = Mask(w, hh); rim.rect(440, 140, 1160, 1080, 320); rim.rect(480, 180, 1120, 1040, 290, v=0); h += pillow(rim, 8, 3) * .6
        h += blur(pearls_along(Mask(w, hh), [(800 + 340 * math.cos(t), 500 + 340 * math.sin(t)) for t in [math.pi + i / 200 * math.pi for i in range(201)]], 8, 26).arr(), 3.6) * .7
        for s in (1, -1):
            pm = Mask(w, hh).poly(paisley(800 + s * 520, 900, 70, s * .4, s > 0)); h += pillow(pm, 14, 4) * .6
    return shade(h, pal, k=60, seed=seed)

def petal_sprite(pal, seed, k, variant):
    S = 160; m = Mask(S, S)
    if variant == 'blush':
        m.poly(petal(80, 140, .3 * (k - 1), 120, 46, tip=.4))
    else:
        for i in range(5): m.poly(petal(80, 80, 2 * math.pi * i / 5 + k * .3, 62, 20))
    a = m.arr(); h = blur(a, 8) * .6 + blur(a, 2) * .2
    if variant != 'blush': h += blur(Mask(S, S).circle(80, 80, 10).arr(), 3) * .4
    p = dict(pal)
    if variant == 'blush': p.update(base=(244, 200, 204), shade=(200, 140, 150), hi=(255, 240, 240))
    else: p.update(base=(252, 250, 244), shade=(214, 204, 180))
    return shade(h, p, k=50, alpha=a, seed=seed + k)

def extras(th):
    pal = PAL[th]; sd = 31 if th == 'blush' else 47
    for nm, im in bow_pieces(pal, sd).items(): save(im, th, 'bow-' + nm, 86)
    save(foil(pal, sd + 1), th, 'foil', 86)
    for k in range(3): save(petal_sprite(pal, sd, k, th), th, f'petal-{k}', 86)
    adir = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'engine', 'templates', f'moti-mahal-{th}-wedding-001', 'assets'); os.makedirs(adir, exist_ok=True)
    def asset(im, name):
        im = im.convert('RGB'); im.save(os.path.join(adir, name + '.webp'), 'WEBP', quality=82, method=6)
        im.resize((800, int(800 * im.height / im.width)), Image.LANCZOS).save(os.path.join(adir, name + '-800.webp'), 'WEBP', quality=82, method=6)
        print(th, 'asset', name)
    for who in ('bride', 'groom'):
        im, _ = cameo(pal, sd + (3 if who == 'bride' else 4), who); asset(im, 'cameo-' + who)
    for i, kind in enumerate(('pond', 'rings', 'mandap', 'jaali')): asset(tile(pal, sd + 10 + i, kind), 'tile-' + kind)
