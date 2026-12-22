"""Science exhibition (science-exhibition-001): hold to heat the flask; steam runs through the coloured glass, spins a turbine and lights the bulb."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/science-exhibition-001/assets/')
CY, MG, YE, GR, OR, WH = '#35E0F2', '#FF5FB8', '#FFD93B', '#6BEF8F', '#FF9A3D', '#EAF4FF'
def wall(a, W, H, bench):
    a.add(rect(0, 0, W, H, a.lin('#12225A', '#1B3A86', '#234A9C')), rect(0, 0, W, bench, a.tile(20, 20, line('M20 0H0V20', '#8FB4FF', .7, o=.16))))
def glassp(d, a, o=.1): return path(d, '#fff', fo=o, stroke=WH, sw=2.6, join='round')
def txt(x, y, t, s, c=WH, o=.55, r=0): return f'<text transform="translate({x} {y}) rotate({r})" text-anchor="middle" font-family="Trebuchet MS,Verdana,Arial,sans-serif" font-weight="700" font-size="{s}" fill="{c}" opacity="{o}">{t}</text>'
def bubs(cls, pts, c='#fff'): return g(cls, *(f'<g class="lb-b" style="--d:{i*37%100/100}">' + circ(x, y, r, c, fo=.35, stroke='#fff', sw=1.2) + '</g>' for i, (x, y, r) in enumerate(pts)))
def tube(d, c): return line(d, WH, 13, o=.8) + line(d, '#1B3A86', 9) + line(d, '#fff', 9, o=.1), line(d, c, 8)
def bulb(a, r=36):   # glass centre (0,0); base below
    o = path(f'M{-r*.42} {r*.86}C{-r*.5} {r*.5} {-r} {r*.4} {-r} {-r*.12}A{r} {r} 0 0 1 {r} {-r*.12}C{r} {r*.4} {r*.5} {r*.5} {r*.42} {r*.86}Z', '#C9DBF5', fo=.28, stroke=WH, sw=2.6)
    o += g('lb-on', path(f'M{-r*.42} {r*.86}C{-r*.5} {r*.5} {-r} {r*.4} {-r} {-r*.12}A{r} {r} 0 0 1 {r} {-r*.12}C{r} {r*.4} {r*.5} {r*.5} {r*.42} {r*.86}Z', a.rad(('#FFFDE8', 0), ('#FFE873', .6), ('#FFC21F', 1)), stroke='#FFF6C8', sw=2.6))
    o += line(f'M{-r*.2} {r*.84}L{-r*.3} {r*.1}L{-r*.12} {-r*.12}L0 {r*.08}L{r*.12} {-r*.12}L{r*.3} {r*.1}L{r*.2} {r*.84}', '#E0713A', 2)
    o += ell(-r * .5, -r * .4, r * .14, r * .26, '#fff', o=.7, t=f'rotate(28 {-r*.5:.1f} {-r*.4:.1f})')
    m = a.lin('#6E7F9E', '#E8EFFA', '#8091B0', a=0); return o + ''.join(rect(-r * .44, r * (.86 + .17 * i), r * .88, r * .15, m, 3) for i in range(3))
def turbine(a, r=36):
    o = circ(0, 0, r + 7, '#0D1A48') + circ(0, 0, r + 7, 'none', stroke='#9DB8E8', sw=4) + ''.join(circ(*pt(r + 7, 45 + i * 90), 3, '#fff') for i in range(4))
    return o + g('lb-wheel', circ(0, 0, r, '#fff', fo=.04), ring(6, 0, path(f'M0 0C{-r*.1} {-r*.5} {r*.2} {-r*.95} {r*.55} {-r*.78}C{r*.42} {-r*.5} {r*.3} {-r*.25} 0 0Z', a.lin('#FFE873', '#FF9A3D'))), circ(0, 0, 6, '#fff'))
def burner(a): return rect(-26, -9, 52, 9, '#8FA6CE', 4) + rect(-8, -34, 16, 27, a.lin('#6E7F9E', '#E8EFFA', '#6E7F9E', a=0), 2) + circ(0, -20, 4, '#FF5FB8') + line('M8 -14C34 -14 30 -2 56 -2', '#FF9A3D', 5)
def flame_(): return path('M0 0C-14 -4 -13 -20 0 -40C13 -20 14 -4 0 0Z', '#3BA7FF') + path('M0 0C-8 -3 -8 -13 0 -26C8 -13 8 -3 0 0Z', '#C8F4FF')
def ttube(a, x, y, h, c, lvl): return at(x, y, path(f'M-10 {-h}V-10A10 10 0 0 0 10 -10V{-h}', '#fff', fo=.1) + path(f'M-10 {-h*lvl}V-10A10 10 0 0 0 10 -10V{-h*lvl}Z', c) + path(f'M-10 {-h}V-10A10 10 0 0 0 10 -10V{-h}', 'none', stroke=WH, sw=2.4) + rect(-13, -h - 3, 26, 5, WH, 2.5) + rect(-6, -h * lvl + 6, 3, h * lvl - 18, '#fff', 1.5, o=.6))
def sprout(a): return line('M0 0C0 -14 2 -20 0 -34', '#4FBF6A', 3) + at(0, -30, leaf(24, 9, '#7BE495', '#3BA45B'), r=-58) + at(0, -32, leaf(26, 9, '#7BE495', '#3BA45B'), r=52)
def atom(r, c=('#35E0F2', '#FF5FB8', '#FFD93B')): return ''.join(at(0, 0, ell(0, 0, r, r * .36, 'none', stroke=k, sw=2.4) + circ(r * .7, r * .257, r * .1, k), r=i * 60) for i, k in enumerate(c)) + circ(0, 0, r * .17, '#FF9A3D') + circ(-r * .05, -r * .05, r * .06, '#fff')
def scene(a):
    wall(a, 400, 820, 676)
    for t in ((58, 246, 'H₂O', 21, CY, .7, -8), (342, 236, 'E = mc²', 18, YE, .75, 6), (66, 214, 'π', 0, MG, 0, 0)):
        if t[3]: a.add(txt(*t))
    a.add(g('lb-glow', at(200, 280, glow(a, 170, '#FFC857', .55))))
    a.add(g('lb-rays', at(200, 280, ring(14, 58, rect(-2, -17, 4, 17, '#FFE873', 2)))))
    # shelf
    a.add(rect(34, 366, 332, 10, '#0a1440', 3, o=.35), rect(30, 358, 340, 11, a.lin('#FFFFFF', '#C9D8F2'), 3), path('M60 369L60 388L76 369ZM340 369L340 388L324 369Z', '#9DB8E8'))
    a.add(at(88, 316, g('lb-atom', atom(34))), rect(84, 344, 8, 14, '#C9D8F2'), rect(72, 353, 32, 6, '#C9D8F2', 2))
    a.add(at(318, 358, path('M-20 -34V-4Q-20 0 -16 0H16Q20 0 20 -4V-34', '#fff', fo=.12) + path('M-20 -14V-4Q-20 0 -16 0H16Q20 0 20 -4V-14Z', '#8A5A3A') + at(0, -13, sprout(a), s=1.2) + path('M-20 -34V-4Q-20 0 -16 0H16Q20 0 20 -4V-34', 'none', stroke=WH, sw=2.4) + line('M8 -30H18M10 -23H18', WH, 1.6)))
    a.add(rect(176, 339, 48, 20, a.lin('#FF5FB8', '#C42C82'), 5), at(200, 280, bulb(a, 36)))
    # wires from the turbine to the bulb
    a.add(line('M312 392V376C312 350 262 372 224 350', '#FF6B5E', 3.4), line('M322 394V382C322 340 262 360 224 344', '#2B2F55', 3.4))
    # glass path
    segs = [('M92 478V428Q92 412 108 412H184Q200 412 200 426', CY)]
    coil = 'M200 426' + ''.join(f'C{200+s*44} {430+i*22} {200+s*44} {446+i*22} 200 {448+i*22}' for i, s in enumerate((1, -1, 1, -1, 1))) + 'V584'
    segs += [(coil, '#8C7BFF'), ('M222 596V572Q222 560 234 560H248Q260 560 260 548V436Q260 420 276 420', MG)]
    B, F = zip(*(tube(d, c) for d, c in segs)); a.add(*B, *(g(f'lb-s lb-s{i}', f) for i, f in enumerate(F)))
    a.add(at(314, 420, turbine(a, 35)))
    # bench
    a.add(rect(0, 676, 400, 144, a.lin('#0F1C4E', '#16286A')), rect(0, 672, 400, 14, a.lin('#5FE6D6', '#2BB9B0')), rect(0, 686, 400, 8, '#070F33', o=.4))
    for x in (24, 214): a.add(rect(x, 708, 162, 90, '#1D3580', 8), rect(x + 56, 722, 50, 7, '#9DB8E8', 3.5))
    # round flask on its stand
    a.add(at(92, 672, burner(a)), at(92, 638, g('lb-flame', flame_())))
    a.add(line('M44 614H140M50 614L42 672M134 614L142 672', '#C9D8F2', 4), rect(58, 609, 68, 5, '#9DB8E8', 2))
    fl = 'M80 486V506A53 53 0 1 0 104 506V486'
    a.add(glassp(fl, a), path('M42 548A53 53 0 1 0 142 548Q118 541 92 548T42 548Z', a.lin('#7DF3FF', '#17B4DE')), bubs('lb-bub', [(72, 590, 5), (92, 598, 7), (112, 588, 5), (84, 578, 4), (104, 600, 4)]), path('M52 542A44 44 0 0 1 66 522', 'none', stroke='#fff', sw=5, cap='round', o=.75), rect(75, 478, 34, 11, '#FF9A3D', 4))
    # conical flask
    a.add(glassp('M186 590V612L152 662Q148 672 158 672H254Q264 672 260 662L234 612V590', a), path('M168 640L154 661Q150 670 159 670H253Q262 670 258 661L247 640Q228 634 207 640T168 640Z', a.lin('#FF9AD6', '#E03594')), bubs('lb-bub', [(184, 660, 5), (206, 664, 6), (232, 660, 5), (218, 652, 4)]), rect(180, 582, 60, 11, '#FF9A3D', 4), line('M172 654L186 630', '#fff', 4, o=.7))
    # rack of test tubes
    a.add(rect(284, 664, 92, 9, '#F2C48B', 3), rect(288, 588, 7, 80, '#D99A55', 2), rect(366, 588, 7, 80, '#D99A55', 2))
    for x, c, l in ((308, GR, .5), (331, YE, .68), (354, OR, .4)): a.add(ttube(a, x, 662, 92, c, l))
    a.add(bubs('lb-bub', [(308, 648, 3.4), (331, 646, 3.4), (331, 630, 2.6), (354, 648, 3.4)]), rect(284, 604, 92, 10, a.lin('#F2C48B', '#D99A55'), 3))
def planets(a, W, xs):   # a paper solar-system mobile hung from the top edge
    o = ''
    for x, y, r, c, kind in xs:
        o += line(f'M{x} 0V{y-r}', '#9DB8E8', 1.2) + circ(x, y, r, a.rad(c[0], c[1], cx=.35, cy=.3, r=.8))
        if kind == 'ring': o += ell(x, y, r * 1.75, r * .42, 'none', stroke='#FFE1A8', sw=3, t=f'rotate(-16 {x} {y})') + path(f'M{x-r} {y}A{r} {r} 0 0 1 {x+r} {y}Z', c[0], t=f'rotate(-16 {x} {y})')
        if kind == 'band': o += line(f'M{x-r*.86} {y-r*.3}Q{x} {y-r*.05} {x+r*.86} {y-r*.3}M{x-r*.92} {y+r*.2}Q{x} {y+r*.5} {x+r*.92} {y+r*.2}', '#fff', r * .14, o=.5)
        if kind == 'earth': o += path(f'M{x-r*.6} {y-r*.3}q{r*.4} {-r*.4} {r*.7} 0t{-r*.2} {r*.5}t{-r*.5} {-r*.5}M{x+r*.2} {y+r*.35}q{r*.4} {-r*.2} {r*.4} {r*.1}t{-r*.4} {r*.2}Z', '#6BEF8F')
    return o
def volcano(a): return path('M-62 0C-34 -14 -26 -62 -18 -84H18C26 -62 34 -14 62 0Z', a.lin('#B9764A', '#7A4528')) + path('M-18 -84C-20 -66 -30 -58 -24 -44C-20 -36 -12 -44 -11 -56C-9 -40 -8 -20 0 -20S6 -46 9 -56C12 -36 24 -34 22 -50C21 -64 20 -70 18 -84Z', '#FF6B3D') + ell(0, -84, 18, 5, '#FFB03B') + ''.join(circ(x, y, r, c) for x, y, r, c in ((-8, -100, 9, '#FF8A3D'), (8, -104, 11, '#FFB03B'), (0, -120, 9, '#FFD93B'), (-20, -116, 5, '#FF6B3D'), (22, -124, 5, '#FF8A3D'), (4, -138, 4, '#FF6B3D'))) + rect(-70, -4, 140, 8, '#6BEF8F', 3)
def robot(a):
    m = a.lin('#F4F9FF', '#B8CCEE', a=0); o = rect(-20, -14, 14, 14, '#7E97C6', 3) + rect(6, -14, 14, 14, '#7E97C6', 3) + rect(-28, -62, 56, 50, m, 8) + rect(-22, -104, 44, 36, m, 9) + rect(-5, -69, 10, 8, '#7E97C6')
    o += rect(-16, -96, 32, 18, '#14245C', 7) + circ(-7, -87, 4, CY) + circ(7, -87, 4, CY) + line('M0 -104V-118', '#7E97C6', 2.6) + circ(0, -120, 5, MG) + rect(-18, -52, 36, 20, '#14245C', 4) + line('M-14 -42H-7L-3 -48L3 -36L7 -42H14', GR, 2.2) + ''.join(circ(x, -22, 3.4, c) for x, c in ((-12, MG), (0, YE), (12, GR)))
    return o + line('M-28 -52Q-46 -48 -44 -28', '#7E97C6', 6) + line('M28 -52Q48 -58 46 -80', '#7E97C6', 6) + circ(-44, -26, 6, MG) + circ(46, -83, 6, MG)
def lemon(a):   # two lemons in a row light a small lamp
    f = a.rad('#FFF07A', '#F2B705', cx=.35, cy=.3, r=.8); one = lambda x: ell(x, -13, 20, 14, f) + path(f'M{x+18} -16l7 3l-7 4Z', '#F2B705') + rect(x - 11, -36, 5, 19, '#D98236', 1) + rect(x + 5, -36, 5, 19, '#C5D3E8', 1)
    return line('M-14 -36C-14 -50 10 -50 10 -36M-30 -36C-34 -64 -8 -58 -5 -72M31 -36C34 -64 8 -58 5 -72', '#FF6B5E', 2.2) + one(-21) + one(21) + at(0, -88, glow(a, 34, '#FFE36B', .9) + circ(0, 0, 12, '#FFE873', stroke='#fff', sw=2) + rect(-6, 10, 12, 8, '#B8C7DD', 2))
def windmill(a): return path('M-5 0L-2 -84H2L5 0Z', WH) + at(0, -86, ring(3, 0, path('M0 0C-8 -14 -6 -34 0 -46C5 -34 5 -14 0 0Z', '#fff')) + circ(0, 0, 5, CY)) + rect(-16, -5, 32, 6, GR, 3)
def table(a, W, y, H): return rect(0, y, W, H - y, a.lin('#0F1C4E', '#122257')) + rect(0, y - 5, W, 14, a.lin('#5FE6D6', '#2BB9B0')) + rect(0, y + 9, W, 7, '#070F33', o=.4)
def cover(a):
    a.add(rect(0, 0, 400, 820, a.lin('#12225A', '#17307A', '#234A9C')), rect(0, 0, 400, 760, a.tile(20, 20, line('M20 0H0V20', '#8FB4FF', .7, o=.12))))
    a.add(planets(a, 400, ((40, 66, 17, ('#FFC58A', '#E0713A'), 'band'), (96, 34, 9, ('#FF9AD6', '#C42C82'), ''), (318, 44, 13, ('#8FE3FF', '#2476D6'), 'earth'), (366, 88, 14, ('#FFE9A8', '#E8A33A'), 'ring'))))
    a.add(at(200, 742, glow(a, 210, '#4F8BFF', .5)), table(a, 400, 764, 820))
    a.add(at(82, 756, volcano(a), s=.98), at(192, 760, robot(a), s=1.02), at(281, 760, lemon(a), s=.98), at(342, 760, windmill(a), s=1.05))
def wide(a):
    a.add(rect(0, 0, 1440, 900, a.lin('#12225A', '#17307A', '#234A9C')), rect(0, 0, 1440, 780, a.tile(30, 30, line('M30 0H0V30', '#8FB4FF', .9, o=.12))))
    a.add(at(360, 520, glow(a, 460, '#4F8BFF', .5)))
    a.add(planets(a, 1440, ((90, 150, 36, ('#FFC58A', '#E0713A'), 'band'), (220, 84, 18, ('#FF9AD6', '#C42C82'), ''), (360, 210, 60, ('#FFE873', '#FF9A3D'), ''), (520, 110, 28, ('#8FE3FF', '#2476D6'), 'earth'), (640, 220, 30, ('#FFE9A8', '#E8A33A'), 'ring'), (1330, 80, 20, ('#B9A8FF', '#6A4FD8'), 'band'))))
    a.add(table(a, 1440, 786, 900), at(150, 780, volcano(a), s=2.1), at(385, 784, robot(a), s=2.35), at(580, 782, lemon(a), s=1.8), at(700, 784, windmill(a), s=2.4))
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for n, f, w, h in (('scene', scene, 400, 820), ('cover', cover, 400, 820), ('wide', wide, 1440, 900)): a = Art(w, h); f(a); a.save(OUT + n + '.svg')
    a = Art(240, 48); N = '#17307A'; a.add(line('M6 34H84M156 34H234', '#2BB9B0', 2.4), at(120, 44, path('M-9 -40V-24L-24 -4Q-26 0 -22 0H22Q26 0 24 -4L9 -24V-40', '#fff', stroke=N, sw=2.6, join='round') + path('M-17 -13L-23 -4Q-24 -1.4 -21 -1.4H21Q24 -1.4 23 -4L17 -13Z', MG) + line('M-12 -40H12', N, 3) + circ(-5, -18, 2.4, CY) + circ(4, -22, 3, YE)), *(circ(x, 34, r, c, stroke=N, sw=1.6) for x, r, c in ((84, 5, CY), (156, 5, YE), (62, 3, MG), (178, 3, GR)))); a.save(OUT + 'divider.svg')
