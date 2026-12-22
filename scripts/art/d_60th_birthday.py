"""60th birthday (60th-birthday-001): an old banyan at dusk with sixty lanterns, one for each year, in twelve groups of five that light up while the guest holds; a swing for the grandchildren."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/60th-birthday-001/assets/'); os.makedirs(OUT, exist_ok=True)
G = ('#07281F', '#0E3D2C', '#17553A', '#277148', '#4B9355'); LC = (('#FFD35A', '#F39A1E'), ('#FF9A62', '#E2542B'), ('#FFF0B8', '#F6BE3C'), ('#FF8D8D', '#C93A4E'))
def canopy(a, blobs, leaves=190, tones=G):   # layered crown: blobs (x, y, r) from the back to the front, light from below and the middle
    r = a.rng; puff = lambda c, n: a.sym(ring(n, 6.6, circ(0, 0, 4.1, c)) + circ(0, 0, 7.4, c))
    o = ''.join(at(x, y + 10, puff(tones[0], 9), s=round(q / 10, 2), r=x % 40) for x, y, q in blobs) + ''.join(at(x, y, puff(tones[1], 9), s=round(q / 10, 2), r=y % 40) for x, y, q in blobs)
    o += ''.join(at(x + q * .1, y - q * .2, puff(tones[2], 8), s=round(q / 14, 2), r=x % 45) for x, y, q in blobs) + ''.join(at(x + dx * q, y + dy * q, puff(tones[3], 7), s=round(q * k / 10, 2), r=(x + dx * 90) % 50) for x, y, q in blobs for dx, dy, k in ((.26, -.42, .27), (-.3, -.3, .2), (.02, -.02, .16)))
    lf = [a.sym(leaf(13, 4.6, c, d)) for c, d in ((tones[3], tones[2]), (tones[2], tones[1]), (tones[4], tones[3]))]
    for i in range(leaves):
        x, y, q = blobs[i % len(blobs)]; an = r.uniform(0, 360); k = r.uniform(.2, 1.03); dx, dy = pt(q * k, an); o += at(x + dx, y + dy, lf[2 if dy < -q * .1 and r.random() > .45 else i % 2], r=r.randint(0, 359), s=round(r.uniform(.8, 1.25), 2))
    return o
def lantern(a, k, s=1):   # an unlit and a lit body; hangs from (0,0)
    c = LC[k % 4]; sh = 'M-7 6Q-11 15-7 24H7Q11 15 7 6Z'
    off = path(sh, '#5D6B4A') + rect(-5, 3, 10, 4, '#2A2A1C', 1) + rect(-5, 23, 10, 3, '#2A2A1C', 1)
    on = circ(0, 15, 30, a.rad((c[0], 0, .62), (c[1], .45, .2), (c[1], 1, 0))) + path(sh, a.lin(c[1], c[0], '#FFF7D6', c[0], c[1], a=0)) + rect(-5, 3, 10, 4, '#6B3A14', 1) + rect(-5, 23, 10, 3, '#6B3A14', 1)
    return a.sym(off), a.sym(on)
def lamps(a, pts):   # pts: (x, y where it hangs, string length, scale)
    off = ''; groups = [''] * 12; order = sorted(range(len(pts)), key=lambda i: abs(pts[i][0] - 200) * .9 + (i * 37 % 50))
    for n, i in enumerate(order):
        x, y, l, s = pts[i]; u, v = lantern(a, i); off += line(f'M{x} {R(float(y-l))}V{y+4}', '#C9B57A', .8, o=.6) + at(x, y, u, s=s); groups[n * 12 // len(pts)] += at(x, y, v, s=s)
    return off + ''.join(g(f'bylamp y{i}', m) for i, m in enumerate(groups))
def root(x1, y1, x2, y2, w, c, bend=8): return path(f'M{x1-w} {y1}Q{x1-w*.5+bend} {(y1+y2)/2} {x2-w*1.3} {y2}Q{x2} {y2-5} {x2+w*1.5} {y2}Q{x1+w*.5+bend} {(y1+y2)/2} {x1+w} {y1}Z', c)
def trunk(a, x, top, base):
    b = a.lin('#2B1A12', '#6E4A2E', '#8A6038', '#3C2618', a=0); o = ''
    for dx, bx, w, bd in ((-126, -132, 4, 6), (118, 128, 4.5, -6), (-92, -88, 5, -5), (88, 82, 5, 6), (150, 158, 3, 4)): o += root(x + dx, top - 8, x + bx, base - 4, w, '#3C2618', bd) + line(f'M{x+dx+1} {top}Q{x+dx+bd} {(top+base)/2} {x+bx+1} {base-6}', '#7A5535', 1.4, o=.7)
    o += path(f'M{x-120} {top-34}Q{x-54} {top+4} {x-42} {top+56}Q{x-34} {base-50} {x-84} {base+4}Q{x-48} {base-10} {x-36} {base+6}Q{x-16} {base-12} {x} {base+8}Q{x+20} {base-12} {x+40} {base+6}Q{x+52} {base-10} {x+90} {base+4}Q{x+34} {base-54} {x+42} {top+54}Q{x+56} {top+4} {x+126} {top-34}Z', b)
    return o + ''.join(line(f'M{x+d} {top+4+abs(d)*.3}Q{x+d*.55+e} {(top+base)/2} {x+d*1.25} {base-6}', c, w, o=.6) for d, e, c, w in ((-34, 4, '#241610', 3), (-20, -5, '#A87B4C', 2), (-7, 5, '#241610', 2.6), (8, -6, '#A87B4C', 2), (22, 5, '#241610', 3), (33, 0, '#8A6038', 2)))
def swing(a, l=200):   # hangs from (0,0): plank, cushion, ropes with marigolds
    m = marigold(a, 5.5); m2 = marigold(a, 5.5, ('#FFF1C4', '#FFD35A', '#D9962B'))
    return ''.join(line(f'M{x} 0V{l}', '#D9B77A', 2.6) + ''.join(at(x, 26 + i * 15, m if i % 2 else m2) for i in range(int((l - 40) / 15))) for x in (-32, 32)) + rect(-42, l, 84, 8, a.lin('#B9783E', '#7A4720'), 3) + rect(-30, l - 12, 60, 13, a.lin('#F06A4A', '#B5312F'), 6) + ''.join(circ(-20 + i * 10, l - 5.5, 1.8, '#FFD35A') for i in range(5))
def cot(a):   # a charpai with bolsters, standing on (0,0)
    o = ell(0, 2, 68, 8, '#041a12', o=.45) + ''.join(rect(x, -36, 7, 38, a.lin('#4A2A14', '#A56A38', '#4A2A14', a=0), 3) for x in (-60, 53)) + ''.join(rect(x, -44, 5, 38, '#3a2212', 2) for x in (-46, 42))
    o += path('M-60-32L-48-42H48L60-32V-26H-60Z', '#F2DFB4') + ''.join(line(f'M{-58+i*11} -32L{-48+i*9.6} -42', '#C98F46', 1.6) for i in range(11)) + rect(-60, -32, 120, 6, a.lin('#B9783E', '#7A4720'), 2)
    return o + at(-34, -44, rect(-16, -9, 32, 16, a.lin('#F6BE3C', '#D9861E'), 8) + circ(-15, -1, 7, '#FFE08A')) + at(30, -44, rect(-18, -9, 36, 16, a.lin('#2FA08A', '#1B6B5C'), 8) + circ(17, -1, 7, '#8FE0CC'))
def rug(a, w): return ell(0, 0, w, w * .15, '#A8322E') + ell(0, 0, w * .88, w * .125, '#F6BE3C') + ell(0, 0, w * .8, w * .11, '#C9462F') + ''.join(at(*(math.cos(math.radians(t)) * w * .66, math.sin(math.radians(t)) * w * .09), path('M-6 0L0-2.6L6 0L0 2.6Z', '#FFE7A8')) for t in range(0, 360, 24)) + ell(0, 0, w * .4, w * .055, '#17553A')
def tuft(a, c='#4B9355'): return a.sym(''.join(line(f'M0 0Q{x*.3} -7 {x} {-13+abs(x)*.5}', c, 1.8) for x in (-8, -4, 0, 4, 8)))
def cakebig(a):   # a round cake with six candles, one for each ten years
    return at(0, 0, cake(a, 66, ('#FFE9C4', '#E8663C', '#FFF6EC'), 1, '#F2DFB4')) + ''.join(at(-20 + i * 8, -27, rect(-1.4, -13, 2.8, 13, '#17553A' if i % 2 else '#C93A4E') + at(0, -13, flame(9))) for i in range(6))
def scene(a):
    a.add(rect(0, 0, 400, 820, a.lin('#07302F', ('#0F5148', .28), ('#5E8F4E', .52), ('#F2A93C', .72), ('#F2A93C', 1))), stars(a, 40, 400, 210, '#FFF3D0'), at(200, 560, glow(a, 230, '#FFE08A', .8)))
    a.add(hills(400, 590, 40, '#3E6E3D', 3, 60), hills(400, 604, 30, '#255236', 4, 60, 1), rect(0, 600, 400, 220, a.lin('#1D4A30', '#07281F')), ell(200, 652, 230, 40, '#3A6B3A', o=.55))
    a.add(trunk(a, 200, 420, 640))
    a.add(canopy(a, [(30, 380, 58), (372, 378, 58), (-6, 330, 60), (408, 326, 60), (110, 398, 50), (296, 398, 50), (60, 306, 66), (340, 304, 66), (200, 388, 52), (126, 274, 66), (274, 272, 66), (200, 262, 70), (90, 350, 48), (312, 352, 48), (200, 326, 60)], 230))
    a.add(g('bywarm', ell(200, 380, 210, 130, a.rad(('#FFC94A', 0, .42), ('#FFC94A', 1, 0)))))
    a.add(g('byswing', at(76, 424, swing(a, 206)), svg_origin=True))
    r = a.rng; pts = []
    for row, (y0, n) in enumerate(((258, 9), (300, 11), (342, 11), (388, 11), (436, 11), (492, 7))):
        for i in range(n):
            x = 200 + (i - (n - 1) / 2) * (342 / 10.4 if n > 7 else 46) + (row % 2) * 6 - 3 + r.uniform(-5, 5); yy = y0 + r.uniform(-9, 9) + (abs(x - 200) * .12 if row < 3 else 0)
            if row == 5: x = 142 + i * 32 + r.uniform(-4, 4); yy -= 34 if x > 245 else 0
            pts.append((round(x, 1), round(yy, 1), 10 + row * 4, (.72, .8, .86, .94, 1.06, 1.14)[row]))
    assert len(pts) == 60; a.add(lamps(a, pts))
    a.add(at(200, 680, rug(a, 128)), at(200, 674, cakebig(a), s=1.15), at(318, 662, cot(a), s=.98), *(at(x, y, tuft(a), s=s) for x, y, s in ((16, 640, 1), (128, 648, .8), (388, 700, 1.2), (40, 738, 1.3), (352, 746, 1.2), (110, 760, 1.4), (285, 770, 1.3), (12, 800, 1.5))))
def cover(a, W, H, light='#FFF1D0'):   # a frame of leaves and hanging roots
    big = W > 500; a.add(rect(0, 0, W, H, a.rad(('#FFF8E4', 0), (light, .7), ('#FBDD9C', 1), cy=.55, r=.75)))
    b = a.lin('#4A2F1C', '#94683E', '#4A2F1C', a=0); side = ((4, 12, 10), (20, 5, -16), (30, 3.4, 14), (41, 2, -7)) if not big else ((20, 36, 30), (84, 15, -46), (112, 9, 44), (150, 6, -30), (176, 3.5, 24))
    for x, w, bd in side:
        for s in (0, 1): X = W - x if s else x; o = root(X, 40, X, H - (24 if big else 34), w, b, -bd if s else bd); a.add(o, line(f'M{X} 60Q{X+(-bd if s else bd)} {H/2} {X} {H-50}', '#C09060', max(1, w * .12), o=.7))
    if not big: bl = [(-10, 120, 56), (410, 118, 56), (22, 158, 40), (380, 156, 40), (70, 100, 52), (330, 100, 52), (130, 72, 50), (270, 72, 50), (200, 54, 54), (30, 50, 60), (370, 50, 60), (110, 20, 56), (290, 20, 56), (200, 6, 60)]
    else: bl = [(-10, 190, 90), (1450, 190, 90), (70, 250, 62), (1370, 250, 62), (150, 160, 92), (1290, 160, 92), (290, 110, 86), (1150, 110, 86), (430, 76, 76), (1010, 76, 76), (570, 56, 70), (870, 56, 70), (720, 44, 72), (60, 60, 110), (1380, 60, 110), (240, 20, 90), (1200, 20, 90), (440, 0, 80), (1000, 0, 80), (640, -10, 70), (800, -10, 70)]
    a.add(canopy(a, bl, 150 if not big else 330))
    hang = [(66, 176, .9), (100, 148, 1.05), (140, 132, .8), (176, 118, 1.1), (222, 124, .85), (258, 130, 1.1), (300, 150, .9), (336, 178, 1), (30, 212, .9), (372, 214, .9)] if not big else [(120, 280, 2), (210, 262, 1.6), (300, 222, 2), (390, 184, 1.5), (480, 158, 1.9), (570, 134, 1.5), (660, 126, 1.8), (780, 126, 1.6), (870, 134, 1.8), (960, 160, 1.5), (1050, 184, 2), (1140, 222, 1.6), (1230, 262, 2), (1320, 284, 1.7)]
    for i, (x, y, s) in enumerate(hang): u, v = lantern(a, i); a.add(line(f'M{x} {y-40*s}V{y+4}', '#7A5535', 1.2), at(x, y, v, s=s))
    if not big: a.add(path('M0 770Q100 748 200 762T400 768V820H0Z', '#277148'), path('M0 788Q120 768 240 784T400 786V820H0Z', '#17553A'), at(96, 806, rug(a, 60)), at(96, 802, cakebig(a), s=.8), at(300, 806, cot(a), s=.72), *(at(x, y, tuft(a)) for x, y in ((18, 794), (180, 806), (222, 798), (380, 800))))
    else: a.add(path('M0 820Q360 780 720 806T1440 816V900H0Z', '#277148'), path('M0 850Q430 812 860 842T1440 846V900H0Z', '#17553A'), at(300, 870, rug(a, 130)), at(300, 862, cakebig(a), s=1.7), at(1130, 872, cot(a), s=1.6), *(at(x, y, tuft(a), s=1.8) for x, y in ((60, 860), (480, 868), (700, 858), (930, 870), (1330, 862))))
    if big: a.add(at(232, 250, swing(a, 420), s=1.06))
a = Art(); scene(a); a.save(OUT + 'scene.svg')
for n, W, H in (('cover', 400, 820), ('wide', 1440, 900)):
    a = Art(W, H); cover(a, W, H); a.svg = (lambda s: lambda: s.replace('<svg ', '<svg preserveAspectRatio="none" ', 1))(Art.svg(a)); a.save(OUT + n + '.svg')
a = Art(240, 44); m = lantern(a, 0)[1]; a.add(line('M14 8Q120 26 226 8', '#7A5535', 1.4), *(at(x, y, lantern(a, i)[1], s=.8) for i, (x, y) in enumerate(((60, 12), (120, 15), (180, 12))))); a.save(OUT + 'divider.svg')
