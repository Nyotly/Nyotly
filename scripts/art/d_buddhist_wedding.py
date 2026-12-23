"""Buddhist wedding (buddhist-wedding-001): Navayana wedding, Maharashtra. Two bodhi boughs drawn together by one white thread,
above a white-clothed table with candles and flowers, before a rising sun that carries the eight-spoked Dhamma wheel."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/buddhist-wedding-001/assets/')
GR = ('#8FB58A', '#4E8A66', '#2C5F4B'); BL = ('#A9C9E2', '#6E9DC4', '#3F6E9C'); PALE = ('#FFFFFF', '#E7F0F6', '#C7DAE8')
def bodhi(a, l=100, c=GR, vein='#F4F8EE', vo=.75):   # heart-shaped pipal leaf hanging from its stem at (0,0), long drip tip at the foot
    w = l * .46; f = a.lin(c[0], c[1], c[2], a=60)
    d = f'M0 0C{-w*.5} {-l*.13} {-w*1.12} {l*.02} {-w} {l*.3}C{-w*.86} {l*.54} {-w*.26} {l*.62} {-w*.05} {l*.8}Q{w*.02} {l*.92} {w*.12} {l}Q{w*.1} {l*.9} {w*.08} {l*.8}C{w*.28} {l*.62} {w*.86} {l*.54} {w} {l*.3}C{w*1.12} {l*.02} {w*.5} {-l*.13} 0 0Z'
    half = f'M0 0C{w*.5} {-l*.13} {w*1.12} {l*.02} {w} {l*.3}C{w*.86} {l*.54} {w*.28} {l*.62} {w*.08} {l*.8}Q{w*.1} {l*.9} {w*.12} {l}Q0 {l*.9} 0 {l*.8}Z'
    v = f'M0 0V{l*.8}Q{w*.03} {l*.92} {w*.11} {l*.98}' + ''.join(f'M0 {l*y}Q{s*w*.45} {l*(y+.02)} {s*w*x} {l*(y+dy)}' for y, x, dy in ((.05, .8, .02), (.16, .92, .08), (.28, .84, .12), (.4, .62, .11), (.52, .36, .08)) for s in (-1, 1))
    return path(d, f) + path(half, c[2], o=.22) + line(v, vein, max(.6, l * .008), o=vo)
def bough(a, pts, big, c=GR, bark='#7A5A44'):   # pts: small leaves (x, y, length, turn); drawn from the left edge
    o = path('M-190 -34C-120 -22 -60 -30 0 0C-58 -20 -120 -10 -190 -16Z', a.lin('#5F4434', '#A07A5C', a=90)) + line('M-120 -21Q-90 -52 -62 -62M-150 -23Q-120 8 -96 14M-60 -22Q-36 -46 -20 -50', bark, 3)
    return o + ''.join(at(x, y, line('M0 -9V0', bark, 1.4) + a.sym(bodhi(a, l, c)), r=t) for x, y, l, t in pts) + big
def wheel(a, r, c='#FFFFFF', w=3):   # Dhamma wheel: eight spokes
    o = circ(0, 0, r, 'none', stroke=c, sw=w * 2.2) + circ(0, 0, r * .86, 'none', stroke=c, sw=w * .6) + circ(0, 0, r * .22, 'none', stroke=c, sw=w * 1.3) + circ(0, 0, r * .09, c)
    return o + ring(8, 0, path(f'M{-w*.8} {-r*.24}L{-w*1.7} {-r*.52}L{-w*.8} {-r*.84}H{w*.8}L{w*1.7} {-r*.52}L{w*.8} {-r*.24}Z', c)) + ring(8, r * 1.1, circ(0, 0, w * 1.5, c)) + ring(16, r, circ(0, 0, w * .55, '#F0A03C'))
def taper(a, h):   # white candle on a small brass foot
    return shadow(17, 4, .18, '#24405E') + path('M-13 0Q-11 -6 -4 -7V-13H4V-7Q11 -6 13 0Z', a.lin('#8A5A12', '#F6D36B', '#A8701A', a=0)) + rect(-5, -h, 10, h - 12, a.lin('#D9E4EC', '#FFFFFF', '#E8EEF2', a=0), 2) + line(f'M0 {-h}v-5', '#5a4a3a', 1.3) + g('bwf', at(0, -h - 4, glow(a, 46, '#FFD27A', .8) + flame(20)))
def flowers(a, s=1):   # brass bowl heaped with white and saffron flowers
    o = shadow(62, 8, .2, '#24405E')
    for x, y, k in ((-38, -36, 0), (-20, -44, 1), (0, -50, 0), (20, -45, 1), (38, -36, 0), (-28, -30, 1), (-8, -34, 0), (12, -33, 0), (30, -28, 1)):
        o += at(x, y, a.sym(lotus_top(a, 15, ('#FFFFFF', '#F3F6FA', '#D4E0EA')) if not k else marigold(a, 11, ('#FFC25A', '#F39A2E', '#D9761A'))))
    return at(0, 0, o + path('M-52 -28H52C48 -8 24 -3 20 -2H-20C-24 -3 -48 -8 -52 -28Z', a.lin('#8A5A12', '#F6D36B', '#B8791F', '#7A4C0E', a=0)) + ell(0, -28, 52, 4, '#8A5A12') + rect(-22, -4, 44, 5, '#A8701A', 2), s=s)
def cloth(a, y, W=400, H=820):
    o = rect(0, y, W, H - y, a.lin('#FFFFFF', '#DCE8F1', '#C3D6E5')) + ''.join(path(f'M{x} {y+18}Q{x+5} {y+90} {x-7} {H}H{x+13}Q{x+17} {y+90} {x+10} {y+18}Z', '#A9C2D6', o=.32) for x in range(14, W, 38))
    o += rect(0, y - 8, W, 18, a.lin('#FFFFFF', '#EDF3F7')) + rect(0, y + 9, W, 3, '#3F6E9C', o=.55)
    j = a.sym(jasmine(a, 7)); m = marigold(a, 7, ('#FFC25A', '#F39A2E', '#D9761A'))
    for k in range(int(W / 100)): o += garland(a, k * 100, y + 12, k * 100 + 100, y + 12, 26, 13, lambda i: m if i == 6 else j) + at(k * 100, y + 14, m + ''.join(at(0, 11 + 9 * i, j) for i in range(5)) + at(0, 58, m))
    return o
def drape(a, side):
    f = a.lin(('#FFFFFF', 0, .95), ('#D5E4EF', .5, .9), ('#FFFFFF', 1, .6), a=0)
    o = ''.join(path(f'M{x} 0H{x+22}Q{x+18-k*2} 330 {x*.55+16} 640H{x*.55-4}Q{x-k*2} 330 {x} 0Z', f) for k, x in enumerate((-22, -4, 14, 32, 50)))
    return at(0 if side > 0 else 400, 0, o, sx=side)
def scene():
    a = Art(400, 820, 5); a.add(rect(0, 0, 400, 820, a.lin(('#BFD9EC', 0), ('#E3EFF6', .3), ('#FFF6E9', .62), ('#FFE6C2', .8))))
    a.add(at(200, 428, g('bwray', ring(32, 0, path('M-2 -140L-7 -330H7L2 -140Z', a.lin(('#FFFFFF', 0, 0), ('#FFF3DC', 1, .75))))) + glow(a, 260, '#FFD08A', .55) + circ(0, 0, 136, a.lin('#FFD894', '#F5A544')) + circ(0, 0, 136, 'none', stroke='#FFF3DC', sw=2) + g('bwwheel', wheel(a, 112, '#FFF6E6', 3))))
    a.add(drape(a, 1), drape(a, -1), cloth(a, 640))
    for x, h in ((62, 78), (98, 54), (302, 54), (338, 78)): a.add(at(x, 640, taper(a, h)))
    a.add(at(200, 642, flowers(a)))
    small = [(-150, -18, 60, 24), (-118, -20, 46, -8), (-62, -62, 40, 150), (-22, -50, 34, 130), (-96, 14, 52, 6), (-52, -22, 44, 14), (-126, -30, 40, 170)]
    big = line('M0 0Q3 10 0 20', '#7A5A44', 3)
    tie = ell(0, 14, 7, 4.5, '#fff', stroke='#9DB8CE', sw=1) + ell(0, 19, 7, 4.5, '#fff', stroke='#9DB8CE', sw=1)
    L = math.hypot(105, 60)
    for cls, x, sx, c in (('bwl', 95, 1, GR), ('bwr', 305, -1, BL)):
        th = g(f'{cls}t', rect(-1.4, 0, 2.8, L, '#FFFFFF', 1.4, stroke='#8FAEC6', sw=.7))
        a.add(g(cls, at(x, 330, bough(a, small, big + at(0, 20, bodhi(a, 176, c)) + tie, c, '#7A5A44'), sx=sx) + at(x, 346, th)))
    a.add(g('bwtas', circ(200, 418, 44, '#fff', fo=0) + at(200, 406, circ(0, 0, 9, '#fff', stroke='#8FAEC6', sw=1) + marigold(a, 9, ('#FFC25A', '#F39A2E', '#D9761A')) + ''.join(line(f'M{x*.4} 9Q{x*.6} 26 {x} 44', '#fff' if x % 2 == 0 else '#CFE0EC', 2.2) for x in range(-7, 8, 2)) + rect(-5, 8, 10, 6, '#3F6E9C', 2))))
    a.add(g('bwknot', at(200, 352, ell(0, 0, 41, 7, 'none', stroke='#fff', sw=3.4) + ell(0, 6, 41, 7, 'none', stroke='#fff', sw=3.4) + ell(0, 6, 41, 7, 'none', stroke='#8FAEC6', sw=.8) + at(0, 3, a.sym(jasmine(a, 13))) + ''.join(at(s * 20, 5, a.sym(jasmine(a, 8))) for s in (-1, 1)))))
    a.save(OUT + 'scene.svg')
def frame(W, H, name):
    a = Art(W, H, 9); BG = '#F6FAFD'; a.add(rect(0, 0, W, H, BG))
    k = H / 820; mid = W / 2; z = 1.75 if W > H else 1; q = .8 if W > H else 1
    a.add(at(mid, 0, circ(0, 0, 118 * k * q, a.lin('#FFF1D8', '#FFDDA6')) + at(0, 0, wheel(a, 88 * k * q, '#F6B45E', 1.5))))
    rng = a.rng; ls = [a.sym(bodhi(a, 62, c)) for c in (GR, BL, PALE)]
    def spray(x, y, s, sx, sy=1):   # a corner of boughs
        o = line('M0 0Q60 24 120 14M0 40Q40 70 58 118M0 0Q24 60 14 170', '#8A6A50', 2.4)
        for i, (px, py, t, q, m) in enumerate(((14, 6, -20, 1.0, 1), (40, 12, 4, .95, 0), (72, 18, -10, .85, 1), (104, 14, -24, .7, 0), (126, 10, -40, .5, 1), (12, 44, 10, 1.05, 0), (36, 60, -14, .9, 2), (54, 96, -6, .8, 0), (60, 122, -20, .6, 1), (8, 92, 14, .95, 1), (16, 130, 2, .85, 0), (13, 168, 6, .7, 1))): o += at(px, py, ls[m], s=q, r=t)
        return at(x, y, f'<g transform="scale({sx} {sy})">{o}</g>', s=s)
    a.add(spray(0, 0, 1.05 * k * z, 1), spray(W, 0, 1.05 * k * z, -1))
    # flowers along the foot, tied with one white thread
    f = [lotus_top(a, 26, ('#FFFFFF', '#EDF4F9', '#BCD2E3')), marigold(a, 19, ('#FFC25A', '#F39A2E', '#D9761A')), a.sym(jasmine(a, 17)), a.sym(bodhi(a, 58, GR)), a.sym(bodhi(a, 58, BL))]
    n = int(W / (30 * k))
    for i in range(n + 1): x = W * i / n; e = abs(x - mid) / mid; h = (18 + 74 * e ** 2.2) * k; a.add(at(x, H - h * .9, f[3 + i % 2], s=k, r=180 + rng.randint(-34, 34)))
    for i in range(n * 2 + 1): x = W * i / (n * 2); e = abs(x - mid) / mid; h = (10 + 66 * e ** 2.2) * k; a.add(at(x, H - h * rng.uniform(.25, .95), f[(0, 2, 1, 2, 0, 1)[i % 6]], s=k * rng.uniform(.8, 1.1), r=rng.randint(0, 60)))
    s = a.svg().replace('<svg ', '<svg preserveAspectRatio="none" ', 1); t = re.sub(r'(?<=[\d ,(\-"MLCQSAZa-z])(-?\d+\.\d\d)\d+', r'\1', s); open(OUT + name, 'w').write(t); print(name, len(t) // 1024, 'KB')
os.makedirs(OUT, exist_ok=True); scene(); frame(400, 820, 'cover.svg'); frame(1440, 900, 'wide.svg')
a = Art(240, 44); a.add(line('M10 14Q60 30 112 12M230 14Q180 30 128 12', '#6E9DC4', 1.4), at(112, 6, bodhi(a, 36, GR), r=14), at(128, 6, bodhi(a, 36, BL), r=-14), at(120, 9, jasmine(a, 7)), *(at(x, y, marigold(a, 4, ('#FFC25A', '#F39A2E', '#D9761A'))) for x, y in ((62, 21), (178, 21)))); a.save(OUT + 'divider.svg')
