"""Sundarkand Path (sundarkand-path-001): the leap over the ocean, told only with a gada, its saffron pennant and golden Lanka."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/sundarkand-path-001/assets/')
RAM = 'M-31.5 2H-32.5L-52.3 -22.3Q-56 -26.8 -57.5 -29.6Q-59.1 -32.5 -59.1 -34.2Q-59.1 -37.4 -54 -37.4Q-52.5 -37.4 -49.9 -37.2Q-47.2 -37 -45.5 -36.8Q-45 -39.3 -44.8 -42.6Q-44.7 -45.8 -44.7 -48.2Q-44.7 -50.3 -44.7 -51.8Q-44.8 -53.3 -44.9 -54.5H-63.1L-66.5 -61V-62H-24.9L-21.5 -55.5V-54.5H-36.6Q-36.5 -52.6 -36.4 -50.3Q-36.2 -48 -36.2 -47.1Q-36.2 -38.9 -37.5 -34.1Q-38.7 -29.3 -41.1 -26.9Q-43.6 -24.5 -47.2 -23.7L-26.4 -2.2ZM5.2 -54.5H-6.4L-6.2 1.5H-7.2L-15.2 -3.7L-14.8 -54.5H-23.6L-27.1 -61V-62H1.9L5.2 -55.5ZM10.2 -31H15.7L15.8 -54.5H3.1L-0.4 -61V-62H63.1L66.5 -55.5V-54.5H54.8L55 1H54L46 -4.2L46.1 -23.5H24.2V-16.3Q24.2 -13.8 21.9 -13.8Q20.4 -13.8 18 -15.4Q15.7 -16.9 13.3 -19.3Q10.9 -21.7 9.3 -24.2Q7.8 -26.8 7.8 -28.7Q7.8 -29.6 8.3 -30.3Q8.9 -31 10.2 -31ZM46.4 -54.5H23.9L24.1 -31H46.2Z'   # the word Ram, outline of Tiro Devanagari (OFL), for the engraved ring
def gada(a, h=150, pennant=True):   # mace, head up, its middle on (0,0)
    m = a.lin('#7A4A0C', '#FFE08A', '#D9942B', '#8A4F0C', a=0); hb = a.rad('#FFF1B8', '#F0B23A', '#9A5A10', cx=.34, cy=.3, r=.8); y = -h * .24; r = h * .2
    o = ''
    if pennant: o += g('pen', path(f'M{-h*.02} {h*.02}C{-h*.2} {h*.0} {-h*.26} {h*.16} {-h*.46} {h*.1}Q{-h*.36} {h*.2} {-h*.5} {h*.3}C{-h*.3} {h*.34} {-h*.2} {h*.2} {-h*.02} {h*.26}Z', a.lin('#FF8A2A', '#E8501E', '#B9320F', a=160)) + line(f'M{-h*.04} {h*.07}C{-h*.2} {h*.07} {-h*.26} {h*.21} {-h*.4} {h*.17}', '#FFD08A', h * .012))
    o += rect(-h * .032, y, h * .064, h * .72, m, h * .03) + ''.join(line(f'M{-h*.032} {h*(.0+.05*i)}L{h*.032} {h*(.03+.05*i)}', '#7A4A0C', 1, o=.6) for i in range(8)) + ''.join(ell(0, h * k, h * .055, h * .02, m) for k in (-.03, .42, .46)) + circ(0, h * .5, h * .045, hb)
    o += path(f'M0 {y-r*1.5}L{r*.16} {y-r*.98}H{-r*.16}Z', m) + circ(0, y - r * 1.02, r * .2, m) + circ(0, y, r, hb)
    o += ''.join(path(f'M0 {y-r}Q{x*r*2} {y} 0 {y+r}', 'none', stroke='#8A4F0C', sw=h * .008, so=.75) for x in (-.88, -.46, 0, .46, .88)) + path(f'M{-r*.98} {y-r*.1}Q0 {y+r*.24} {r*.98} {y-r*.1}V{y+r*.12}Q0 {y+r*.46} {-r*.98} {y+r*.12}Z', a.lin('#B9320F', '#E8501E', '#B9320F', a=0)) + ''.join(circ(x * r, y + r * (.21 - .32 * x * x * .9), r * .062, '#FFE9A8') for x in (-.75, -.5, -.25, 0, .25, .5, .75))
    return o + ell(0, y + r * 1.02, r * .42, r * .13, m) + ell(-r * .4, y - r * .5, r * .2, r * .3, '#fff', o=.45, t=f'rotate(30 {R(-r*.4)} {R(y-r*.5)})')
def tower(a, w, h, c, lit): return rect(-w/2, -h, w, h, c) + path(f'M{-w*.62} {-h}C{-w*.62} {-h-w*.5} {-w*.12} {-h-w*.7} 0 {-h-w*1.15}C{w*.12} {-h-w*.7} {w*.62} {-h-w*.5} {w*.62} {-h}Z', c) + line(f'M0 {-h-w*1.1}V{-h-w*1.5}', '#C98B22', 1.2) + rect(-w * .62, -h, w * 1.24, w * .14, '#B8791F') + ''.join(at(x * w, -h * y, path(pointed(w * .2, w * .42), lit)) for x in (-.24, .24) for y in (.62, .22))
def lanka(a, lit='#8A3A12'):   # the golden city on its three-peaked hill; base on (0,0), about 250 wide
    gd = a.lin('#C9821F', '#FFE79A', '#E6A93A', '#A8641A', a=0); hill = a.lin('#6E7F3E', '#2F5D4A')
    o = path('M-140 0C-122 -30 -104 -34 -92 -52C-78 -74 -58 -66 -46 -78C-28 -100 26 -100 46 -78C62 -62 82 -72 94 -50C106 -34 124 -28 140 0Z', hill)
    for x, y, w, h in ((-84, -46, 15, 28), (84, -44, 15, 30), (-62, -60, 18, 36), (62, -62, 18, 38), (-34, -76, 20, 44), (34, -76, 20, 46), (0, -84, 30, 58)): o += at(x, y, tower(a, w, h, gd, lit))
    o += path('M-104 -40Q0 -84 104 -40V-22Q0 -62 -104 -22Z', a.lin('#F4C95A', '#B8741F')) + ''.join(rect(x - 3, -44 - 21 * (1 - (x / 104) ** 2) - 5, 6, 7, '#F4C95A') for x in range(-98, 100, 14)) + at(0, -42, path(pointed(20, 28), '#7A3410'))
    return o + ''.join(at(x, y, tree(a, h, ('#4E8A4A', '#2B5F3B'))) for x, y, h in ((-112, -8, 28), (-84, -14, 32), (-54, -22, 28), (56, -22, 30), (90, -14, 32), (114, -6, 26)))
def waves(a, y0, y1, n, c1, c2, seed=3):   # rows of curled waves, larger as they come nearer
    o = ''
    for k in range(n):
        t = k / (n - 1); y = y0 + (y1 - y0) * t ** 1.5; w = 22 + 58 * t; f = a.lin(*(c1 if k % 2 else c2)); x = -w * (.2 + .5 * (k % 2)); d = f'M{x:.1f} {y+w*.9:.1f}V{y:.1f}'
        cur = ''
        while x < 410: d += f'q{w*.28:.1f} {-w*.02:.1f} {w*.5:.1f} {-w*.22:.1f}q{w*.22:.1f} {-w*.06:.1f} {w*.24:.1f} {w*.1:.1f}q{-w*.1:.1f} {-w*.05:.1f} {-w*.13:.1f} {w*.03:.1f}q0 {w*.1:.1f} {w*.39:.1f} {w*.09:.1f}'; cur += f'M{x+w*.18:.1f} {y+w*.02:.1f}q{w*.2:.1f} {-w*.02:.1f} {w*.33:.1f} {-w*.15:.1f}'; x += w
        o += g(f'wv wv{k%3}', path(d + f'V{y+w*.9:.1f}Z', f), line(d.split('V', 1)[1].join(('M' + d[1:].split('V')[0].split(' ')[0] + ' ', '')), '#E8FBF6', .8 + t, o=.75), line(cur, '#BFEDE6', .7 + t * .8, o=.5))
    return o
def mainak(a, s=1): return at(0, 0, path('M-58 10C-46 -14 -34 -16 -26 -42Q-20 -50 -14 -40C-8 -56 -2 -70 6 -72C14 -68 16 -52 24 -40Q30 -46 34 -34C42 -14 52 -12 60 10Z', a.lin('#FFE08A', '#D9942B', '#8A5A2A')) + path('M6 -72C14 -68 16 -52 24 -40Q30 -46 34 -34C42 -14 52 -12 60 10H18C14 -10 12 -40 6 -72Z', '#7A4414', o=.35) + ''.join(at(x, y, tree(a, 16)) for x, y in ((-34, -6), (-20, 2), (30, 0), (42, 4))) + line('M-62 9q12 -8 22 0t22 0t22 0t22 0t22 0', '#E8FBF6', 2), s=s)
def shore(a):   # Mahendra hill, on Bharat's side
    o = path('M-20 830V640C10 622 40 640 62 622C88 604 118 616 140 634C170 652 176 690 214 712C262 738 330 742 420 786V830Z', a.lin('#8C6A4A', '#4E3A34', '#2E2430')) + path('M-20 640C10 622 40 640 62 622C88 604 118 616 140 634C170 652 176 690 214 712C262 738 330 742 420 786V800C330 756 258 752 206 726C164 704 164 664 134 648C112 632 90 622 66 638C44 654 10 640 -20 656Z', a.lin('#8FB35A', '#4E7F43'))
    o += ''.join(line(d, '#2A1F2A', 1.6, o=.35) for d in ('M24 672q30 20 18 60t20 60', 'M84 660q26 30 14 58t34 78', 'M150 706q10 30 36 40t30 50'))
    return o + ''.join(at(x, y, a.sym(ell(0, 0, 9, 5, '#6FA04A') + ell(-6, 2, 6, 4, '#4E7F43') + ell(6, 2, 6, 4, '#8FB35A'))) for x, y in ((20, 646), (122, 640), (176, 700), (236, 734), (300, 752), (360, 772)))
def dhwaja(a, h=120, t='#E8501E'): return rect(-1.6, -h, 3.2, h, '#6B3A14') + circ(0, -h, 3, '#F0B23A') + g('dhw', path(f'M1 {-h+4}C{h*.2} {-h-6} {h*.3} {-h+16} {h*.56} {-h+8}Q{h*.44} {-h+20} {h*.54} {-h+36}C{h*.3} {-h+42} {h*.2} {-h+26} 1 {-h+38}Z', a.lin('#FF9A3C', t, a=0)))
SKY = (('#0E4A73', 0), ('#2F7FA0', .3), ('#F6C27A', .74), ('#FF9A4A', 1))
def scene(a):
    W = 400; a.add(rect(0, 0, W, 420, a.lin(*SKY)))
    a.add(at(262, 330, g('sun', glow(a, 170, '#FFE3A0', .85), circ(0, 0, 58, a.rad('#FFF8DC', '#FFD06A')))))
    for x, y, w, o_ in ((70, 262, 96, .5), (352, 236, 80, .45), (30, 330, 70, .55), (150, 300, 54, .4)): a.add(at(x, y, cloud(w, '#FFE9CF', o_)))
    a.add(''.join(line(f'M{x} {y}q4 -5 8 0q4 -5 8 0', '#6B3A2A', 1.5) for x, y in ((96, 226), (118, 238), (84, 246))))
    a.add(rect(0, 392, W, 440, a.lin('#F3B96B', ('#4AA3A8', .1), ('#0F6A8C', .4), '#0A3F63')), at(262, 396, lanka(a)), at(262, 396, g('lit', lanka(a, '#FFF3B0'), at(0, -90, glow(a, 170, '#FFD36B', .28)))))
    a.add(ell(262, 398, 120, 26, a.rad(('#FFE9A8', 0, .85), ('#FFE08A', 1, 0))))
    a.add(waves(a, 410, 700, 9, ('#3FA6AE', '#0F6A8C'), ('#2C8FA3', '#0B5478')))
    a.add(at(104, 462, mainak(a, .95)), shore(a), at(34, 640, palm(a, 132)), at(196, 724, dhwaja(a, 92)))
    # the leap: from the hill (112, 590) to the gate of the city (262, 354); the trail follows the same curve as --p in theme.css
    X = lambda p: 112 + 150 * p; Y = lambda p: 566 - 212 * p - 4 * 170 * p * (1 - p)
    for i in range(30):
        p = i / 31; dx, dy = X(p + .02) - X(p - .02), Y(p + .02) - Y(p - .02); an = math.degrees(math.atan2(dy, dx)); s = 1.15 - .75 * p
        a.add(at(X(p), Y(p), g('tr', petal(24, 7, a.lin('#FFE79A', '#F2701E', a=90)) if i % 2 else petal(17, 6, '#FFC24A'), st=f'--t:{p:.3f}'), r=an + 90, s=round(s, 2)))
    a.add(at(112, 566, g('gx', g('gy', g('gs', circ(0, 0, 70, '#fff', fo=0) + g('gl', glow(a, 92, '#FFE08A', .7)) + at(0, 0, gada(a, 128), r=24))))))
def ringm(a, w=70):   # the ring that carried Ram's name to Sita ji
    m = a.lin('#8A4F0C', '#FFE79A', '#D9942B', '#7A4A0C', a=0); return ell(0, w * .1, w * .42, w * .4, 'none', stroke=m, sw=w * .11) + ell(0, w * .1, w * .36, w * .34, 'none', stroke='#FFF3C4', sw=w * .015, so=.7) + path(f'M{-w*.36} {-w*.3}Q0 {-w*.72} {w*.36} {-w*.3}Q0 {w*.06} {-w*.36} {-w*.3}Z', m, stroke='#8A4F0C', sw=1) + path(f'M{-w*.29} {-w*.3}Q0 {-w*.6} {w*.29} {-w*.3}Q0 {-w*.04} {-w*.29} {-w*.3}Z', '#FFF0B8') + at(0, -w * .245, path(RAM, '#9E2A0E'), s=round(w * .0027, 4))
def ashoka(a, fl=True):   # a leafy ashoka spray, stem at the top-left, hanging down to the right
    L = a.sym(leaf(-58, 9, '#4E9A4A', '#1F5F3A')); o = line('M-10 -6C30 10 80 18 128 58', '#5B3A1C', 4)
    for x, y, r in ((6, 0, 30), (22, 6, -8), (40, 10, 34), (58, 16, 0), (76, 24, 30), (94, 34, -4), (112, 46, 20), (128, 58, -22), (128, 58, 8), (4, -2, -24)): o += at(x, y, L, r=r)
    if fl:
        for x, y, r in ((30, 4, 15), (84, 24, 17), (122, 50, 13)): o += at(x, y, ''.join(circ(*pt(rr, i * 137.5), 3.4, ('#FF8A2A', '#E8501E', '#FFC24A')[i % 3]) for i in range(20) for rr in [r * math.sqrt((i + .5) / 20)]))
    return o
def cover(a):   # full screen: words in the calm sky; below, the ocean at first light and the ring under the ashoka tree
    W = 400; a.add(rect(0, 0, W, 820, a.lin(('#EAF6F5', 0), ('#F3F8F0', .5), ('#FFE3BC', .72), ('#FFC98A', .8))))
    a.add(at(252, 612, circ(0, 0, 170, a.rad(('#FFF3C4', 0, .9), ('#FFF3C4', 1, 0))) + circ(0, 0, 46, a.rad('#FFFDF0', '#FFD98A'))), at(262, 654, lanka(a, '#FFF3B0'), s=.8), rect(0, 650, W, 170, a.lin('#7CC3BF', '#0F6A8C')))
    a.add(at(330, 540, cloud(84, '#FFF6E6', .8)), at(54, 566, cloud(70, '#FFF6E6', .7)), ''.join(line(f'M{x} {y}q4 -5 8 0q4 -5 8 0', '#8A4A2A', 1.5) for x, y in ((120, 536), (144, 548), (104, 554))))
    a.add(waves(a, 660, 778, 6, ('#5FB9B9', '#1A7C98'), ('#3FA0AB', '#0F6A8C')))
    a.add(at(-8, 4, ashoka(a), s=.8), at(408, 4, ashoka(a), s=.8, sx=-1), at(76, 742, dhwaja(a, 150)))
    a.add(path('M-10 830V742C30 720 70 734 110 738C170 744 210 782 300 830Z', a.lin('#6F8F4A', '#3E4A34')), at(168, 706, gada(a, 132, False), r=6), at(150, 742, ell(0, 28, 26, 5, '#26331f', o=.4)))
a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg')
a = Art(400, 820); cover(a); a.save(OUT + 'cover.svg')
a = Art(240, 56); a.add(line('M6 32q10 -12 20 0t20 0t20 0M174 32q10 -12 20 0t20 0t20 0', '#0F6A8C', 2.2), at(120, 32, ringm(a, 46)), *(circ(x, 32, 2.6, '#E8501E') for x in (80, 160))); a.save(OUT + 'divider.svg')
