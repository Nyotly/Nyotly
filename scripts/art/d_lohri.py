"""Lohri (lohri-001): a bonfire in a Punjab field on a cold night; the guest throws rewri, peanuts and popcorn into it."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/lohri-001/assets/')
KH, KH2, OR, YE, PK, GR, CR = '#7A1230', '#5A0B22', '#FF7A1F', '#FFC63A', '#F0488A', '#2E9A5B', '#FFF1D6'
def bagh(s, c1, c2, c3, n=6):   # one phulkari diamond of long darning stitches: two quarters shine across, two shine down
    o = ''
    for i in range(n):
        t = (i + .5) / n; y = s * t; x = s * (1 - t); w = s / n * .72
        o += line(f'M{-x:.1f} {-y:.1f}H-.6M.6 {y:.1f}H{x:.1f}', c1, w) + line(f'M{y:.1f} {-x:.1f}V-.6M{-y:.1f} .6V{x:.1f}', c2, w)
    return o.replace('stroke-linecap="round"', '') + path(f'M0 {-s*.24}L{s*.24} 0L0 {s*.24}L{-s*.24} 0Z', KH2) + path(f'M0 {-s*.14}L{s*.14} 0L0 {s*.14}L{-s*.14} 0Z', c3)
def cloth(a, s=44):
    A, B2 = a.sym(bagh(s * .43, OR, YE, PK)), a.sym(bagh(s * .43, PK, OR, YE)); return a.tile(s, s, at(s / 2, s / 2, A) + ''.join(at(x, y, B2) for x in (0, s) for y in (0, s)))
def band(a, y, w=400, h=30, n=10):   # border row
    k = w / n; A, B2 = a.sym(bagh(h * .4, YE, OR, GR, 5)), a.sym(bagh(h * .4, PK, YE, OR, 5)); return rect(0, y, w, h, KH2) + ''.join(at(k * (i + .5), y + h / 2, A if i % 2 else B2) for i in range(n)) + ''.join(line(f'M0 {yy}H{w}', c, 2.4, dash='6 3') for yy, c in ((y + 1.5, YE), (y + h - 1.5, YE)))
def cane(a, h=430, f=1, seed=1):   # a clump of sugarcane, base on (0,0)
    r = random.Random(seed); o = ''
    for x, lean, l in ((-30, -5, .82), (24, 4, .86), (-14, -2, .96), (10, 2, 1), (-2, 0, .9)):
        L = h * l; st = rect(-5, -L, 10, L, a.lin('#4A2340', '#9A5A78', '#5A2A48', a=0), 3) + ''.join(rect(-5.6, -L * k / 9, 11.2, 2.6, '#E6CFA0', 1) for k in range(1, 9))
        for i, (s_, q, wd, up) in enumerate(((-1, .2, .1, 0), (1, .22, .1, 0), (-1, .27, .06, 0), (1, .28, .055, 0), (-1, .1, .13, 0), (1, .11, .13, 0), (-1, .13, .1, .16), (1, .14, .1, .28), (-1, .12, .09, .4))): st += at(0, -L * (1 - up) + i * 2, path(f'M0 4Q{s_*h*wd*.5:.1f} {-h*q:.1f} {s_*h*wd*1.5:.1f} {-h*q*.62:.1f}Q{s_*h*wd*.55:.1f} {-h*q*.84:.1f} 0 -10Z', ('#2F6B4A', '#4A9A5E', '#25573F')[i % 3]))
        o += at(x, 0, st, r=lean)
    return at(0, 0, o, sx=f)
def peanut(a): return a.sym(path('M-10 0C-10 -7 -3 -7 0 -4.500C3 -7.500 11 -7 11 0C11 7 3 7.500 0 4.500C-3 7 -10 7 -10 0Z', a.lin('#EBC58A', '#B98443')) + line('M-7 -2.500h4M-7 1.500h4M3 -3h5M3 1h5M4 4h3', '#8A5A28', .8, o=.7))
def corn(a): return a.sym(''.join(circ(x, y, r, c) for x, y, r, c in ((-4, 1, 5, '#F4E6C6'), (4, 2, 5, '#EFDDB4'), (0, -4, 5.4, '#FFFDF4'), (-1, 3, 4, '#FFFBEC'), (4, -3, 3.6, '#FFFDF4'))) + circ(0, 1, 1.8, '#D9A24A'))
def rewri(a): return a.sym(ell(0, 1.6, 8, 5.6, '#A87840') + ell(0, 0, 8, 5.6, a.rad('#FFF6DF', '#E8C88E', cx=.4, cy=.3, r=.8)) + ''.join(ell(*pt(1.3 + i % 3 * 1.7, i * 77), 1.2, .7, '#fff' if i % 2 else '#C99A58') for i in range(9)))
def basket(a, art, n=22, w=92, seed=2):   # woven chhabri heaped with an offering; bottom on (0,0)
    r = random.Random(seed); o = ell(0, 2, w * .46, 7, '#1a0410', o=.45); c = a.lin('#8A5524', '#E0A95A', '#B47A36', '#7A4A1E', a=0)
    o += ell(0, -30, w * .5, 11, '#5B3414')
    pts = sorted([(x, y) for i in range(n) for q in [math.sqrt((i + .5) / n)] for x, y in [(math.cos(i * 2.4) * q * w * .42, -34 - (1 - q) * 20 + math.sin(i * 2.4) * q * 8)]], key=lambda p: p[1])
    o += ''.join(at(x, y, art, r=r.randint(-50, 50)) for x, y in pts)
    o += path(f'M{-w*.5} -30Q0 -10 {w*.5} -30L{w*.38} -2Q0 7 {-w*.38} -2Z', c) + ''.join(line(f'M{-w*(.485-.03*i)} {-24+i*7}Q0 {-5+i*5} {w*(.485-.03*i)} {-24+i*7}', '#6B3F18', 1.2, o=.6, dash='7 4') for i in range(3)) + line(f'M{-w*.5} -30Q0 -10 {w*.5} -30', PK, 4.4, dash='7 5') + line(f'M{-w*.5} -30Q0 -10 {w*.5} -30', YE, 1.6)
    return o
def handful(a, art): return ''.join(at(x, y, art, r=r_, s=1.15) for x, y, r_ in ((-14, 4, 20), (12, 6, -30), (0, -8, 60), (-22, -10, -20), (22, -10, 40), (0, 14, 10)))
def fire(a, h, c=('#E23A12', '#FF8A1F', '#FFD84A', '#FFF6CC')):   # one body of fire, base on (0,0)
    d = lambda s: f'M{-h*.24*s:.1f} 0C{-h*.42*s:.1f} {-h*.24*s:.1f} {-h*.2*s:.1f} {-h*.34*s:.1f} {-h*.25*s:.1f} {-h*.56*s:.1f}C{-h*.12*s:.1f} {-h*.5*s:.1f} {-h*.12*s:.1f} {-h*.4*s:.1f} {-h*.1*s:.1f} {-h*.36*s:.1f}C{-h*.1*s:.1f} {-h*.64*s:.1f} {h*.06*s:.1f} {-h*.72*s:.1f} {-h*.01*s:.1f} {-h*s:.1f}C{h*.16*s:.1f} {-h*.82*s:.1f} {h*.12*s:.1f} {-h*.6*s:.1f} {h*.12*s:.1f} {-h*.46*s:.1f}C{h*.16*s:.1f} {-h*.5*s:.1f} {h*.18*s:.1f} {-h*.58*s:.1f} {h*.17*s:.1f} {-h*.68*s:.1f}C{h*.32*s:.1f} {-h*.46*s:.1f} {h*.4*s:.1f} {-h*.2*s:.1f} {h*.22*s:.1f} 0Z'
    return '<g transform="scale(.82 1)">' + ''.join(path(d(s), k) for s, k in zip((1, .8, .58, .34), c)) + '</g>'
def logs(a, w=150):   # crossed firewood, base centre on (0,0)
    o = ell(0, 4, w * .66, 15, '#12060A', o=.6) + ''.join(ell(*p, 9, 6, '#3A2A2E') for p in ((-w * .5, 5), (-w * .3, 11), (0, 13), (w * .3, 11), (w * .5, 5)))
    for x1, y1, x2, y2 in ((-w * .46, 4, w * .16, -w * .5), (w * .46, 4, -w * .16, -w * .5), (-w * .22, 8, w * .05, -w * .58), (w * .24, 8, -w * .06, -w * .56), (-w * .5, 0, w * .5, 4)):
        o += line(f'M{x1:.0f} {y1:.0f}L{x2:.0f} {y2:.0f}', '#2E1610', 15) + line(f'M{x1:.0f} {y1-3:.0f}L{x2:.0f} {y2-3:.0f}', '#7A4020', 7) + line(f'M{x1:.0f} {y1-5:.0f}L{x2:.0f} {y2-5:.0f}', '#FF9A3C', 1.8, dash='14 6 5 7') + circ(x1, y1, 7.4, '#C98A4A') + circ(x1, y1, 4, 'none', stroke='#7A4020', sw=1.2)
    return o
SK = '#B8713F'
def bhangra(a, kurta, vest, turban, f=1):   # man, 100 high: turban with a fan, waistcoat, chadra, one knee up
    o = path('M-11 -46L-15 -14L-5 -13L1 -36L12 -22L7 -8L16 -7L21 -28L11 -46Z', CR) + line('M-10 -13V-3M11 -8V2', SK, 4.6) + line('M-10 -1h-6M11 3h6', '#3A1410', 3.6)
    o += path('M-9 -74Q0 -78 9 -74L15 -40Q0 -34 -15 -40Z', kurta) + path('M-9 -74L-3 -75L-2 -52H-10.500ZM9 -74L3 -75L2 -52H10.500Z', vest) + line('M-15 -41Q0 -35 15 -41', YE, 2)
    o += line('M8 -72L20 -80L17 -95', kurta, 5.4) + line('M-8 -72L-21 -78L-20 -93', kurta, 5.4) + ''.join(circ(x, y, 3.2, SK) + line(f'M{x} {y-2}l{d} -6', SK, 2) for x, y, d in ((17, -97, -1), (-20, -95, 1)))
    o += rect(-2.6, -80, 5.2, 7, SK) + circ(0, -86, 7, SK) + path('M-6.500 -84Q-6 -77 0 -76.500Q6 -77 6.500 -84Q0 -79.500 -6.500 -84Z', '#2A1414')
    o += path('M3 -96L9 -109L13 -102L18 -104L10 -92Z', turban, stroke=YE, sw=1) + path('M-9 -87Q-10 -100 1 -100Q11 -99 9 -87Q4 -94 -1 -94Q-6 -92 -9 -87Z', turban) + line('M-8 -90Q-2 -98 8 -93', YE, 1.3)
    return at(0, 0, o, sx=f)
def giddha(a, suit, dup, f=1):   # woman, 100 high: salwar suit, phulkari dupatta, paranda, hands about to clap
    o = path('M-10 -34C-16 -20 -14 -8 -9 -2H-3L-1 -30H1L3 -2H9C14 -8 16 -20 10 -34Z', dup) + line('M-7 0h-5M7 0h5', '#3A1410', 3)
    o += path('M-7.500 -73Q0 -77 7.500 -73L7 -56L15 -28Q0 -22 -15 -28L-7 -56Z', suit) + line('M-14.500 -30Q0 -24 14.500 -30', YE, 2.6)
    o += path('M-8 -92C-15 -80 -13 -58 -19 -34L-9 -38C-6 -58 -5 -70 -3 -78Z', dup) + line('M-14 -46l5 -1M-13.500 -56l6 -1M-12.500 -66l6 -1', YE, 2, dash='2 1.500')
    o += line('M7 -70L18 -76L16 -91', suit, 4.8) + line('M-6 -70L-16 -80L-8 -93', suit, 4.8) + circ(16, -93, 3, SK) + circ(-7, -95, 3, SK) + line('M14 -87h5M-11 -89h5', YE, 2)
    o += rect(-2.2, -79, 4.4, 7, SK) + circ(0, -85, 6.6, SK) + path('M-8 -78C-11 -96 8 -99 7.500 -87Q2 -92 -4 -88Q-6 -84 -5 -76Z', dup) + line('M-4.500 -88Q1 -93 7 -88', YE, 1.6)
    return at(0, 0, o, sx=f)
def house(a, w, h, c='#4A2438'): return rect(-w / 2, -h, w, h, c) + rect(-w / 2 - 4, -h - 6, w + 8, 7, '#5E3048') + ''.join(rect(-w / 2 + 4 + i * (w - 8) / 6, -h - 13, (w - 8) / 9, 8, '#5E3048') for i in range(6)) + path(f'M-7 0V-24Q0 -32 7 -24V0Z', '#2A0F20') + ''.join(rect(x * w - 6, -h * .7, 12, 14, '#FFC66A', 1) + line(f'M{x*w} {-h*.7}v14', '#7A3A20', 1.2) for x in (-.32, .32))
def field(a, y, c1='#2A4A3A', c2='#16302C'):   # winter wheat and mustard in flower
    r = random.Random(8); o = rect(0, y, 400, 830 - y, a.lin(c1, c2)); tuft = a.sym(line('M0 0V-13M-3 0L-6 -10M3 0L6 -10', '#4E8A4A', 1.6) + ''.join(circ(x, y_, 2, '#F2C93A') for x, y_ in ((0, -14), (-6, -11), (6, -11), (-2, -11), (3, -13))))
    for k in range(5): o += ''.join(at(x + r.uniform(-5, 5), y + 6 + k * 11, tuft, s=round(.55 + k * .13, 2)) for x in range(-4 + k % 2 * 9, 410, 19 - k))
    return o
def scene(a):
    a.add(rect(0, 0, 400, 820, a.lin(('#0B1533', 0), ('#1C2A56', .28), ('#5B3566', .52), ('#A84A52', .66))), stars(a, 70, 400, 330, '#E9F0FF'))
    a.add(at(60, 536, house(a, 84, 62)), at(354, 538, house(a, 72, 50)), at(118, 536, tree(a, 78, ('#2F4A48', '#24393E'), '#241A28')), at(300, 538, tree(a, 62, ('#2F4A48', '#24393E'), '#241A28')))
    a.add(*(at(x, y, f'<g transform="scale(1 .18)">{glow(a, 150, "#DDE6FF", .34)}</g>') for x, y in ((90, 520), (310, 506), (200, 540))), field(a, 530))
    a.add(path('M-10 640V612Q90 584 200 586T410 612V640Z', '#4A2A22'), at(200, 604, f'<g transform="scale(1 .26)">{g("lg0", glow(a, 190, "#FF9A3C", .8))}{g("lg1", glow(a, 260, "#FFC25A", .8))}</g>'))
    a.add(at(20, 624, cane(a, 340)), at(384, 624, cane(a, 340, -1, 4)))
    a.add(at(200, 470, g('halo', glow(a, 230, '#FF8A2A', .62))))
    fl = lambda n, *p: ''.join(at(x, y, g(f'lick k{i%3} f{n}', fire(a, h))) for i, (x, y, h) in enumerate(p))
    a.add(fl(2, (200, 596, 316)), fl(1, (180, 598, 222), (222, 598, 206)), fl(0, (166, 600, 138), (236, 600, 146), (201, 600, 200)), at(200, 604, logs(a, 128)), fl('b', (200, 604, 104), (178, 606, 62), (224, 606, 68)))
    for i, (x, y, s, w) in enumerate(((56, 620, 1.12, bhangra(a, YE, KH, PK)), (344, 620, 1.12, bhangra(a, '#38B0C9', KH, OR, -1)), (106, 612, .98, giddha(a, GR, PK)), (294, 612, .98, giddha(a, PK, YE, -1)))): a.add(at(x, y, ell(0, 1, 26, 5, '#12060A', o=.5) + g(f'jn j{i%2}', w), s=s))
    a.add(rect(0, 634, 400, 190, KH), rect(0, 634, 400, 190, cloth(a, 46)), rect(0, 634, 400, 190, a.lin((KH2, 0, .1), ('#2A0410', 1, .62))), band(a, 630, h=28))
    for i, (x, art, n) in enumerate(((78, rewri(a), 26), (200, peanut(a), 24), (322, corn(a), 26))):
        a.add(at(x, 718, basket(a, art, n, 98, i + 2)), g(f'offer o{i}', at(x, 676, circ(0, 10, 44, '#fff', fo=0) + g('hand', handful(a, art))), tap=True))
def cover(a):   # a phulkari all round, the fire at its foot
    a.add(rect(0, 0, 400, 820, KH), rect(0, 0, 400, 820, cloth(a, 40)), rect(35, 35, 330, 750, KH2), rect(38, 38, 324, 744, 'none', stroke=YE, sw=2.4, dash='6 3'), rect(44, 44, 312, 732, a.rad(('#8E1C3C', 0), (KH, .7), ('#6A0E28', 1), cy=.5, r=.75)))
    k = a.sym(bagh(15, YE, OR, PK, 6)); o = ''   # stepped corners inside the frame
    for sx in (-1, 1):
        for sy in (-1, 1): o += ''.join(at(200 + sx * (139 - i * 17), 410 + sy * (349 - j * 17), k, s=.96) for i in range(4) for j in range(4 - i))
    a.add(o, at(200, 742, glow(a, 130, '#FF8A2A', .7)), at(200, 752, at(0, -4, fire(a, 92)) + at(-20, 0, fire(a, 56)) + at(22, 0, fire(a, 60)) + logs(a, 78)))
a = Art(400, 820, 4); scene(a); a.save(OUT + 'scene.svg')
a = Art(400, 820, 9); cover(a); a.save(OUT + 'cover.svg')
t = open(OUT + 'cover.svg').read(); open(OUT + 'cover.svg', 'w').write(t.replace('<svg ', '<svg preserveAspectRatio="none" ', 1))   # the frame must stretch to every phone
a = Art(240, 40); a.add(*(at(120 + s * (30 + i * 27), 20, a.sym(bagh(12, *((YE, OR, PK) if i % 2 else (PK, YE, OR)), 5))) for s in (-1, 1) for i in range(4)), at(120, 20, bagh(18, OR, YE, PK, 6))); a.save(OUT + 'divider.svg')
