"""Holi (holi-001): a white chikan kurta on the line in front of a white wall. Four bowls of gulal; each throw bursts a cloud of colour.
Own motifs here: gulal burst, bowl of gulal, chikan kurta, gujiya plate, thandai glass, hand print."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/holi-001/assets/')
PINK, BLUE, YEL, GRN = ('#FF6FAE', '#E5106F', '#A80756'), ('#8F7BFF', '#5A35D6', '#371C99'), ('#FFE45C', '#FFB800', '#F07F00'), ('#4FE0B8', '#06AE90', '#057A72')
def burst(a, R, c, seed, sq=.9, n=30, dust=150):   # a thrown handful of dry colour, centred on (0,0)
    r = random.Random(seed); hi, mid, lo = c; o = ''
    soft = [a.rad((x, 0, .95), (x, .55, .72), (x, 1, 0)) for x in (mid, lo, hi)]; lump = a.rad((hi, 0, .95), (mid, .5, .8), (lo, .84, .42), (lo, 1, 0), cx=.42, cy=.36, r=.6); lump2 = a.rad((hi, 0, .8), (mid, .6, .55), (mid, 1, 0), cx=.44, cy=.4, r=.56)
    for i in range(20): t = r.uniform(0, 360); l = R * r.uniform(.95, 1.32); w = r.uniform(2, 6); x1, y1 = pt(R * .3, t); x2, y2 = pt(l, t + r.uniform(-5, 5)); px, py = pt(w, t + 90); o += path(f'M{x1+px:.1f} {(y1+py)*sq:.1f}L{x2:.1f} {y2*sq:.1f}L{x1-px:.1f} {(y1-py)*sq:.1f}Z', mid, o=round(r.uniform(.18, .5), 2))
    o += circ(0, 0, R * .98, soft[0])
    for i in range(n): t = i * 137.5; d = R * (.2 + .62 * (i / n) ** .6) * r.uniform(.86, 1.08); x, y = pt(d, t); o += circ(x, y * sq, R * r.uniform(.2, .36), soft[i % 3 if y > 0 or i % 3 != 1 else 0])
    for i in range(int(n * .9)): t = i * 137.5 + 40; d = R * (.12 + .62 * (1 - i / n) ** .5) * r.uniform(.8, 1.1); x, y = pt(d, t); o += circ(x, y * sq, R * r.uniform(.12, .25), lump if i % 3 else lump2, o=round(r.uniform(.55, .92), 2))
    for i in range(dust): t = r.uniform(0, 360); d = R * (.55 + .85 * r.random() ** 1.5); x, y = pt(d, t); o += circ(x, y * sq, round(r.choice((.7, .9, 1.2, 1.6, 2.4)), 1), r.choice((mid, mid, hi, lo)))
    return o
def heap(a, w, c, seed):   # cone of loose powder, base on (0,0)
    r = random.Random(seed); hi, mid, lo = c; return path(f'M{-w/2} 0C{-w*.36} {-w*.1} {-w*.2} {-w*.42} {-w*.03} {-w*.46}C{w*.12} {-w*.44} {w*.3} {-w*.14} {w/2} 0Q0 {w*.16} {-w/2} 0Z', a.lin(hi, mid, lo, a=35)) + path(f'M{-w*.03} {-w*.46}C{w*.12} {-w*.44} {w*.3} {-w*.14} {w/2} 0Q{w*.2} {w*.09} {w*.1} {w*.07}Q{w*.08} {-w*.2} {-w*.03} {-w*.46}Z', lo, o=.4) + ''.join(circ(r.uniform(-.36, .36) * w, r.uniform(-.2, .06) * w, r.uniform(.6, 1.7), r.choice((hi, lo)), o=.8) for _ in range(22))
def bowl(a, w=84, c=PINK, seed=1, full=True):   # brass katori, stands on (0,0)
    m = a.lin('#8A5A12', '#FCE28A', '#D99A2B', '#8A5A12', a=0); o = ell(2, 1, w * .5, w * .1, '#4B3A78', o=.28); back = ell(0, -w * .4, w * .5, w * .13, '#7A4C0E') + ell(0, -w * .39, w * .45, w * .1, '#B5792A')
    front = path(f'M{-w*.5} {-w*.4}C{-w*.48} {-w*.12} {-w*.26} {-w*.02} {-w*.2} 0H{w*.2}C{w*.26} {-w*.02} {w*.48} {-w*.12} {w*.5} {-w*.4}Q0 {-w*.14} {-w*.5} {-w*.4}Z', m) + line(f'M{-w*.5} {-w*.4}Q0 {-w*.14} {w*.5} {-w*.4}', '#FFF0B8', 1.6) + line(f'M{-w*.42} {-w*.2}Q0 0 {w*.42} {-w*.2}', '#8A5A12', 1, o=.6) + ''.join(at(x * w, -w * (.17 - .22 * x * x), circ(0, 0, w * .02, '#8A5A12')) for x in (-.3, -.18, -.06, .06, .18, .3))
    return o, back, at(0, -w * .33, heap(a, w * .88, c, seed)), front
def buti(c='#C7D2E6', s=1):   # chikan embroidery sprig
    return at(0, 0, line('M0 10Q2 3 0 -2', c, 1) + ''.join(at(0, -4, petal(5.6, 2.4, '#fff', stroke=c, sw=.8), r=d) for d in range(0, 360, 72)) + circ(0, -4, 1.4, c) + ''.join(at(.6, 5, petal(6, 2.2, '#fff', stroke=c, sw=.8), r=d) for d in (-70, 70)), s=s)
KURTA = 'M-19 0C-34 5 -52 8 -64 16C-82 28 -98 92 -112 158Q-100 166 -84 164L-60 84C-58 130 -62 200 -68 262Q-36 270 -4 266L0 262L4 266Q36 270 68 262C62 200 58 130 60 84L84 164Q100 166 112 158C98 92 82 28 64 16C52 8 34 5 19 0Q0 12 -19 0Z'
def kurta(a, stain=False):   # hangs from pegs at (±40,8)
    sh = '#AFBBD6'; o = path(KURTA, '#8E9CC4', o=.13, t='translate(7 7)') + path(KURTA, a.lin('#FFFFFF', '#F4F6FC', '#DDE4F2'), stroke='#C5CEE2', sw=1)
    o += ''.join(path(d, sh, o=q) for d, q in (('M-60 84Q-50 60 -58 34Q-44 60 -52 100Q-54 180 -60 262L-67 262Q-60 180 -60 84Z', .4), ('M60 84Q50 60 58 34Q44 60 52 100Q54 180 60 262L67 262Q60 180 60 84Z', .55), ('M-30 130Q-22 200 -34 266L-24 267Q-14 200 -30 130Z', .25), ('M30 110Q24 200 34 266L22 267Q16 200 30 110Z', .32), ('M-98 140Q-86 90 -72 62Q-80 110 -92 162Z', .25), ('M98 140Q86 90 72 62Q80 110 92 162Z', .35)))
    o += line('M-19 0Q0 14 19 0', '#AEB9D3', 1.4) + path('M-20 -3Q0 11 20 -3L20 4Q0 19 -20 4Z', '#fff', stroke='#C5CEE2', sw=1) + path('M-6 12H6V104L0 110L-6 104Z', '#FBFCFF', stroke='#C5CEE2', sw=1) + ''.join(circ(0, y, 1.9, '#B9C5E0') for y in (24, 42, 60, 78))
    o += ''.join(at(s * x, y, buti(s=q)) for x, y, q in ((20, 34, .9), (22, 62, .9), (20, 90, .9), (40, 46, .8), (42, 78, .8), (22, 140, .8), (44, 170, .8), (20, 196, .8), (44, 118, .8), (90, 112, .7)) for s in (-1, 1)) + ''.join(at(-60 + i * 12, 246 + (i - 5) ** 2 * .06, petal(8, 3.4, '#fff', stroke='#C7D2E6', sw=.8)) for i in range(11)) + line('M-66 250Q0 260 66 250', '#C7D2E6', 1, dash='2 2') + ''.join(line(f'M{s*108} 146Q{s*96} 154 {s*86} 152', '#C7D2E6', 1.2, dash='2 2') for s in (-1, 1))
    return o + ''.join(path(f'M{x-3} -6h6l1.6 22h-9.2Z', a.lin('#E6B778', '#B07A3C')) for x in (-40, 40))
def stainart(a, c, spots, seed): r = random.Random(seed); k = a.rad((c[1], 0, .95), (c[1], .6, .8), (c[1], 1, 0)); return ''.join(circ(x, y, q, k) + ''.join(circ(x + r.uniform(-.7, .7) * q, y + r.uniform(-.7, .8) * q, q * r.uniform(.4, .75), k) for _ in range(4)) + ''.join(circ(x + r.uniform(-1.5, 1.5) * q, y + r.uniform(-1.4, 1.4) * q, r.uniform(.8, 3), c[1], o=.85) for _ in range(12)) for x, y, q in spots)
def hand(c, s=1):   # open palm print
    return at(0, 0, path('M-15 6C-17 -8 -10 -13 0 -13C10 -13 16 -8 15 6C14 20 8 26 0 26C-8 26 -14 20 -15 6Z', c) + ''.join(at(x, y, rect(-3.8, -l, 7.6, l, c, 3.8), r=d) for x, y, l, d in ((-11, -9, 22, -13), (-3.6, -13, 27, -4), (4.2, -13, 26, 4), (11.4, -8, 20, 13), (-13, 10, 21, -56))), s=s)
def scene():
    a = Art(400, 820); a.add(rect(0, 0, 400, 820, a.lin('#FFFFFF', ('#F3F5FB', .6), '#E4E9F5', a=70)))
    r = a.rng; a.add(*(path(f'M{x} {y}q{r.uniform(8,24):.0f} {r.uniform(-4,4):.0f} {r.uniform(20,50):.0f} 0', stroke='#D5DCEC', sw=1.2, so=.7) for x, y in ((r.uniform(0, 380), r.uniform(20, 620)) for _ in range(26))))
    a.add(''.join(at(r.uniform(250, 420), r.uniform(-10, 150), a.sym(petal(30, 7, '#B9C5E2', o=.28)), r=r.uniform(90, 260)) for _ in range(34)))   # shade of a neem branch
    a.add(rect(0, 620, 400, 200, a.lin('#D3DBEC', '#B4C0DB')), rect(0, 612, 400, 12, a.lin('#FFFFFF', '#DCE3F1')), rect(0, 624, 400, 7, '#8E9CC4', o=.35))
    P = [('c0', 112, 176, 178, PINK, 1), ('c1', 306, 206, 170, BLUE, 2), ('c2', 96, 470, 150, YEL, 3), ('c3', 312, 486, 146, GRN, 4)]
    for n, x, y, R_, c, s in P: a.add(g(f'cl {n}', at(x, y, burst(a, R_, c, s))))
    a.add(g('mix', at(200, 156, f'<g transform="scale(1.18 .8)">{burst(a, 190, (PINK[1], "#D10A6A", "#7A1FA8"), 9, 1, 30, 60)}</g>')))
    a.add(line('M-6 300Q200 322 406 296', '#8C7A66', 2.2), line('M-6 299Q200 321 406 295', '#E9DDC8', .8)); cp = a.clip(path(KURTA, '#000'))
    K = at(0, 0, kurta(a), s=1); a.add(g('kurta', at(200, 306, K + ''.join(g(f'st t{i}', f'<g clip-path="{cp}">{stainart(a, c, sp, i)}</g>') for i, (c, sp) in enumerate(((PINK, ((-44, 40, 34), (-86, 120, 24), (14, 96, 26))), (BLUE, ((48, 34, 32), (86, 100, 26), (30, 170, 22))), (YEL, ((-34, 176, 34), (-8, 236, 30), (-52, 250, 22))), (GRN, ((46, 232, 34), (52, 130, 22), (10, 140, 18)))))) + g('palm', at(-16, 150, hand('#E5106F', 1.05), r=-14)))))
    for i, (x, c) in enumerate(((56, PINK), (152, BLUE), (248, YEL), (344, GRN))):
        s, b, h, f = bowl(a, 86, c, i + 11); a.add(at(x, 706, s + b), g(f'gul b{i}', at(x, 706, circ(0, -28, 45, '#fff', fo=0) + g('hp', h)), tap=True), at(x, 706, f), at(x, 712, ''.join(circ(r.uniform(-34, 34), r.uniform(-2, 9), r.uniform(.7, 2), c[1], o=.8) for _ in range(16))))
    a.save(OUT + 'scene.svg')
def gujiya(a, s=1): return at(0, 0, path('M-30 6Q-26 -30 0 -32Q26 -30 30 6Q0 16 -30 6Z', a.lin('#FBE0A6', '#E2A24C', '#B9732A')) + path('M-30 6' + ''.join('q3 -7 6 -1' for _ in range(10)) + 'Q0 18 -30 6Z', '#D08F3E') + line('M-30 6Q-26 -30 0 -32Q26 -30 30 6', '#A8621E', 1.2) + ''.join(line(f'M{x} {4-abs(x)*.1}l4 -7', '#A8621E', 1) for x in range(-24, 24, 6)) + path('M-18 -10Q-10 -24 2 -25Q-10 -18 -14 -8Z', '#FFF3CF', o=.8) + ''.join(ell(x, y, 2.6, 1.3, c, t=f'rotate({d} {x} {y})') for x, y, d, c in ((4, -14, 20, '#7FA84A'), (12, -8, -30, '#7FA84A'), (-4, -6, 50, '#FFF6E0'), (8, -20, 0, '#C2185B'))), s=s)
def thandai(a, h=92): w = h * .27; return ell(0, 1, w * 1.1, 6, '#4B3A78', o=.25) + path(f'M{-w} {-h}L{-w*.78} 0H{w*.78}L{w} {-h}Z', a.lin('#8C97AE', '#FFFFFF', '#C3CCDD', '#EEF2F8', '#8C97AE', a=0)) + ''.join(line(f'M{-w*(1-.22*t)} {-h*(1-t)}Q0 {-h*(1-t)+5} {w*(1-.22*t)} {-h*(1-t)}', '#7F8BA6', 1.1, o=.7) for t in (.3, .36, .86)) + ell(0, -h, w, w * .24, '#FFF4DC', stroke='#8C97AE', sw=2) + ''.join(ell(x, -h + y, 2.8, 1.2, c, t=f'rotate({d} {x} {-h+y})') for x, y, d, c in ((-9, 0, 20, '#7FA84A'), (-2, 2.4, -20, '#C98A3A'), (7, -1, 50, '#7FA84A'), (12, 1, 0, '#E5106F'), (1, -2, 10, '#E8A21C')))
def cover():
    a = Art(400, 540); a.add(rect(0, 0, 400, 540, '#FFFFFF'))
    a.add(at(74, 128, burst(a, 170, PINK, 21)), at(330, 120, burst(a, 165, BLUE, 22)), at(206, 196, burst(a, 140, YEL, 23)), at(30, 330, burst(a, 118, GRN, 24)), at(372, 320, burst(a, 120, (PINK[0], '#FF4F2E', '#C21F12'), 25)))
    a.add(rect(0, 430, 400, 110, a.lin('#DDE4F2', ('#D3DBEC', .5), '#FFFFFF')), rect(0, 424, 400, 9, '#fff'))
    for x, y, w, c, i in ((66, 452, 104, PINK, 31), (336, 452, 104, GRN, 32)): s, b, h, f = bowl(a, w, c, i); a.add(at(x, y, s + b + h + f))
    st = a.lin('#8C97AE', '#FFFFFF', '#B4BFD3', '#8C97AE', a=0); a.add(at(214, 470, ell(3, 9, 98, 17, '#4B3A78', o=.25) + ell(0, 2, 96, 19, st) + ell(0, -2, 84, 14, '#D5DCEA') + at(-44, -12, gujiya(a)) + at(38, -12, gujiya(a)) + at(-4, -30, gujiya(a)) + at(-2, -6, gujiya(a, 1.08))), at(140, 446, thandai(a, 104)), at(290, 440, thandai(a, 92)))
    a.save(OUT + 'cover.svg')
scene(); cover()
a = Art(240, 52); a.add(*(at(x, 27, burst(a, r_, c, i, .9, 14, 40)) for i, (x, r_, c) in enumerate(((36, 15, PINK), (78, 12, YEL), (204, 15, BLUE), (162, 12, GRN)))), at(120, 26, hand('#E5106F', .72))); a.save(OUT + 'divider.svg')
