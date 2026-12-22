"""Teddy bear party · "Bholu's Picnic": a big honey teddy with a zip in its tummy. Unzip it and the little teddies come out to wave."""
import os
from kit import *
D = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/teddy-bear-party-001/assets/')
HON = ('#FFCF7D', '#EBA03C', '#B9691C'); COC = ('#B47B55', '#8A5333', '#5E331C'); CRM = ('#FFF3DE', '#EBD3AE', '#BD9566'); ROS = ('#FFC3C0', '#EE8F92', '#B95560'); GRY = ('#CBD6EA', '#94A8CC', '#5D729C')
INK, BLU, BL2, IV, STR = '#4A2410', '#2F62B8', '#9CC0F2', '#FFF9EC', '#E8465A'
def fuzz(rx, ry, f, n=None, j=.035, **k):   # an oval with a soft plush edge
    n = n or int((rx + ry) * .62); return path('M' + 'L'.join('%.1f %.1f' % (rx * (1 + (j if i % 2 else -j * .3)) * math.cos(math.tau * i / (2 * n) + (.05 if i % 2 else 0)), ry * (1 + (j if i % 2 else -j * .3)) * math.sin(math.tau * i / (2 * n) + (.05 if i % 2 else 0))) for i in range(2 * n)) + 'Z', f, **k)
def ging(a, s=30, c=BLU, b=IV): return a.tile(s, s, rect(0, 0, s, s, b) + rect(0, 0, s / 2, s, c, o=.5) + rect(0, 0, s, s / 2, c, o=.5))
def stitch(d, c=INK, w=2, o=.6): return path(d, stroke=c, sw=w, dash='6 5', cap='round', so=o)
def button(r, c='#2F62B8', d='#1E4180'): return circ(0, r * .1, r, d) + circ(0, 0, r, c) + circ(0, 0, r * .74, 'none', stroke='#fff', sw=r * .08, so=.4) + ''.join(circ(x * r * .26, y * r * .26, r * .13, d) for x in (-1, 1) for y in (-1, 1)) + line(f'M{-r*.26} {-r*.26}L{r*.26} {r*.26}M{r*.26} {-r*.26}L{-r*.26} {r*.26}', IV, r * .1)
def bow(c=STR, d='#B82A42', s=1): return at(0, 0, ''.join(f'<g transform="scale({m} 1)">' + path('M4 0C20-26 50-26 50-6C50 16 22 22 4 4Z', c) + path('M6 0Q24-8 38-8Q24 4 6 3Z', d) + path('M2 6L26 40L14 40L6 34L-2 10Z', c) + '</g>' for m in (-1, 1)) + rect(-9, -9, 18, 19, d, 6) + rect(-7, -8, 12, 15, c, 5), s=s)
def head(a, c, eye='bead', patch=None):   # head centred on (0,0), about 150 wide
    f = a.rad(c[0], c[1], c[2], cx=.4, cy=.32, r=.78); o = ''
    for s in (-1, 1): o += at(s * 56, -50, fuzz(29, 28, f) + fuzz(17, 16, a.rad('#FFF3DE', c[0])) if not (patch and s > 0) else fuzz(29, 28, f) + circ(0, 0, 18, patch) + circ(0, 0, 18, 'none', stroke=INK, sw=2, dash='5 4', so=.6))
    o += fuzz(75, 66, f) + stitch('M0-66V-14', c[2], 2.2, .8)
    for s in (-1, 1): o += ell(s * 44, 18, 13, 9, '#FF8A7A', o=.45)
    o += fuzz(35, 27, a.rad('#FFFBF2', '#FFECCB', c[0]), t='translate(0 22)') + path('M-14 6Q0-2 14 6Q12 20 0 22Q-12 20-14 6Z', INK) + ell(-4, 8, 5, 2.4, '#fff', o=.5) + line('M0 22V32M0 32Q-10 42-19 34M0 32Q10 42 19 34', INK, 3)
    be = lambda x: circ(x, -8, 10, INK) + circ(x + 3, -12, 3.6, '#fff') + circ(x - 3, -4, 1.6, '#fff', o=.8)
    return o + be(-33) + (at(33, -8, button(13)) if eye == 'button' else be(33))
def limb(a, c, l, w): return fuzz(w, l, a.rad(c[0], c[1], c[2], cx=.4, cy=.3, r=.8))
def small(a, c, acc, m=1, cls='tdWave', eye='bead', patch=None, i=0):   # a sitting small bear on (0,0), about 190 high; m = the side that waves
    f = a.rad(c[0], c[1], c[2], cx=.4, cy=.3, r=.8)
    o = shadow(62, 9, .22, INK) + at(-m * 48, -62, limb(a, c, 30, 15), r=m * 28) + at(0, -46, fuzz(47, 50, f) + fuzz(28, 32, a.rad('#FFF6E4', c[0]), t='translate(0 6)') + stitch('M0-42V46', c[2], 2, .8))
    for s in (-1, 1): o += at(s * 40, -14, fuzz(24, 21, f) + circ(0, 0, 12, '#FFF0D6') + ''.join(circ(x, y, 3, c[2], o=.55) for x, y in ((-5, -5), (5, -5), (0, -8))) + ell(0, 3, 5.5, 4, c[2], o=.55))
    o += g(cls + f' v{i}', at(m * 48, -78, at(m * 16, -26, limb(a, c, 32, 14), r=m * 32)))
    return at(0, 0, o + at(0, -128, head(a, c, eye, patch), s=.8) + acc)
