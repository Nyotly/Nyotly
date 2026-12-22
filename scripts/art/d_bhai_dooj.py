"""Bhai Dooj (bhai-dooj-001): a sister's finger puts the roli tilak on her brother's forehead, rice grains stay on it, and the aarti thali goes round once."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/bhai-dooj-001/assets/')
ROSE, DEEP, HALDI, GERU, ROLI = '#EE8FA6', '#9C1C49', '#F7B92C', '#A63A24', '#CF1230'
def tilak(k=1): return path('M0-17C7-10 8 2 6 9A6.4 6.4 0 0 1-6 9C-8 2-7-10 0-17Z', ROLI)
def grain(a, s=1): return a.sym(ell(0, 0, 1.8 * s, 4.2 * s, '#FFFDF2', stroke='#D9C79A', sw=.4))
def grains(a): return ''.join(at(x, y, grain(a), r=d) for x, y, d in ((-2.5, 6, 30), (3.5, 1, -40), (-1, -5, 10), (3, 9, 70)))
def brother(a):   # chin at (0,96), forehead centre at (0,-22); eyes closed, smiling
    skin = a.lin('#D9A077', '#C48558'); hair = '#2A1A1E'
    o = path('M-170 330C-168 206-120 176-44 158L0 172L44 158C120 176 168 206 170 330Z', a.lin('#FBC94A', '#EFA51C')) + path('M-26 84V150Q0 182 26 150V84Z', '#B3754A') + path('M-44 158Q-30 140-26 132Q0 178 26 132Q30 140 44 158L22 184L0 170L-22 184Z', '#E0901A') + line('M0 172V320', '#D9860F', 3) + ''.join(circ(0, y, 3.6, '#FFF6DC', stroke='#C97A0E', sw=1) for y in (194, 222, 250))
    o += ''.join(line(f'M{s*62} 172Q{s*92} 230 {s*92} 330', '#E0951A', 2.4, o=.7) for s in (-1, 1)) + ''.join(at(x, y, a.sym(ring(5, 0, petal(5, 2, '#FFF1C2')))) for x, y in ((-60, 210), (-34, 236), (-66, 256), (60, 210), (34, 236), (66, 256), (-120, 236), (120, 236), (-118, 280), (118, 280)))
    o += ''.join(ell(s * 70, 12, 12, 19, '#C48558') + line(f'M{s*70} 3q{s*6} 8 {-s*1} 16', '#9A5F3B', 2) for s in (-1, 1))
    o += path('M-68-40C-70 10-64 52-40 78Q-20 98 0 98Q20 98 40 78C64 52 70 10 68-40C66-86-66-86-68-40Z', skin)
    o += path('M-67 10C-64 46-56 62-39.500 78Q-20 97 0 97Q20 97 39.500 78C56 62 64 46 67 10C62 34 54 44 40 50Q22 42 0 42Q-22 42-40 50C-54 44-62 34-68 6Z', hair, o=.24)                  # short beard, soft
    o += path('M-72 6C-84-58-70-104 0-106C70-104 84-58 72 6C66-14 66-32 60-46Q30-62-2-60Q-34-60-60-44C-66-32-66-14-72 6Z', hair)
    o += path('M-60-56C-74-20-80 24-90 62Q-78 74-66 66C-70 30-70-10-62-44Z', '#8E1740') + path('M60-56C74-20 80 24 90 62Q78 74 66 66C70 30 70-10 62-44Z', '#8E1740')
    o += path('M0-116C-70-118-86-66-86-20C-88 14-92 40-100 60Q-90 70-80 66C-74 30-74-12-62-40Q-40-68 0-68Q40-68 62-40C74-12 74 30 80 66Q90 70 100 60C92 40 88 14 86-20C86-66 70-118 0-116Z', a.lin('#D8416F', '#A81E4E'))
    o += line('M-80 64C-74 28-74-12-62-40Q-40-68 0-68Q40-68 62-40C74-12 74 28 80 64', HALDI, 5) + line('M-85 60C-80 24-80-14-68-44Q-44-75 0-75Q44-75 68-44C80-14 80 24 85 60', '#FFE9B0', 1.6, dash='.1 6')
    o += line('M-24-112Q-40-96-50-72M20-113Q34-100 42-82M-4-115Q-8-100-6-84', '#8E1740', 1.8, o=.6) + ''.join(at(x, y, a.sym(ring(5, 0, petal(4.6, 1.8, '#FFD777')))) for x, y in ((-64, -78), (-30, -96), (8, -98), (62, -80), (36, -92), (-78, -30), (78, -30), (-82, 14), (82, 14)))   # a cloth over the head, as is the custom
    o += ''.join(line(f'M{s*46} -4Q{s*30} -15 {s*15} -6', hair, 4.4) + line(f'M{s*44} 13Q{s*30} 24 {s*17} 13', hair, 3.2) + line(f'M{s*44} 14l{s*5} 4', hair, 2) for s in (-1, 1))
    o += line('M-1 6Q-8 28-8 33Q-2 39 6 35', '#A0633F', 2.6) + path('M-20 57Q-8 53 0 56Q8 53 20 57Q10 69 0 69Q-10 69-20 57Z', '#A84F48') + line('M-24 55Q0 66 24 55', '#6E2A2C', 2.4) + ''.join(ell(s * 42, 38, 10, 6, '#E0705A', o=.28) for s in (-1, 1))
    return o
def hand(a):   # a finger pointing up, its tip at (0,0); palm side turned a little away
    s = a.lin('#F0C39C', '#D99E74', '#BF8058', a=0); d = '#A56A45'
    o = path('M-34 118C-40 84-26 74-10 74H26C44 78 46 104 38 124L30 172L32 420H-30L-28 172Z', s)
    o += ''.join(path(f'M{x} {y}h{w}a11 11 0 0 1 0 22h-{w}a11 11 0 0 1 0-22Z', s, t=f'rotate({r} {x} {y})') + line(f'M{x} {y+22}h{w}', d, 1.4, o=.6, t=f'rotate({r} {x} {y})') for x, y, w, r in ((4, 74, 30, 18), (2, 92, 32, 12), (0, 111, 30, 6)))
    o += path('M-10 6A10.5 11 0 0 1 11 6L15 86Q0 96-15 86Z', s) + path('M-6 6A7 8 0 0 1 7 6L6 17Q0 20-6 17Z', '#A3122E') + path('M-11 8A11 11 0 0 1 11 8Q8-8 0-8Q-8-8-11 8Z', ROLI) + line('M-9 42q9 4 20 0M-10 47q9 4 20 0', d, 1.2, o=.6)
    o += path('M-32 104C-44 92-42 72-32 66Q-22 64-20 76Q-18 96-8 108Z', s)
    for i, c in enumerate((HALDI, '#2F8F6B', '#2F8F6B', DEEP, '#2F8F6B', DEEP, DEEP, HALDI)): o += rect(-33, 176 + i * 9, 66, 9, c, 4.4) + rect(-33, 176 + i * 9, 66, 9, a.lin(('#fff', .05, 0), ('#fff', .3, .5), ('#fff', .45, 0), ('#2a0210', 1, .4), a=0), 4.4)
    return o + path('M-38 262Q0 274 38 262L52 470H-52Z', a.lin('#7A1238', '#B62A5C', '#7A1238', a=0)) + path('M-38 262Q0 274 38 262L39 278Q0 290-39 278Z', HALDI) + ''.join(at(x, y, a.sym(ring(5, 0, petal(5, 2, '#F6CE7C')))) for y in (306, 336, 366, 396) for x in (-24, 0, 24))
def supari(a): return a.sym(ell(0, 0, 8, 7, a.rad('#C98B52', '#7A4522', cx=.35, cy=.3)) + line('M-4-3Q0 0 5-2M-5 2Q0 4 4 3', '#5E3216', .8))
def paan(a, l=52): return path(f'M0 0C{-l*.62} {-l*.1} {-l*.6} {-l*.72} 0 {-l}C{l*.6} {-l*.72} {l*.62} {-l*.1} 0 0Z', a.lin('#5FAE55', '#2A7B3E')) + line(f'M0 {l*.16}V{-l*.92}M0 {-l*.1}Q{-l*.3} {-l*.3} {-l*.36} {-l*.5}M0 {-l*.1}Q{l*.3} {-l*.3} {l*.36} {-l*.5}M0 {-l*.4}Q{-l*.18} {-l*.54} {-l*.22} {-l*.68}M0 {-l*.4}Q{l*.18} {-l*.54} {l*.22} {-l*.68}', '#BFE29A', 1.3)
def gola(a, r=24): return circ(2, 4, r, '#3a1210', o=.25) + circ(0, 0, r, a.rad('#A46A3E', '#6B3B1E', cx=.35, cy=.3, r=.8)) + ''.join(line(f'M{x*r} {-r*.86}Q{x*r*1.7} 0 {x*r} {r*.86}', '#4E2812', .8, o=.55) for x in (-.4, 0, .4)) + path(f'M{-r*.96} {-r*.2}Q0 {r*.16} {r*.96} {-r*.2}V{r*.1}Q0 {r*.46} {-r*.96} {r*.1}Z', ROLI) + circ(0, r * .13, r * .16, HALDI)   # dry coconut with mauli
def laddoo(a, r=12): return a.sym(circ(0, 0, r, a.rad('#FFD36B', '#E28E12', cx=.35, cy=.3, r=.8)) + ''.join(circ(*pt(r * .62, i * 51), r * .1, '#C9720E', o=.7) for i in range(7)) + ell(r * .1, -r * .2, r * .12, r * .24, '#7BA13E'))
def thali_side(a, w=170, cls='bd-fl'):
    m = a.lin('#B8791F', '#FCE28A', '#C98B22', '#8A5A12', a=10)
    o = ell(0, 0, w * .5, w * .15, m) + ell(0, -3, w * .46, w * .125, '#C98B22') + ell(0, -1, w * .43, w * .11, a.lin('#E8B540', '#F9DC82'))
    return o + at(-w * .27, -w * .02, ell(0, 0, w * .1, w * .036, DEEP) + path(f'M{-w*.08} 0Q0 {-w*.13} {w*.08} 0Z', ROLI)) + at(-w * .06, w * .045, path(f'M{-w*.1} 0Q0 {-w*.09} {w*.1} 0Q0 {w*.05} {-w*.1} 0Z', '#FFFBEA') + ''.join(at(x, -3, grain(a, .7), r=d) for x, d in ((-8, 40), (-2, -30), (5, 70)))) + ''.join(at(x * w, y * w, laddoo(a, w * .06)) for x, y in ((.25, .03), (.35, .01), (.3, -.05))) + at(w * .07, 0, diya(a, w * .27, cls=cls))
def aipan(a, r, c='#FFF6E6', k=1):   # rice-paste floor drawing on red geru
    return circ(0, 0, r, 'none', stroke=c, sw=2.4) + circ(0, 0, r * .92, 'none', stroke=c, sw=1.2) + ring(32, r * .83, a.sym(circ(0, 0, r * .022, c))) + circ(0, 0, r * .75, 'none', stroke=c, sw=1.8) + ring(16, r * .57, petal(r * .15, r * .06, 'none', stroke=c, sw=1.5)) + ring(8, 0, petal(r * .54, r * .15, 'none', stroke=c, sw=2)) + ring(8, r * .18, circ(0, -r * .1, r * .03, c)) + ring(8, r * .52, circ(0, 0, r * .03, c), 22.5)
def scene(a):
    pat = a.tile(50, 50, ''.join(at(x, y, a.sym(ring(5, 0, petal(8, 3, '#FFC2CF')) + circ(0, 0, 1.8, HALDI) + at(0, 4, leaf(-9, 2.6, '#D86E8A', '#D86E8A')))) for x, y in ((12, 14), (37, 39))))
    a.add(rect(0, 0, 400, 820, a.lin('#F6A9BA', ROSE)), rect(0, 0, 400, 640, pat, o=.75), rect(0, 40, 400, 190, a.lin(('#F6A9BA', 0, 0), ('#F6A9BA', .3, .85), ('#F6A9BA', .75, .85), ('#F6A9BA', 1, 0))))
    a.add(at(200, 610, path(cusped(318, 398, 9), HALDI)), at(200, 610, path(cusped(298, 380, 9), a.rad(('#FFF3C8', 0), ('#FFDF8A', 1), cy=.6, r=.7))), at(200, 392, g('bd-glow', glow(a, 170, '#fff', .8))))
    a.add(garland(a, 48, 300, 352, 300, 0, 1, lambda i: ''.join(at(0, j * 15, a.sym(marigold(a, 9 - j * .4))) for j in range(12))))
    a.add(toran(a, 400, 8, 13, 13))
    a.add(at(200, 402, brother(a), s=.98), at(200, 375, g('bd-tilak', at(0, 0, tilak(), s=1.25)) + g('bd-rice', grains(a))))
    a.add(path('M0 612H400V820H0Z', a.lin('#BC4A30', '#8E2C1B')), rect(0, 606, 400, 9, HALDI), at(200, 742, f'<g transform="scale(1 .42)">{aipan(a, 186)}</g>'), line('M0 628H400', '#FFF6E6', 1.6, dash='2 8'))
    a.add(at(64, 690, shadow(40, 8) + at(-12, 0, paan(a, 58), r=-26) + at(10, 2, paan(a, 58), r=20) + at(-6, -10, supari(a)) + at(8, -7, supari(a)) + at(0, -14, supari(a))), at(336, 676, shadow(28, 7) + at(0, -22, gola(a, 27))))
    a.add(at(200, 712, ell(0, 14, 100, 20, '#4a1408', o=.4)), g('bd-thali', at(200, 704, thali_side(a, 184))))
    a.add(g('bd-hand', at(200, 382, hand(a), r=-38)))
def cover(a):
    a.add(rect(0, 0, 400, 480, a.lin('#BC4A30', '#9E3520')), at(200, 240, aipan(a, 226)), *(at(x, y, aipan(a, 44)) for x, y in ((14, 14), (386, 14), (14, 466), (386, 466))))
    a.add(circ(206, 250, 172, '#4a1408', o=.35), circ(200, 240, 170, a.lin('#FCE28A', '#C98B22', '#F6D36B', '#A8701A', a=50)), circ(200, 240, 158, a.lin('#C98B22', '#F4CF68', a=50)), circ(200, 240, 152, a.rad('#FBE08C', '#E2A93A')), circ(200, 240, 140, 'none', stroke='#C98B22', sw=1.4, dash='2 6'))
    bowl = lambda x, y, r, c1, c2, extra='': at(x, y, circ(3, 5, r, '#5a2408', o=.35) + circ(0, 0, r, a.lin('#FFF1B0', '#B8791F', a=50)) + circ(0, 0, r * .86, c2) + circ(-r * .06, -r * .06, r * .7, c1) + extra)
    r = random.Random(4)
    a.add(at(110, 176, paan(a, 78), r=-150), at(140, 160, paan(a, 78), r=178), at(118, 198, supari(a), s=1.3), at(140, 190, supari(a), s=1.3), at(128, 212, supari(a), s=1.3))
    a.add(bowl(200, 144, 38, ROLI, '#8E0F28', circ(-8, -10, 9, '#E8485E', o=.7)), bowl(276, 192, 40, '#FFFBEA', '#E4D6B0', ''.join(at(r.uniform(-24, 24), r.uniform(-24, 24), grain(a, 1.2), r=r.randint(0, 180)) for _ in range(26))))
    a.add(at(284, 296, gola(a, 42)), *(at(x, y, circ(2, 4, 22, '#5a2408', o=.3) + laddoo(a, 22)) for x, y in ((112, 290), (152, 322), (112, 338), (158, 280), (196, 350))))
    a.add(at(206, 240, circ(3, 5, 34, '#5a2408', o=.35) + path('M-34 4A34 34 0 1 1 30 14L46 26Q30 30 16 28A34 34 0 0 1-34 4Z', a.lin('#D9803F', '#8A3D16')) + circ(-2, 0, 24, '#E8B04A') + line('M0 0Q20 10 36 21', '#FFFDF0', 4) + at(40, 24, glow(a, 46) + at(0, 4, flame(34)))), at(240, 356, marigold(a, 18)), at(268, 350, a.sym(rose(a, 15))))
a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg')
a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
a = Art(220, 44); a.add(line('M8 24H84M136 24H212', '#C9476E', 1.6), *(at(x, 24, a.sym(ring(8, 0, petal(9, 3, 'none', stroke='#A63A24', sw=1.4)) + circ(0, 0, 1.8, '#A63A24'))) for x in (40, 68, 152, 180)), at(110, 24, circ(0, 0, 19, HALDI) + circ(0, 0, 15.5, '#FBE08C') + at(0, 1, tilak(), s=.72) + at(0, 1, grains(a), s=.72))); a.save(OUT + 'divider.svg')
