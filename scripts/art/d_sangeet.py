"""Sangeet (sangeet-001): a dholak on a round stage before a great peacock fan; every beat lights one row of feathers and bulbs, then a bandhani dupatta swirls in."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/sangeet-001/assets/')
GOLD = ('#8A5A12', '#FBDD8A', '#C08A2A')

def plume(a, h, lit):   # one peacock feather, root at (0,0), eye at the top
    if lit: barb, mid, br, tq, nv, st = '#1FA08A', '#7CCB6B', '#E9A63A', '#19C3C9', '#1B2A86', '#BFE07A'
    else: barb, mid, br, tq, nv, st = '#0B4C52', '#12615D', '#7A5A34', '#136F78', '#0B1A48', '#2C6E62'
    w = h * .2; o = path(f'M0 0C{-w*.5} {-h*.3} {-w*1.5} {-h*.62} {-w*1.12} {-h*.84}Q{-w*.7} {-h*1.02} 0 {-h*1.04}Q{w*.7} {-h*1.02} {w*1.12} {-h*.84}C{w*1.5} {-h*.62} {w*.5} {-h*.3} 0 0Z', barb)
    o += line(''.join(f'M0 {-h*(.2+.085*i)}q{s*w*(.4+.07*i):.1f} {-h*.05:.1f} {s*w*(.62+.075*i):.1f} {-h*.15:.1f}' for i in range(8) for s in (-1, 1)), mid, .8, o=.75) + line(f'M0 0V{-h*.7}', st, 1)
    o += at(0, -h * .8, ell(0, 0, w * .78, w * .9, mid) + ell(0, w * .04, w * .62, w * .74, br) + ell(0, w * .12, w * .45, w * .52, tq) + path(f'M0 {-w*.16}C{-w*.1} {-w*.36} {-w*.36} {-w*.2} {-w*.3} {w*.12}C{-w*.24} {w*.42} {w*.24} {w*.42} {w*.3} {w*.12}C{w*.36} {-w*.2} {w*.1} {-w*.36} 0 {-w*.16}Z', nv))
    return a.sym(o)
def bulb(a, lit, r=3.6): return a.sym((glow(a, r * 4, '#FFD27A', .75) if lit else '') + circ(0, 0, r, a.rad('#FFFDF0', '#FFD978') if lit else '#7C5A3E') + circ(-r * .3, -r * .3, r * .3, '#fff', o=.9 if lit else .3))
ROWS = ((156, 11, 116, 0), (238, 15, 122, 6), (322, 19, 128, 0))
def fan(a, i, lit):
    r, n, h, off = ROWS[i]; root = r - h - 6; o = ''
    for k in range(n):
        d = -186 + (192 / (n - 1)) * k; x, y = pt(root, d); X, Y = pt(r, d)
        if abs(X) < 262 and Y < 45: o += at(x, y, plume(a, h, lit), r=d + 90)
    m = int(math.pi * r / 17)
    for k in range(m + 1):
        x, y = pt(r + 6, -180 + 180 * k / m)
        if abs(x) < 210: o += at(x, y, bulb(a, lit))
    return o
def dholak(a, W=190):   # lying on its side, bass head turned a little to us; centre (0,0)
    L, rl, rr, rm = W / 2, W * .235, W * .19, W * .29; g_ = a.lin(*GOLD, GOLD[0]); wood = a.lin('#5C0A34', '#D81E72', '#A3124F', '#430625')
    o = path(f'M{-L} {-rl}Q{-L*.1} {-rm*1.16} {L} {-rr}V{rr}Q{-L*.1} {rm*1.16} {-L} {rl}Z', wood)
    up = lambda x: -(rl + (rr - rl) * (x + L) / (2 * L)) - (rm - rl) * .95 * (1 - ((x) / L) ** 2)
    for x in (-.86, .86): o += path(f'M{x*L-5} {up(x*L-5)}Q{x*L} {up(x*L)} {x*L+5} {up(x*L+5)}V{-up(x*L+5)}Q{x*L} {-up(x*L)} {x*L-5} {-up(x*L-5)}Z', g_)
    xs = [-L * .8 + i * L * 1.6 / 7 for i in range(8)]
    for f in (-.86, -.36, .2, .7):   # rope lacing with sliding brass rings
        z = ''.join(('M' if i == 0 else 'L') + f'{x:.1f} {-up(x)*(f + (.22 if i % 2 else 0)):.1f}' for i, x in enumerate(xs)); o += line(z, '#2E0418', 3.2, o=.45) + line(z, '#FFEFD0', 1.7)
        o += ''.join(rect(x - 2, -up(x) * (f + .1) - 3.4, 4, 6.8, g_, 1.6) for x in xs[1:-1:2])
    o += ''.join(at(x * L, up(x * L) * .5, ring(8, 0, petal(8, 2.6, '#FFD978')) + circ(0, 0, 2.4, '#0E7C82')) for x in (-.33, .33)) + at(0, up(0) * .38, ring(12, 0, petal(14, 3.6, '#FFD978')) + ring(8, 0, petal(8, 2.8, '#17A3A6'), 12) + circ(0, 0, 3, '#fff'))
    o += path(f'M{-L*.94} {-rl*1.03}Q0 {-rm*1.13} {L*.94} {-rr*1.03}Q0 {-rm*.86} {-L*.94} {-rl*.74}Z', '#fff', o=.16)
    head = lambda x, r, k: ell(x, 0, r * k, r, g_) + ell(x, 0, r * k * .86, r * .9, a.rad('#FFF8E6', '#EBCF9E', cx=.42, cy=.35, r=.8)) + ell(x + r * k * .06, r * .06, r * k * .42, r * .44, a.rad('#5A3A2A', '#1E0E0A', cx=.4, cy=.35))
    o += head(-L, rl * 1.06, .42) + ell(L, 0, rr * .3, rr * 1.06, g_)
    for x, y, c in ((L * .62, rr * 1.5, '#17A3A6'), (L * .7, rr * 1.75, '#FFC145')): o += line(f'M{L*.8} {-rr*.7}Q{x+14} {y*.3} {x} {y}', '#FFEFD0', 1.6) + at(x, y, ring(14, 0, petal(8, 2, c)) + circ(0, 0, 4, c)) + line(f'M{x-3} {y+6}v15M{x} {y+6}v18M{x+3} {y+6}v15', c, 1.8)
    return o
def ghungroo(a, w=120, rows=3, n=11):   # an anklet of bells on a velvet band, open in front of the stage; centre (0,0)
    b = a.sym(circ(0, 0, 5.6, a.rad('#FFF3C0', '#D99C34', '#7A4C0E', cx=.36, cy=.3, r=.8)) + line('M-3.4 2.2Q0 4 3.4 2.2', '#4A2A06', 1.1) + circ(-3.4, 2.1, .9, '#4A2A06') + circ(3.4, 2.1, .9, '#4A2A06'))
    o = path(f'M{-w/2-6} -16Q0 12 {w/2+6} -16L{w/2+2} 10Q0 40 {-w/2-2} 10Z', a.lin('#17A3A6', '#0A5A62')) + line(f'M{-w/2-6} -16Q0 12 {w/2+6} -16', '#FBDD8A', 2)
    for s in (-1, 1): o += line(f'M{s*(w/2+5)} -10q{s*14} -8 {s*22} 4M{s*(w/2+4)} 4q{s*12} 2 {s*20} 14', '#FFEFD0', 2.2) + at(s * (w / 2 + 27), -4, circ(0, 0, 3.6, '#D81E72')) + at(s * (w / 2 + 24), 20, circ(0, 0, 3.6, '#D81E72'))
    for r in range(rows):
        for i in range(n + r % 2): x = -w / 2 + 5 + i * (w - 10) / (n - 1) - (5 if r % 2 else 0); o += at(x, -9 + r * 10.5 + 12 * (1 - (x / (w / 2)) ** 2), b)
    return o
def bez(segs, n=16):   # points along joined cubic curves
    out = []
    for p0, p1, p2, p3 in segs:
        for k in range(n): t = k / n; u = 1 - t; out.append(tuple(u**3 * a_ + 3*u*u*t * b_ + 3*u*t*t * c_ + t**3 * d_ for a_, b_, c_, d_ in zip(p0, p1, p2, p3)))
    return out + [segs[-1][3]]
def dupatta(a):   # a long bandhani dupatta caught in mid twirl: one free end at the left, narrow under the drum, wide where it flies up at the right
    T = bez([((26, 418), (74, 452), (44, 566), (116, 616)), ((116, 616), (176, 652), (248, 652), (300, 606)), ((300, 606), (362, 548), (318, 420), (432, 318))])
    B = bez([((-22, 520), (34, 524), (24, 622), (96, 652)), ((96, 652), (164, 692), (264, 690), (322, 652)), ((322, 652), (398, 602), (392, 520), (452, 500))])
    mix = lambda t: [(x1 + (x2 - x1) * t, y1 + (y2 - y1) * t) for (x1, y1), (x2, y2) in zip(T, B)]
    d = lambda P: 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in P)
    band = lambda t1, t2, f, **k: path(d(mix(t1) + mix(t2)[::-1]) + 'Z', f, **k)
    o = band(0, 1, a.lin('#FFB52E', '#FF5E3A', '#E0197A', '#FF4F63', '#FFB52E', a=0)) + band(.2, .36, '#FFD98A', o=.22) + band(.52, .7, '#7A0B46', o=.28) + band(.8, .97, '#7A0B46', o=.22)
    o += line(d(mix(.06)), '#FFE08A', 5) + line(d(mix(.06)), '#B3541A', 1.6, dash='1 6') + line(d(mix(.94)), '#FFE08A', 7) + line(d(mix(.94)), '#B3541A', 2, dash='1 7') + line(d(mix(.14)), '#FFF1C4', 3, dash='.1 8') + ''.join(line(d(mix(t)), '#FFE3A0', .8, o=.6) for t in (.36, .7))
    dots = a.sym(''.join(circ(*pt(5, i * 60), 1.1, '#FFF6D8') for i in range(6)) + circ(0, 0, 1.2, '#FFF6D8')); M, N = mix(.27), mix(.6)
    o += ''.join(at(*M[k], dots) for k in range(3, 49, 5)) + ''.join(at(*N[k], dots) for k in range(1, 49, 5))
    for k in range(9): t = k / 8; x, y = 26 - 48 * t, 418 + 102 * t; o += line(f'M{x:.1f} {y:.1f}q-10 2 -13 12', '#FFE08A', 1.8) + circ(x - 13, y + 14, 2.6, '#D81E72')   # tassels on the free end
    return o
def drape(a, H=470):   # left curtain, tied back
    f = a.lin('#5C0838', '#C71568', '#7A0B46', '#D92A7C', '#5C0838', a=0)
    o = path(f'M-20 0H96C92 150 74 290 14 {H-90}C30 {H-50} 36 {H+60} 30 {H+230}H-20Z', f) + ''.join(line(f'M{x} 0C{x-4} 150 {x*.62} 290 {4+x*.1} {H-94}', '#3E0526', 1.4, o=.5) for x in (22, 44, 66, 84)) + ''.join(line(f'M{x*.4} {H-84}Q{x} {H} {x*.8} {H+226}', '#3E0526', 1.4, o=.45) for x in (12, 24, 34))
    return o + line(f'M96 0C92 150 74 290 14 {H-90}', '#FBDD8A', 3) + line(f'M-10 {H-96}Q10 {H-78} 24 {H-94}', '#FBDD8A', 7) + at(16, H - 84, line('M0 0V12', '#FBDD8A', 3) + path('M-6 12H6L9 44H-9Z', a.lin('#FBDD8A', '#C08A2A')) + circ(0, 12, 6, '#FFC145'))
def stage(a, y, cover=False):
    o = ell(200, y + 36, 236, 48, '#1D0316', o=.55) + path(f'M-40 {y}V{y+30}A240 46 0 0 0 440 {y+30}V{y}Z', a.lin('#0A5A62', '#063B44')) + ell(200, y, 240, 44, a.lin('#0F7F84', '#0A5A62')) + ell(200, y, 222, 38, 'none', stroke='#FBDD8A', sw=1.2, o=.7)
    for i in range(31):
        t = math.pi * (i + .5) / 31; x, yy = 200 + 240 * math.cos(t), y + 15 + 45 * math.sin(t)
        if 0 < x < 400: o += at(x, yy, path('M-9 -8Q0 14 9 -8Z', '#D81E72') + circ(0, -5, 1.8, '#FBDD8A'))
    return o
def gaddi(a, w=176): return path(f'M{-w/2} -14Q{-w/2-14} 4 {-w/2} 20Q0 34 {w/2} 20Q{w/2+14} 4 {w/2} -14Q0 -2 {-w/2} -14Z', a.lin('#FFC145', '#D8781A')) + line(f'M{-w/2+4} 13Q0 26 {w/2-4} 13', '#8E0D4E', 5) + line(f'M{-w/2+4} 13Q0 26 {w/2-4} 13', '#FFE9B0', 1.2, dash='1 5') + ''.join(at(s * (w / 2 + 6), 4, circ(0, 0, 6, '#D81E72') + line('M0 5v14M-3 5v11M3 5v11', '#D81E72', 1.6)) for s in (-1, 1))
def back(a, H): return rect(0, 0, 400, H, a.lin(('#3B0A2E', 0), ('#6A0F4B', .34), ('#8B1660', .62), ('#4B0B3A', 1))) + rect(0, 0, 400, H, a.tile(44, 44, at(22, 22, ring(6, 3, petal(6, 1.8, '#F5A3CB', o=.13))) + circ(0, 0, 1, '#F5A3CB', o=.3) + circ(44, 44, 1, '#F5A3CB', o=.3)))

# the opening
a = Art(400, 820); cx, cy = 200, 566
a.add(back(a, 820), at(cx, cy, circ(0, 0, 332, '#052F38') + circ(0, 0, 332, 'none', stroke='#C08A2A', sw=2)))
for i in (2, 1, 0):
    r = ROWS[i][0]; a.add(at(cx, cy, circ(0, 0, r + 8, ('#0A545A', '#084750', '#063B44')[i]) + fan(a, i, 0)), g(f'row w{i}', at(cx, cy, fan(a, i, 1))))
a.add(g('halo', at(cx, cy - 60, glow(a, 210, '#FFE3A0', .55))), drape(a), at(400, 0, drape(a), sx=-1), rect(0, 586, 400, 240, a.lin('#4B0B3A', '#26041C')), stage(a, 612))
a.add(g('dup', dupatta(a)))
a.add(at(200, 614, gaddi(a)), at(200, 556, dholak(a)))
a.add(g('beat b0', circ(112, 556, 30, 'none', stroke='#FFE9A8', sw=3)), g('beat b1', circ(294, 556, 26, 'none', stroke='#FFE9A8', sw=3)))
a.add(g('hit h0', rect(96, 498, 100, 100, '#fff', fo=0), tap=True), g('hit h1', rect(200, 498, 112, 100, '#fff', fo=0), tap=True))
a.add(g('hit h2', circ(200, 672, 46, '#fff', fo=0) + g('bells', at(200, 672, ell(0, 28, 74, 7, '#100110', o=.5) + ghungroo(a))), tap=True)); a.save(OUT + 'scene.svg')

# the page's first picture: after the last beat, the fan lit from edge to edge
a = Art(400, 480); cx, cy = 200, 372
a.add(back(a, 480), rect(0, 0, 400, 480, a.lin(('#4B0B3A', 0, 0), ('#4B0B3A', .7, 0), ('#4B0B3A', .97))), at(cx, cy, circ(0, 0, 332, '#0A545A')))
for i in (2, 1, 0): a.add(at(cx, cy, circ(0, 0, ROWS[i][0] + 8, ('#0E6E72', '#0B5C64', '#094C56')[i]) + fan(a, i, 1)))
a.add(at(cx, cy - 40, glow(a, 200, '#FFE3A0', .5)), rect(0, 372, 400, 110, a.lin(('#4B0B3A', 0, 0), ('#4B0B3A', .4), ('#4B0B3A', 1))))
a.add(at(0, -238, stage(a, 640) + dupatta(a) + at(200, 640, gaddi(a)) + at(200, 582, dholak(a, 200))), rect(0, 446, 400, 34, a.lin(('#4B0B3A', 0, 0), ('#4B0B3A', 1)))); a.save(OUT + 'cover.svg')
a = Art(240, 44); a.add(line('M8 14Q58 30 104 18M136 18Q182 30 232 14', '#FFD166', 1.4), *(at(x, y, circ(0, 0, 5, a.rad('#FFF3C0', '#D99C34', '#7A4C0E', cx=.36, cy=.3, r=.8)) + line('M-3 2Q0 3.6 3 2', '#4A2A06', 1)) for x, y in ((24, 23), (42, 27), (60, 29), (78, 28), (162, 28), (180, 29), (198, 27), (216, 23))), at(120, 43, plume(a, 42, 1))); a.save(OUT + 'divider.svg')
