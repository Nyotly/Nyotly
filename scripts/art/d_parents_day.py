"""Parents' Day (parents-day-001): a hand-print painting. While the guest holds, big and small painted palms appear; then they grow stems and become flowers."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/parents-day-001/assets/')
CORAL, BLUE, SUN, PINK, LEAF, INK = '#F2543D', '#2B62D9', '#FFB800', '#E83E8C', '#23A25A', '#2A2550'
# ── one painted palm: fingers up, wrist at (0,0), about 100 wide and 128 high; thumb to the right (a left hand's print) ──
FING = ((-30, -58, -17, 40, 15.5), (-11, -64, -5, 50, 17), (9, -64, 5, 47, 17), (27, -56, 17, 34, 14.5))   # x, y, angle, length, width
PALM = 'M-38 -56C-40 -36 -36 -16 -24 -5C-12 5 12 5 22 -5C32 -14 36 -28 36 -40C37 -48 37 -54 35 -58C28 -70 14 -66 9 -67C2 -70 -4 -70 -11 -68C-22 -68 -36 -66 -38 -56Z'
def fing(w, l, c, k={}): return path(f'M{-w*.46} 6L{-w*.5} {-l*.5}Q{-w*.5} {-l*.62} {-w*.46} {-l+w*.4}C{-w*.44} {-l-w*.22} {w*.44} {-l-w*.22} {w*.46} {-l+w*.4}Q{w*.5} {-l*.62} {w*.5} {-l*.5}L{w*.46} 6Z', c, **k)
THUMB = 'M14 -8C28 -12 40 -28 50 -38C58 -47 70 -39 64 -28C54 -10 38 4 20 2Z'
def shapes(c, **k): return path(PALM, c, **k) + ''.join(at(x, y, fing(w, l, c, k), r=d) for x, y, d, l, w in FING) + path(THUMB, c, t='translate(2 -6)', **k)
def hand(a, c, seed=3, dry=True):
    r = random.Random(seed); o = shapes(c)
    for x, y, d, l, w in FING: o += at(x, y, ''.join(line(f'M{-w*.52} {-l*v}q{w*.5} {-2.4} {w*1.04} 0', '#fff', 2) for v in (.04, .38, .68)), r=d)
    o += line('M43 -36q7 0 10 7M28 -21q8 2 10 10', '#fff', 1.8)
    # paper showing through: the lines of the palm, dry bristles and specks, as in a real print
    o += line('M-29 -45Q-10 -52 6 -41T31 -45', '#fff', 1.7, o=.85) + line('M-31 -34Q-12 -32 4 -22T20 -8', '#fff', 1.5, o=.8) + line('M22 -44Q4 -34 6 -4', '#fff', 1.7, o=.85)
    if dry: o += ''.join(line(f'M{r.uniform(-26, 24):.1f} {r.uniform(-56, -8):.1f}l{r.uniform(2, 6):.1f} {r.uniform(-3, 3):.1f}', '#fff', r.choice((.8, 1.2)), o=.7) for _ in range(20)) + ''.join(circ(r.uniform(-27, 25), r.uniform(-58, -6), r.uniform(.5, 1.5), '#fff', o=.75) for _ in range(24))
    return a.sym(o)
def outline(): return shapes('#BDB6DE', stroke='#BDB6DE', sw=5, join='round') + shapes('#F6F5FC')   # a soft pencil line around the hand
def stem(h, c=LEAF, bend=14, lv=(.35, .55), s=1): return line(f'M0 0Q{bend} {-h*.5} 0 {-h}', c, 9 * s) + line(f'M-2 -4Q{bend-3} {-h*.5} -2 {-h+4}', '#7FD69A', 2 * s, o=.8) + ''.join(at(bend * .45, -h * v, path('M0 0C10 -26 36 -34 58 -24C46 -2 22 10 0 0Z', c) + line('M4 -3Q24 -10 48 -21M20 -9l4 -9M31 -13l5 -7', '#fff', 1.4, o=.75), s=s * .8, sx=1 if i % 2 else -1) for i, v in enumerate(lv))
def splat(c, r, seed): q = random.Random(seed); return circ(0, 0, r, c) + ''.join(at(*pt(r * q.uniform(1.2, 2.1), q.uniform(0, 360)), circ(0, 0, r * q.uniform(.12, .32), c)) for _ in range(8))
def thumb(a, c): return a.sym(ell(0, 0, 8, 10.5, c) + ''.join(path(f'M{-6*k} {4*k}A{6*k} {8*k} 0 0 1 {6*k} {4*k}', stroke='#fff', sw=.9, so=.75) for k in (.35, .65, .95)))
def fsun(a, r=26): return ring(12, r + 13, thumb(a, '#FF9F1C')) + circ(0, 0, r, SUN) + ''.join(line(f'M{-r*.6} {y}q{r*.6} -5 {r*1.1} 1', '#fff', 1.6, o=.55) for y in (-12, -2, 9))
def bfly(a, c, s=1): return at(0, 0, ''.join(at(x, y, thumb(a, c), r=d, s=1.1) for x, y, d in ((-9, -7, -38), (9, -7, 38))) + ''.join(at(x, y, thumb(a, c), r=d, s=.78) for x, y, d in ((-7, 8, -130), (7, 8, 130))) + line('M0 -8V10M0 -9q-3 -8 -8 -9M0 -9q3 -8 8 -9', INK, 2), s=s)
def grass(a, W, y, n, h=26): r = a.rng; return ''.join(line(f'M{x:.0f} {y}q{r.uniform(-4, 4):.0f} {-h*.6:.0f} {r.uniform(-8, 8):.0f} {-r.uniform(h*.6, h*1.2):.0f}', r.choice((LEAF, '#58C46F', '#178348')), r.uniform(3, 5.5)) for x in [i * W / n + r.uniform(-3, 3) for i in range(n + 1)])
def dish(a, c, d): return ell(0, 5, 37, 13, INK, o=.16) + ell(0, 0, 36, 13, '#fff', stroke='#D7D3EA', sw=2) + ell(0, 1, 29, 9, c) + path('M-20 -1q10 -6 22 -3', stroke='#fff', sw=2.4, so=.65) + path('M14 4q8 -1 10 -4', stroke=d, sw=2, so=.6)
def brush(c): return rect(-4, -98, 8, 64, a_wood, 4) + rect(-5, -38, 10, 14, '#C9CCD8', 1) + path('M-6 -24H6C8 -12 4 -4 0 4C-4 -4 -8 -12 -6 -24Z', c)
a_wood = '#F2B56B'
def smile(): return circ(-9, -36, 2.6, '#fff') + circ(9, -36, 2.6, '#fff') + line('M-9 -26Q0 -17 9 -26', '#fff', 2.8)
def sheet(a, W, H, tape=True): return rect(0, 0, W, H, '#FFFFFF') + rect(0, 0, W, H, a.rad(('#FFFFFF', 0), ('#FFFFFF', .6), ('#EEF1FB', 1), r=.75))
def scene(a):
    a.add(sheet(a, 400, 820))
    HS = ((112, 500, 1.14, -6, CORAL, 1, 5), (290, 500, 1.14, 6, BLUE, -1, 8), (201, 566, .66, 0, SUN, 1, 11), (354, 600, .5, 8, PINK, -1, 14))
    GY = 700
    a.add(g('ghosts', *(at(x, y, outline(), s=s, r=r, sx=sx) for x, y, s, r, c, sx, k in HS)))
    a.add(g('fsun', at(200, 262, fsun(a, 23))), g('grass', grass(a, 400, GY + 8, 66)))
    for i, (x, y, s, r, c, sx, k) in enumerate(HS): h = GY - y + 6; a.add(g(f'stm m{i}', at(x, GY + 4, stem(h, LEAF, (12, -12, 7, -5)[i], ((.32, .58), (.3, .56), (.36,), (.4,))[i], (1, 1, .72, .6)[i]))))
    for i, (x, y, s, r, c, sx, k) in enumerate(HS): a.add(g(f'pr p{i}', at(x, y, hand(a, c, k), s=s, r=r, sx=sx)))
    a.add(*(g('dots', at(x, y, splat(c, r, k))) for x, y, c, r, k in ((36, 356, SUN, 5, 1), (203, 402, PINK, 4.5, 2), (366, 376, CORAL, 5, 3), (30, 560, BLUE, 4, 4), (238, 330, LEAF, 3.6, 5))))
    a.add(g('fly', at(322, 306, bfly(a, PINK))), g('fly', at(74, 300, bfly(a, BLUE, .8))))
    a.add(g('pots', rect(0, 722, 400, 98, '#E4EAFB'), rect(0, 722, 400, 3, '#C5D0F1'), *(at(x, 752, dish(a, c, d)) for x, c, d in ((48, CORAL, '#B8301D'), (352, BLUE, '#173F9C'))), at(112, 762, brush(SUN), r=78), at(284, 792, brush(PINK), r=-104)))
def border(a, W, H, put, sun_at): # prints round the edge, middle left clean
    a.add(sheet(a, W, H), grass(a, W, H + 4, int(W / 6), 34)); r = a.rng
    for x, y, s, d, c, sx, k, st in put: a.add(at(x, H + 2, stem(H - y + 4, LEAF, 8 if sx > 0 else -8, st, max(.6, s))) if st else '', at(x, y, hand(a, c, k), s=s, r=d, sx=sx))
    a.add(at(*sun_at, fsun(a, 23)))
def cover(a):
    border(a, 400, 820, ((62, 742, .95, -8, CORAL, 1, 5, (.4,)), (338, 742, .95, 8, BLUE, -1, 8, (.4,)), (200, 776, .62, 0, SUN, 1, 11, (.3,)), (134, 794, .44, -5, PINK, 1, 3, (.2,)), (268, 794, .44, 5, '#8A4FD8', -1, 4, (.2,)), (30, 150, .72, 14, SUN, 1, 21, None), (118, 88, .5, 172, LEAF, 1, 22, None)), (352, 92))
    a.add(at(200, 44, bfly(a, BLUE)), at(376, 214, bfly(a, PINK, .8)), at(26, 560, bfly(a, '#8A4FD8', .8)), *(at(x, y, splat(c, q, k)) for x, y, c, q, k in ((262, 66, CORAL, 5, 1), (18, 214, CORAL, 4, 2), (384, 300, SUN, 5, 3), (382, 560, LEAF, 4.4, 5), (16, 420, LEAF, 4, 6))))
def wide(a):
    border(a, 1440, 900, ((150, 700, 2.0, -8, CORAL, 1, 5, (.35, .6)), (400, 740, 1.7, 5, BLUE, -1, 8, (.35, .6)), (285, 812, .95, 0, SUN, 1, 11, (.4,)), (1290, 700, 2.0, 8, BLUE, -1, 15, (.35, .6)), (1045, 740, 1.7, -5, PINK, 1, 16, (.35, .6)), (1165, 812, .95, 0, SUN, -1, 17, (.4,)), (530, 850, .6, -4, '#8A4FD8', 1, 18, (.3,)), (910, 850, .6, 4, '#8A4FD8', -1, 19, (.3,)), (110, 260, 1.25, 16, SUN, 1, 21, None), (330, 130, .9, 168, LEAF, 1, 22, None)), (1270, 170))
    a.add(at(420, 300, bfly(a, BLUE, 1.7)), at(1060, 210, bfly(a, PINK, 1.7)), at(1350, 420, bfly(a, '#8A4FD8', 1.4)), *(at(x, y, splat(c, q, k)) for x, y, c, q, k in ((230, 330, CORAL, 9, 1), (1130, 320, SUN, 9, 3), (60, 420, LEAF, 8, 5), (1180, 90, CORAL, 7, 6))))
for n, f, w, h in (('scene', scene, 400, 820), ('cover', cover, 400, 820), ('wide', wide, 1440, 900)): a = Art(w, h); f(a); a.save(OUT + n + '.svg')
for n in ('cover', 'wide'): p = OUT + n + '.svg'; t = open(p).read().replace('<svg ', '<svg preserveAspectRatio="none" ', 1); open(p, 'w').write(t)
a = Art(240, 40); a.add(*(at(x, 36, hand(a, c, k, False), s=s, sx=sx) for x, c, k, s, sx in ((52, CORAL, 1, .27, 1), (90, BLUE, 2, .27, -1), (120, SUN, 3, .18, 1), (150, PINK, 4, .27, 1), (188, LEAF, 5, .27, -1)))); a.save(OUT + 'divider.svg')
