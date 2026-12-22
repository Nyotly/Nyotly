"""Hanuman Jayanti (hanuman-jayanti-001): sunrise, the hour of his birth. The guest pulls the red sun, ripe as a fruit, up over the
forest until it stands behind the gada; the temple flag opens. Dronagiri with its glowing herbs is on the left."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/hanuman-jayanti-001/assets/')
def gada(a, h=360, gl='shine', flowers=''):   # Hanuman's mace, head up, foot of the shaft on (0,0)
    m = a.lin('#7A3A08', '#FFD567', '#F0A52C', '#A85A10', '#6B2F06', a=0); d = a.lin('#5E2A06', '#C98324', '#5E2A06', a=0); s = h / 360
    o = path('M-11 0L-8 -210H8L11 0Z', m) + ell(0, -4, 17, 9, m) + ell(0, 4, 9, 6, d)
    for y in (-30, -112, -196): o += rect(-14, y - 5, 28, 10, m, 5) + rect(-12, y - 1, 24, 2, '#7A3A08', 1, o=.6)
    o += ''.join(line(f'M-10 {y}L10 {y-9}', '#C4210F' if i % 2 else '#FFE9A8', 4.4) for i, y in enumerate(range(-52, -92, -8)))   # mauli thread
    o += at(0, -212, flowers, s=1 / s) if flowers else ''
    o += path('M-15 -208H15L30 -226H-30Z', d) + ell(0, -226, 32, 7, m)
    o += circ(0, -282, 62, m) + ''.join(path(f'M0 -344C{x} -330 {x} -234 0 -220', stroke='#8A4208', sw=2, so=.75) for x in (-78, -46, -16, 16, 46, 78)) + ''.join(path(f'M0 -342C{x} -328 {x} -236 0 -222', stroke='#FFF0B8', sw=1.6, so=.7) for x in (-71, -39, -9))
    o += path('M-61 -290Q0 -262 61 -290L61 -272Q0 -244 -61 -272Z', a.lin('#7A3A08', '#FFE08A', '#F0A52C', '#7A3A08', a=0)) + ''.join(circ(x, -268 + (1 - (x / 60) ** 2) * 9.5 - 7, 4 if i % 2 else 5.4, '#C4210F' if i % 2 == 0 else '#1F7A4D', stroke='#FFE9A8', sw=1) for i, x in enumerate(range(-48, 49, 16)))
    o += path('M-22 -336Q0 -350 22 -336L15 -350H-15Z', d) + path('M-13 -349C-15 -362 -5 -366 0 -384C5 -366 15 -362 13 -349Z', m) + ell(-24, -304, 11, 20, '#FFF7D8', o=.5, t='rotate(24 -24 -304)')
    o += g(gl, star_glint(a, -30, -312, 26))
    return at(0, 0, o, s=s)
def star_glint(a, x, y, r): return at(x, y, glow(a, r * 1.5, '#FFFBE0', .9) + path(f'M0 {-r}Q{r*.1} {-r*.1} {r} 0Q{r*.1} {r*.1} 0 {r}Q{-r*.1} {r*.1} {-r} 0Q{-r*.1} {-r*.1} 0 {-r}Z', '#FFFFFF'))
def mala(r=44, drop=100, step=9.6, art=None):   # garland: one even loop hanging from (-r,0) and (r,0)
    f = lambda t: ((2 * t - 1) * r * (1 + .32 * math.sin(math.pi * t)), drop * (1 - abs(2 * t - 1) ** 2.6)); o, last, k = '', None, 0
    for i in range(1001):
        x, y = f(i / 1000)
        if last is None or math.hypot(x - last[0], y - last[1]) >= step: o += at(x, y, art(k)); last = (x, y); k += 1
    return o
def dhwaja(a, l=120, cls='dhwaj'):   # saffron pennant, hoist at (0,0), flies right
    return g(cls, path(f'M0 0C{l*.25} {-l*.1} {l*.45} {l*.16} {l*.98} {l*.2}C{l*.6} {l*.3} {l*.45} {l*.5} 0 {l*.56}Z', a.lin('#E2470F', '#FF8A1E', '#F0650F', '#FFA02E', a=0)) + path(f'M0 {l*.05}C{l*.25} {-l*.04} {l*.42} {l*.2} {l*.86} {l*.21}C{l*.55} {l*.28} {l*.42} {l*.44} 0 {l*.5}', stroke='#FFD98A', sw=1.6) + at(l * .23, l * .43, at(0, 0, path('M-1.4 0L-1 -22H1L1.4 0Z', '#7A1408') + circ(0, -27, 7.5, '#7A1408') + path('M-2 -34L0 -39L2 -34Z', '#7A1408')), r=18, s=l / 120))
def dronagiri(a):   # the mountain of herbs, base centre at (0,0)
    r = a.rng; o = path('M-130 0L-104 -52L-84 -66L-66 -120L-40 -148L-20 -196L4 -210L24 -178L42 -160L58 -104L88 -72L104 -34L130 0Z', a.lin('#8E3B5A', '#57294F', '#33203F')) + path('M4 -210L24 -178L42 -160L58 -104L88 -72L104 -34L130 0H40L26 -60L34 -110L10 -150Z', '#2A1838', o=.5) + path('M-20 -196L4 -210L-4 -160L-24 -120L-30 -70L-52 -30L-46 -84L-34 -130Z', '#E08C7A', o=.4)
    for x, y, q in sorted(((r.uniform(-92, 84), 0, 0) for _ in range(44)), key=lambda t: abs(t[0]), reverse=True): y = -r.random() ** 1.7 * (138 - abs(x) * 1.25) - 4; q = r.uniform(3.4, 6.2); o += circ(x, y, q, '#2C4A44') + circ(x - q * .3, y - q * .35, q * .55, '#4E7A5A')
    return o
def herbs(a): return g('buti', *(at(x, y, glow(a, 17, '#C9FFB0', .9) + sprig(a, 15, 4, ('#E2FFC4', '#8FD98A'))) for x, y in ((-62, -82), (-26, -128), (8, -166), (34, -112), (62, -58), (-8, -62), (-84, -34))))
def forest(a, y, n, h, cs, seed, w=400): r = random.Random(seed); return ''.join(at(w * (i + .5) / n + r.uniform(-9, 9), y + r.uniform(-3, 5), (tree(a, h * r.uniform(.8, 1.15), cs, cs[1]) if r.random() < .68 else palm(a, h * r.uniform(1.0, 1.35), cs))) for i in range(n))
def laddoos(a, s=1): return at(0, 0, ell(0, 2, 40, 9, '#7A3A08') + ell(0, 0, 38, 7.5, '#F0B24A') + ''.join(at(x, y, circ(0, 0, 10, a.rad('#FFC45A', '#D9780F', cx=.35, cy=.3, r=.8)) + ''.join(circ(q, w, 1.2, '#FFE6A8') for q, w in ((-4, -3), (3, -5), (1, 2), (-3, 4), (5, 3)))) for x, y in ((-22, -7), (0, -6), (22, -7), (-11, -21), (11, -21), (0, -34))), s=s)
SKY = ('#4E0F35', ('#8E1B3A', .18), ('#D43A24', .36), ('#F77F2A', .52), ('#FFC766', .66), '#FFE2A6')
def scene():
    a = Art(400, 820)
    a.add(rect(0, 0, 400, 820, a.lin('#1D1038', ('#3B1748', .25), ('#7A2650', .5), ('#C2503F', .68), '#E98A4A')), g('day', rect(0, 0, 400, 820, a.lin(*SKY))))
    a.add(g('sun', at(200, 338, ''.join((g('rays', ring(28, 104, path('M-4 0L0 -36L4 0Z', '#FFE08A', o=.55)) + circ(0, 0, 152, '#fff', fo=0)), glow(a, 230, '#FFC24A', .85), circ(0, 0, 98, a.rad(('#FF8A3C', 0), ('#EE3F1C', .6), ('#C4210F', 1), cx=.4, cy=.34, r=.75)), ell(-34, -40, 22, 34, '#FFC08A', o=.4, t='rotate(38 -34 -40)'))))))
    a.add(g('birds', *(at(x, y, line('M-9 -4Q-4 -7 0 0Q4 -7 9 -4', '#5A1230', 2), s=s) for x, y, s in ((66, 268, 1), (92, 254, .8), (48, 292, .7), (330, 262, .9), (352, 284, .7)))))
    a.add(path('M0 520Q50 480 110 500T230 486T330 470T400 494V640H0Z', a.lin('#B9486A', '#7A2A56')), at(62, 566, dronagiri(a)), at(62, 566, herbs(a)))
    a.add(path('M210 600Q260 520 330 512Q380 510 400 520V680H210Z', a.lin('#8E2F52', '#4A1C42')), at(326, 520, shikhara(a, 118, ('#FFC48A', '#B14A34')).replace('class="flag"', 'style="display:none"')), line('M326 404V340', '#5E2A06', 3), at(327, 342, dhwaja(a, 66)))
    a.add(forest(a, 590, 11, 62, ('#6A2A52', '#4E1F47'), 3), path('M0 582Q100 566 200 578T400 572V700H0Z', '#4E1F47'))
    a.add(forest(a, 640, 9, 84, ('#3F5A3C', '#2C3F37'), 8), path('M0 630Q90 612 200 626T400 618V760H0Z', a.lin('#38533A', '#1C2A2B')))
    a.add(path('M0 700Q120 676 200 678T400 700V820H0Z', a.lin('#23332E', '#120F1C')))
    a.add(at(200, 712, shadow(118, 16, .5) + path('M-104 0L-92 -20H92L104 0Z', a.lin('#E98A5A', '#8E3A34')) + path('M-74 -20L-66 -38H66L74 -20Z', a.lin('#F2A06A', '#A34A38')) + rect(-104, 0, 208, 10, '#6B2A30', 2) + ''.join(at(x, -10, ring(6, 0, petal(6, 2.6, '#FFE2A6'))) for x in range(-78, 79, 26)) + rect(-66, -42, 132, 5, '#C4210F', 2)))
    a.add(at(200, 672, gada(a, 356, flowers=mala(34, 104, 10, lambda i: marigold(a, 8.5) if i % 3 else a.sym(rose(a, 9, ('#F2695A', '#D42A1E', '#8E120C')))))))
    a.add(at(120, 704, laddoos(a, .82)), at(280, 706, ell(0, -2, 34, 8, '#7A3A08') + ell(0, -4, 32, 6.5, '#F0B24A') + at(0, -19, coconut(a, 15)) + at(-19, -9, marigold(a, 9)) + at(19, -9, marigold(a, 9)) + at(-9, -5, a.sym(rose(a, 7, ('#F2695A', '#D42A1E', '#8E120C')))) + at(9, -5, a.sym(rose(a, 7, ('#F2695A', '#D42A1E', '#8E120C'))))))
    a.add(g('dusk', rect(0, 430, 400, 390, a.lin(('#1D1038', 0, 0), ('#1D1038', .3, .55), ('#140B2A', 1, .72)))))
    a.save(OUT + 'scene.svg')
def cover():   # the sun is up: the gada before it, the great flag flying
    a = Art(400, 480); BG = '#FFF1E3'
    a.add(rect(0, 0, 400, 480, a.lin('#F0581F', ('#FF9438', .4), ('#FFCB7A', .7), (BG, .96))), at(200, 172, ring(32, 150, path('M-6 0L0 -90L6 0Z', '#FFE08A', o=.5)) + glow(a, 300, '#FFE08A', .8) + circ(0, 0, 142, a.rad(('#FF7A34', 0), ('#E9361A', .65), ('#BE1C0E', 1), cx=.4, cy=.34, r=.75))))
    a.add(''.join(at(x, y, line('M-9 -4Q-4 -7 0 0Q4 -7 9 -4', '#7A1408', 2), s=s) for x, y, s in ((40, 210, 1.1), (66, 194, .8), (28, 238, .7))))
    a.add(path('M0 372Q60 330 130 352T270 340T400 356V480H0Z', '#E58A72', o=.75), at(74, 392, dronagiri(a), s=.72), at(74, 392, herbs(a), s=.72), forest(a, 404, 11, 54, ('#8E4A4A', '#6E3340'), 5), path('M0 396Q100 380 200 392T400 384V480H0Z', '#6E3340'), forest(a, 440, 9, 62, ('#4E7A48', '#335A3C'), 12), path('M0 430Q90 414 200 426T400 418V480H0Z', '#335A3C'))
    a.add(line('M314 440V58', '#5E2A06', 6), circ(314, 54, 7, '#FFD567'), at(314, 68, dhwaja(a, 88)))
    a.add(at(200, 452, gada(a, 400, flowers=mala(38, 122, 11, lambda i: marigold(a, 9.5) if i % 3 else a.sym(rose(a, 10, ('#F2695A', '#D42A1E', '#8E120C')))))))
    a.add(rect(0, 400, 400, 80, a.lin((BG, 0, 0), (BG, .8, 1), (BG, 1, 1))))
    a.save(OUT + 'cover.svg')
scene(); cover()
a = Art(260, 44); a.add(line('M8 22H92M168 22H252', '#E2470F', 2), *(circ(x, 22, 3.4, '#E2470F') for x in (96, 164))); a.add(at(103, 22, gada(a, 62), r=90)); a.save(OUT + 'divider.svg')