def zipteeth(d): return line(d, '#8A97AD', 9) + path(d, stroke='#E6ECF5', sw=9, dash='2.4 3')
def big(a, zipf=True):   # Bholu, sitting; (0,0) is the middle of the head
    c = HON; f = a.rad(c[0], c[1], c[2], cx=.4, cy=.3, r=.8)
    o = ell(0, 392, 178, 24, INK, o=.25) + at(-124, 176, limb(a, c, 74, 34), r=30) + at(124, 176, limb(a, c, 74, 34), r=-30) + at(0, 218, fuzz(126, 142, f)) + path('M-92 130Q-70 330 0 352Q70 330 92 130', 'none')
    for s in (-1, 1): o += at(s * 104, 332, fuzz(56, 52, f) + circ(0, 4, 32, ging(a, 18)) + circ(0, 4, 32, 'none', stroke=INK, sw=2.4, dash='6 5', so=.6))
    if zipf:
        w = 'M-60 0Q0-12 60 0Q50 120 0 224Q-50 120-60 0Z'
        o += at(0, 118, rect(-15, -10, 30, 244, a.lin('#C97F2B', '#E9A648', '#C97F2B', a=0), 12) + stitch('M-20-8V230M20-8V230', c[2], 2.4, .9) + zipteeth('M0-4V226') + g('tdOpen', path(w, a.lin('#7C1E3B', '#C23A56')) + path(w, stroke='#8A97AD', sw=8, join='round') + path(w, stroke='#E6ECF5', sw=8, dash='2.4 3')))
        kid = path('M-44-6Q-40 60 0 104Q40 60 44-6Z', ging(a, 14, STR)) + path('M-44-6Q-40 60 0 104Q40 60 44-6Z', stroke='#B82A42', sw=2) + at(-38, -4, limb(a, COC, 17, 11), r=20) + at(0, -46, head(a, COC), s=.68) + g('tdWave v9', at(44, -8, at(14, -22, limb(a, COC, 26, 11), r=30)))
        o += g('tdKid', at(0, 210, kid)) + g('tdZip', at(0, 112, rect(-11, -8, 22, 30, a.lin('#F7FAFF', '#A9B6CC'), 6) + rect(-11, -8, 22, 30, 'none', 6, stroke='#66748F', sw=1.6) + rect(-4, 14, 8, 14, '#66748F', 3) + at(0, 52, button(23, STR, '#A8243C')) + circ(0, 40, 44, '#fff', fo=0)))
    return o + at(0, 84, bow(BLU, '#1E4180', 1.15)) + at(0, 0, head(a, c, 'button', ging(a, 14, STR)), s=1.28)
def tre(x, y, s, c): return at(x, y, rect(-6, -40, 12, 44, '#8A5333', 3) + ''.join(circ(dx, dy, r, c[k]) for dx, dy, r, k in ((-26, -62, 30, 1), (26, -60, 30, 1), (0, -92, 36, 0), (-8, -58, 28, 0))), s=s)
def bunt(a, x1, y1, x2, y2, sag, n):
    q = lambda t: ((1-t)**2*x1 + 2*t*(1-t)*(x1+x2)/2 + t*t*x2, (1-t)**2*y1 + 2*t*(1-t)*((y1+y2)/2+sag*2) + t*t*y2); cs = [ging(a, 10), '#FFD25E', ging(a, 10, STR), IV]
    return line(f'M{x1} {y1}Q{(x1+x2)/2} {(y1+y2)/2+sag*2} {x2} {y2}', INK, 2) + ''.join(at(*q((i + .5) / n), path('M-12 0H12L0 24Z', cs[i % 4]) + stitch('M-9 3L0 20L9 3', INK, 1.1, .5)) for i in range(n))
