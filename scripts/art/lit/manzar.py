# painted backdrops for openings: a snowed-in valley by night and at dusk. Usage: manzar.py <what> <out dir>
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lib import *
W, H = 1500, 1200; Y, X = np.mgrid[0:H, 0:W].astype(float); R = np.random.default_rng(11)
def line(y, a, s, sd): n = np.random.default_rng(sd).standard_normal(W // s + 4); return y + a * np.interp(np.arange(W) / s, np.arange(n.size), nd.gaussian_filter1d(n, .8, mode='wrap')) * 1.6
def hill(g, top, lo, hi, lit=.5, tex=14, sd=1, rim='#ffffff', deep=300, tx=.05):   # one ridge of snow: brighter on the crest, a soft roll in it, colder at the foot
    d = Y - top[None]; m = np.clip(d + .5, 0, 1); sl = nd.gaussian_filter1d(np.gradient(top), 18)[None]; roll = noise(W, H, 90, 3, sd) * .5 + noise(W, H, tex, 3, sd + 9) * .16
    gy, gx = np.gradient(blur(roll, 5)); t = np.clip(1 - d / deep, 0, 1) ** 1.2 * .55 + lit * .4 - sl * .5 + (-gx * 9 - gy * 12) * .9 + noise(W, H, 1, 1, sd + 5) * tx * .4
    c = hexc(lo) + (hexc(hi) - hexc(lo)) * np.clip(t, 0, 1)[..., None]; c += (np.exp(-np.clip(d, 0, None) / 5) * .16)[..., None] * hexc(rim); a = m[..., None]; g[...] = g * (1 - a) + c * a
def pines(g, top, n, h0, h1, dark, snow, sd, gap=None, sink=.06):      # spruces in tiers, each tier dark below and heaped with snow above
    r = np.random.default_rng(sd); xs = np.sort(r.uniform(-20, W + 20, n))
    for x in r.permutation(xs):
        if gap and gap[0] < x < gap[1]: continue
        h = r.uniform(h0, h1); y0 = top[int(np.clip(x, 0, W - 1))] + h * sink; w = h * r.uniform(.2, .25); S = 2; ww, hh = int(w * 2.4 * S), int(h * S); yy, xx = np.mgrid[0:hh, 0:ww].astype(float); xx = (xx - ww / 2) / (w * S); yy = yy / hh; k = r.integers(7, 11) + r.uniform(0, .4)
        v = yy * k - .55 * np.abs(xx) ** 1.3 * (yy > .1); f = v % 1; tier = np.floor(v); half = (.92 * (np.clip(tier - .15, 0, 9) + f * 1.05) / k) * np.where(yy > .97, .12, 1); droop = 0; jag = .07 * np.sin(xx * r.uniform(19, 30) + tier * 2.1) * (yy > .12) + .05 * r.standard_normal((hh, ww)); edge = half - np.abs(xx) * (1 + .1 * f) + jag * .8
        m = np.clip(edge * w * S * .7, 0, 1); m = np.where(yy < .012, 0, m); sn = np.clip((.52 - f) * 3.4 + .5 * np.sin(xx * 17 + tier * 3) + .3 * r.standard_normal((hh, ww)), 0, 1) * np.clip(1.15 - np.abs(xx + .1) * .5, 0, 1)
        L = np.clip(.72 - xx * .5, .25, 1.1); c = hexc(dark) * (L * (1.25 - .6 * f))[..., None]; c = c + (hexc(snow) * np.clip(L + .12, 0, 1.05)[..., None] - c) * (sn * .85)[..., None]; p = np.dstack([np.clip(c, 0, 1), m]); im = Image.fromarray((np.clip(p, 0, 1) * 255).astype('uint8'), 'RGBA').resize((ww // S, hh // S), Image.LANCZOS); p = np.asarray(im, float) / 255
        q = np.dstack([g, np.ones((H, W))]); a, b = int(x - ww / S / 2), int(y0 - h)
        x0, y1 = max(0, a), max(0, b); x1, y2 = min(W, a + p.shape[1]), min(H, b + p.shape[0])
        if x1 > x0 and y2 > y1: s = p[y1 - b:y2 - b, x0 - a:x1 - a]; g[y1:y2, x0:x1] = g[y1:y2, x0:x1] * (1 - s[..., 3:]) + s[..., :3] * s[..., 3:]
def light(g, x, y, r, c, k=1): add(g, glow(r, c) * k, int(x - r), int(y - r))
def cottage(g, x, y, s, wall='#6a4a3a', roof='#eef4fa', win='#ffc864', sky=.5):
    V = lambda t, st=0: mask(t, f'0 0 200 150', int(200 * s), int(150 * s), st); w, h = int(200 * s), int(150 * s); p = blank(w, h)
    def lay(t, c, R_, k=.8): m = V(t); over(p, cloth(m, max(2, R_ * s), c, k, amb=.42, rim=c, soft=1.2 * s))
    lay('<path d="M34 70H166V138H34Z"/>', wall, 5); lay('<path d="M136 14H154V52H136Z"/>', '#5a3c34', 4); lay('<path d="M100 78H120V138H100Z"/>', '#7a2a1e', 3)
    for a in (48, 74, 132): lay(f'<path d="M{a - 3} 83H{a + 21}V111H{a - 3}Z"/>', '#3a2418', 2); m = V(f'<path d="M{a} 86H{a + 18}V108H{a}Z"/>'); p[..., :3] = p[..., :3] * (1 - m[..., None]) + hexc(win) * m[..., None]; m = V(f'<path d="M{a + 9} 86V108M{a} 97H{a + 18}"/>', 1.6); p[..., :3] *= (1 - .7 * m)[..., None]
    lay('<path d="M14 76Q60 24 74 20H132Q146 26 186 74Q186 84 176 82Q160 76 146 83Q120 74 100 82Q74 76 52 83Q34 76 24 83Q12 84 14 76Z"/>', roof, 16, .9); lay('<path d="M132 16Q134 6 145 7Q157 6 158 16Q157 22 145 21Q134 22 132 16Z"/>', roof, 6)
    g4 = np.dstack([g, np.ones((H, W))]); over(g4, p, int(x - w / 2), int(y - h * .92)); g[...] = g4[..., :3]
    for a in (57, 83, 141): light(g, x - w / 2 + a * s, y - h * .92 + 97 * s, int(46 * s), '#c87820', .55)
    light(g, x, y + 8 * s, int(120 * s), '#8a4a10', .35)
def snowval(night, f):
    g = ramp(Y / H, [(0, '#04100f'), (.3, '#0a2a2a'), (.52, '#1d5552'), (.62, '#3f8580')] if night else [(0, '#f7efe0'), (.22, '#f9dfb4'), (.42, '#f0b48e'), (.56, '#d98f8c'), (.64, '#b98498')])
    if night:
        for _ in range(520): x, y = R.integers(4, W - 4), int(R.uniform(0, 1) ** 1.2 * 620); b = R.uniform(.12, .85) ** 1.8; g[y, x] += b; g[y - 1:y + 2, x - 1:x + 2] += b * .3
        light(g, 925, 395, 420, '#4a8a80', .5); light(g, 925, 395, 90, '#dff4e8', .8)
        d = np.hypot(X - 925, Y - 395); m = np.clip(44 - d, 0, 1); c = ramp(.75 + .1 * noise(W, H, 16, 3, 3) - (X - 910) / 700, [(0, '#8ab8a8'), (1, '#fffbe6')]); g = g * (1 - m[..., None]) + c * m[..., None]
    else: light(g, 470, 560, 620, '#ffb050', .5); light(g, 470, 580, 220, '#fff0b0', .55)
    cl = np.clip(noise(W, H, 170, 4, 21) * np.exp(-((Y - 420) / 170) ** 2) * 1.3 - .15, 0, .5)[..., None]; g = g * (1 - cl) + hexc('#2a605c' if night else '#ffe8cc') * cl
    s = [('#3a7472', '#7fb4ac'), ('#2f6866', '#a6d0ca'), ('#3f7c80', '#d8efea'), ('#5a98a0', '#f4fffc')] if night else [('#a88aa4', '#f0c8b8'), ('#8a90b0', '#f6dcd0'), ('#8aa6c2', '#fdf0e6'), ('#9fbcd4', '#ffffff')]; dk = ['#1a4644', '#0c2c2a', '#071d1c'] if night else ['#5a6a80', '#2f5a58', '#1c4542']; sn = '#9cc8c4' if night else '#f8ece6'
    a = line(620, 70, 190, 2); hill(g, a, *s[0], sd=2); pines(g, a, 80, 46, 84, dk[0], '#5a9490' if night else '#d8b8b8', 5)
    b = line(722, 40, 210, 4); hill(g, b, *s[1], sd=4); pines(g, b, 46, 90, 150, dk[1], sn, 6, (840, 1130)); cottage(g, 962, b[962] + 30, 1)
    c = line(812, 40, 260, 8); hill(g, c, *s[2], sd=6); pines(g, np.where(np.abs(X[0] - 760) > 262, c, 9999), 26, 170, 300, dk[2], sn, 8, (500, 1040))
    e = line(910, 46, 300, 12); hill(g, e, *s[3], .62, sd=9, deep=340, tx=.08)
    # a track up to the door, and the sparkle of the snow
    for i in range(34): t = i / 33; x = 700 + 262 * t ** 1.4 + 50 * np.sin(t * 5) + (8 if i % 2 else -8) * (1 - t); y = 1180 - 420 * t ** .8; r = max(2, 13 * (1 - t)); d = np.hypot((X[int(y) - 20:int(y) + 20, int(x) - 30:int(x) + 30] - x), (Y[int(y) - 20:int(y) + 20, int(x) - 30:int(x) + 30] - y) * 2.1); g[int(y) - 20:int(y) + 20, int(x) - 30:int(x) + 30] *= (1 - .3 * np.clip(1.4 - d / r, 0, 1))[..., None] if d.size else 1
    for _ in range(260): x, y = R.integers(2, W - 2), R.integers(880, H - 2); g[y, x] += R.uniform(.05, .3)
    v = 1 - .3 * np.clip(np.hypot((X - W / 2) / (W * .7), (Y - H * .56) / (H * .75)) - .55, 0, 1); save(np.clip(g * v[..., None], 0, 1), f, None, 72, .006)
def bare(g, x, y, h, sd, c='#120828', rim='#8a5ab8'):      # a bare tree, grown by halves
    r = np.random.default_rng(sd); P = []
    def grow(x, y, a, l, w):
        if l < h * .035: return
        x2, y2 = x + np.cos(a) * l, y - np.sin(a) * l; bx, by = (x + x2) / 2 + r.normal(0, l * .12), (y + y2) / 2; P.append(f'<path d="M{x:.1f} {y:.1f}Q{bx:.1f} {by:.1f} {x2:.1f} {y2:.1f}" stroke-width="{w:.1f}"/>')
        for q in (r.uniform(.25, .6), -r.uniform(.25, .6)) + ((r.uniform(-.2, .2),) if r.random() < .5 else ()): grow(x2, y2, a + q, l * r.uniform(.62, .8), w * .64)
    grow(x, y, np.pi / 2 + r.normal(0, .08), h * .28, h * .055); m = mask(''.join(P).replace('/>', ' fill="none" stroke="#fff" stroke-linecap="round"/>'), f'0 0 {W} {H}', W, H); n = normals(puff(m, max(2, h * .02), 1), .9); t = np.clip(-n[..., 0] * .0 + n[..., 0] * .5 - n[..., 1] * .5, 0, 1); col = hexc(c) + (hexc(rim) - hexc(c)) * (t ** 1.4 * .7)[..., None]; g[...] = g * (1 - m[..., None]) + col * m[..., None]
def bhoot(f):
    g = ramp(Y / H, [(0, '#0e0522'), (.3, '#2c1258'), (.5, '#5a2682'), (.62, '#9c4488'), (.7, '#d0607a')])
    for _ in range(380): x, y = R.integers(4, W - 4), int(R.uniform(0, 1) ** 1.2 * 560); b = R.uniform(.1, .7) ** 1.8; g[y, x] += b; g[y - 1:y + 2, x - 1:x + 2] += b * .25
    mx, my = 912, 430; light(g, mx, my, 460, '#b070c0', .5); light(g, mx, my, 170, '#ffe2a8', .7); d = np.hypot(X - mx, Y - my); m = np.clip(88 - d, 0, 1); cr = noise(W, H, 34, 3, 8); c = ramp(.86 + .16 * np.where(cr > .25, -.6, .15) - np.clip(d / 88, 0, 1) ** 3 * .22, [(0, '#c89850'), (.6, '#f4d890'), (1, '#fffbe6')]); g = g * (1 - m[..., None]) + c * m[..., None]
    for sd, y0, k, c1 in ((31, 330, .8, '#3a1c66'), (32, 500, .9, '#7a3a8c')): n = nd.gaussian_filter(np.random.default_rng(sd).standard_normal((H, W)), (26, 120)); n = n / n.std() + .5 * noise(W, H, 60, 3, sd); cl = np.clip(n * .6 - .3, 0, 1) * np.exp(-((Y - y0) / 120) ** 2) * k; e = np.clip(cl - np.roll(cl, 7, 0), 0, 1) * 2.4; g = g * (1 - cl[..., None]) + hexc(c1) * cl[..., None] + e[..., None] * hexc('#ffd8b0') * .7
    a = line(742, 40, 200, 3); hill(g, a, '#241044', '#5a2c7c', .2, 10, 2, '#e080a0', 200)
    for x, h, sd in ((90, 430, 1), (430, 330, 2), (1120, 360, 9), (1390, 470, 4), (270, 250, 6), (1260, 240, 7)): bare(g, x, a[x] + 20, h, sd)
    b = line(850, 26, 260, 5); hill(g, b, '#12062a', '#3e2060', .3, 9, 4, '#a060b0', 260, .12)
    r = np.random.default_rng(9); bl = ''.join(f'<path d="M{x:.0f} {b[int(np.clip(x, 0, W - 1))] + 6 + dy:.0f}q{q:.0f} {-h * .6:.0f} {q * 2:.0f} {-h:.0f}" stroke-width="2.4"/>' for x, q, h, dy in zip(r.uniform(0, W, 1500), r.normal(0, 5, 1500), r.uniform(10, 30, 1500), r.uniform(0, 300, 1500) ** 1)); m = mask(bl.replace('/>', ' fill="none" stroke="#fff" stroke-linecap="round"/>'), f'0 0 {W} {H}', W, H) * .55; g = g * (1 - m[..., None]) + hexc('#4c2a70') * m[..., None]
    for i in range(3): n = np.clip(noise(W, H, 200, 2, 50 + i) + .2, 0, 1) * np.exp(-((Y - 800 - i * 70) / 46) ** 2) * .3; g = g * (1 - n[..., None]) + hexc('#b888d0') * n[..., None]
    v = 1 - .4 * np.clip(np.hypot((X - W / 2) / (W * .7), (Y - H * .56) / (H * .75)) - .5, 0, 1); save(np.clip(g * v[..., None], 0, 1), f, None, 72, .006)
def clouds(g, y0, s, k, c, sd, sh='#c8d8ec', n=5):      # heaped day clouds: puffs with a lit top and a cool, flat base
    r = np.random.default_rng(sd); m = np.zeros((H, W)); d = np.zeros((H, W))
    for _ in range(n):
        cx, cy, w = r.uniform(0, W), y0 + r.normal(0, s * .8), r.uniform(1.6, 3) * s
        for _ in range(16): u = r.uniform(-1, 1); q = s * r.uniform(.35, .75) * (1.15 - abs(u)); x, y = cx + u * w, cy - q * .75; e = np.sqrt(np.clip(1 - ((X - x) ** 2 + (Y - y) ** 2) / (q * q), 0, 1)) * (Y < cy + 6); d = np.maximum(d, e * q)
    d = blur(d, 3) + blur(noise(W, H, 40, 4, sd), 2) * 7 * (d > 1); m = np.clip(d / 9, 0, 1) * k; gy, gx = np.gradient(blur(d, 4)); L = np.clip(.62 - gy * .8 * -1 - gx * .5, 0, 1); col = hexc(sh) + (hexc(c) - hexc(sh)) * L[..., None]; g[...] = g * (1 - m[..., None]) + col * m[..., None]
def tree(g, x, y, h, c, sd, trunk='#5a3a22', fruit=None):   # a round tree: clumps of leaves, lit from the upper left
    r = np.random.default_rng(sd); a, b = int(max(0, x - h * .7)), int(min(W, x + h * .7)); t, u = int(max(0, y - h * 1.32)), int(min(H, y + 6))
    if b <= a or u <= t: return
    yy, xx = np.mgrid[t:u, a:b].astype(float); tm = np.clip(h * .05 * (1 + .6 * ((yy - y + h) / h) ** 6) - np.abs(xx - x), 0, 1) * (yy > y - h * .55); G = g[t:u, a:b]; tc = hexc(trunk) * (1.15 - .7 * np.clip((xx - x) / (h * .08) * .5 + .5, 0, 1))[..., None]; G[:] = G * (1 - tm[..., None]) + tc * tm[..., None]; hh = np.zeros_like(xx); P = [(r.normal(0, .23), r.uniform(-.98, -.42), r.uniform(.13, .24)) for _ in range(26)] + [(0, -.68, .3)]
    for px, py, q in P: hh = np.maximum(hh, np.sqrt(np.clip(1 - ((xx - x - px * h) ** 2 + (yy - y - py * h) ** 2) / (q * h) ** 2, 0, 1)) * q * h + py * -h * .05)
    on = hh > h * .05; nz = nd.gaussian_filter(r.standard_normal(xx.shape), max(1, h * .012)); nz /= nz.std(); hh = hh + nz * h * .012; gy, gx = np.gradient(hh); L = np.clip(.5 + (-(-gx) * -.34 + gy * .42) * -1 * -1, 0, 1.2); L = np.clip(.52 + gx * .3 + gy * .42, .08, 1.2); m = blur((on & (nz > -2.1)).astype(float), .8)[..., None]
    lo, hi = hexc(c) * .42, np.clip(hexc(c) * 1.45 + .06, 0, 1); col = lo + (hi - lo) * np.clip(L, 0, 1)[..., None]; G[:] = G * (1 - m) + col * m
    if fruit:
        for _ in range(int(h / 9)): px, py, q = P[r.integers(0, len(P))]; fx, fy = x + (px + r.normal(0, q * .5)) * h, y + (py + r.normal(0, q * .4)) * h; d = np.hypot(xx - fx, yy - fy); f = np.clip(h * .02 + 1 - d, 0, 1)[..., None]; G[:] = G * (1 - f) + (hexc(fruit) * np.clip(1.2 - ((xx - fx) + (yy - fy)) / (h * .06), .5, 1.25)[..., None]) * f
def grass(g, top, c, n, sd, y1=H, op=.6):
    r = np.random.default_rng(sd); xs = r.uniform(0, W, n); t = r.uniform(0, 1, n) ** 1.5; ys = top[np.clip(xs, 0, W - 1).astype(int)] + t * (y1 - top.min()); b = ''.join(f'<path d="M{x:.0f} {y:.0f}q{q:.1f} {-l * .6:.1f} {q * 2:.1f} {-l:.1f}" stroke-width="{1 + 2 * k:.1f}" fill="none" stroke="#fff" stroke-linecap="round"/>' for x, y, q, l, k in zip(xs, ys, r.normal(0, 3.5, n), 6 + 26 * t, t)); m = mask(b, f'0 0 {W} {H}', W, H) * op; g[...] = g * (1 - m[..., None]) + hexc(c) * m[..., None]
def maidan(f, track=True):    # a school ground on a clear morning: hills, a row of trees, a running track with white lanes
    g = ramp(Y / H, [(0, '#3f97de'), (.34, '#a5d8f8'), (.5, '#eaf7ff')]); clouds(g, 330, 62, .95, '#ffffff', 4); clouds(g, 440, 34, .7, '#ffffff', 9, n=6)
    a = line(500, 60, 170, 2); hill(g, a, '#7d9cc4', '#c3d8ee', .4, 14, 3, '#ffffff', 220); b = line(566, 30, 210, 6); hill(g, b, '#5a8f76', '#a4cc9c', .4, 9, 5, '#e8ffd0', 160); top = np.full(W, 640.)
    r = np.random.default_rng(3)
    for x in np.arange(-20, W + 40, 62): tree(g, x + r.normal(0, 14), 652, r.uniform(92, 142), ['#3f8f3a', '#5aa53e', '#2f7d46'][r.integers(0, 3)], int(x) + 50)
    hill(g, top, '#3d8c34', '#8fd05a', .45, 8, 8, '#e8ffb0', 560, .09); grass(g, top, '#b8e878', 2600, 5, 1200, .4); vx, vy = 750, 470; w = np.abs(X - vx) / np.maximum(Y - vy, 1) + (0 if track else 9); m = np.clip((.62 - w) * 60, 0, 1) * (Y > 664); c = ramp((Y - 664) / 540, [(0, '#c4553a'), (1, '#a8381f')]) * (1 + noise(W, H, 2, 2, 7) * .1 + noise(W, H, 90, 3, 8) * .06)[..., None]; g = g * (1 - m[..., None]) + c * m[..., None]
    for k in (-.6, -.36, -.12, .12, .36, .6) if track else (): u = (X - vx) / np.maximum(Y - vy, 1) - k; q = np.clip((.012 - np.abs(u)) * np.maximum(Y - vy, 1) * .9 + .3, 0, 1) * (Y > 664) * (.86 + .1 * noise(W, H, 3, 2, 12)); g = g * (1 - q[..., None]) + hexc('#fff8ee') * q[..., None]
    save(np.clip(g, 0, 1), f, None, 74, .006)
def khet(f, soil=True, sky=((0, '#4aa3dd'), (.4, '#bfe6f6'), (.56, '#fdf6d8')), tr='#4c9a3c', fruit=None, sd=0, a0=600, grs='#5aa53a'):    # a kitchen garden or an orchard, with the sun just up
    g = ramp(Y / H, list(sky)); q = np.exp(-(np.hypot(X - 960, Y - 330) / 210) ** 2)[..., None] * .85; g = g * (1 - q) + hexc('#fff0b8') * q; d = np.hypot(X - 960, Y - 330); m = np.clip(52 - d, 0, 1)[..., None] * (1 if soil else 0); g = g * (1 - m) + hexc('#fff3b0') * m; clouds(g, 300, 50, .9, '#ffffff', 14 + sd, '#d8e4ee', 4)
    a = line(a0 - 50, 60, 200, 21 + sd); hill(g, a, '#6fa58c', '#b9dcb4', .4, 14, 3, '#ffffe0', 200); b = line(a0 + 30, 50, 230, 25 + sd); hill(g, b, '#4e9440', '#a6d468', .45, 10, 5, '#ffffc0', 260); r = np.random.default_rng(6 + sd)
    for x in np.sort(r.uniform(0, W, 22)): tree(g, x, b[int(x)] + 12, r.uniform(60, 120), tr, int(x) + sd, fruit=fruit)
    top = line(a0 + 120, 22, 300, 31 + sd)
    if soil:
        hill(g, top, '#3c2010', '#8a5630', .4, 9, 7, '#d8a468', 420, .12); vx, vy = 750, a0 + 30
        for k in np.arange(-6, 6.1, .56): u = (X - vx) / np.maximum(Y - vy, 1) - k; q = np.exp(-(u / .085) ** 2) * (Y > top[None] + 6) * .5; g = g * (1 - q[..., None]) + hexc('#2a1408') * q[..., None]; q = np.exp(-((u + .16) / .07) ** 2) * (Y > top[None] + 6) * .3; g = g * (1 - q[..., None]) + hexc('#b87a48') * q[..., None]
        for k in np.arange(-3.92, 4, .56):
            for z in np.linspace(.12, 1, 9) ** 1.6: y = top.mean() + 10 + z * (H - top.mean()); x = vx + (k + .28) * (y - vy); s_ = 8 + 46 * z; sp = ''.join(f'<path d="M{x:.0f} {y:.0f}q{q * s_ * .5:.0f} {-s_ * .7:.0f} {q * s_:.0f} {-s_ * (1.1 - abs(q) * .4):.0f}q{-q * s_ * .2:.0f} {s_ * .7:.0f} {-q * s_:.0f} {s_ * (1.1 - abs(q) * .4):.0f}Z"/>' for q in (-.7, -.25, .3, .75)); X0, Y0 = int(x - s_ * 1.2), int(y - s_ * 1.4); w_, h_ = int(s_ * 2.4), int(s_ * 1.6); (abs(x - vx) > 190 and 0 < X0 < W - w_ and Y0 > 0 and Y0 + h_ < H) and paste_leaf(g, sp, X0, Y0, w_, h_, s_)
    else: hill(g, top, '#2f7a28', '#9ad655', .45, 8, 7, '#f4ffb0', 460, .1); grass(g, top, '#c8ee7c', 3200, 9 + sd)
    save(np.clip(g, 0, 1), f, None, 74, .006)
def paste_leaf(g, sp, x, y, w, h, s_): m = mask(sp, f'{x} {y} {w} {h}', w, h); G = g[y:y + h, x:x + w]; n = normals(puff(m, max(2, s_ * .12), .8), .9); L = np.clip(.62 + n[..., 0] * -.4 - n[..., 1] * .5, .2, 1.2)[..., None]; G[:] = G * (1 - m[..., None]) + np.clip(hexc('#5fae3a') * L, 0, 1) * m[..., None]
def chhat(f):    # the city from a terrace, just after sunset: towers with somebody home
    g = ramp(Y / H, [(0, '#12144a'), (.3, '#44408f'), (.5, '#a8568e'), (.62, '#ee8a6a'), (.72, '#ffc07a')]); r = np.random.default_rng(8)
    for sd, y0, k, c1 in ((41, 420, .7, '#7a4a90'), (42, 560, .7, '#d8707a'), (43, 660, .6, '#ffb088')): n = nd.gaussian_filter(np.random.default_rng(sd).standard_normal((H, W)), (12, 120)); n = n / n.std() + .4 * noise(W, H, 60, 3, sd); cl = np.clip(n * .5 - .3, 0, 1) * np.exp(-((Y - y0) / 70) ** 2) * k; g = g * (1 - cl[..., None]) + hexc(c1) * cl[..., None]
    for _ in range(170): x, y = r.integers(4, W - 4), int(r.uniform(0, 1) ** 1.3 * 420); b = r.uniform(.1, .8); g[y, x] += b; g[y - 1:y + 2, x - 1:x + 2] += b * .25
    for L, (y0, h0, h1, w0, w1, lo, hi, on) in enumerate(((830, 60, 210, 44, 90, '#6a4a86', '#c87a8a', .16), (900, 90, 330, 70, 130, '#3e3272', '#8a5488', .3), (1000, 90, 300, 110, 190, '#1f1d50', '#4c3a78', .42))):
        x = -30
        while x < W:
            w = r.uniform(w0, w1); h = r.uniform(h0, h1) * (.62 if abs(x + w / 2 - 750) < 170 and L else 1); a, b, t = int(max(0, x)), int(min(W, x + w)), int(y0 - h)
            if b > a:
                G = g[t:, a:b]; u = np.linspace(0, 1, b - a)[None, :, None]; v = np.linspace(0, 1, H - t)[:, None, None]; c = (hexc(hi) * (1 - u) + hexc(lo) * u) * (1.12 - .5 * v); G[:] = c * (1 + noise(b - a, H - t, 3, 2, int(x) + 99)[..., None] * .05); G[:3] = np.clip(hexc(hi) * 1.5, 0, 1); s_ = 9 + L * 5; q = s_ * 1.9
                for wy in np.arange(12 + L * 6, H - t - s_, q * 1.15):
                    for wx in np.arange(8 + L * 3, b - a - s_, q): z = G[int(wy):int(wy + s_ * 1.15), int(wx):int(wx + s_ * .8)]; lit_ = r.random() < on; z[:] = (hexc(['#ffd27a', '#ffb860', '#fff0c0', '#9fd8e8'][r.integers(0, 4)]) * r.uniform(.8, 1) if lit_ else hexc(lo) * .55); 
                if r.random() < .5 and L: z = g[max(0, t - 26):t, a + int((b - a) * .3):a + int((b - a) * .62)]; z[:] = hexc(lo) * np.linspace(1.5, .8, z.shape[1])[None, :, None]
            x += w + r.uniform(-4, 22) * (L < 2)
        g += (np.exp(-((Y - y0) / 60) ** 2) * .1 * (2 - L))[..., None] * hexc('#ff9a6a')
    save(np.clip(g, 0, 1), f, None, 74, .006)
def nadi(f):      # a wide river in the afternoon, palms on the far bank
    g = ramp(Y / H, [(0, '#f9a94a'), (.3, '#ffd07a'), (.58, '#ffeec4')]); q = np.exp(-(np.hypot(X - 990, Y - 560) / 260) ** 2)[..., None] * .8; g = g * (1 - q) + hexc('#fff6cc') * q; d = np.hypot(X - 990, Y - 560); m = np.clip(60 - d, 0, 1)[..., None]; g = g * (1 - m) + hexc('#fffbe0') * m; clouds(g, 380, 50, .8, '#fff8e8', 24, '#f4b888', 5); a = line(690, 60, 180, 41); hill(g, a, '#c88a70', '#f4c89c', .4, 14, 3, '#ffffff', 200); b = line(770, 26, 200, 45); hill(g, b, '#4a7a4a', '#a8b85a', .4, 9, 5, '#ffffc0', 140); r = np.random.default_rng(12)
    for x in np.sort(r.uniform(0, W, 34)): tree(g, x, b[int(x)] + 16, r.uniform(44, 96), ['#4f8a3c', '#6d9a3e', '#3a7448'][r.integers(0, 3)], int(x))
    y0 = 842; v = np.clip((Y - y0) / (H - y0), 0, 1); t = noise(W, H, 60, 2, 51) * .8; w = np.sin((v ** .5) * 70 + t * 2.4 + np.sin(X / (30 + 190 * v)) * 1.6) * .5 + .5; c = ramp(v, [(0, '#6cb0b8'), (.25, '#2f8aa4'), (1, '#0c4a74')]); c = c * (.8 + .34 * w)[..., None]; gl = np.clip(w - .72, 0, 1) * 3 * np.exp(-((X - 990) / (60 + 260 * v)) ** 2); c = c + gl[..., None] * hexc('#fff0b8'); m = np.clip(Y - y0, 0, 1)[..., None]; g = g * (1 - m) + c * m; e = np.exp(-((Y - y0 - 5) / 7) ** 2) * .5; g = g * (1 - e[..., None]) + hexc('#1f4a48') * e[..., None]; save(np.clip(g, 0, 1), f, None, 74, .006)
def poolside(f):     # late sun over a garden wall, a hedge and a few round trees behind the pool
    g = ramp(Y / H, [(0, '#f58a6a'), (.3, '#ffb88a'), (.55, '#ffe2b0'), (.7, '#fff2d0')]); q = np.exp(-(np.hypot(X - 930, Y - 470) / 230) ** 2)[..., None] * .8; g = g * (1 - q) + hexc('#fff6cc') * q; d = np.hypot(X - 930, Y - 470); m = np.clip(56 - d, 0, 1)[..., None]; g = g * (1 - m) + hexc('#fffbe6') * m; clouds(g, 330, 52, .85, '#fff4e6', 61, '#f0a088', 5); clouds(g, 450, 30, .6, '#fff0da', 64, '#f4b090', 6)
    r = np.random.default_rng(31)
    for x in np.arange(-10, W + 60, 96): tree(g, x + r.normal(0, 26), 770, r.uniform(150, 250), ['#3f8a4e', '#5b9c46', '#2f7a5a'][r.integers(0, 3)], int(x) + 900)
    for x in np.arange(-10, W + 40, 34): tree(g, x + r.normal(0, 6), 806, r.uniform(74, 96), '#4c9648', int(x) + 40)
    m = np.clip(Y - 786, 0, 1)[..., None]; b = ((Y - 786) / 26); row = np.floor(b); fx = ((X + row % 2 * 30) % 60) / 60; e = np.minimum(np.minimum(fx, 1 - fx) * 60, np.minimum(b % 1, 1 - b % 1) * 26); c = hexc('#f0d2b0') * (.82 + .2 * np.clip(e / 5, 0, 1) + noise(W, H, 5, 3, 77) * .06)[..., None]; g = g * (1 - m) + c * m; save(np.clip(g, 0, 1), f, None, 74, .006)
if __name__ == '__main__':
    o = sys.argv[2]; {'barf': lambda: (snowval(True, o + '/ghati-raat.webp'), snowval(False, o + '/ghati-shaam.webp'))
     , 'bhoot': lambda: bhoot(o + '/raat-bhoot.webp')
     , 'maidan': lambda: maidan(o + '/maidan.webp'), 'maidan2': lambda: maidan(o + '/maidan-khel.webp', False), 'khet': lambda: khet(o + '/khet.webp'), 'baag': lambda: khet(o + '/baag.webp', False, ((0, '#58b0e0'), (.4, '#c8ecf6'), (.56, '#fff8dc')), '#3f8f34', '#ffb02e', 5, 700), 'chhat': lambda: chhat(o + '/shehar-shaam.webp'), 'pool': lambda: poolside(o + '/baghiche-shaam.webp'), 'bus': lambda: khet(o + '/pahadi-subah.webp', False, ((0, '#7cc8ea'), (.3, '#c8ecf4'), (.44, '#fff4d8')), '#5aa040', None, 17, 420), 'nadi': lambda: nadi(o + '/nadi.webp')}[sys.argv[1]]()
