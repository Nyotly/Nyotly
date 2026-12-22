"""Chhath Puja (chhath-puja-001): sugarcane canopy (kosi) on the ghat, clay elephant, bamboo soop. Painted like a geru wall:
red earth, rice-paste white, turmeric, sindoor, leaf green, dark ink outline."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/chhath-puja-001/assets/')
INK, RICE, HALDI, SIN, LEAF, GERU, TEAL = '#2B0D08', '#FFEBCB', '#FFC24A', '#E2471B', '#5E8E3A', '#6E2416', '#1C5A60'
O = dict(stroke=INK, sw=1.8, join='round')
def cane(a, h=330, w=9, c=('#8FB04A', '#5E7E2A', '#6B2C49')):   # one sugarcane standing on (0,0)
    f = a.lin(c[1], '#C8D77A', c[0], c[1], a=0); o = rect(-w / 2, -h, w, h, f, 3, **O); n = int(h / 34)
    for i in range(1, n): y = -h * i / n; o += rect(-w * .62, y - 2, w * 1.24, 4, c[2], 2) + line(f'M{-w*.3} {y-4}V{y-8}', RICE, 1, o=.7)
    return o
def blade(l, w, bend, c): return path(f'M0 0Q{bend*.5} {-l*.75} {bend} {-l*.72}Q{bend*1.25} {-l*.7} {bend*1.5} {-l*.4}Q{bend*1.05} {-l*.62} {bend*.72} {-l*.6}Q{bend*.3} {-l*.5} {w} 0Z', c, stroke=INK, sw=1.1, join='round') + line(f'M{w*.5} -2Q{bend*.4} {-l*.6} {bend} {-l*.67}', RICE, .7, o=.6)
def tuft(a, s=1): return at(0, 0, ''.join(blade(l, 7, b, c) for l, b, c in ((100, -74, '#3F6B2B'), (100, 74, '#3F6B2B'), (128, -48, LEAF), (128, 48, LEAF), (146, -18, '#7FA848'), (146, 20, '#7FA848'))), s=s)
def thekua(a, w=30): return ell(0, 0, w * .5, w * .36, a.rad('#E39A45', '#9A4F16', cx=.4, cy=.3, r=.8), stroke=INK, sw=1.4) + ell(0, 0, w * .4, w * .27, 'none', stroke='#6B300C', sw=1) + line(f'M0 {-w*.26}V{w*.26}' + ''.join(f'M0 {y*w}L{s*w*.3} {(y-.12)*w}' for y in (-.08, .04, .16) for s in (-1, 1)), '#6B300C', 1.2)
def thekuas(a): t = a.sym(thekua(a, 36)); return at(-15, 6, t, r=-8) + at(15, 7, t, r=10) + at(0, -3, t) + at(1, -14, t, r=-14)
def bananas(a, s=1):
    f = a.lin('#FFE07A', '#F2B021', '#C98716'); o = ''
    for i, d in enumerate((-46, -24, -2, 20, 42)): o += at(0, -24, path('M-4 0C-9 14 -8 30 0 44Q3 48 6 44C8 30 7 14 4 0Z', f, stroke=INK, sw=1.4, join='round') + line('M0 4Q-3 22 2 40', '#B9771A', .9) + path('M0 44L6 43L4 49Z', '#5E300C'), r=d)
    return at(0, 0, o + path('M-9 -20L-5 -36H6L10 -20Q0 -14 -9 -20Z', '#7FA848', stroke=INK, sw=1.4, join='round'), s=s)
def nariyal(a, r=20): return path(f'M{-r*.2} {-r*.9}L{-r*.5} {-r*1.75}L{-r*.1} {-r*1.35}L{r*.1} {-r*1.9}L{r*.25} {-r*1.35}L{r*.6} {-r*1.7}L{r*.25} {-r*.9}Z', '#C98B3A', **O) + ell(0, 0, r * .92, r, a.rad('#C48A50', '#6B3514', cx=.35, cy=.3, r=.85), **O) + ''.join(line(f'M{x*r} {-r*.75}Q{x*r*1.6} 0 {x*r} {r*.75}', '#54260C', .9, o=.7) for x in (-.5, -.2, .2, .5)) + line(f'M{-r*.8} {-r*.32}Q0 {-r*.1} {r*.8} {-r*.32}', SIN, 3.4) + circ(0, r * .2, r * .17, SIN)
def nimbu(a, r=22): return ell(0, 0, r, r * 1.04, a.rad(('#F6F08A', 0), ('#D3CF3E', .6), ('#8A9A24', 1), cx=.35, cy=.3, r=.8), **O) + ''.join(circ(*pt(r * q, d), .9, '#7E8A1E') for q, d in ((.3, 20), (.5, 80), (.6, 150), (.45, 220), (.7, 300), (.75, 30), (.72, 110), (.75, 200), (.2, 260))) + at(0, -r * .96, path('M0 0Q12 -16 30 -12Q20 4 0 0Z', LEAF, **O) + path('M0 0Q-8 -14 -22 -12Q-16 2 0 0Z', '#3F6B2B', **O) + rect(-2, -7, 4, 8, '#5E300C'))
def haldi(a): return ''.join(at(0, 0, path('M-2 0C-10 -26 -8 -50 2 -66C11 -48 10 -24 3 0Z', c, stroke=INK, sw=1.2) + line('M0 0Q0 -30 2 -60', RICE, .8, o=.7), r=d) for d, c in ((-26, '#3F6B2B'), (24, '#3F6B2B'), (-2, LEAF)))
def soop_back(a, w=240):   # the woven winnowing tray; the open side is towards us
    wv = a.tile(16, 12, rect(0, 0, 16, 12, '#D9A24E') + rect(0, 0, 8, 6, '#F2CB7C') + rect(8, 6, 8, 6, '#F2CB7C') + line('M0 0H16M0 6H16M0 0V12M8 0V12', '#8A531C', .8))
    return ell(0, 46, w * .54, 13, INK, o=.4) + path(f'M{-w*.5} 44L{-w*.45} -22Q{-w*.42} -62 0 -64Q{w*.42} -62 {w*.45} -22L{w*.5} 44Q0 58 {-w*.5} 44Z', wv, **O) + path(f'M{-w*.5} 44L{-w*.45} -22Q{-w*.42} -62 0 -64Q{w*.42} -62 {w*.45} -22L{w*.5} 44', stroke='#8A531C', sw=11, join='round') + path(f'M{-w*.5} 44L{-w*.45} -22Q{-w*.42} -62 0 -64Q{w*.42} -62 {w*.45} -22L{w*.5} 44', stroke='#E9B864', sw=7.5, join='round') + path(f'M{-w*.5} 44L{-w*.45} -22Q{-w*.42} -62 0 -64Q{w*.42} -62 {w*.45} -22L{w*.5} 44', stroke='#A8431A', sw=7.5, dash='3 13')
def soop_front(w=240): return path(f'M{-w*.5} 44Q0 58 {w*.5} 44', stroke=INK, sw=8, cap='round') + path(f'M{-w*.5} 44Q0 58 {w*.5} 44', stroke='#E9B864', sw=5, cap='round')
def hathi(a, s=1):   # the clay elephant of the kosi, facing left, stands on (0,0); a pot with a lamp on its back
    t = a.lin('#E07A3A', '#B34A1C'); P = [('M-34 -52C-20 -76 40 -76 50 -46C54 -34 52 -10 50 0H32L30 -20Q14 -14 2 -20L0 0H-18L-22 -30Z', t), ('M-24 -34C-20 -62 -50 -80 -68 -66C-80 -56 -78 -40 -82 -26C-84 -14 -92 -8 -98 -14L-104 -8C-96 6 -76 2 -70 -14C-67 -22 -64 -26 -58 -28C-44 -24 -30 -24 -24 -34Z', t)]
    o = ''.join(path(d, f, **O) for d, f in P) + path('M-46 -62C-28 -74 -14 -60 -20 -40C-24 -28 -38 -28 -42 -40Q-44 -52 -46 -62Z', '#8E3412', **O) + line('M-40 -58C-28 -66 -20 -56 -24 -42Q-28 -34 -36 -40', RICE, 1.3, dash='.2 4') + path('M-64 -28Q-60 -18 -70 -14Q-66 -22 -68 -28Z', RICE, stroke=INK, sw=1) + path('M-62 -52Q-56 -56 -52 -51Q-57 -47 -62 -52Z', RICE, stroke=INK, sw=1) + circ(-57, -51.6, 1.8, INK) + line('M50 -46Q62 -36 56 -18', INK, 3)
    o += path('M-14 -66Q14 -80 40 -62Q42 -44 36 -34Q12 -26 -10 -36Q-16 -50 -14 -66Z', SIN, **O) + line('M-10 -62Q14 -74 36 -59Q38 -46 33 -38Q12 -31 -7 -39Q-12 -50 -10 -62Z', HALDI, 1.6) + ''.join(at(x, y, ring(6, 0, petal(6, 2.2, RICE)) + circ(0, 0, 1.6, HALDI)) for x, y in ((2, -52), (25, -50))) + line('M2 -4H-14M34 -4H48M-72 -62Q-60 -72 -48 -64', RICE, 1.8, dash='.2 4')
    return at(0, 0, o + at(13, -68, path('M-14 0C-22 -8 -18 -20 -8 -22V-27H8V-22C18 -20 22 -8 14 0Z', t, **O) + line('M-14 -10Q0 -5 14 -10', RICE, 1.6, dash='.2 4') + path('M-13 -27H13L9 -20H-9Z', '#8E3412', **O) + g('flame', at(0, -27, glow(a, 26) + flame(20)))), s=s)
def surya(a, r=44):   # a painted sun: petals and rings, no face
    return ring(20, r, path(f'M-6 0L0 {-r*.42}L6 0Z', HALDI, stroke=INK, sw=1.2)) + circ(0, 0, r, SIN, **O) + circ(0, 0, r * .8, HALDI, stroke=INK, sw=1.2) + ring(16, r * .44, petal(r * .33, r * .08, SIN)) + circ(0, 0, r * .42, SIN, stroke=INK, sw=1.2) + ring(8, 0, petal(r * .36, r * .1, RICE)) + circ(0, 0, r * .09, INK)
def fish(a, w=46, c=('#E9803A', SIN)): return path(f'M{-w*.5} 0Q{-w*.1} {-w*.34} {w*.26} 0L{w*.5} {-w*.2}Q{w*.42} 0 {w*.5} {w*.2}L{w*.26} 0Q{-w*.1} {w*.34} {-w*.5} 0Z', c[0], **O) + line(f'M{-w*.24} {-w*.13}Q{-w*.14} 0 {-w*.24} {w*.13}', INK, 1.2) + ''.join(line(f'M{w*x} {-w*.1}Q{w*(x+.06)} 0 {w*x} {w*.1}', RICE, 1.2) for x in (-.12, -.02, .08)) + circ(-w * .34, -w * .02, w * .035, RICE, stroke=INK, sw=.8)
def waves(W, y0, y1, r, step=17, c=RICE, o=.55): return ''.join(line(f'M{-20+(k%2)*18} {y}' + 'q9 -7 18 0t18 0' * int(W / 36 + 2), c, 1.3, o=o * (1 if k % 2 else .55)) for k, y in enumerate(range(int(y0), int(y1), step)))
def border(W, y, h=20):   # double line with leaves, drawn our own way
    o = rect(0, y, W, h, '#4A130A') + line(f'M0 {y+1}H{W}M0 {y+h-1}H{W}', RICE, 1.6); n = round(W / 25)
    return o + ''.join(at(W * (i + .5) / n, y + h / 2, ring(4, 1, petal(7, 3, (HALDI, SIN)[i % 2]), 45) + circ(0, 0, 1.8, RICE)) + (at(W * i / n, y + h / 2, line('M0 -6V6', RICE, 1.2)) if i else '') for i in range(n))
def offerings(a, full=False):   # places in the soop: x, y, art, scale
    return (('coco', -64, -20, nariyal(a, 21)), ('nim', -4, -26, nimbu(a, 22)), ('kela', 58, -20, bananas(a, .92)), ('thek', -40, 24, thekuas(a)), ('diya', 34, 32, diya(a, 44, cls='dl')))
def canopy(a, y=520, h=330, spread=128, ts=.62):
    o = ''
    for d, x in ((1, 6), (-1, -spread), (1, spread), (-1, -spread * .62), (1, spread * .62)): ang = math.degrees(math.atan2(-x, h - 20)); o += at(x, y, cane(a, math.hypot(x, h - 20) + 6, 10), r=ang * 1.0)
    o += at(0, y - h + 24, tuft(a, ts))
    return o + at(0, y - h + 40, path('M-17 -12Q0 -20 17 -12L14 12Q0 18 -14 12Z', HALDI, **O) + line('M-16 -3Q0 -9 16 -3M-15 5Q0 0 15 5', SIN, 2.4) + path('M10 8Q30 18 26 44L16 40Q18 24 6 14Z', HALDI, **O) + path('M-10 8Q-28 20 -22 48L-13 42Q-16 24 -5 14Z', SIN, **O))
def scene(a):
    W, H = 400, 820
    a.add(rect(0, 0, W, H, a.lin(('#5A170D', 0), ('#7A2816', .16), ('#C4541F', .36), ('#F09A3A', .5))), at(200, 330, glow(a, 230, '#FFD98A', .55)))
    a.add(g('ch-sun', at(312, 300, surya(a, 32))))
    a.add(''.join(at(x, 404, palm(a, s, ('#3A5A2A', '#24401F'))) for x, s in ((26, 92), (62, 70), (384, 100))), rect(0, 398, W, 8, '#24401F'))
    a.add(rect(0, 404, W, 100, a.lin('#2F7C7C', TEAL, '#123F49')), waves(W, 416, 482, a.rng), g('ch-f1', at(46, 440, fish(a, 44))), g('ch-f2', at(362, 462, fish(a, 40, ('#FFC24A', SIN)), sx=-1)))
    a.add(path('M0 494Q100 484 200 492T400 490V820H0Z', a.lin('#A8451F', '#7A2816', '#4A130A')), line('M0 494Q100 484 200 492T400 490', RICE, 1.6))
    lamp = a.sym(diya(a, 30, lit=False))
    # aripan: rice-paste drawing on the ground
    ar = ''.join(ell(0, 0, r_ * 1.06, r_ * .3, 'none', stroke=RICE, sw=1.5, dash=d) for r_, d in ((186, None), (178, '1 6'), (150, None))) + ''.join(at(math.cos(t) * 173, math.sin(t) * 49, ring(5, 0, petal(8, 2.6, RICE)), s=1) for t in [i * math.pi / 14 for i in range(28)])
    a.add(at(200, 614, ar, s=1))
    a.add(g('ch-lit', at(200, 470, glow(a, 190, '#FFC24A', .75))))
    a.add(g('ch-can', at(200, 0, canopy(a, 548, 286, 138, .56))), ell(212, 508, 84, 9, '#1a0503', o=.4), at(214, 508, hathi(a, .98)))
    a.add(''.join(at(x, 540, lamp + g('flame', at(15, -11, glow(a, 24) + flame(17)))) for x in (34, 88, 312, 366)))
    a.add(at(200, 566, at(-78, -36, haldi(a), r=-26) + at(80, -36, haldi(a), r=26) + soop_back(a, 236)))
    X = (52, 126, 200, 274, 348); order = (3, 2, 0, 1, 4); off = offerings(a)
    for i, k in enumerate(order):
        n, tx, ty, art = off[k]; y = 664 if i % 2 else 654
        a.add(at(X[i], y + 26, ell(0, 0, 33, 7, '#1a0503', o=.45) + path('M-34 -4Q0 12 34 -4Q26 -12 0 -10Q-26 -12 -34 -4Z', '#3F6B2B', stroke=INK, sw=1.2) + line('M-30 -4Q0 4 30 -4', '#A9C66A', 1)))
        print(n, f'translate({200+tx-X[i]}px,{566+ty-y}px)')
        a.add(g(f'ch-o ch-{n}', at(X[i], y, circ(0, 0, 33, '#fff', fo=0) + art), tap=True))
    a.add(at(200, 566, soop_front(236)))
    a.add(border(W, 800, 20))
def frame(W, H, wide=False):
    a = Art(W, H); a.add(rect(0, 0, W, H, GERU), at(W / 2, H * .45, circ(0, 0, 10, 'none')))
    dots = a.tile(26, 26, circ(6, 6, 1, RICE, o=.14) + circ(19, 19, 1, HALDI, o=.12)); a.add(rect(0, 0, W, H, dots))
    wy = H - (150 if wide else 112); cx = W / 2
    a.add(rect(0, wy, W, H - wy, a.lin('#2F7C7C', TEAL, '#123F49')), line(f'M0 {wy}H{W}', RICE, 2), waves(W, wy + 12, H - 16, a.rng))
    if wide:
        for s in (-1, 1):
            x0 = cx + s * 520
            for k in range(3): a.add(rect(x0 - 215 - k * 26, wy - 34 + k * 26, 430 + k * 52, 27, ('#B9562A', '#9A3F1C', '#7A2816')[k], 3, **O) + line(f'M{x0-205-k*26} {wy-26+k*26}H{x0+205+k*26}', RICE, 1.4, dash='.2 6'))
            a.add(at(x0, 0, canopy(a, wy - 22, 520, 176, 1.05)), at(x0 + s * 12, wy - 34, hathi(a, 1.45), sx=-s))
            for dx in (-196, 196): a.add(at(x0 + dx, wy - 36, diya(a, 44, cls='fl')))
        a.add(at(cx, 96, surya(a, 44)), at(cx - 230, wy + 104, fish(a, 70)), at(cx + 236, wy + 112, fish(a, 66, ('#FFC24A', SIN)), sx=-1))
    else:
        for s in (-1, 1): a.add(at(cx + s * 176, wy + 16, cane(a, 560, 10) + at(0, -556, tuft(a, .72)), r=s * 1.2), at(cx + s * 192, wy + 24, cane(a, 480, 9) + at(0, -476, tuft(a, .5)), r=s * 1))
        a.add(at(cx, 84, surya(a, 30)), at(52, wy + 74, fish(a, 44)), at(346, wy + 86, fish(a, 40, ('#FFC24A', SIN)), sx=-1))
    y = wy + (52 if wide else 22); s = .95 if wide else .86
    a.add(at(cx, y, ell(0, 46, 150, 20, '#0d2f36', o=.6) + at(-78, -36, haldi(a), r=-26) + at(80, -36, haldi(a), r=26) + soop_back(a, 236) + ''.join(at(x, yy, art) for _, x, yy, art in offerings(a)) + soop_front(236), s=s))
    for yy in (0, H - 20): a.add(border(W, yy, 20))
    t = a.svg().replace('<svg ', '<svg preserveAspectRatio="none" ', 1); a.svg = lambda: t; a.save(OUT + ('wide.svg' if wide else 'cover.svg'))
a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg'); frame(400, 820); frame(1440, 900, True)
a = Art(240, 46); t = a.sym(thekua(a, 34)); a.add(line('M6 23H78M162 23H234', RICE, 1.6), line('M10 28H74M166 28H230', HALDI, 1.6, dash='.2 5'), at(98, 25, t), at(142, 25, t), at(120, 38, diya(a, 30, cls='x'))); a.save(OUT + 'divider.svg')
a = Art(200, 20); a.add(border(200, 0, 20)); a.save(OUT + 'border.svg')
