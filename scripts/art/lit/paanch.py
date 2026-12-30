# five openings lifted again: the cradle night, the rice baby and its table, the office street, the shop front, the present. Usage: paanch.py <what> <templates dir>
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lib import *
what, T = sys.argv[1:3]; A = lambda i, n: f'{T}/{i}-001/assets/{n}'
class Kaagaz:      # a sheet in the drawing's own units
    def __init__(s, x, y, w, h, k): s.b, s.k, s.W, s.H, s.g = (x, y, w, h), k, int(w * k), int(h * k), blank(int(w * k), int(h * k))
    def m(s, t, st=0): return mask(t, ' '.join(map(str, s.b)), s.W, s.H, st)
    def shadow(s, m, dx, dy, r, op, c='#200a10'): q = blur(np.roll(m, (int(dy * s.k), int(dx * s.k)), (0, 1)), r * s.k) * op; over(s.g, np.dstack([np.ones(m.shape + (3,)) * hexc(c), np.clip(q, 0, 1)]))
    def lay(s, t, c, R, k=.8, sh=(1, 2.5, 2.5, .35), **q): m = s.m(t) if isinstance(t, str) else t; (s.shadow(m * 1., *sh) if sh else None); over(s.g, cloth(m, max(2, R * s.k), c, k, **q)); return m
    def gold(s, t, R=3, sh=(1, 2, 2, .35), **q): m = s.m(t) if isinstance(t, str) else t; (s.shadow(m, *sh) if sh else None); over(s.g, metal(m, max(2, R * s.k), **q)); return m
    def flat(s, m, c, op=1): m = s.m(m) if isinstance(m, str) else m; over(s.g, np.dstack([np.ones(m.shape + (3,)) * hexc(c), m * op]))
    def soft(s, x, y, rx, ry, c, op): yy, xx = np.mgrid[0:s.H, 0:s.W] / s.k; d = np.hypot((xx + s.b[0] - x) / rx, (yy + s.b[1] - y) / ry); q = np.clip(1 - d, 0, 1); q = q * q * (3 - 2 * q); over(s.g, np.dstack([np.ones(q.shape + (3,)) * hexc(c), q * op * (s.g[..., 3] > .5)]))
    def save(s, f, size=None, q=84): save(np.clip(s.g, 0, 1), f, size, q)
CHAANDI = [(0, '#2a2622'), (.25, '#77706a'), (.5, '#bdb8b2'), (.75, '#f2efe8'), (1, '#ffffff')]
def cloudy(g, cx, cy, w, h, sd, lit='#ffffff', sh='#8a94c8', op=1, sun=(-.45, -.75, .5)):    # one cloud: many soft balls, small at the edge, torn a little, lit from the moon's side
    H, W = g.shape[:2]; r = np.random.default_rng(sd); x0, x1, y0, y1 = max(0, int(cx - w * .75)), min(W, int(cx + w * .75)), max(0, int(cy - h * 1.3)), min(H, int(cy + h * .8)); yy, xx = np.mgrid[y0:y1, x0:x1].astype(float); z = np.full(yy.shape, -1e9); n1 = noise(W, H, max(6, int(w * .045)), 4, sd)[y0:y1, x0:x1] * w * .018; B = []
    for i in range(46): t = r.uniform(-1, 1); e = 1 - t * t; rad = h * (.16 + .34 * e * r.uniform(.6, 1)); B.append((cx + t * w * .46, cy - r.uniform(0, 1) * h * .55 * e, rad))
    for x, y, rad in B: d2 = rad * rad - (xx - x) ** 2 - ((yy - y) * 1.12) ** 2; q = np.where(d2 > 0, np.sqrt(np.clip(d2, 0, None)), -1e9); z = np.maximum(z, q)
    m = (z > -1e8) * 1.; z = np.where(z < -1e8, 0, z) + n1 * m; base = np.clip((cy + h * .2 - yy) / (h * .16), 0, 1); m = blur(m * base, w * .006); z = blur(z, w * .007); n = normals(z, .9); L = np.array(sun) / np.linalg.norm(sun); d = np.clip((n * L).sum(-1) * .62 + .42, 0, 1) * np.clip(1.05 - (yy - (cy - h * .6)) / (h * 1.5) * .5, .4, 1.1)
    c = hexc(sh) + (hexc(lit) - hexc(sh)) * np.clip(d, 0, 1)[..., None]; q = np.dstack([c, m * op]); over(g, q, x0, y0)
