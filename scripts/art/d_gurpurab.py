"""Gurpurab (gurpurab-001): a golden gurdwara in its sarovar on Kartik Purnima night; five diyas on the parikrama light it part by part."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/gurpurab-001/assets/')
BAS = '#F7B916'; NAVY = '#17265E'
def khanda(s, c):   # double-edged khanda, chakkar, two kirpans; centred on (0,0), about 2s high
    o = path('M0-52C7-44 9-34 7-22L5 30H-5L-7-22C-9-34-7-44 0-52Z', c) + path('M-13 28H13L10 34H-10Z', c) + rect(-3, 34, 6, 12, c) + circ(0, 49, 4.4, c) + circ(0, -8, 21, 'none', stroke=c, sw=5)
    for m in (1, -1): o += at(0, 0, path('M-27-44C-47-24-49 8-30 27C-21 36-10 41 6 45L9 39C-6 34-16 29-23 21C-37 5-38-20-27-44Z', c) + path('M3 40L15 47L12 53L0 46Z', c) + line('M-13 45L-7 32', c, 3), sx=m)
    return at(0, 0, o, s=s / 52)
def ribdome(a, w, h, ln='#A8661A', fin=True, c=('#B87418', '#FFE48A', '#F0B12C', '#9A5A12')):   # fluted golden dome with an upturned lotus and kalash, sits on (0,0)
    g_ = a.lin(*c, a=0); r = w / 2; o = path(f'M{-r*.86} 0C{-r*1.22} {-h*.4} {-r*.86} {-h*.84} {-r*.2} {-h*.98}H{r*.2}C{r*.86} {-h*.84} {r*1.22} {-h*.4} {r*.86} 0Z', g_, stroke=ln, sw=.6)
    o += ''.join(path(f'M{k*r*.86:.1f} 0C{k*r*1.22:.1f} {-h*.4:.1f} {k*r*.86:.1f} {-h*.84:.1f} {k*r*.2:.1f} {-h*.98:.1f}', 'none', stroke=ln, sw=.8, so=.6) for k in (-.72, -.42, -.14, .14, .42, .72))
    o += ''.join(at(k * r * .13, -h * .99, petal(-h * .2, r * .13, '#FFE9A0', stroke=ln, sw=.4), r=-k * 17) for k in (-2, -1, 0, 1, 2)) + ell(0, -h * 1.0, r * .24, h * .035, g_, stroke=ln, sw=.4)
    o += ''.join(at((i - 3.5) * r * .235, 0, petal(h * .13, r * .1, '#FFE9A0', stroke=ln, sw=.4)) for i in range(8))
    if fin: o += circ(0, -h * 1.07, h * .06, g_) + ell(0, -h * 1.15, h * .035, h * .02, g_) + path(f'M{-h*.02} {-h*1.15}L0 {-h*1.42}L{h*.02} {-h*1.15}Z', g_) + path(f'M{-h*.13} {-h*1.3}Q0 {-h*1.41} {h*.13} {-h*1.3}Z', g_)
    return o
def chhatri(a, w=26, day=False):   # small domed kiosk
    gd = a.lin('#B87418', '#FFE48A', '#B87418', a=0); return rect(-w * .5, -w * .8, w, w * .8, '#8A4E14' if not day else '#B26D1C') + ''.join(rect(x * w - 1.2, -w * .8, 2.4, w * .8, gd) for x in (-.44, -.15, .15, .44)) + path(f'M{-w*.66} {-w*.78}Q0 {-w*.98} {w*.66} {-w*.78}V{-w*.88}Q0 {-w*1.06} {-w*.66} {-w*.88}Z', gd) + at(0, -w * .92, ribdome(a, w * .9, w * .72)) + rect(-w * .56, -3, w * 1.12, 3, gd)
def gurdwara(a, day=False):   # marble below, gold above; stands on (0,0), 220 wide, 240 high
    gd = a.lin('#FFE58E', '#F0AE28', '#BC7418'); gs = a.lin('#B87418', '#FFE48A', '#F2B632', '#A8661A', a=0); ln = '#A8661A'; mb = a.lin('#FFFFFF', '#E6E0F0' if not day else '#F6E7CB'); dk = '#5B2E14'; o = ''
    o += rect(-116, -7, 232, 7, a.lin('#FFFFFF', '#BFC3DA')) + rect(-110, -11, 220, 5, '#F6F4FA') + rect(-105, -58, 210, 48, mb)
    for i in range(7):   # marble storey with inlay
        x = -90 + i * 30; o += rect(x - 13.5, -55, 27, 42, 'none', stroke='#C9A25E', sw=.7) + at(x, -13, path(cusped(17, 31, 5), a.lin('#3B2A3F', '#7A4A24'), stroke='#C9A25E', sw=1)) + ''.join(circ(x + q * 10, -49, 1.5, c) for q, c in ((-1, '#C4452E'), (0, '#2B8A6C'), (1, '#C4452E')))
    o += rect(-109, -64, 218, 7, gs) + ''.join(rect(-107 + i * 5.1, -70, 1.6, 6, '#FFE48A') for i in range(43)) + rect(-109, -72, 218, 2.4, gs)
    o += rect(-101, -118, 202, 46, gd)
    for i in (0, 1, 2, 6, 7, 8): x = -88 + i * 22; o += rect(x - 9.6, -115, 19.2, 42, 'none', stroke=ln, sw=.8) + at(x, -75, path(cusped(12, 29, 5), dk, stroke='#FFF0B0', sw=1)) + line(f'M{x-7} -110H{x+7}', ln, 1, dash='1.4 2')
    o += rect(-32, -122, 64, 50, gs) + ''.join(rect(q * 27 - 3, -118, 6, 44, '#D8921E', 2, stroke='#FFE9A0', sw=.6) for q in (-1, 1)) + at(0, -75, path(cusped(36, 42, 7), dk, stroke='#FFF0B0', sw=1.4))
    o += path('M-114-116Q0-124 114-116L106-126Q0-132-106-126Z', gs, stroke=ln, sw=.6) + ''.join(at(-100 + i * 10, -126 - 4 * (1 - (abs(i - 10) / 10) ** 2), path('M-3.6 0C-5-5-1.500-7 0-10C1.500-7 5-5 3.6 0Z'.replace('.500', '.5'), '#FFD95E', stroke=ln, sw=.4)) for i in range(21))
    o += rect(-42, -152, 84, 26, gd) + ''.join(at(-32 + i * 16, -130, path(cusped(10, 18, 5), dk, stroke='#FFF0B0', sw=.9)) for i in range(5)) + path('M-50-150Q0-157 50-150L45-157Q0-163-45-157Z', gs, stroke=ln, sw=.6)
    for s in (-1, 1): o += at(s * 91, -126, chhatri(a, 25, day)) + at(s * 60, -128, chhatri(a, 16, day))
    return o + at(0, -159, ribdome(a, 80, 52))
def nishan(a, h=250):   # Nishan Sahib: the whole pole is wrapped in basanti cloth
    p = a.lin('#D9920C', '#FFDE6B', '#C98208', a=0); return rect(-9, -8, 18, 8, '#F4F1FA', 1) + rect(-13, -3, 26, 4, '#D5D3E6', 1) + rect(-2.6, -h + 14, 5.2, h - 20, p) + line(f'M-2.4 {-h+40}' + ''.join(f'M-2.4 {-h+40+i*18}l4.800 6'.replace('.800', '.8') for i in range(int((h - 60) / 18))), '#B87408', .9, o=.6) + at(0, -h + 10, khanda(9, '#E4E8F4')) + g('gp-flag', path(f'M2 {-h+24}Q26 {-h+22} 58 {-h+46}Q28 {-h+50} 2 {-h+66}Z', a.lin('#FFD84A', '#F3A90E', a=0)) + at(19, -h + 43, khanda(11, NAVY)))
def far(a, c='#33417F', c2='#26326A'):   # the arcade round the water, from (0,0)
    o = rect(0, -36, 400, 36, c) + rect(0, -39, 400, 4, '#4A5A9C') + ''.join(at(9 + i * 14.7, -3, path(cusped(8.6, 24, 5), c2)) for i in range(27))
    for x, h in ((26, 92), (366, 76)): o += rect(x - 13, -h, 26, h, c) + ''.join(at(x, -h + 26 + k * 24, path(cusped(12, 17, 5), c2)) for k in range(int((h - 40) / 24) + 1)) + rect(x - 16, -h - 3, 32, 4, '#4A5A9C') + at(x, -h - 3, path('M-12 0C-16-10-9-18 0-24C9-18 16-10 12 0Z', c) + line('M0-23V-31', '#6A79B8', 1.6))
    return o
def dots(pts, r=1.7, c='#FFE9A0'): return ''.join(circ(x, y, r, c) for x, y in pts)
def halo(a, pts, r=8): h = a.sym(circ(0, 0, r, a.rad(('#FFD36B', 0, .75), ('#FFB52E', 1, 0)))); return ''.join(at(x, y, h) for x, y in pts)
def bulbsat(a, pts, r=1.8): return halo(a, pts, r * 4) + dots(pts, r)
def firework(a, r, c, n=18, seed=1):
    q = random.Random(seed); o = glow(a, r * .8, c, .35)
    for i in range(n):
        d = i * 360 / n; k = q.uniform(.84, 1); x0, y0 = pt(r * .3, d); x1, y1 = pt(r * k, d); y1 += r * .07; o += path(f'M{x0:.1f} {y0:.1f}L{x1:.1f} {y1:.1f}', stroke=c, sw=1.3, cap='round', so=.85) + circ(x1, y1, 1.9, '#FFFBE6')
        x2, y2 = pt(r * .58, d + 180 / n); o += circ(x2, y2 + r * .03, 1.3, c)
    return o
def bigdiya(a, w=50): return diya(a, w)
def scene(a):
    a.add(rect(0, 0, 400, 470, a.lin('#0C1540', '#17265E', '#3A3F86', '#7A5A8E')), stars(a, 70, 400, 330, '#FFF3D0'), at(52, 268, glow(a, 60, '#FFF3C8', .5) + circ(0, 0, 17, a.rad('#FFFDF0', '#F3E2B4', cx=.4, cy=.4, r=.7)) + circ(-5, -4, 4, '#E2CF9C', o=.5) + circ(5, 5, 3, '#E2CF9C', o=.5)))
    for i, (x, y, r, c) in enumerate(((104, 258, 44, '#FFC83A'), (350, 322, 34, '#FF8A5C'), (284, 246, 38, '#8FC7FF'), (36, 336, 28, '#FFE9A0'))): a.add(at(x, y, g(f'gp-fw f{i}', firework(a, r, c, 18, i))))
    Y = 462; a.add(at(200, Y - 90, g('gp-lit', glow(a, 210, '#FFC24A', .6))), at(0, Y, far(a)), at(322, Y, nishan(a, 214)))
    b = a.sym(gurdwara(a)); a.add(at(196, Y, b)); a.add(rect(0, Y, 400, 170, a.lin('#33417F', '#1B2A66', '#111B48')))
    a.add(f'<g opacity=".55"><g transform="translate(196 {Y}) scale(1 -.78)">{b}</g></g>', rect(0, Y, 400, 150, a.lin(('#1B2A66', 0, .1), ('#14205A', .6, .55), ('#111B48', 1, .95))))
    r = a.rng; a.add(''.join(rect(r.uniform(-10, 380), y, r.uniform(20, 90), r.uniform(.8, 1.8), c, 1, o=round(r.uniform(.25, .6), 2)) for y in [Y + 4 + i * 3.1 for i in range(44)] for c in (r.choice(('#0F1A4A', '#0F1A4A', '#5E6DB0')),)), rect(0, Y - 1, 400, 2, '#C9CCE6', o=.7))
    a.add(g('gp-dim', rect(0, 0, 400, 602, '#0A1238', o=.46)))
    # the parikrama: marble steps down to the water, inlay border
    a.add(rect(0, 602, 400, 10, a.lin('#D9D7EA', '#9FA3C8')), rect(0, 612, 400, 12, a.lin('#EFECF6', '#B4B6D6')), rect(0, 624, 400, 200, a.lin('#F5EFF0', '#CFCBE0', '#8E90BC')), rect(0, 623, 400, 2.4, '#FFFFFF'))
    a.add(rect(0, 676, 400, 30, '#3A2A5E'), rect(0, 674, 400, 2.4, '#D9A441'), rect(0, 705, 400, 2.4, '#D9A441'), ''.join(at(20 + i * 40, 691, a.sym(star8(11, '#F3EEF6') + star8(7.4, '#C4452E') + circ(0, 0, 3, BAS))) + (at(40 + i * 40, 691, a.sym(ring(4, 0, petal(9, 3.4, BAS), 0))) if i < 10 else '') for i in range(10)))
    a.add(*(line(f'M{200+(x-200)*.9:.0f} 708L{200+(x-200)*1.35:.0f} 822', '#8587B4', .9, o=.6) for x in range(0, 401, 66)), line('M0 752H400', '#8587B4', .9, o=.6))
    a.add(swags(a))
    X = (64, 132, 200, 268, 336)
    lamps = ''.join(g(f'gp-d d{i}', at(x - 6, 664, circ(6, -14, 32, '#fff', fo=0) + g('gp-pool', ell(6, 3, 50, 12, a.rad(('#FFC24A', 0, .85), ('#FFC24A', 1, 0)))) + bigdiya(a, 46)), tap=True) for i, x in enumerate(X))
    bx = lambda pts: [(196 + x, Y + y) for x, y in pts]
    arc = lambda x: bulbsat(a, [(9 + i * 14.7, Y - 38) for i in range(27) if x[0] <= 9 + i * 14.7 <= x[1]], 1.5) + ''.join(at(9 + i * 14.7, Y - 3, path(cusped(8.6, 24, 5), '#FFC24A', o=.9)) for i in range(27) if x[0] <= 9 + i * 14.7 <= x[1])
    tow = lambda x, h: bulbsat(a, [(x + q * 16, Y - h - 3) for q in (-1, -.5, 0, .5, 1)] + [(x, Y - h - 34)], 1.6) + ''.join(at(x, Y - h + 26 + k * 24, path(cusped(12, 17, 5), '#FFC24A', o=.9)) for k in range(int((h - 40) / 24) + 1))
    win = lambda xs, y, w, h, n: ''.join(at(196 + x, Y + y, path(cusped(w, h, n), a.sym and '#FFD46A')) for x in xs)
    L = [arc((0, 88)) + tow(26, 92), win([-90 + i * 30 for i in range(7)], -13, 14, 28, 5) + bulbsat(a, bx([(-105 + i * 14, -60) for i in range(16)])),
         bulbsat(a, bx([(40 * k * (.86 if t == 0 else 1), -159 - 52 * u) for u, k0 in ((.02, .9), (.2, 1.0), (.4, 1.0), (.6, .9), (.78, .7), (.92, .42)) for k in (-k0, k0) for t in (1,)] + [(0, -233)]), 1.9) + win([-32 + i * 16 for i in range(5)], -130, 8, 16, 5),
         win([-88 + i * 22 for i in (0, 1, 2, 6, 7, 8)], -75, 10, 26, 5) + win([0], -75, 31, 39, 7) + bulbsat(a, bx([(-108 + i * 13.5, -119 - 5 * (1 - (abs(i - 8) / 8) ** 2)) for i in range(17)])),
         arc((306, 400)) + tow(366, 76) + at(322, Y - 170, glow(a, 60, '#FFE08A', .5))]
    ref = lambda i: ''.join(ell(196 + x, Y + y, w, 1.6, '#FFD46A', o=.75) for x, y, w in {0: [(-170, 9, 16), (-170, 17, 12), (-140, 7, 14), (-168, 27, 7)], 1: [(-90 + k * 30, 12, 7) for k in range(7)] + [(-90 + k * 30, 20, 5) for k in range(7)], 2: [(0, 122, 26), (0, 130, 18), (0, 138, 11), (0, 114, 32)], 3: [(-88 + k * 22, 62 + (k % 2) * 5, 6) for k in range(9)] + [(-88 + k * 22, 74 - (k % 2) * 4, 5) for k in range(9)], 4: [(170, 9, 16), (150, 17, 12), (126, 7, 8), (168, 27, 7)]}[i])
    a.add(f'<g>{lamps}' + ''.join(g(f'gp-l gp-l{i}', L[i], ref(i)) for i in range(5)) + '</g>')
def swags(a): return ''.join(garland(a, i * 100, 626, i * 100 + 100, 626, 9, 11, lambda k: marigold(a, 5.2) if k % 3 else marigold(a, 5.2, ('#FFFFFF', '#F6F0DC', '#D8D2B4'))) for i in range(4))
def cover(a):   # amrit vela: the same place at first light
    B = '#FFF8E3'; Y = 372; a.add(rect(0, 0, 400, Y, a.lin(('#2A3C86', 0), ('#7C74B0', .3), ('#F3B48C', .62), ('#FFE08A', 1)))); r = a.rng
    a.add(stars(a, 22, 400, 90, '#FFF3D0'), at(200, Y - 60, glow(a, 230, '#FFF1B8', .95)), at(66, 128, cloud(110, '#FFD9B8', .55)), at(338, 176, cloud(90, '#FFE6B8', .6)))
    a.add(f'<g opacity=".6">{at(0, Y, far(a, "#E7B58E", "#C98E70"))}</g>', at(50, Y, nishan(a, 292)))
    b = a.sym(gurdwara(a, True)); a.add(at(234, Y, b, s=1.24), rect(0, Y, 400, 110, a.lin('#F7C978', '#FFE9B0', B)), f'<g opacity=".5"><g transform="translate(234 {Y}) scale(1.24 -.6)">{b}</g></g>', rect(0, Y, 400, 110, a.lin(('#FFE3A0', 0, .1), (B, .8, .9), (B, 1, 1))))
    a.add(''.join(rect(r.uniform(-10, 380), y, r.uniform(20, 90), r.uniform(1, 2), '#FFF8E3', 1, o=round(r.uniform(.4, .8), 2)) for y in [Y + 5 + i * 4 for i in range(20)]), rect(0, Y - 1, 400, 2, '#fff', o=.8))
    a.add(*(at(x, y, line('M-6-2Q-3-5 0 0Q3-5 6-2', '#4A3A6E', 1.4), s=s) for x, y, s in ((322, 92, 1), (342, 82, .8), (356, 98, .7), (120, 74, .8), (304, 74, .6))))
for n, h, f in (('scene', 820, scene), ('cover', 480, cover)): a = Art(400, h, 13); f(a); a.save(OUT + n + '.svg')
a = Art(240, 48); a.add(line('M6 40H234', '#D9920C', 1.4), *(at(x - w * .06, 40, diya(a, w)) for x, w in ((56, 24), (88, 28), (120, 34), (152, 28), (184, 24)))); a.save(OUT + 'divider.svg')
