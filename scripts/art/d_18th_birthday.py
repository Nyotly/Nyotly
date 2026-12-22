"""18th birthday (18th-birthday-001): a rooftop neon sign at midnight; the guest switches on the 1, the two rings of the 8 and the key."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/18th-birthday-001/assets/')
HOT, CY, YEL, ORG, MID = '#FF2E88', '#22E3FF', '#FFE14A', '#FF7A3C', '#0B0A26'
def glass(d, w=6.5): return path(d, stroke='#07061A', sw=w, cap='round', join='round', o=.6, t='translate(3 5)') + path(d, stroke='#5C5880', sw=w, cap='round', join='round') + path(d, stroke='#A7A3C9', sw=w*.28, cap='round', join='round', o=.8, t='translate(-1 -1)')
def lit(d, c, w=6.5, pale='#fff'): return ''.join(path(d, stroke=k, sw=s, cap='round', join='round', o=o) for k, s, o in ((c, w*6.4, .07), (c, w*4.2, .12), (c, w*2.6, .22), (c, w*1.55, .75), (pale, w*.62, .95)))
ring_ = lambda x, y, r: f'M{x-r} {y}A{r} {r} 0 1 1 {x+r} {y}A{r} {r} 0 1 1 {x-r} {y}Z'
KEY = ring_(318, 300, 25) + 'M318 325V492M318 492H343M318 466H337M318 440H331'
TUBES = [   # (outer, colour, inner, colour, touch box)
    ('M74 318L122 268V500', HOT, 'M90 332L105 316V500', ORG, (58, 252, 82, 262)),
    (ring_(215, 322, 54), CY, ring_(215, 322, 38), HOT, (152, 256, 122, 120)),
    (ring_(215, 440, 62), CY, ring_(215, 440, 46), HOT, (146, 378, 136, 130)),
    (KEY, YEL, ring_(318, 300, 11), ORG, (286, 262, 68, 246))]
def clips(): return ''.join(rect(x-5, y-3.4, 10, 6.8, '#1C1940', 2, stroke='#77739C', sw=.9) for x, y in ((122, 300), (122, 400), (122, 494), (105, 360), (105, 450), (215, 268), (161, 322), (269, 322), (153, 440), (277, 440), (215, 502), (318, 360), (318, 420), (318, 275)))
def bulbs_(cls):   # chasing lamps round the sign
    p = [(30 + i*17, 238) for i in range(21)] + [(370, 255 + i*17) for i in range(16)] + [(370 - i*17, 527) for i in range(21)] + [(30, 510 - i*17) for i in range(16)]
    return p
def sign(a, on=False, live=True):
    s = a.lin('#2B2752', '#171436'); o = ''
    for x in (84, 200, 316): o += rect(x-4, 520, 8, 130, '#3A3566')
    o += line('M84 540L200 640M200 540L84 640M200 540L316 640M316 540L200 640M84 590H316', '#3A3566', 3)
    o += rect(18, 226, 364, 313, '#07061A', 14) + rect(20, 228, 360, 309, s, 12, stroke='#6A6596', sw=2.4) + rect(41, 249, 318, 267, '#0F0D2B', 6, stroke='#3A3566', sw=1.4)
    o += ''.join(line(f'M42 {y}H358', '#1B183F', 1.2) for y in range(262, 516, 13)) + line('M122 500q0 22 40 14M215 502v14M318 492q6 26 -40 22', '#07061A', 2.4) + rect(150, 510, 130, 12, '#1C1940', 3)
    P = bulbs_(0); off = a.sym(circ(0, 0, 3.6, '#4A4576')); o += ''.join(at(x, y, off) for x, y in P)
    for k in (0, 1):
        b = a.sym(circ(0, 0, 9, a.rad((ORG, 0, .7), (ORG, 1, 0))) + circ(0, 0, 3.6, '#FFF0C0')); o += g(f'nk-ch nk-ch{k}', *(at(x, y, b) for x, y in P[k::2])) if live or on else ''
    o += ''.join(glass(t[0]) + glass(t[2], 4.4) for t in TUBES)
    for i, t in enumerate(TUBES):
        L = lit(t[0], t[1]) + lit(t[2], t[3], 4.4)
        o += (g(f'nk-t nk-t{i}', rect(*t[4], '#fff', fo=0), g('nk-l', L), tap=True) if live else L)
    return o + clips()
def city(a, w, y, hs, seed, c, win, n, lo, hi):   # one row of towers with windows
    r = random.Random(seed); x = -10; o = ''
    W = [a.sym(rect(0, 0, 3, 4.4, k)) for k in win]
    while x < w:
        bw, bh = r.uniform(*n), r.uniform(lo, hi) * (.34 if x > 690 else 1); o += rect(x, y-bh, bw, bh, c); t = r.random()
        o += line(f'M{x+bw/2} {y-bh}v-{r.randint(8, 24)}', c, 1.6) if t < .4 else rect(x+bw*.2, y-bh-7, bw*.35, 7, c, 1.5) if t < .7 else ''
        for j in range(int((bh-8)/11)):
            for i in range(int((bw-6)/8)):
                if r.random() < hs: o += at(round(x+5+i*8), round(y-bh+7+j*11), W[r.randrange(len(W))])
        x += bw + r.uniform(0, 3)
    return o
def sky(a, w, h, y): return rect(0, 0, w, h, a.lin(('#080720', 0), ('#15103F', .4), ('#3A1A66', .66), ('#7A2478', .8), ('#7A2478', 1))) + stars(a, 70 if w < 500 else 160, w, y*.62, '#E8E4FF')
def tank(s=1): return at(0, 0, line('M-20 0V-22M20 0V-22M0 0V-22', '#1C1940', 3.4) + rect(-25, -25, 50, 4, '#1C1940') + path('M-22 -25V-60Q-22 -70 -8 -71V-76H8V-71Q22 -70 22 -60V-25Z', '#141131') + ''.join(line(f'M-22 {y}H22', '#2B2752', 1.6) for y in (-34, -43, -52, -61)), s=s)
def speaker(a): return ell(0, 1, 28, 5, '#050417', o=.6) + rect(-23, -84, 46, 84, a.lin('#2B2752', '#15122F'), 5, stroke='#4A4576', sw=1.2) + ''.join(circ(0, y, r, '#07061A', stroke='#6A6596', sw=2) + circ(0, y, r*.5, '#231F47') + circ(0, y, r*.2, '#6A6596') for y, r in ((-28, 18), (-64, 11)))
def potplant(a, s=1): return at(0, 0, ell(0, 1, 18, 3.6, '#050417', o=.6) + path('M-14 -24H14L10 0H-10Z', '#3A1A66') + ''.join(at(0, -22, path(f'M0 0Q{l*.18} {-l*.6} 0 {-l}Q{-l*.18} {-l*.6} 0 0Z', c), r=d) for d, l, c in ((-62, 38, '#134A5C'), (62, 38, '#0F3B4D'), (-34, 50, '#1A6172'), (34, 50, '#134A5C'), (-10, 58, '#23788A'), (14, 56, '#1A6172'))), s=s)
def roof(a, w, y, h):
    return rect(0, y, w, h, a.lin('#241F4D', '#0E0C2A')) + ''.join(line(f'M0 {R(y+d)}H{w}', '#34306A', 1.2, o=.7) for d in (22, 50, 88, 138)) + ''.join(line(f'M{R(w/2+x*w*.09)} {y}L{R(w/2+x*w*.2)} {y+h}', '#34306A', 1.2, o=.7) for x in range(-6, 7))
def fairy(a, x1, y1, x2, y2, sag, n, cs): return line(f'M{x1} {y1}Q{(x1+x2)/2} {(y1+y2)/2+sag*2} {x2} {y2}', '#07061A', 1.4) + garland(a, x1, y1, x2, y2, sag, n, lambda i: a.sym(circ(0, 5, 11, a.rad((cs[i % len(cs)], 0, .6), (cs[i % len(cs)], 1, 0))) + circ(0, 5, 3.2, '#FFF6E0')))
def reflect(a, cx, y, s=1): return ''.join(ell(cx+x*s, y+dy*s, rx*s, ry*s, a.rad((c, 0, .55), (c, 1, 0))) for x, dy, rx, ry, c in ((-90, 14, 90, 26, HOT), (15, 20, 110, 32, CY), (110, 12, 70, 22, YEL), (10, 60, 190, 34, HOT)))
WIN, DIM = ('#FFD98A', '#FF9AC4', '#9BEBFF'), ('#4A3A78', '#3B3570')
def scene():
    a = Art(400, 820)
    a.add(sky(a, 400, 820, 640), city(a, 400, 642, .5, 4, '#2A1C5E', DIM, (26, 44), 110, 260), g('nk-win', city(a, 400, 642, .4, 9, '#1A1445', WIN, (30, 52), 50, 150)))
    a.add(at(40, 642, tank(.9)), at(366, 642, tank(.75)), g('nk-beam', at(200, 640, *((''.join(at(0, 0, path('M-4 0L-46 -620H46L4 0Z', a.lin((c, 0, 0), (c, 1, .34))), r=d) for d, c in ((-34, HOT), (34, CY), (-14, '#8A5BFF'), (14, '#8A5BFF'))),)))))
    a.add(rect(0, 640, 400, 14, '#3A3566'), rect(0, 640, 400, 3, '#6A6596'), roof(a, 400, 654, 166), g('nk-ref', reflect(a, 200, 672)))
    a.add(at(0, 12, g('nk-sign', sign(a))))
    a.add(at(50, 700, speaker(a)), at(352, 700, speaker(a)), at(94, 704, potplant(a, .8)), at(306, 704, potplant(a, .8)))
    a.save(OUT + 'scene.svg')
def cover():
    a = Art(400, 820)
    a.add(rect(0, 0, 400, 820, a.lin(('#0D0B2B', 0), ('#120E38', .45), ('#3A1A66', .72), ('#7A2478', .84), ('#7A2478', 1))), stars(a, 60, 400, 480, '#E8E4FF'))
    a.add(city(a, 400, 752, .5, 4, '#2A1C5E', DIM, (26, 44), 90, 215), city(a, 400, 752, .45, 9, '#1A1445', WIN, (30, 52), 30, 105), rect(0, 750, 400, 70, a.lin('#241F4D', '#0D0B2B')), rect(0, 748, 400, 4, '#6A6596'), reflect(a, 200, 768, .62))
    a.add(at(200-200*.56, 754-640*.56, sign(a, True, False), s=.56).replace('scale(0.6)', 'scale(.56)'), at(46, 792, speaker(a), s=.8), at(356, 792, speaker(a), s=.8), at(84, 794, potplant(a, .7)), at(318, 794, potplant(a, .7)))
    a.save(OUT + 'cover.svg')
def wide():
    a = Art(1440, 900)
    a.add(sky(a, 1440, 900, 700), city(a, 1440, 742, .5, 4, '#2A1C5E', DIM, (40, 70), 120, 330), city(a, 1440, 742, .45, 9, '#1A1445', WIN, (46, 80), 40, 170))
    a.add(rect(0, 740, 1440, 160, a.lin('#241F4D', '#0D0B2B')), rect(0, 738, 1440, 5, '#6A6596'), reflect(a, 360, 768, 1.3), at(1372, 740, tank(1.5)))
    a.add(at(120, 740-640*1.2, sign(a, True, False), s=1.2), at(70, 830, speaker(a), s=1.5), at(650, 830, speaker(a), s=1.5), at(150, 838, potplant(a, 1.4)), at(570, 838, potplant(a, 1.4)))
    a.save(OUT + 'wide.svg')
scene(); cover(); wide()
a = Art(200, 50); k = 'M58 25A14 14 0 1 1 86 25A14 14 0 1 1 58 25ZM86 25H146M146 25V38M132 25V36M118 25V33'; a.add(lit(k, YEL, 3.4)); a.save(OUT + 'divider.svg')