def moon():
    I = 'moon-cradle-baby'; k = 3; W, H = 1200, 2460; Y, X = np.mgrid[0:H, 0:W].astype(float); g = ramp(Y / H, [(0, '#0c1338'), (.35, '#24307a'), (.66, '#5a5cb0'), (.84, '#a88cc8'), (.95, '#e8b0b8')]); r = np.random.default_rng(5)
    q = np.exp(-(np.hypot(X - 610, Y - 1560) / 620) ** 2)[..., None]; g = g + q * hexc('#ffdca0') * .3
    for _ in range(700): x, y = r.integers(3, W - 3), int(r.uniform(0, 1) ** 1.3 * 1700); b = r.uniform(.15, 1) ** 2.4; g[y - 1:y + 2, x - 1:x + 2] += b * .4; g[y, x] += b * .8
    G = np.dstack([np.clip(g, 0, 1), np.ones((H, W))])
    for cx, cy, w, h, sd in ((40, 1500, 420, 150, 3), (1150, 1370, 470, 165, 4), (1010, 1850, 360, 125, 6), (190, 1080, 250, 80, 9), (900, 940, 220, 66, 12)): cloudy(G, cx, cy, w, h, sd, '#c8ccf6', '#4a5098', .85, (.2 if cx < 600 else -.2, .1, .8))
    # hills and a sleeping town, moonlight on the roofs, lamps in a few windows
    P = Kaagaz(0, 0, 400, 820, k); P.g = G; top = 'M0 742Q50 724 100 742Q150 702 200 742Q250 724 300 742Q350 702 400 742V820H0Z'; P.lay(f'<path d="{top}"/>', '#4c4a8e', 26, .7, (0, 0, 1, 0), rim='#c8c0ff')
    def ghar(x, y, w, h, c, rf, lit, ch): 
        P.lay(f'<path d="M{x} {y}H{x + w}V{y + h}H{x}Z"/>', c, 2, .6, (1, 1, 2, .4), rim='#c8c0ff')
        if ch: P.lay(f'<path d="M{x + w * .7} {y - 20}h6v18h-6Z"/>', '#4a3a6e', 1.4, .6, None)
        m = P.m(f'<path d="M{x - 5} {y + 2}L{x + w / 2} {y - w * .56}L{x + w + 5} {y + 2}Q{x + w / 2} {y - 2} {x - 5} {y + 2}Z"/>'); yy = np.mgrid[0:P.H, 0:P.W][0] / k; xx = np.mgrid[0:P.H, 0:P.W][1] / k; tl = 1 - .3 * (((yy / 3.4) % 1) < .25) - .14 * ((((xx + np.floor(yy / 3.4) % 2 * 2.5) / 5) % 1) < .16); P.lay(m, rf, 4, .9, (0, 2, 2, .5), tex=tl[..., None], rim='#d8d0ff')
        for a in (.22, .6):
            on = lit > a / 2 and (int(x * 7 + a * 10) % 3); wx, wy = x + w * a, y + h * .2; P.flat(f'<path d="M{wx - 1} {wy - 1}h8.500v11.500h-8.500Z"/>', '#2a2350'); P.flat(f'<path d="M{wx} {wy}h6.500v9.500h-6.500Z"/>', '#ffd88a' if on else '#54549a'); P.flat(f'<path d="M{wx + 2.9} {wy}h.8v9.500h-.8ZM{wx} {wy + 4.300}h6.500v.8h-6.500Z"/>', '#2a2350')
            if on: rr = 60; P.g[max(0, int(wy * k) - rr):int(wy * k) + rr, max(0, int(wx * k) - rr + 9):int(wx * k) + rr + 9, :3] += glow(rr, '#ffa040')[:P.g[max(0, int(wy * k) - rr):int(wy * k) + rr].shape[0], max(0, rr - 9 - int(wx * k)):][:, :P.g[:, max(0, int(wx * k) - rr + 9):int(wx * k) + rr + 9].shape[1]] * .4
    u = np.random.default_rng(14); x = -14
    while x < 400: w = u.uniform(26, 42); ghar(x, 748 + u.uniform(-10, 8), w, 90, ['#5e5aa4', '#6e62a8', '#524f98'][u.integers(0, 3)], ['#3c3676', '#4e3a7a', '#34386e'][u.integers(0, 3)], u.uniform(0, 1), u.uniform() > .5); x += w + u.uniform(-2, 9)
    hz = np.clip((np.mgrid[0:P.H, 0:P.W][0] / k - 760) / 60, 0, 1)[..., None] * .55; P.g[..., :3] = P.g[..., :3] * (1 - hz) + hexc('#1c1c4c') * hz
    save(np.clip(P.g[..., :3], 0, 1), A(I, 'raat-shehar.webp'), (1000, 2050), 80, .006)
    # the cradle: a crescent with real craters, a quilt with folds, the baby
    P = Kaagaz(70, 340, 270, 320, 4); yy, xx = np.mgrid[0:P.H, 0:P.W].astype(float); C = lambda t: f'<g transform="translate(200 536)">{t}</g>'; MOON = '<path d="M-104 -34C-112 60 -40 112 34 100C92 90 124 40 116 -26C100 30 56 56 6 54C-46 52 -86 16 -104 -34Z"/>'
    P.gold(P.m(C('<path d="M-104 -34Q-60 -150 6 -166M116 -26Q80 -140 6 -166"/>'), 3), 1.4); P.gold(C('<path transform="translate(6 -168)" d="M0 -17L4.200 -5.600L16.200 -5.200L6.800 2.200L10 13.700L0 7.200L-10 13.700L-6.800 2.200L-16.200 -5.200L-4.200 -5.600Z"/>'), 7, k=1.6)
    m = P.m(C(MOON)); hh = puff(m, 30 * P.k, 3) + noise(P.W, P.H, 60, 4, 4) * 9 + noise(P.W, P.H, 12, 3, 5) * 2.2; u = np.random.default_rng(3); cr = np.zeros_like(hh)
    for x, y, rr in [(-62, 50, 10), (-22, 80, 13), (42, 78, 9), (86, 40, 8), (-88, 12, 6), (12, 92, 5), (66, 62, 5), (-44, 70, 5), (102, 10, 5), (24, 68, 4), (-74, 32, 4), (-4, 66, 4), (58, 86, 4)]: d = np.hypot(xx / P.k + 70 - 200 - x, yy / P.k + 340 - 536 - y) / rr; cr += np.where(d < 1, -(1 - d * d) * rr * 1.5, 0) + np.exp(-((d - 1.05) / .16) ** 2) * rr * .5
    n = normals(blur(hh + cr * P.k * .55, 1.6), .85); L = np.array([-.4, -.55, .72]); L /= np.linalg.norm(L); d = np.clip((n * L).sum(-1), 0, 1); c = ramp(np.clip(.08 + d * .95, 0, 1), [(0, '#8a5a34'), (.4, '#d89c4a'), (.72, '#f8d680'), (1, '#fff8dc')]); rm = sm(.5, .95, 1 - n[..., 2])[..., None] * np.clip(n[..., 1], 0, 1)[..., None]; c = c + rm * hexc('#8a80e0') * .35; P.shadow(m, 0, 5, 6, .35, '#141040'); over(P.g, np.dstack([np.clip(c, 0, 1), m]))
    wv = 1 + .05 * np.sign(np.sin(xx * 1.1) * np.sin(yy * 1.1)); fold = 1 + noise(P.W, P.H, 26, 3, 9) * .12
    P.lay(C('<path d="M-90 -10C-60 26 -20 40 8 40C48 40 84 18 106 -12C98 36 56 60 8 58C-40 56 -78 34 -90 -10Z"/>'), '#f4efff', 10, .9, (0, 2, 2, .3), tex=(wv * fold)[..., None], rim='#c0b8ff'); P.lay(C('<ellipse cx="-46" cy="16" rx="40" ry="19" transform="rotate(8 -46 16)"/>'), '#fffaf2', 17, .9, (0, 2, 2, .3), tex=(wv * fold)[..., None], rim='#c8c0ff')
    P.lay(C('<circle cx="-65" cy="7" r="5"/>'), '#d99c72', 4, .8, None, rim='#ffc8a0'); P.lay(C('<path d="M-67 2C-67 -20 -50 -25 -42 -23C-28 -21 -23 -8 -26 6C-29 22 -40 27 -48 26C-60 25 -67 16 -67 2Z"/>'), '#eab088', 17, .75, (1, 2, 3, .4), rim='#ffc8a0', amb=.42)
    hr = noise(P.W, P.H, 7, 3, 6) * .25; P.lay(C('<path d="M-68 -2C-68 -25 -52 -30 -41 -27C-28 -25 -22 -12 -26 0C-28 -10 -36 -15 -42 -15Q-46 -11 -45 -8Q-50 -14 -56 -13Q-64 -10 -68 -2Z"/>'), '#46281e', 6, 1, (0, 1.2, 1.6, .35), tex=(1 + hr)[..., None], rim='#a87858'); P.soft(-59 + 200, 13 + 536, 9, 7, '#f07060', .5); P.soft(-34 + 200, 13 + 536, 9, 7, '#f07060', .5); P.soft(-52 + 200, -8 + 536, 12, 8, '#fff0d8', .22)
    P.flat(P.m(C('<path d="M-59 5q4.500 4.500 9.500 0M-42 5q4.500 4.500 9.500 0M-59 5l-1.500 -1.200M-32.500 5l1.500 -1.200"/>'), 1.5), '#4a2418'); P.flat(P.m(C('<path d="M-50 15.500q4 3.200 8.500 0"/>'), 1.6), '#a8483c'); P.lay(C('<ellipse cx="-46" cy="10" rx="3" ry="2.200"/>'), '#e8a57c', 2, .7, None, rim='#ffd0a8')
    # the quilt: stitched squares, gold stars, a turned-down edge, a small hand on top
    Q = '<path d="M-34 14C-24 -16 58 -26 92 0C98 26 62 48 10 46C-18 44 -38 34 -34 14Z"/>'; u1, u2 = (xx * .82 + yy * .5) / P.k, (yy * .9 - xx * .28) / P.k; st = np.minimum(np.abs((u1 / 17) % 1 - .5), np.abs((u2 / 17) % 1 - .5)); tq = .8 + .26 * sm(0, .16, st); P.lay(C(Q), '#5f94d8', 15, 1, (0, 3, 3, .4), tex=(tq * wv * fold)[..., None], rim='#c8d8ff')
    for x, y in ((2, 14), (26, 2), (48, 20), (68, 2), (20, 31), (74, 22), (-14, 26)): P.gold(C(f'<path transform="translate({x} {y})" d="M0 -5.500L1.300 -1.900L5.300 -1.700L2.200 .7L3.200 4.500L0 2.300L-3.200 4.500L-2.200 .7L-5.300 -1.700L-1.300 -1.900Z"/>'), 2.4, (0, .8, .8, .35))
    P.lay(C('<path d="M-36 14C-28 -8 0 -14 18 -17Q22 -11 17 -7C-2 -4 -18 6 -28 24Q-37 24 -36 14Z"/>'), '#fff8f0', 6, .9, (1, 2, 2, .35), tex=(wv * fold)[..., None], rim='#c8c0ff'); P.lay(C('<path d="M-19 6Q-22 -3 -14 -6Q-10 -9 -6 -6Q0 -7 -1 0Q1 7 -7 9Q-15 11 -19 6Z"/>'), '#eab088', 5, .8, (0, 1.4, 1.4, .4), rim='#ffc8a0'); P.flat(P.m(C('<path d="M-13 -4.500q1.500 3 1 5M-8.500 -5.500q1.200 3 .8 5.200"/>'), .8), '#b8745a', .7)
    P.save(A(I, 'chaand-palna.webp'), (810, 960))
    P = Kaagaz(30, 590, 340, 140, 4); 
    for cx, cy, w, h, sd in ((116, 652, 128, 50, 21), (300, 650, 128, 50, 22), (206, 676, 190, 74, 23)): cloudy(P.g, (cx - 30) * 4, (cy - 590) * 4, w * 4, h * 4, sd, '#fffdf4', '#8c8cd0', 1, (0, -.75, .6))
    P.save(A(I, 'baadal.webp'), (1020, 420)); href = '/engine/templates/moon-cradle-baby-001/assets/'
    old = open(A(I, 'scene.svg')).read(); import re; gr = re.search(r'<radialGradient id="g6".*?</radialGradient>', old).group(0); st = ''.join(re.findall(r'<g class="st".*?</g></g></g>', old))
    open(A(I, 'raat.svg'), 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 820"><defs>{gr}</defs><image href="{href}raat-shehar.webp" width="400" height="820"/><g class="halo"><circle cx="200" cy="536" r="250" fill="url(#g6)"/></g>{st}<g class="crad"><image href="{href}chaand-palna.webp" x="70" y="340" width="270" height="320"/></g><g class="cloud"><image href="{href}baadal.webp" x="30" y="590" width="340" height="140"/></g></svg>')
def baby():
    I = 'annaprashan'; P = Kaagaz(0, -92, 300, 420, 3.4); yy, xx = np.mgrid[0:P.H, 0:P.W].astype(float); SK = '#e0a271'; sat = 1 + .05 * np.sin((xx + yy) * .5) * .4 + noise(P.W, P.H, 40, 3, 3) * .14
    # shoulders in red silk, a round collar, the gold chain
    P.lay('<path d="M44 318Q40 262 98 246Q150 232 202 246Q260 262 256 318Q210 330 150 330Q90 330 44 318Z"/>', '#c81c24', 34, .9, None, tex=sat[..., None], rim='#ff9070'); P.lay('<path d="M118 236H182V262Q150 280 118 262Z"/>', '#c98a5c', 12, .7, None, rim='#ffc090'); P.gold(P.m('<path d="M110 250Q150 292 190 250"/>', 6), 2.8)
    for t in np.linspace(.06, .94, 12): x = 110 + 80 * t; y = 250 + 84 * t * (1 - t) + 1; P.gold(f'<circle cx="{x:.1f}" cy="{y + 5:.1f}" r="2.600"/>', 2.6, (0, 1, 1, .4))
    for x in (47, 253): P.lay(f'<path d="M{x} 144C{x - 24} 144 {x - 24} 190 {x} 190C{x + 24} 190 {x + 24} 144 {x} 144Z"/>', SK, 11, .8, None, rim='#ffc090'); P.soft(x, 168, 11, 14, '#b0603c', .45); P.gold(f'<circle cx="{x}" cy="194" r="4.500"/>', 4)
    # a chubby face: one smooth volume, fuller at the cheeks
    F = '<path d="M150 64C214 64 246 106 247 152C254 178 246 212 216 235C196 249 172 254 150 254C128 254 104 249 84 235C54 212 46 178 53 152C54 106 86 64 150 64Z"/>'; m = P.m(F); P.shadow(m, 0, 7, 6, .4); d = nd.distance_transform_edt(m > .5); h = blur(76 * P.k * np.sqrt(np.clip(1 - (1 - np.clip(d / (76 * P.k), 0, 1)) ** 2, 0, 1)), 9 * P.k)
    for cx, cy, rr, a in ((90, 196, 40, 13), (210, 196, 40, 13), (150, 174, 15, 11), (150, 232, 22, 6)): h += a * P.k * np.exp(-((xx / P.k - cx) ** 2 + (yy / P.k - 92 - cy) ** 2) / (rr * .62) ** 2)
    n = normals(h, .62); L = np.array([-.36, -.55, .75]); L /= np.linalg.norm(L); q = np.clip((n * L).sum(-1), 0, 1); c = ramp(np.clip(q, 0, 1), [(0, '#6e3420'), (.3, '#a8643f'), (.62, '#d8966a'), (.85, '#ecb488'), (1, '#f8cfa6')]); sp = np.clip((n * np.array([-.2, -.32, .925])).sum(-1), 0, 1) ** 40; c = c + sp[..., None] * .1 + (sm(.5, .95, 1 - n[..., 2]) * np.clip(n[..., 0], 0, 1))[..., None] * hexc('#ff7050') * .3; over(P.g, np.dstack([np.clip(c, 0, 1), blur(m, .7)]))
    for x in (92, 208): P.soft(x, 200, 34, 25, '#ee6048', .42)
    P.soft(150, 188, 15, 6, '#8a4426', .5); P.soft(143, 186, 4, 3, '#6a2e1c', .55); P.soft(157, 186, 4, 3, '#6a2e1c', .55); P.soft(147, 171, 7, 6, '#fff0d8', .4); P.soft(150, 240, 26, 5, '#a85c3c', .35)
    for x in (104, 196): P.soft(x, 150, 32, 30, '#9a5434', .2)
    hr = noise(P.W, P.H, 9, 3, 6) * .3; P.lay('<path d="M70 118C70 82 104 60 150 60C196 60 230 82 230 118C222 106 214 100 206 100Q198 110 188 96Q180 108 168 94Q160 110 150 98Q140 110 130 94Q120 108 112 96Q104 110 94 100C84 102 76 108 70 118Z"/>', '#2c1712', 9, 1, (0, 3, 3, .4), tex=(1 + hr)[..., None], rim='#9a6a50')
    # the topor: carved white pith, tier on tier, gold paper and beads
    pith = 1 + noise(P.W, P.H, 5, 3, 8) * .07; W_ = dict(rim='#ffe0b0', amb=.42)
    P.lay('<path d="M150 -36Q158 -62 150 -86Q142 -62 150 -36Z"/>', '#fffaf0', 5, .9, None, **W_); cone = P.m('<path d="M94 76Q116 6 150 -42Q184 6 206 76Q150 98 94 76Z"/>'); y_ = yy / P.k - 92; rl = 1 - .2 * np.exp(-(((y_ + np.abs(xx / P.k - 150) ** 2 / 260 * -1 + 3) % 15.5 - 7.7) / 1.5) ** 2); P.lay(cone, '#fff6e8', 34, .95, (0, 5, 4, .4), tex=(rl * pith)[..., None], **W_)
    for y, w, N in ((60, 48, 9), (34, 37, 7), (8, 25, 5), (-14, 14, 3)):
        for j in range(N): t = (j + .5) / N * 2 - 1; P.lay(f'<path transform="translate({150 + t * w:.1f} {y + (1 - t * t) * 7:.1f}) rotate({t * -14:.0f})" d="M-5 -4Q0 -10 5 -4Q6 4 0 8Q-6 4 -5 -4Z"/>', '#fffdf6', 3.4, 1, (0, 1.4, 1.4, .35), **W_); P.gold(f'<circle cx="{150 + t * w:.1f}" cy="{y + (1 - t * t) * 7:.1f}" r="1.500"/>', 1.5, None)
    for j in range(13): t = j / 12 * 2 - 1; P.lay(f'<circle cx="{150 + t * 60:.1f}" cy="{82 + (1 - t * t) * 9:.1f}" r="8"/>', '#fffdf6', 7, 1, (0, 2, 2, .4), **W_); P.gold(f'<circle cx="{150 + t * 60:.1f}" cy="{82 + (1 - t * t) * 9:.1f}" r="2"/>', 2, None)
    for sx in (-1, 1):
        for j, y in enumerate((104, 118, 131, 143, 154)): P.lay(f'<circle cx="{150 + sx * (63 + j * 1.2)}" cy="{y}" r="{7 - j * .8:.1f}"/>', '#fffdf6', 6, 1, (0, 2, 2, .4), **W_)
        P.gold(f'<circle cx="{150 + sx * 69}" cy="163" r="3.600"/>', 3.4)
    P.gold('<path d="M150 18L156 30L150 44L144 30Z"/>', 4)
    for i in range(7): t = (i - 3) / 3; x, y = 150 + t * 46, 117 + t * t * 7; P.lay(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{3.4 if i != 3 else 5.500}"/>', '#fffdf4', 3.4, .9, (0, 1, 1, .35), **W_)
    P.lay('<circle cx="150" cy="117" r="2.600"/>', '#d0202a', 2.6, .9, None); P.save(A(I, 'shishu.webp'), (900, 1260), 86)
    # eyes, brows and mouths, each a loose piece
    def piece(n, b, f, k=6): Q = Kaagaz(*b, k); f(Q); Q.save(A(I, n), (int(b[2] * 4), int(b[3] * 4)), 86)
    def eyes(Q):
        for x in (104, 196): Q.lay(f'<ellipse cx="{x}" cy="153" rx="20" ry="23"/>', '#fffdf8', 14, .5, None, amb=.6, rim='#ffffff'); Q.soft(x, 134, 26, 14, '#7a4630', .5); Q.flat(Q.m(f'<path d="M{x - 21} 150Q{x - 18} 130 {x} 129Q{x + 18} 130 {x + 21} 150"/>', 3), '#2a1210')
    piece('aankhen.webp', (74, 120, 152, 60), eyes)
    def iris(Q):
        for x in (104, 196): Q.flat(f'<circle cx="{x}" cy="155" r="14.500"/>', '#3a1a10'); Q.soft(x + 2, 162, 13, 10, '#b86a34', .9); Q.flat(f'<circle cx="{x}" cy="154" r="8.500"/>', '#120604'); Q.flat(f'<circle cx="{x - 5}" cy="148" r="4.600"/><circle cx="{x + 5}" cy="161" r="2.200"/>', '#ffffff')
    piece('putli.webp', (84, 136, 132, 38), iris)
    piece('bhaunh.webp', (76, 100, 148, 26), lambda Q: Q.lay('<path d="M84 121Q100 106 121 114Q123 118 119 119Q102 113 87 124Q83 124 84 121ZM216 121Q200 106 179 114Q177 118 181 119Q198 113 213 124Q217 124 216 121Z"/>', '#4a2a1e', 2.4, .8, None, rim='#a07050'))
    def haa(Q): Q.lay('<path d="M150 186C172 186 181 198 180 212C179 230 168 240 150 240C132 240 121 230 120 212C119 198 128 186 150 186Z"/>', '#c8584c', 7, 1, None); Q.flat('<path d="M150 191C167 191 175 200 174 212C173 227 164 235 150 235C136 235 127 227 126 212C125 200 133 191 150 191Z"/>', '#5a100e'); Q.lay('<path d="M132 226Q150 210 168 226Q162 235 150 235Q138 235 132 226Z"/>', '#e8707a', 6, .8, None); Q.lay('<path d="M138 191H149V200Q143 203 138 200ZM151 191H162V200Q157 203 151 200Z"/>', '#fffdf6', 3, .7, None, amb=.6)
    piece('haa.webp', (114, 180, 72, 66), haa)
    def khush(Q): Q.lay('<path d="M106 198Q150 212 194 198Q190 240 150 242Q110 240 106 198Z"/>', '#c8584c', 5, 1, None); Q.flat('<path d="M112 203Q150 215 188 203Q183 236 150 237Q117 236 112 203Z"/>', '#5a100e'); Q.lay('<path d="M130 230Q150 214 170 230Q162 237 150 237Q138 237 130 230Z"/>', '#e8707a', 6, .8, None); Q.lay('<path d="M137 209Q143 211 149 211V220Q143 223 137 220ZM151 211Q157 211 163 209V220Q157 223 151 220Z"/>', '#fffdf6', 3, .7, None, amb=.6)
    piece('khush.webp', (100, 192, 100, 56), khush)
    import re; H = '/engine/templates/annaprashan-001/assets/'; p = f'{T}/{I}-001/paint.js'; s = open(p).read(); a = s.index("'18ekkus'"); e = s.index('\n', a); t = s[a:e]; IM = lambda n, x, y, w, h: f'<image href=\\"{H}{n}\\" x=\\"{x}\\" y=\\"{y}\\" width=\\"{w}\\" height=\\"{h}\\" />'
    im = r'<image [^>]*?/>'; t = re.sub(r'(aria-hidden=\\"true\\">)' + im + r'<g class=\\"is-gaal\\".*?</g>', lambda q: q.group(1) + IM('shishu.webp', 0, -92, 300, 420), t); t = re.sub(r'(<g class=\\"is-khola\\">)' + im, lambda q: q.group(1) + IM('aankhen.webp', 74, 120, 152, 60), t); t = re.sub(r'(<g class=\\"is-putli\\"[^>]*>)' + im, lambda q: q.group(1) + IM('putli.webp', 84, 136, 132, 38), t)
    t = re.sub(r'(</g>)' + im + r'(<g class=\\"is-muh a\\">)' + im, lambda q: q.group(1) + IM('bhaunh.webp', 76, 100, 148, 26) + q.group(2) + IM('haa.webp', 114, 180, 72, 66), t); t = re.sub(r'(<g class=\\"is-muh c\\">)' + im, lambda q: q.group(1) + IM('khush.webp', 100, 192, 100, 56), t); open(p, 'w').write(s[:a] + t + s[e:])
def mez():      # a low table laid for the first rice: red cloth with a gold border, a brass plate with small bowls
    I = 'annaprashan'; P = Kaagaz(0, 0, 800, 300, 2); yy, xx = np.mgrid[0:P.H, 0:P.W].astype(float); u, v = xx / 2, yy / 2; wv = 1 + .04 * np.sign(np.sin(xx * 1.5) * np.sin(yy * 1.5)) + noise(P.W, P.H, 90, 4, 3) * .07
    P.lay('<path d="M-20 26H820V320H-20Z"/>', '#e8b24a', 7, .8, (0, -6, 10, .5), tex=wv[..., None], rim='#fff0c0'); tp = P.m('<path d="M-20 26H820V104H-20Z"/>'); P.flat(tp * 1., '#fff2c8', .18); P.flat('<path d="M-20 104H820V108H-20Z"/>', '#7a4a10', .35)
    for x in range(-10, 820, 40): P.lay(f'<path d="M{x} 128L{x + 20} 148L{x} 168L{x - 20} 148Z"/>', '#b81c28', 5, .8, (0, 1, 1, .25), tex=wv[..., None]); P.gold(f'<circle cx="{x + 20}" cy="148" r="3.500"/>', 3, None)
    P.lay('<path d="M-20 178H820V186H-20ZM-20 112H820V118H-20Z"/>', '#b81c28', 3, .8, None); P.shadow(P.m('<ellipse cx="400" cy="74" rx="150" ry="27"/>'), 4, 8, 7, .5); r = np.hypot((u - 400) / 150, (v - 66) / 27)
    M = P.m('<ellipse cx="400" cy="66" rx="150" ry="27"/>'); n = np.stack([np.where(r > .86, (u - 400) / 150 * 1.6, -(u - 400) / 700), np.where(r > .86, (v - 66) / 27 * 1.4, -(v - 66) / 160), np.ones_like(r)], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True); c = ramp(studio(n) * .9 + .12 * np.sin(r * 90) * .2, GOLD); over(P.g, np.dstack([c, M]))
    def katori(x, y, w, food, cc, sd):
        h = w * .62; P.shadow(P.m(f'<ellipse cx="{x}" cy="{y + h * .7}" rx="{w * .8}" ry="{w * .2}"/>'), 3, 3, 4, .55); P.gold(f'<path d="M{x - w} {y}Q{x - w * .9} {y + h} {x - w * .34} {y + h}H{x + w * .34}Q{x + w * .9} {y + h} {x + w} {y}Z"/>', w * .5, None, stops=CHAANDI if food == 'kheer' else GOLD, k=1); P.gold(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w * .24}"/>', 3, None, stops=CHAANDI if food == 'kheer' else GOLD); m = P.m(f'<ellipse cx="{x}" cy="{y + 1}" rx="{w * .88}" ry="{w * .18}"/>'); tx = 1 + noise(P.W, P.H, 6, 3, sd) * .3; P.lay(m, cc, 6, .9, None, tex=tx[..., None])
    katori(296, 44, 24, 'dal', '#e0a020', 1); katori(504, 44, 24, 'saag', '#5a8a30', 2); katori(560, 60, 0.01, 'x', '#ffffff', 3) if 0 else None
    for x, y, c in ((334, 78, '#e8b080'), (352, 82, '#f0c090')): P.lay(f'<circle cx="{x}" cy="{y}" r="11"/>', c, 10, .9, (1, 3, 3, .5), tex=(1 + noise(P.W, P.H, 4, 2, 9) * .15)[..., None])
    for a in range(5): P.lay(f'<ellipse cx="0" cy="-9" rx="4.500" ry="9" transform="translate(468 80) rotate({a * 72})"/>', '#fff4e8', 4, .9, (0, 1, 1, .4))
    P.gold('<circle cx="468" cy="80" r="3.500"/>', 3); P.save(A(I, 'mez.webp'), (1200, 450), 80)
    P = Kaagaz(0, 0, 160, 90, 5); P.gold('<path d="M8 20Q14 82 58 84H102Q146 82 152 20Z"/>', 34, None, stops=CHAANDI, k=1); P.gold('<ellipse cx="80" cy="20" rx="73" ry="13"/>', 4, None, stops=CHAANDI); m = P.m('<ellipse cx="80" cy="21" rx="66" ry="9.500"/>'); P.lay(m, '#fff3da', 8, .9, None, tex=(1 + noise(P.W, P.H, 9, 3, 2) * .1)[..., None], amb=.5)
    r_ = np.random.default_rng(4)
    for i in range(26): x, y = 80 + r_.uniform(-54, 54), 21 + r_.uniform(-5, 5); P.lay(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="3.600" ry="1.500" transform="rotate({r_.uniform(-40, 40):.0f} {x:.0f} {y:.0f})"/>', '#fffdf6' if i % 6 else ['#8a4a1e', '#6fa03a'][i % 4 // 2], 1.6, .9, (0, .6, .6, .3))
    P.save(A(I, 'bati.webp'), (640, 360), 86)
def office():     # dusk over a street of glass towers, near ones dark with lit windows, far ones lost in the haze; wet paving below
    I = 'office-inauguration'; W, H = 1000, 1640; Y, X = np.mgrid[0:H, 0:W].astype(float); r = np.random.default_rng(8); g = ramp(Y / H, [(0, '#0c1534'), (.3, '#223a80'), (.52, '#5f6cba'), (.68, '#d08f9c'), (.8, '#ffc48c'), (.9, '#ffdca8')]); G = np.dstack([g, np.ones((H, W))])
    for _ in range(160): x, y = r.integers(2, W - 2), int(r.uniform(0, 1) ** 1.6 * 700); G[y, x, :3] += r.uniform(.2, .7)
    for cx, cy, w, h, sd in ((140, 560, 420, 90, 3), (860, 480, 460, 100, 4), (480, 700, 380, 70, 6), (930, 800, 300, 60, 7)): cloudy(G, cx, cy, w, h, sd, '#ffc0a0', '#5a5a9c', .7, (.1, .7, .6))
    g = G[..., :3]; add(g, glow(620, '#ff9a50') * .5, -120, 700); gy = 1428
    def tower(x, w, y, c, hz, lit, win, sd):      # one tower: a lit face, a dark side, a grid of panes, each pane with its own reflection
        u = np.random.default_rng(sd); side = int(w * .2); 
        for a, b, k in ((x, x + w - side, 1.), (x + w - side, x + w, .5)):
            a0, b0 = max(0, a), min(W, b)
            if b0 <= a0: continue
            yy, xx = np.mgrid[y:gy, a0:b0].astype(float); base = hexc(c) * (k * (1.12 - .35 * (yy - y) / (gy - y)))[..., None]; pw, ph = win; cx, cy = np.floor((xx - a) / pw).astype(int), np.floor((yy - y - 10) / ph).astype(int); fx, fy = ((xx - a) / pw) % 1, ((yy - y - 10) / ph) % 1; pane = (fx > .16) & (fx < .88) & (fy > .2) & (fy < .82) & (cy >= 0); R_ = np.random.default_rng(sd + 1).uniform(0, 1, (200, 80)); v = R_[np.clip(cy, 0, 199), np.clip(cx, 0, 79)]; sky = hexc('#8a9ad8') * (.5 + .5 * v)[..., None] * k * (1.1 - .5 * fy)[..., None] * .75 + hexc('#ffb080') * (np.clip((yy - y) / (gy - y), 0, 1) * .25 * k)[..., None]; on = v > 1 - lit; lamp = hexc('#ffcf80') * (.75 + .35 * (1 - fy) + .1 * v)[..., None] * (1 if k == 1 else .75)
            p = np.where(pane[..., None], np.where(on[..., None], lamp, sky), base); e = np.exp(-(xx - a) / 5) * .22 * k; p = p + e[..., None] * hexc('#ffd8b0'); h_ = hzv = hz + (1 - hz) * .3 * np.clip((yy - y) / (gy - y), 0, 1) ** 2; g[y:gy, a0:b0] = p * (1 - h_[..., None]) + ramp(yy / H, [(0, '#3a4a90'), (.55, '#7a78b8'), (.8, '#e8a890'), (1, '#f0b890')]) * h_[..., None]
        a0, b0 = max(0, x - 3), min(W, x + w + 2); g[y - 8:y, a0:b0] = hexc(c) * (1.5 * (1 - hz) + .4) * .8
    for x, w, y, sd in ((-20, 120, 860, 1), (110, 90, 780, 2), (215, 130, 930, 3), (360, 100, 820, 4), (470, 150, 900, 5), (640, 90, 760, 6), (740, 140, 880, 7), (890, 130, 800, 8)): tower(x, w, y, '#4a5698', .62, .25, (15, 20), sd)
    for x, w, y, sd in ((-60, 190, 980, 11), (150, 120, 1060, 12), (290, 160, 1010, 13), (560, 150, 1040, 14), (720, 120, 960, 15), (850, 210, 1000, 16)): tower(x, w, y, '#2c3870', .28, .34, (20, 26), sd)
    # paving: slabs running back, a warm wet shine, a kerb and round planters
    yy = np.mgrid[gy:H, 0:W][0].astype(float); xx = np.mgrid[gy:H, 0:W][1].astype(float); t = (yy - gy) / (H - gy) + .02; z = 1 / (t * .9 + .18); u = (xx - W / 2) * z / 90; v = z * 5; jt = np.minimum(np.abs(u % 1 - .5), np.abs(v % 1 - .5)); wet = np.clip(noise(W, H - gy, 60, 4, 5), -1, 1); c = hexc('#3c456e') * (.8 + .3 * t + .1 * wet)[..., None] * (.72 + .28 * sm(0, .06, jt))[..., None]; sh = np.exp(-((xx - 480) / 260) ** 2) * np.exp(-t * 1.6); c = c + hexc('#ffb060') * (sh * (.42 + .2 * wet))[..., None]; g[gy:] = c; g[gy - 5:gy + 5] = hexc('#7a84b0')
    save(np.clip(g, 0, 1), A(I, 'sheher-shaam.webp'), (820, 1344), 78, .004)
    # the entrance: glass doors with brass handles between stone piers, a lit hall behind, a canopy, two steps, two plants
    P = Kaagaz(0, 0, 220, 78, 6); yy, xx = np.mgrid[0:P.H, 0:P.W].astype(float); st = 1 + noise(P.W, P.H, 24, 5, 2) * .1; P.lay('<path d="M0 0H220V70H0Z"/>', '#d8d2c8', 3, .7, None, tex=st[..., None]); jo = (np.abs((yy / 6) % 17 - 8.5) > 8.2) * .25; P.flat(jo * (P.g[..., 3] > .5), '#5a5048')
    P.flat('<path d="M44 14H176V70H44Z"/>', '#ffdf9c'); P.soft(110, 24, 80, 34, '#fff8e0', .9); P.flat('<path d="M44 52H176V70H44Z"/>', '#c07a3a', .5); P.lay('<path d="M92 46H128V60H92Z"/>', '#8a4a24', 3, .8)
    for x in (62, 158): P.lay(f'<path d="M{x - 1.500} 14h3v10h-3Z"/>', '#b88a30', 1, .8, None); P.lay(f'<circle cx="{x}" cy="27" r="5"/>', '#fff6d8', 5, .5, None, amb=.8)
    P.flat('<path d="M46 16L70 16L52 70H46ZM112 16H122L104 70H94ZM150 16H158L140 70H132Z"/>', '#ffffff', .2)
    for x in (44, 76, 108.5, 141, 173): P.lay(f'<path d="M{x} 12h3v58h-3Z"/>', '#2a3350', 1.5, .8, (1, 0, 1, .3))
    for x in (103, 115): P.gold(f'<path d="M{x} 34h2.400v22h-2.400Z"/>', 1.4)
    P.lay('<path d="M30 6H190V15H30Z"/>', '#2356e6', 4, .9, (0, 5, 4, .5), rim='#a0c0ff'); P.lay('<path d="M20 69H200V74H20Z"/>', '#c8c0b4', 2, .8, (0, 1, 1, .4)); P.lay('<path d="M8 73H212V79H8Z"/>', '#b0a89c', 2, .8, None)
    for x in (21, 199):
        for i in range(16): a = -90 + (i - 7.5) * 13; P.lay(f'<path transform="translate({x} 54) rotate({a + 90:.0f}) scale({.8 + (i % 3) * .14})" d="M0 0Q-5 -14 0 -30Q5 -14 0 0Z"/>', ['#3f8a4a', '#2f7040', '#5aa050'][i % 3], 2.4, .9, (.6, .8, .8, .3), rim='#d8f0a0')
        P.lay(f'<path d="M{x - 11} 52H{x + 11}L{x + 8} 71H{x - 8}Z"/>', '#b8562e', 7, .9)
    P.save(A(I, 'dwaar.webp'), (880, 312), 84)
def shop():      # a bazaar shopfront: striped awning, painted piers, a stone step with plants; and its rolling shutter, slat by slat
    I = 'shop-opening'; P = Kaagaz(0, 0, 400, 590, 3); yy, xx = np.mgrid[0:P.H, 0:P.W].astype(float); u, v = xx / 3, yy / 3; wear = 1 + noise(P.W, P.H, 50, 5, 3) * .13
    for x in (0, 356): P.lay(f'<path d="M{x} 60H{x + 44}V548H{x}Z"/>', '#1f7f86', 5, .8, (0, 2, 4, .4), tex=wear[..., None], rim='#a0f0e0')
    for x in (22, 378):
        for y, h in ((112, 176), (330, 100)): P.lay(f'<path d="M{x - 13} {y + 14}Q{x - 13} {y} {x} {y - 12}Q{x + 13} {y} {x + 13} {y + 14}V{y + h}H{x - 13}Z"/>', '#f4c24a', 3, .8, (0, 1, 1, .4), tex=wear[..., None]); P.lay(f'<path d="M{x - 9} {y + 16}Q{x - 9} {y + 4} {x} {y - 5}Q{x + 9} {y + 4} {x + 9} {y + 16}V{y + h - 5}H{x - 9}Z"/>', '#17646e', 2.4, -.8, None, tex=wear[..., None])
        for i in range(8): P.lay(f'<ellipse cx="0" cy="-6" rx="3" ry="6" transform="translate({x} 200) rotate({i * 45})"/>', '#e8552e', 2, .8, (0, .6, .6, .3))
        P.gold(f'<circle cx="{x}" cy="200" r="3"/>', 3); P.lay(f'<path d="M{x - 25} 298H{x + 25}V312H{x - 25}Z"/>', '#f4c24a', 4, .8, tex=wear[..., None]); P.lay(f'<path d="M{x - 26} 470H{x + 26}V548H{x - 26}Z"/>', '#c9452c', 5, .8, tex=wear[..., None])
    st = 1 + noise(P.W, P.H, 14, 5, 7) * .14; P.lay('<path d="M-6 546H406V568H-6Z"/>', '#cfc0a6', 5, .8, (0, -2, 5, .4), tex=st[..., None]); P.lay('<path d="M-10 566H410V592H-10Z"/>', '#b7a78c', 5, .8, (0, 0, 2, .4), tex=st[..., None])
    for x in (22, 378):
        for i in range(17): P.lay(f'<path transform="translate({x} 506) rotate({(i - 8) * 13}) scale({.9 + (i * 7 % 5) * .12:.2f})" d="M0 0Q-6 -18 0 -36Q6 -18 0 0Z"/>', ['#3f8a4a', '#2f7040', '#5aa050'][i % 3], 2.6, .9, (.8, 1, 1, .35), rim='#d8f0a0')
        for i in range(9): P.lay(f'<circle cx="{x + (i * 37 % 40) - 20}" cy="{474 + (i * 23 % 32)}" r="4.200"/>', '#ff9a2a', 4, 1, (0, 1, 1, .4), tex=(1 + noise(P.W, P.H, 4, 2, i) * .3)[..., None])
        P.gold(f'<path d="M{x - 17} 504H{x + 17}L{x + 13} 552Q{x} 556 {x - 13} 552Z"/>', 13, k=1); P.gold(f'<path d="M{x - 19} 500H{x + 19}V508H{x - 19}Z"/>', 3)
    # the awning: broad stripes that sag a little between the rods, scalloped edge, its own shadow on the piers
    N = 10; w = 420 / N; edge = lambda dy: 'M-6 6H406L410 70' + ''.join(f'Q{410 - (i + .5) * w} {96 + dy} {410 - (i + 1) * w} 70' for i in range(N)) + 'Z'; m = P.m(f'<path d="{edge(0)}"/>'); P.shadow(m, 0, 13, 10, .55); q = (u + 10) / w; stripe = (np.floor(q) % 2)[..., None]; base = hexc('#c8281e') * (1 - stripe) + hexc('#fff0d0') * stripe; wv = 1 + .04 * np.sign(np.sin(xx * 1.2) * np.sin(yy * 1.2)); sag = .84 + .22 * np.sin((q % 1) * np.pi); fall = 1.1 - .3 * sm(20, 74, v) + .16 * sm(66, 74, v); over(P.g, np.dstack([np.clip(base * (wv * sag * fall)[..., None], 0, 1), m])); P.flat(P.m('<path d="M-6 68H410"/>', 2), '#5a120c', .35); P.gold(P.m('<path d="M410 70' + ''.join(f'Q{410 - (i + .5) * w} 96 {410 - (i + 1) * w} 70' for i in range(N)) + '"/>', 2.6), 1.3, None); P.lay('<path d="M-10 0H410V10H-10Z"/>', '#7a3a1a', 4, .9)
    P.save(A(I, 'mukh.webp'), (1000, 1475), 82)
    S = Kaagaz(0, 0, 312, 426, 3.4); yy, xx = np.mgrid[0:S.H, 0:S.W].astype(float); u, v = xx / 3.4, yy / 3.4; ph = (v / 15.2) % 1; ny = np.where(ph < .86, (ph - .43) * 2.1, -1.6); n = np.stack([np.sin(u / 47) * .05, ny, np.ones_like(ny)], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True); steel = ramp(np.clip((studio(n) - .45) * 1.05 + .52 - .5 * (ny > .4) * (ny - .4) + noise(S.W, S.H, 70, 4, 2) * .05, 0, 1), [(0, '#1c2228'), (.25, '#56626c'), (.5, '#95a2aa'), (.75, '#c8d2d6'), (1, '#f4f8f8')])
    X_, Y_ = u - 156, v - 196; a, d = np.arctan2(Y_, X_), np.hypot(X_, Y_); ray = np.floor((a + np.pi) / (np.pi / 16)) % 2; paint = np.where(ray[..., None] > 0, hexc('#d63a22'), hexc('#ffc23a')); paint = np.where((d < 62)[..., None], hexc('#ffc93e'), paint); paint = np.where(((d > 62) & (d < 70))[..., None], hexc('#b8261a'), paint); on = ((u > 24) & (u < 288) & (v > 50) & (v < 342)) * 1.; on = blur(on, 1.2) * (.86 + .1 * np.clip(noise(S.W, S.H, 30, 5, 9), -1, .8)) * (ph < .88); lum = steel.mean(-1, keepdims=True); c = steel * (1 - on[..., None]) + np.clip(paint * (lum * 1.45 + .08) + (lum > .86) * (lum - .86) * 2, 0, 1) * on[..., None]
    rust = np.clip(noise(S.W, S.H, 26, 5, 12) - .35, 0, 1) * np.clip(1.4 - np.minimum(u, 312 - u) / 26, 0, 1) * .8; c = c * (1 - rust[..., None]) + hexc('#7a3e1e') * rust[..., None]; c *= (.78 + .3 * np.exp(-((u - 110) / 130) ** 2) - .5 * np.exp(-v / 16))[..., None]; S.g[...] = np.dstack([np.clip(c, 0, 1), np.ones(u.shape)])
    for x in (4, 308): S.lay(f'<path d="M{x - 6} 0h12v426h-12Z"/>', '#4a545c', 3, .9, (0, 0, 3, .5))
    S.lay('<path d="M0 408H312V426H0Z"/>', '#5a666e', 4, .9, (0, -2, 2, .5)); S.shadow(S.m('<path d="M106 372H206V392H106Z"/>'), 2, 6, 4, .5); S.gold(S.m('<path d="M110 390V376Q110 370 116 370H196Q202 370 202 376V390"/>', 9), 4.4, None); S.gold('<path d="M100 384h20v13h-20ZM192 384h20v13h-20Z"/>', 4)
    save(np.clip(S.g[..., :3], 0, 1), A(I, 'shutter.webp'), (780, 1065), 78)
def gift():      # the present: thick paper with a printed dot, a satin band, a soft fold at each corner
    I = 'gender-reveal'; P = Kaagaz(0, 0, 252, 203, 4); yy, xx = np.mgrid[0:P.H, 0:P.W].astype(float); u, v = xx / 4, yy / 4; fib = 1 + noise(P.W, P.H, 4, 3, 2) * .03 + noise(P.W, P.H, 80, 3, 4) * .07; dot = np.hypot((u + (np.floor(v / 15) % 2) * 12) % 24 - 12, v % 15 - 7.5); dots = sm(3.2, 2.6, dot)[..., None]; base = hexc('#fff3c4') * (1 - dots) + hexc('#f6c84a') * dots; m = P.m('<path d="M1 0H251L247 193Q247 202 238 202H14Q5 202 5 193Z"/>')
    sh = (1.04 - .34 * sm(150, 252, u) + .06 * np.exp(-((u - 66) / 50) ** 2)) * (1 - .24 * sm(110, 203, v)) * (1 - .55 * np.exp(-v / 13)); c = base * fib[..., None] * np.clip(sh, 0, 1.1)[..., None] ** np.array([.55, .9, 1.35]); e = np.exp(-np.minimum(u - 2, 250 - u).clip(0) / 1.6) * .25; c = c + e[..., None]; over(P.g, np.dstack([np.clip(c, 0, 1), m]))
    r = P.m('<path d="M105 0H147V202H105Z"/>'); P.shadow(r, 1.5, 0, 3, .4, '#5a3000'); t = (u - 126) / 21; s_ = .72 + .4 * np.exp(-((t + .35) / .26) ** 2) + .16 * np.exp(-((t - .62) / .14) ** 2) - .25 * np.abs(t) ** 3 + .05 * np.sin(v / 5 + t * 3) * np.exp(-((t + .3) / .4) ** 2); c = hexc('#ff8030') * np.clip(s_ * 1.12 * (1 - .22 * sm(110, 203, v)) * (1 - .55 * np.exp(-v / 13)), 0, 1.2)[..., None] ** np.array([.6, 1., 1.3]) + np.clip(s_ - 1, 0, 1)[..., None] * .9; over(P.g, np.dstack([np.clip(c, 0, 1), r * m]))
    for x in (106.5, 145.5): P.flat(P.m(f'<path d="M{x} 0V202"/>', .8) * m, '#ffd9a8', .7)
    P.save(A(I, 'dibbe-ka-mukh.webp'), (880, 708), 84)
def ghar():      # two old houses across the lane at the blue hour: lime plaster, shuttered windows, lamps on behind some of them
    for f, wall, trim, sd in (('ghar-neela.webp', '#6a58b8', '#e8d8ff', 3), ('ghar-gulabi.webp', '#c4587e', '#ffe0d8', 8)):
        P = Kaagaz(0, 0, 230, 300, 4); u = np.random.default_rng(sd); yy, xx = np.mgrid[0:P.H, 0:P.W].astype(float); tx = 1 + noise(P.W, P.H, 70, 5, sd) * .14 - .22 * np.clip(noise(P.W, P.H, 34, 5, sd + 1) - .5, 0, 1); lg = (1.16 - .5 * (xx / P.W))[..., None] if sd == 3 else (.7 + .45 * (xx / P.W))[..., None]
        P.lay('<path d="M0 22H230V300H0Z"/>', wall, 3, .7, None, tex=tx[..., None] * lg, rim='#ffc0a0'); P.lay('<path d="M-4 14H234V26H-4Z"/>', trim, 4, .9, (0, 5, 4, .5), tex=tx[..., None] * lg)
        for x in range(6, 230, 14): P.lay(f'<path d="M{x - 3} 0H{x + 3}L{x + 2} 7L{x + 3} 14H{x - 3}L{x - 2} 7Z"/>', trim, 2.4, .9, (1, 1, 1, .4), tex=lg)
        P.lay('<path d="M-4 -3H234V3H-4Z"/>', trim, 2.5, .9, (0, 2, 2, .4), tex=lg)
        for r in range(4):
            for c in range(4):
                x, y, on = 32 + c * 56, 46 + r * 66, u.uniform() < .55; P.lay(f'<path d="M{x - 12} {y + 40}V{y + 8}Q{x - 12} {y - 5} {x} {y - 6}Q{x + 12} {y - 5} {x + 12} {y + 8}V{y + 40}Z"/>', trim, 2.4, .9, (.8, 1.5, 1.5, .4), tex=lg); m = P.m(f'<path d="M{x - 9.5} {y + 38}V{y + 8}Q{x - 9.5} {y - 2} {x} {y - 3}Q{x + 9.5} {y - 2} {x + 9.5} {y + 8}V{y + 38}Z"/>')
                if on: P.flat(m, '#ffb84a'); P.soft(x, y + 10, 16, 20, '#fff0b8', .95); P.flat(P.m(f'<path d="M{x - 9.5} {y}Q{x - 4} {y + 18} {x - 9.5} {y + 38}ZM{x + 9.5} {y}Q{x + 4} {y + 18} {x + 9.5} {y + 38}Z"/>') * m, '#d86a3a', .75)
                else: P.flat(m, '#241c50'); P.flat(P.m(f'<path d="M{x - 9} {y + 22}L{x + 6} {y - 3}H{x + 10}L{x - 9} {y + 30}Z"/>') * m, '#8f8ad8', .35)
                P.flat(f'<path d="M{x - .8} {y - 3}h1.600v41h-1.600ZM{x - 9.5} {y + 14}h19v1.400h-19Z"/>', trim, .9)
                for sx in (-1, 1): a, b = sorted((x + sx * 12.5, x + sx * 21)); P.lay(f'<path d="M{a} {y + 2}H{b}V{y + 39}H{a}Z"/>', '#2f7f7a' if sd == 3 else '#3a5aa8', 1.6, .9, (.8, 1, 1, .4), tex=(1 - .3 * (((yy / P.k) % 3.4) < .9))[..., None] * lg)
                P.lay(f'<path d="M{x - 24} {y + 40}H{x + 24}V{y + 44}H{x - 24}Z"/>', trim, 2, .9, (0, 2, 2, .45), tex=lg)
                if on: rr = 120; X_, Y_ = int(x * P.k) - rr, int((y + 16) * P.k) - rr; add(P.g, glow(rr, '#ff9030') * .28, X_, Y_)
        P.save(A('rooftop-party', f), (690, 900), 80)
{'moon': moon, 'baby': lambda: (baby(), mez()), 'mez': mez, 'office': office, 'shop': shop, 'gift': gift, 'ghar': ghar}[what]()