def pot(a, s=1): return at(0, 0, shadow(34, 5, .25, INK) + path('M-26-46Q-40-20-24 0H24Q40-20 26-46Z', a.lin('#F2A93B', '#C9761E', a=0)) + path('M-28-50H28V-40Q22-34 16-38Q12-24 6-36Q-6-30-10-38Q-20-32-28-40Z', '#FFD25E') + rect(-31, -56, 62, 9, '#8A5333', 4) + ell(0, -20, 17, 10, IV) + path('M-6-24h12l3 4l-3 4h-12l-3-4Z', '#F2A93B') + line('M10-56L26-86', '#8A5333', 5) + circ(27, -88, 7, '#B98350'), s=s)
def cakeS(a, s=1): return at(0, 0, shadow(44, 6, .22, INK) + rect(-44, -8, 88, 8, IV, 4) + rect(-34, -42, 68, 34, '#F6D7A4', 5) + rect(-34, -28, 68, 7, STR) + path('M-36-44Q-36-54 0-54Q36-54 36-44V-36Q30-28 24-36Q18-26 10-36Q2-28-6-36Q-14-26-20-36Q-28-28-36-36Z', '#fff') + ''.join(at(x, -56, path('M0 9C-11 0-9-10 0-9C9-10 11 0 0 9Z', STR) + path('M-6-8L0-4L6-8L0-13Z', '#3E8E41')) for x in (-20, 0, 20)), s=s)
def sandwich(): return path('M-28 0L0-30L28 0Z', '#FFE7BE') + path('M-28 0L0-30L28 0', stroke='#C98A45', sw=5, join='round') + line('M-24 3H24', '#6FB04A', 5) + line('M-24 9H24', '#FFE7BE', 7)
if __name__ == '__main__':
    G1, G2 = ('#9CCB6A', '#7DB452'), ('#8CC4A2', '#6BAA8A')
    a = Art(); a.add(rect(0, 0, 400, 820, a.lin(('#BFE0FF', 0), ('#E9F5FF', .5), ('#E9F5FF', 1))), g('tdCl', at(70, 236, cloud(80, '#fff', 1)), at(346, 286, cloud(66, '#fff', 1))), path('M-10 470Q90 410 210 452T410 430V830H-10Z', '#B9DD8E'), *(tre(x, y, s, G2) for x, y, s in ((40, 470, .8), (92, 456, .6), (330, 462, .7), (376, 470, .9))), path('M-10 520Q120 478 230 508T410 494V830H-10Z', a.lin('#9CCB6A', '#6FA845')))
    a.add(bunt(a, -12, 236, 412, 224, 20, 13), path('M-60 830L34 640H366L460 830Z', ging(a, 44)), path('M34 640H366', stroke=IV, sw=6), *(at(x, y, path('M-2 0L-5-16M0 0V-20M2 0L6-15', stroke='#4F8A33', sw=2.4, cap='round')) for x, y in ((24, 600), (380, 610), (12, 660), (390, 680))))
    a.add(g('tdS q0', at(64, 512, small(a, CRM, at(0, -84, bow(STR, '#B82A42', .5)), -1, i=0), s=.8)), g('tdS q1', at(338, 508, small(a, GRY, at(26, -186, bow('#FFD25E', '#E09A22', .5), r=16), 1, i=1), s=.8)), at(200, 346, big(a), s=.98))
    a.add(g('tdS q2', at(66, 772, small(a, ROS, at(0, -84, bow(BLU, '#1E4180', .5)), -1, i=2), s=.82)), g('tdS q3', at(338, 776, small(a, COC, at(0, -82, path('M-34-6Q0 12 34-6V8Q0 26-34 8Z', ging(a, 10, STR)) + path('M14 8L30 44L16 46L6 12Z', ging(a, 10, STR))), 1, eye='button', i=3), s=.82)), g('tdS q4', at(200, 800, cakeS(a, .95))))
    a.save(D + 'scene.svg')
    # ── cover: the picnic itself, seen from the blanket
    a = Art(400, 480); a.add(rect(0, 0, 400, 480, a.lin('#BFE0FF', '#E9F5FF', '#E9F5FF')), at(330, 76, circ(0, 0, 34, '#FFD25E') + glow(a, 80, '#FFD25E', .6)), at(80, 70, cloud(90, '#fff', 1)), path('M-10 250Q90 200 210 236T410 214V490H-10Z', '#B9DD8E'), *(tre(x, y, s, G2) for x, y, s in ((26, 256, 1), (370, 250, 1.1), (320, 238, .7), (88, 240, .7))), path('M-10 286Q120 256 230 276T410 262V490H-10Z', a.lin('#9CCB6A', '#7DB452')), bunt(a, -12, 18, 412, 10, 16, 12))
    a.add(path('M-90 500L30 318H370L490 500Z', ging(a, 46)), path('M30 318H370', stroke=IV, sw=5), at(76, 352, small(a, CRM, at(0, -84, bow(STR, '#B82A42', .5)), -1, i=0), s=.94), at(326, 350, small(a, GRY, at(26, -186, bow('#FFD25E', '#E09A22', .5), r=16), 1, i=1), s=.94), at(200, 356, small(a, HON, at(0, -84, bow(BLU, '#1E4180', .6)), 1, eye='button', patch=ging(a, 12, STR), i=2), s=1.22))
    a.add(at(200, 424, cakeS(a, 1.2)), at(104, 416, pot(a, .95)), at(304, 408, sandwich()), at(340, 414, sandwich()), at(322, 426, ell(0, 0, 58, 9, IV)), *(at(x, 424, path('M-13-24H13L10 0H-10Z', BLU) + path('M13-20q12 0 10 10q-2 7-12 5', stroke=BLU, sw=4)) for x in (36,))); a.save(D + 'cover.svg')
    a = Art(240, 40); a.add(stitch('M6 20H92M148 20H234', INK, 3, .75), at(120, 21, button(15)), at(98, 20, button(7, STR, '#A8243C')), at(142, 20, button(7, STR, '#A8243C'))); a.save(D + 'divider.svg')
