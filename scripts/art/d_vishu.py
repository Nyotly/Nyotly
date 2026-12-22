"""Vishu (vishu-001): the Vishukkani. Eyes, drawn like a Kerala mural and closed, open on the uruli, konna, valkannadi and lamps at dawn."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/vishu-001/assets/'); os.makedirs(OUT, exist_ok=True)
BR = ('#6E430F', '#F9DC84', '#C08A2A', '#6B400C')
def konna_fl(a, r=9):   # one kanikkonna flower (Cassia fistula): five round petals, long curved stamens
    f = a.rad(('#F2B200', 0), ('#FFDB3A', .6), ('#FFF08A', 1), cy=.9, r=.95)
    return a.sym(ring(5, 0, path(f'M0 0C{-r*.75} {-r*.3} {-r*.62} {-r*1.02} 0 {-r}C{r*.62} {-r*1.02} {r*.75} {-r*.3} 0 0Z', f, stroke='#D99A00', sw=.4)) + ''.join(line(f'M0 0Q{r*x} {r*.1} {r*x*1.5} {-r*.42}', '#C97F00', r * .07) + circ(r * x * 1.5, -r * .42, r * .09, '#8A5200') for x in (-.4, -.16, .14, .36)))
def konna(a, l=150, n=15, seed=1, w=17):   # a hanging bunch: open flowers above, round buds at the tip
    r = random.Random(seed); o = line(f'M0 0Q{w*.2} {l*.5} 0 {l}', '#8A9A2E', 1.5)
    for i in range(n):
        t = i / n; y = l * (.03 + t * .74); s = 1 - .5 * t; x = (-1) ** i * w * s * r.uniform(.35, 1)
        o += line(f'M0 {y-4:.1f}L{x:.1f} {y:.1f}', '#9DAA3A', .8) + at(x, y, konna_fl(a), s=round(1.12 * s + .12, 2), r=r.randint(0, 71))
    for i in range(9): t = i / 9; y = l * (.76 + t * .24); x = (-1) ** i * w * .42 * (1 - t); o += circ(x, y, 3.1 - 1.7 * t, '#F2C81E' if i < 6 else '#B9BE3A')
    return o
def konna_leaf(a, s=1): return ''.join(at(0, 0, leaf(46 * s, 11 * s, '#3F7A2E', '#23501D'), r=d) for d in (110, 150, 205, 250))
def lamp(a, h=190):   # nilavilakku: broad foot, turned stem, round oil dish with five wicks, tall finial. Stands on (0,0)
    b = a.lin(*BR, a=0); k = h / 100; P = lambda d: at(0, 0, path(d, b), s=k)
    o = shadow(h * .22, h * .035, .45) + P('M-20 0Q-20-4-9-7Q-4-9-3-15H3Q4-9 9-7Q20-4 20 0Z') + P('M-2.4-14H2.4L2-62H-2Z') + ''.join(at(0, -h * y, ell(0, 0, h * r, h * .02, b)) for y, r in ((.15, .055), (.22, .035), (.31, .055), (.35, .04), (.46, .04), (.55, .055), (.59, .035)))
    o += P('M-17-68Q-14-60 0-59Q14-60 17-68Z') + ell(0, -h * .68, h * .172, h * .032, '#4A2A08') + ell(0, -h * .678, h * .14, h * .02, '#A8701A') + P('M-2-68Q-3-78 0-80Q3-78 2-68Z') + P('M-4-82Q0-90 0-97Q0-90 4-82Q0-77-4-82Z')
    return o + g('flame', at(0, -h * .7, glow(a, h * .36, '#FFC24A', .55)), *(at(h * x, -h * y, flame(h * f)) for x, y, f in ((-.155, .69, .1), (.155, .69, .1), (-.085, .665, .12), (.085, .665, .12), (0, .655, .13))))
def mirror(a, h=120):   # valkannadi: oval metal mirror with a pierced border and a long handle; stands on (0,0)
    b = a.lin(*BR, a=0); w = h * .27; cy = -h * .66
    return path(f'M-4 0L-3 {-h*.36}H3L4 0Z', b) + ''.join(ell(0, -h * y, 7, 2.6, b) for y in (.08, .2, .33)) + ring_ov(24, w * 1.17, h * .36, cy, lambda: circ(0, 0, 3.4, '#F6D36B', stroke='#6B400C', sw=.6)) + ell(0, cy, w * 1.12, h * .335, b, stroke='#6B400C', sw=1) + ell(0, cy, w * .92, h * .285, '#7A4C0E') + ell(0, cy, w * .86, h * .27, a.lin('#FFF6D8', '#D9E1DB', '#8FA6A6', a=60)) + path(f'M{-w*.5} {cy-h*.1}Q{-w*.1} {cy-h*.24} {w*.42} {cy-h*.17}', 'none', stroke='#fff', sw=3, so=.75, cap='round') + path(f'M-5 {cy-h*.33}Q0 {cy-h*.47} 5 {cy-h*.33}Z', b)
def ring_ov(n, rx, ry, cy, f): return ''.join(at(math.cos(math.tau * i / n) * rx, cy + math.sin(math.tau * i / n) * ry, f()) for i in range(n))
def cloth_fan(a, w=120, h=78, n=9):   # kasavu mundu pleated into a fan, standing on (0,0)
    o = ''
    for i in range(n):
        d0, d1 = -62 + 124 * i / n, -62 + 124 * (i + 1) / n; (x0, y0), (x1, y1) = pt(h, d0 - 90), pt(h, d1 - 90); q = h * 1.03; (mx, my) = pt(q, (d0 + d1) / 2 - 90)
        o += path(f'M0 0L{x0:.1f} {y0:.1f}L{mx:.1f} {my:.1f}Z', '#FFF9EA') + path(f'M0 0L{mx:.1f} {my:.1f}L{x1:.1f} {y1:.1f}Z', '#E4D3B2')
        o += path(f'M{x0:.1f} {y0:.1f}L{mx:.1f} {my:.1f}L{mx*.84:.1f} {my*.84:.1f}L{x0*.84:.1f} {y0*.84:.1f}Z', '#F0B92F') + path(f'M{mx:.1f} {my:.1f}L{x1:.1f} {y1:.1f}L{x1*.84:.1f} {y1*.84:.1f}L{mx*.84:.1f} {my*.84:.1f}Z', '#BF8416')
    return o
def cucumber(a, l=130):   # kani vellari, the golden cucumber, lying down
    o = path(f'M{-l*.5} 0C{-l*.5} {-l*.24} {-l*.2} {-l*.25} 0 {-l*.24}C{l*.26} {-l*.23} {l*.5} {-l*.18} {l*.52} 0C{l*.5} {l*.17} {l*.2} {l*.2} 0 {l*.2}C{-l*.3} {l*.2} {-l*.5} {l*.18} {-l*.5} 0Z', a.lin('#FFD84A', '#F5A41B', '#B8620C'))
    o += ''.join(path(f'M{-l*.48} {y*l*.05}Q0 {y*l*.42-l*.02} {l*.5} {y*l*.04}', 'none', stroke='#FFF0A0', sw=w_, so=.75, dash=d) for y, w_, d in ((-.42, 2.4, '16 3 7 4'), (-.18, 3, '9 4 20 3'), (.08, 2.6, '13 5 5 3'), (.3, 2, '7 5 14 4')))
    return o + path(f'M{l*.5} -3q7 -1 10 -7l3 2q-3 9 -12 10Z', '#6F7A2E') + ell(-l * .12, -l * .15, l * .14, l * .025, '#fff', o=.5)
def nut_half(a, r=30):   # half a coconut, open side up and towards us
    return path(f'M{-r} 0C{-r} {r*1.05} {r} {r*1.05} {r} 0Z', a.lin('#8A5730', '#3E210D')) + ''.join(line(f'M{-r*.86+i*r*.19:.1f} {r*.24+ (r*.4 - abs(i-4.5)*r*.08):.1f}l{r*.07} {r*.14}', '#B98350', .9) for i in range(10)) + ell(0, 0, r, r * .42, '#6B3F1C') + ell(0, 0, r * .92, r * .37, '#FFFDF4') + ell(0, r * .03, r * .66, r * .24, a.lin('#D8CDB4', '#F6F0DF'))
def mango(a, r=24, c=('#FFD04A', '#F08A1E', '#7FA03A')): return path(f'M0 {-r}C{r*.8} {-r*1.05} {r*1.05} {r*.1} {r*.5} {r*.72}C{r*.1} {r*1.1} {-r*.9} {r*.8} {-r*.86} {-r*.05}C{-r*.84} {-r*.6} {-r*.5} {-r*.96} 0 {-r}Z', a.rad(c[0], c[1], c[2], cx=.4, cy=.35, r=.8)) + line(f'M0 {-r}q2 -6 6 -8', '#5B3A1C', 2) + ell(-r * .3, -r * .4, r * .13, r * .26, '#fff', o=.4, t=f'rotate(24 {-r*.3:.1f} {-r*.4:.1f})')
def jackfruit(a, l=84):
    r = random.Random(3); f = a.rad('#C9C04A', '#8A9130', '#55601E', cx=.4, cy=.3, r=.8); sh = f'M{-l*.5} 0C{-l*.5} {-l*.42} {-l*.1} {-l*.42} {l*.12} {-l*.36}C{l*.5} {-l*.3} {l*.54} {l*.24} {l*.14} {l*.34}C{-l*.2} {l*.42} {-l*.5} {l*.34} {-l*.5} 0Z'
    return path(sh, f) + f'<g clip-path="{a.clip(path(sh))}">' + ''.join(at(-l * .52 + (i + (j % 2) * .5) * l * .085, -l * .4 + j * l * .07, a.sym(path(f'M-3 2L0 -3L3 2Z', '#E2DB7A', o=.8) + path('M-3 2L0 4L3 2Z', '#4A5518', o=.55))) for i in range(13) for j in range(12)) + '</g>' + line(f'M{-l*.48} {-l*.06}q-9 -6 -16 -16', '#6B4A1E', 5)
def betel(a, n=4): return ''.join(at(0, 0, path('M0 0C-20 -8 -22 -34 0 -50C22 -34 20 -8 0 0Z', a.lin('#7DB04A', '#3F7A2E')) + line('M0 0V-44M0 -10Q-10 -18 -14 -30M0 -10Q10 -18 14 -30', '#CDE39A', .9, o=.8), r=-54 + i * 26) for i in range(n))
def coin(a, r=9): return a.sym(circ(0, 0, r, a.lin('#FFE68A', '#C98B22'), stroke='#8A5A12', sw=.7) + circ(0, 0, r * .74, 'none', stroke='#9A6A16', sw=.8) + ring(6, 0, petal(r * .56, r * .16, '#9A6A16')))
def grantha(a, w=92):   # palm-leaf book tied with a red cord
    return ''.join(rect(-w / 2 + i % 2, -5 - i * 4, w, 3.4, '#E2BE7A' if i % 2 else '#C99A52', 1) for i in range(5)) + rect(-w / 2 - 3, 0, w + 6, 6, '#7A3414', 2) + rect(-w / 2 - 3, -28, w + 6, 6, '#8E4A1C', 2) + rect(-w * .16, -28, 5, 34, '#C3272B') + rect(w * .13, -28, 5, 34, '#C3272B')
def uruli(a, w=290, part='all'):   # wide bell-metal vessel, rim centre at (0,0)
    b = a.lin(*BR, '#E0B04A', '#6B400C', a=0); h = w * .3
    back = ell(0, 0, w * .5, w * .1, b) + ell(0, 1, w * .455, w * .078, '#3E2208')
    front = path(f'M{-w*.5} 0C{-w*.5} {w*.13} {w*.5} {w*.13} {w*.5} 0L{w*.485} {w*.05}C{w*.45} {h*.75} {w*.3} {h} 0 {h}C{-w*.3} {h} {-w*.45} {h*.75} {-w*.485} {w*.05}Z', b)
    front += path(f'M{-w*.49} {w*.035}C{-w*.46} {w*.155} {w*.46} {w*.155} {w*.49} {w*.035}', 'none', stroke='#7A4C0E', sw=1.6, so=.7) + path(f'M{-w*.44} {w*.13}C{-w*.3} {w*.22} {w*.3} {w*.22} {w*.44} {w*.13}', 'none', stroke='#FFF0B8', sw=2.4, so=.35)
    return {'back': back, 'front': front}.get(part, back + front)
def kani(a, s=1):   # the whole arrangement; the rim of the uruli is at (0,0)
    o = at(0, 96, shadow(170, 18, .5)) + uruli(a, 300, 'back') + ell(0, -4, 130, 26, '#F6EBD2') + ''.join(ell(random.Random(i).uniform(-120, 120), random.Random(i + 99).uniform(-14, 10), 3, 1.3, '#FFFDF4' if i % 2 else '#D9C49A') for i in range(70))
    o += at(-78, -24, betel(a), r=-16) + at(98, -34, jackfruit(a, 92)) + at(4, -20, cloth_fan(a, h=96)) + at(4, -24, mirror(a, 150)) + at(-100, -28, mango(a, 25)) + at(-70, -14, mango(a, 22, ('#FFE27A', '#F2A71B', '#D96A1E')), r=12)
    o += at(20, 0, cucumber(a, 132), r=-5) + at(-84, 12, nut_half(a, 33)) + at(108, 6, nut_half(a, 30)) + ''.join(at(x, y, coin(a), s=.9) for x, y in ((-40, 28), (-26, 33), (-33, 22), (62, 30), (76, 26)))
    o += line('M-46 30C-10 44 26 18 56 34', '#7A4C0E', 3.6) + line('M-46 30C-10 44 26 18 56 34', '#FFDD6B', 2.6, dash='.2 3.6')
    return o + uruli(a, 300, 'front') + ''.join(at(x, y, konna_fl(a), s=q, r=r) for x, y, q, r in ((-132, 10, 1.3, 0), (-118, 19, 1.1, 30), (-140, 22, .9, 50), (138, 14, 1.2, 10), (124, 22, 1, 44), (-6, 38, 1, 20), (10, 41, 1.15, 60)))
def wall(a, w, h, seed=2):   # dark teak boards with a carved frieze
    r = random.Random(seed); o = rect(0, 0, w, h, a.lin('#24110A', '#3E1E10', '#5A2E16')); n = int(w / 57) + 1
    for i in range(n): x = i * 57; o += rect(x, 0, 57, h, '#7A4220', o=r.uniform(.02, .16)) + rect(x, 0, 1.6, h, '#140804') + ''.join(path(f'M{x+q:.0f} 0Q{x+q+r.uniform(-9,9):.0f} {h*.5:.0f} {x+q+r.uniform(-4,4):.0f} {h}', 'none', stroke='#A8642E', sw=.7, so=.22) for q in (13, 25, 40))
    return o
def carved(a, w, y):   # carved beam with lotus roundels
    b = a.lin('#8A4E22', '#4A240F'); o = rect(0, y, w, 34, b) + rect(0, y, w, 3, '#C98B4A') + rect(0, y + 31, w, 3, '#2A1208')
    return o + ''.join(at(x, y + 17, a.sym(circ(0, 0, 12, '#3A1A0A') + ring(8, 0, petal(11, 4, '#B8743A')) + circ(0, 0, 3, '#E0A860'))) + at(x + 28, y + 17, a.sym(path('M-9 0L0 -9L9 0L0 9Z', '#3A1A0A') + path('M-5 0L0 -5L5 0L0 5Z', '#B8743A'))) for x in range(22, w, 57))
def table(a, w, y, h):   # low wooden peetham covered with a kasavu cloth
    o = rect(0, y, w, h, a.lin('#3A1B0D', '#1C0B05')) + rect(0, y, w, 3, '#8A4E22')
    c = a.lin('#FFFBEF', '#EADBBB'); x0, x1 = w / 2 - 186, w / 2 + 186
    return o + path(f'M{x0+16} {y-22}H{x1-16}L{x1} {y+26}H{x0}Z', c) + path(f'M{x0} {y+26}H{x1}V{y+64}H{x0}Z', a.lin('#F1E3C6', '#CDB88C')) + rect(x0, y + 44, 372, 12, a.lin('#FFDD6B', '#C98B22')) + rect(x0, y + 40, 372, 2, '#D9A93A') + ''.join(rect(x0 + i * 31, y + 26, 1.4, 38, '#B79E6E', o=.5) for i in range(1, 12))
def lids(a):   # closed eye, drawn full screen in the line of a Kerala mural: brow, crease, thick kohl, lashes
    seam = 'M-20 452C90 500 310 500 420 452'; gold, skin = '#E8A92E', a.lin('#3A120A', '#6E2413', '#8A3118')
    up = path('M-20 -40H420V452C310 500 90 500 -20 452Z', skin); lo = path('M-20 452C90 500 310 500 420 452V880H-20Z', a.lin('#7A2A15', '#4A170C', '#2C0D07'))
    dots = a.tile(26, 26, circ(13, 13, 1.1, '#F2B632', o=.22) + circ(0, 0, 1.1, '#F2B632', o=.22) + circ(26, 0, 1.1, '#F2B632', o=.22) + circ(0, 26, 1.1, '#F2B632', o=.22) + circ(26, 26, 1.1, '#F2B632', o=.22))
    up += path('M-20 -40H420V452C310 500 90 500 -20 452Z', dots)
    up += path('M22 300C90 214 300 206 384 286C306 244 110 246 22 300Z', '#1C0704') + line('M20 306C96 250 306 246 388 294', gold, 2) + line('M8 392C100 330 300 330 392 392', '#2A0B05', 5) + line('M10 398C102 338 298 338 390 398', gold, 1.8)
    up += path('M-4 426C96 380 304 380 404 426C306 408 94 408 -4 426Z', '#A8431E', o=.7)
    kohl = 'M-20 440C90 484 310 484 420 440V460C310 516 90 516 -20 460Z'
    up += path(kohl, '#120403') + line('M-20 437C90 481 310 481 420 437', gold, 1.6)
    lash = ''
    for i in range(33):   # long curved lashes, in alternating lengths
        t = (i + .5) / 33; x = -20 + 440 * t; y = 455 + 4 * 34 * t * (1 - t); d = t - .5; L = (54 if i % 2 else 38) * (1 - .5 * d * d * 4); X = x + d * L * 2.1; lash += path(f'M{x-3:.1f} {y+4:.1f}Q{x+d*10:.1f} {y+L*.75:.1f} {X:.1f} {y+L:.1f}Q{x+d*20+3:.1f} {y+L*.5:.1f} {x+3.4:.1f} {y+4:.1f}Z', '#120403')
    lo += line('M30 540C130 590 270 590 370 540', '#2A0B05', 3, o=.7) + line('M60 566C140 604 260 604 340 566', gold, 1.4, o=.8)
    lo += ''.join(circ(200 + x, 640 + abs(x) * -.12, 3 if x else 5, gold, o=.9) for x in range(-90, 91, 18))
    return g('lo', lo) + g('seam', path('M-20 440C90 484 310 484 420 440V470C310 526 90 526 -20 470Z', a.lin(('#FFC24A', 0, 0), ('#FFD774', .5, .9), ('#FFC24A', 1, 0)))) + g('up', up, lash)
def scene(a):
    a.add(wall(a, 400, 700), at(200, 470, g('dawn', glow(a, 330, '#FFB23A', .75))), carved(a, 400, 288))
    a.add(rect(0, 322, 400, 5, '#120703', o=.6))
    for x, l, n, s, d in ((14, 205, 20, 4, 3), (52, 150, 15, 5, 0), (90, 92, 10, 6, -3), (386, 214, 20, 7, -3), (347, 158, 15, 8, 0), (310, 96, 10, 9, 3)): a.add(g(f'kn', at(x, -14, konna_leaf(a, .8) + konna(a, l, n, s))))
    a.add(table(a, 400, 676, 144)); a.add(at(42, 668, lamp(a, 236)), at(358, 668, lamp(a, 236)))
    a.add(at(200, 586, kani(a)))
    a.add(g('veil', rect(0, 0, 400, 820, '#160703')), g('lids', lids(a)))
def cover(a, W=400, H=820, wide=False):
    a.add(rect(0, 0, W, H, '#2A130A'))
    if wide:
        a.add(wall(a, 760, 900), at(380, 560, glow(a, 460, '#FFB23A', .7)), )
        for x, l, n, s in ((30, 330, 26, 4), (90, 250, 21, 5), (150, 170, 15, 6), (640, 330, 26, 7), (580, 250, 21, 8), (520, 170, 15, 9)): a.add(at(x, -10, konna_leaf(a, 1.1) + konna(a, l, n, s, 24)))
        a.add(at(-12, 0, at(0, 0, table(a, 512, 560, 90), s=1.42)), rect(520, 0, 200, 900, a.lin(('#2A130A', 0, 0), ('#2A130A', 1, 1), a=0)), rect(719, 0, 721, 900, '#2A130A'), at(118, 852, lamp(a, 340)), at(592, 852, lamp(a, 340)), at(355, 690, kani(a), s=1.42)); return
    a.add(at(200, 720, glow(a, 270, '#E88A1E', .6)))
    for x, l, n, s in ((10, 118, 13, 4), (46, 84, 10, 5), (84, 52, 6, 6), (390, 122, 13, 7), (354, 88, 10, 8), (316, 54, 6, 9), (200, 34, 4, 2), (160, 40, 5, 12), (240, 42, 5, 3), (122, 48, 6, 13), (278, 50, 6, 14)): a.add(at(x, -12, konna_leaf(a, .6) + konna(a, l, n, s, 14)))
    a.add(at(200, 706, kani(a), s=.94))
a = Art(); scene(a); a.save(OUT + 'scene.svg')
a = Art(); cover(a); a.save(OUT + 'cover.svg')
a = Art(1440, 900); cover(a, 1440, 900, True); a.save(OUT + 'wide.svg')
a = Art(200, 60); a.add(*(at(100 + x, 4, konna(a, l, n, s, 11)) for x, l, n, s in ((-13, 40, 6, 3), (13, 40, 6, 4), (0, 54, 8, 5))), line('M6 6H70M130 6H194', '#C98B22', 1.4), circ(74, 6, 2.4, '#F2B632'), circ(126, 6, 2.4, '#F2B632')); a.save(OUT + 'divider.svg')
