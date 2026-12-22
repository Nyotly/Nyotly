"""Rooftop party · "Blue Hour": a Mumbai-style terrace at dusk. Five bulbs on a wire; every bulb wakes a block of the city."""
import os, random
from kit import *
D = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/rooftop-party-001/assets/'); os.makedirs(D, exist_ok=True)
AM, AM2, NAVY = '#FFC25C', '#FF8A3D', '#12143F'
def win(x, y, w, h, rr, p, gx=11, gy=14, ww=5, wh=7):   # lit windows of a block, as one path
    d = ''
    for j in range(int((h - 10) // gy)):
        for i in range(int((w - 8) // gx)):
            if rr.random() < p: d += f'M{x+6+i*gx:.0f} {y+9+j*gy:.0f}h{ww}v{wh}h-{ww}z'
    return d
def block(a, x, top, w, base, c, side, roof=0, seed=1):   # a building with dark windows; returns (body, lit windows)
    rr = random.Random(seed); h = base - top
    o = rect(x, top, w, h, c) + rect(x + w * .8, top, w * .2, h, side, o=.6) + path(win(x, top, w * .8, h, rr, 1), '#0B0D30', o=.3) + rect(x - 2, top - 3, w + 4, 4, side)
    if roof == 1: o += tank(a, x + w * .3, top - 3, .3)
    if roof == 2: o += line(f'M{x+w*.4} {top}v-34M{x+w*.4-9} {top-28}h18M{x+w*.4-6} {top-22}h12', side, 1.4)
    if roof == 3: o += rect(x + w * .2, top - 18, w * .42, 18, c) + rect(x + w * .17, top - 20, w * .48, 3, side)
    return o, path(win(x, top, w * .8, h, rr, .52), AM)
def tank(a, x, y, s=1):   # the black plastic water tank of every Indian terrace; stands on (x,y)
    m = a.lin('#171946', '#4A4C96', '#22245E', '#0E1036', a=0)
    o = path('M-44 0V-70Q-44-80-30-84L-16-90H16L30-84Q44-80 44-70V0Q0 9-44 0Z', m) + ell(0, -90, 16, 4.5, '#3A3C80') + rect(-9, -98, 18, 8, '#22245E', 3)
    o += ''.join(path(f'M-44 {y0}Q0 {y0+9} 44 {y0}', stroke='#0B0D30', sw=3, so=.6) + path(f'M-44 {y0+3}Q0 {y0+12} 44 {y0+3}', stroke='#6C6EBE', sw=1, so=.6) for y0 in (-16, -32, -48, -64))
    return at(x, y, o + line('M44-10h9V8', '#8587C9', 3), s=s)
def bulb(a, on=False, s=1):   # hangs from (0,0)
    off = path('M-9 17C-20 27-19 47 0 50C19 47 20 27 9 17Z', a.rad(('#A9ABEA', 0, .75), ('#5B5DB0', .8, .6), ('#8F91DA', 1, .8), cx=.35, cy=.35, r=.8)) + line('M-4 18L-6 33L-2 28L2 33L6 28L4 18', '#D9DAFF', 1.1)
    li = at(0, 34, glow(a, 74, AM, .8)) + path('M-9 17C-20 27-19 47 0 50C19 47 20 27 9 17Z', a.rad('#FFFBE6', '#FFE08A', AM, cy=.6, r=.6)) + line('M-4 18L-6 33L-2 28L2 33L6 28L4 18', AM2, 1.3)
    cap = rect(-8, 2, 16, 16, a.lin('#2B2D70', '#6163B4', '#1A1C50', a=0), 3) + line('M0-3V3', '#0B0D30', 3)
    return (li if on else off + g('rfOn', li[li.index('</g>') + 4:])) + cap + path('M-10 27Q-10 35-6 41', stroke='#fff', sw=2.2, so=.6, cap='round')
def pot(a, x, y, s=1, m=1):
    f = a.lin('#C96A4A', '#7A3350', a=20); rr = random.Random(3); o = ''
    for i in range(9): d = -64 + i * 16; o += at(0, -34, path(f'M0 0Q{4} {-34} 0 {-66-(i%3)*12}Q-9 -34 0 0Z', '#2C7A6B' if i % 2 else '#1B5560'), r=d)
    return at(x, y, shadow(24, 5, .45, '#07082A') + o + path('M-20-36H20L15 0H-15Z', f) + rect(-23, -40, 46, 8, '#E08259', 2), s=s, sx=m)
def glassN(a, c1, c2):   # tall glass, straw, slice
    return line('M3-10L10-46', '#fff', 2.2) + path('M-10-34H10L8 0H-8Z', a.lin(c1, c2)) + path('M-11-38H11L8 1H-8Z', '#fff', o=.22) + circ(-9, -36, 7, '#FFE08A') + circ(-9, -36, 4.8, '#FF9E3D') + line('M-7-28L-6-5', '#fff', 1.6, o=.6)
def charpai(a, lit=False):   # woven cot with a bolster, seen from the side front, 190 wide, stands on (0,0)
    w = '#7A3E66'; o = shadow(100, 9, .5, '#07082A')
    o += ''.join(rect(x - 5, -44, 10, 44, a.lin('#B0563C', '#6A2C50', a=0), 4) + circ(x, -46, 7, '#D9774E') for x in (-88, 88)) + ''.join(rect(x - 3, -34, 7, 26, '#4A2250', 3) for x in (-64, 64))
    o += path('M-92-40L-66-62H66L92-40Z', a.tile(12, 12, rect(0, 0, 12, 12, '#E9B27A') + path('M0 0h6v6h-6zM6 6h6v6h-6z', '#C97A4E'))) + rect(-92, -42, 184, 9, a.lin('#C96A44', '#7A3350'), 4)
    o += at(-44, -62, rect(-26, -20, 52, 25, a.lin('#FF9E3D', '#D9562E'), 11) + ''.join(rect(x, -20, 4, 25, '#FFE3A0', o=.85) for x in (-14, 0, 12)) + ell(-26, -7.500, 5, 12, '#B8431F'))
    o += at(28, -60, path('M-24 2Q-30-26-20-32Q2-38 22-32Q30-26 24 2Q0 8-24 2Z', a.lin('#5E62E6', '#2D2F9C')) + ''.join(circ(-12 + i * 12, -15 + (i % 2) * 5, 3.4, AM) for i in range(3)), r=-6)
    return o
def rug(a): # dhurrie in perspective
    s = ''; cs = ['#D9562E', '#F6B04A', '#2D2F9C', '#F3DDB8', '#9A3B6B', '#F6B04A', '#D9562E']; n = len(cs)
    for i, c in enumerate(cs): a0, a1 = i / n, (i + 1) / n; s += path(f'M{70+260*a0:.0f} 690L{70+260*a1:.0f} 690L{-20+440*a1:.0f} 830L{-20+440*a0:.0f} 830Z', c)
    return s + line('M66 704H334M54 722H346', '#12143F', 2.5, o=.45, dash='7 7') + line('M70 690H330', '#F3DDB8', 4)
def terrace(a, y=560, w=400):   # parapet with jaali blocks and the floor
    P = a.lin('#4A4B9A', '#2C2E74'); b = a.tile(44, 44, path('M22 5L37 21 22 37 7 21Z', '#1A1C56') + path('M22 13L30 21 22 29 14 21Z', '#4A4B9A'))
    return rect(0, y, w, 62, P) + f'<g transform="translate(0 {y+13})">' + rect(0, 0, w, 42, b) + '</g>' + rect(-4, y - 7, w + 8, 11, a.lin('#7D7FD0', '#4A4B9A'), 2) + rect(0, y + 60, w, 8, '#191B52') + rect(0, y + 66, w, 400, a.lin('#3A3C86', '#1C1E58')) + ''.join(line(f'M0 {y+66+k}H{w}', '#15174A', 1.4, o=.6) for k in (16, 40, 76, 128))
def city(a, base=566, w=400, low=9999):   # returns far + mid blocks and the five groups of lit windows
    far = ''; rr = random.Random(12); x = -6
    while x < w: ww = rr.randint(18, 36); hh = rr.randint(60, 165) * (.3 if x > low else 1); far += rect(x, base - hh, ww + 1, hh, '#6E5BB4'); x += ww
    body = ''; lit = ['' for _ in range(5)]; x = -14; k = 0; tops = [168, 118, 206, 140, 92, 178, 128, 224, 104, 154, 122, 190]
    while x < w:
        ww = [62, 48, 56, 44, 66, 50][k % 6]; b, l = block(a, x, base - tops[k % 12] * (.36 if x > low else 1), ww, base, ('#34358A', '#2A2B78', '#3E3A94')[k % 3], '#1C1D5C', k % 4, k + 4); body += b; lit[min(4, int(max(0, x) / w * 5))] += l; x += ww + 3; k += 1
    return far, body, lit
def strand(x1, y1, x2, y2, sag): return path(f'M{x1} {y1}Q{(x1+x2)/2} {(y1+y2)/2+sag*2} {x2} {y2}', stroke='#0B0D30', sw=2.6)
def onq(x1, y1, x2, y2, sag, t): mx, my = (x1 + x2) / 2, (y1 + y2) / 2 + sag * 2; return (1-t)**2*x1 + 2*t*(1-t)*mx + t*t*x2, (1-t)**2*y1 + 2*t*(1-t)*my + t*t*y2
def stair(a, lit):   # the stair-head room with the tank on it
    o = rect(-10, 452, 104, 176, a.lin('#5154A6', '#2F3180', a=0)) + rect(78, 452, 16, 176, '#1F2162', o=.7) + rect(-14, 444, 114, 11, '#7376C8', 2) + tank(a, 42, 446, .86)
    o += rect(16, 520, 46, 108, '#15174A') + g('rfDoor' if not lit else 'x', rect(16, 520, 46, 108, a.lin('#FFE9A8', AM2)) + path('M16 628L-10 700H110L62 628Z', a.lin((AM, 0, .6), (AM, 1, 0))) + path('M16 628V612H28V600H40V588H52V576H62V628Z', '#C9562E', o=.7)) + rect(12, 514, 54, 7, '#8D90DC', 2)
    return o + line('M104 628V462M118 628V462' + ''.join(f'M104 {y}H118' for y in range(476, 626, 17)), '#8D90DC', 2.4)
SKY = ('#161A5C', ('#2B2F8F', .3), ('#6A4FB8', .5), ('#E27A78', .64), ('#FFB45E', .72))
def sky(a, h=820, w=400): return rect(0, 0, w, h, a.lin(('#161A5C', 0), ('#2C318F', .28), ('#6A4FB8', .39), ('#D8718A', .5), ('#FFA85C', .6), ('#FFC878', .69)))
def birds(x, y): return line(f'M{x} {y}q5-6 9 0q4-6 9 0M{x+24} {y-12}q4-5 7 0q3-5 7 0', '#1C1D5C', 1.6)
# ── scene
a = Art(); f, b, L = city(a); a.add(sky(a), stars(a, 44, 400, 250, '#E9E6FF', 'rfStars'), birds(250, 396), f, b)
a.add(*(g(f'rfW w{i}', l) for i, l in enumerate(L)), terrace(a), g('rfWash', rect(0, 560, 400, 260, a.rad((AM, 0, .5), (AM2, .6, .2), (AM2, 1, 0), cy=.3, r=.7))), stair(a, 0))
a.add(rect(352, 262, 7, 372, a.lin('#8D90DC', '#2F3180', a=0), 2), circ(355.5, 260, 6, '#8D90DC'), pot(a, 366, 652, 1.15), rug(a), at(238, 700, charpai(a), s=.98))
a.add(at(96, 752, shadow(48, 7, .4, '#07082A') + rect(-38, -26, 76, 9, a.lin('#E9A06A', '#B0563C'), 4) + line('M-28-18L-34 0M28-18L34 0', '#7A3350', 5) + at(-18, -26, glassN(a, '#FFD36B', '#FF7A3D')) + at(8, -26, glassN(a, '#FF9FB0', '#D9436E')) + at(27, -26, path('M-10-8H10Q8 0 0 0Q-8 0-10-8Z', '#6C6EE0') + ''.join(circ(-6 + i * 4, -9 - (i % 2) * 2, 3, '#F6B04A') for i in range(4)))))
W1 = (-20, 268, 355, 262, 26); W2 = (355, 262, 46, 372, 20)
a.add(strand(*W2), *(at(*onq(*W2, t / 9), circ(0, 5, 4.4, '#8F91DA') + g('rfS', at(0, 5, glow(a, 22, AM, .8)), circ(0, 5, 4.8, '#FFE9A8'))) for t in range(1, 9)), strand(*W1))
for i, t in enumerate((.21, .365, .52, .675, .83)):
    a.add(g(f'rfB b{i}', at(*onq(*W1, t), circ(0, 28, 34, '#fff', fo=0) + bulb(a)), tap=True))
a.save(D + 'scene.svg')
# ── cover: full, later in the evening
def nsky(a, w, h): return rect(0, 0, w, h, a.lin(('#12143F', 0), ('#1B1E63', .55), ('#3A3192', .8), ('#8A4F9E', 1)))
def lights(a, W, ts, s): return strand(*W) + ''.join(at(*onq(*W, t), bulb(a, True), s=s) for t in ts)
a = Art(); f, b, L = city(a, 740); a.add(nsky(a, 400, 820), stars(a, 60, 400, 560, '#E9E6FF', 'x'), lights(a, (-20, 6, 420, 20, 24), [.08 + i * .12 for i in range(8)], .62))
a.add(at(0, 40, f, s=1), b, *L, terrace(a, 738), rect(0, 700, 400, 120, a.rad((AM, 0, .45), (AM2, 1, 0), cy=.7, r=.7)), pot(a, 372, 812, 1), tank(a, 46, 742, .8), at(210, 822, charpai(a), s=.72))
a.save(D + 'cover.svg')
a = Art(1440, 900); f, b, L = city(a, 720, 1440, 700); a.add(nsky(a, 1440, 900), stars(a, 150, 1440, 560, '#E9E6FF', 'x'), f, b, *L, terrace(a, 716, 1440), rect(0, 560, 1440, 340, a.rad((AM, 0, .45), (AM2, 1, 0), cx=.25, cy=.7, r=.5)))
a.add(at(70, 188, stair(a, 1), s=.92), at(400, 850, charpai(a), s=1.55), at(658, 872, shadow(58, 9, .5, '#07082A')), at(640, 868, glassN(a, '#FFD36B', '#FF7A3D'), s=1.5), at(676, 872, glassN(a, '#FF9FB0', '#D9436E'), s=1.5), pot(a, 1370, 850, 2), pot(a, 30, 880, 1.7))
a.add(lights(a, (-20, 90, 760, 10, 70), [.1 + i * .115 for i in range(8)], 1.05), lights(a, (740, 10, 1460, 40, 26), [.1 + i * .1 for i in range(9)], .6)); a.save(D + 'wide.svg')
a = Art(240, 40); a.add(path('M0 6Q120 26 240 6', stroke='#8587E0', sw=2), *(at(*onq(0, 6, 240, 6, 10, t), bulb(a, True), s=.42) for t in (.14, .32, .5, .68, .86))); a.save(D + 'divider.svg')
