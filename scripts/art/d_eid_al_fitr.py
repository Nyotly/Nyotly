"""Eid al-Fitr (eid-al-fitr-001): Chaand Raat on an old-city terrace. The guest lifts the new moon out of the clouds; lanterns light."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/eid-al-fitr-001/assets/')
SIL = ('#F2F7F4', '#7F9C93')
def moon(a, r):   # a real new crescent: thin, lit on the side of the sun that has just set (lower right)
    d = f'M0 {-r}A{r} {r} 0 0 1 0 {r}A{r*1.07:.1f} {r*1.07:.1f} 0 0 0 0 {-r}Z'
    return at(0, 0, circ(0, 0, r, '#BFE3D6', o=.07) + path(d, a.lin('#FFFFFF', '#DCE8E3', '#F7FBF9')) + ''.join(circ(*pt(r * f, t), r * q, '#A9BFB7', o=.4) for f, t, q in ((.88, -34, .035), (.86, 4, .05), (.9, 22, .03), (.88, 46, .035))), r=42)
def bank(a, w, cs, seed, n=9):   # one soft cloud bank, flat below, w wide, standing on (0,0)
    r = random.Random(seed); d = f'M{-w/2} 0a9 9 0 0 1 0-18H{w/2}a9 9 0 0 1 0 18Z'
    for i in range(n):
        t = (i + .5) / n; q = w * .105 * (math.sin(math.pi * t) * .9 + .35) * r.uniform(.8, 1.2); x = -w / 2 + w * t; d += f'M{x-q:.0f} {-10-q*.55:.0f}a{q:.0f} {q:.0f} 0 1 1 {2*q:.0f} 0a{q:.0f} {q:.0f} 0 1 1 {-2*q:.0f} 0Z'
    return path(d, a.lin(*cs))
def arch(w, h, f, **k): return path(pointed(w, h), f, **k)
def house(a, w, h, wall, edge, lit, cols, rows, dome=False, jh=True):   # old-city house standing on (0,0), left edge at 0
    o = rect(0, -h, w, h, wall) + rect(-3, -h, w + 6, 6, edge) + ''.join(arch(8, 10, edge) .replace('<path', f'<path transform="translate({5+i*10} {-h})"') for i in range(int(w / 10))); W = ''
    for r in range(rows):
        for c in range(cols):
            x, y = w * (c + .5) / cols, -h + 46 + r * 56; o += at(x, y, arch(20, 34, edge) + rect(-13, 0, 26, 4, edge)); W += at(x, y - 1, arch(14, 28, lit) + line('M0 -26V0M-7 -11H7', wall, 1.3))
    if dome: o += at(w * .5, -h - 8, rect(-15, -12, 30, 14, wall) + path('M-15 -12C-21 -26 -8 -34 0 -46C8 -34 21 -26 15 -12Z', wall) + line('M0 -45V-56', SIL[1], 1.6))
    if jh: o += at(w * .5, -h + 128, rect(-24, -4, 48, 22, edge, 2) + path('M-27 -44Q0 -66 27 -44Z', edge) + ''.join(rect(x, -44, 3, 42, edge) for x in (-22, -8, 6, 19)) + ''.join(circ(-18 + 9 * i, 7, 3, 'none', stroke=wall, sw=1.4) for i in range(5))); W += at(w * .5, -h + 124, rect(-19, -40, 38, 40, lit, o=.8) + ''.join(rect(x, -40, 3, 40, edge) for x in (-8, 6)))
    return o, W
def sevai(a, w=120):   # a bowl of sheer khurma: vermicelli in milk, pistachio, almond and dates. Stands on (0,0)
    b = a.lin('#5F7C73', '#F7FBF9', '#A9C0B7', '#4F6B63', a=0); h = w * .4; r = random.Random(3)
    o = shadow(w * .44, w * .07, .28, '#01110f') + path(f'M{-w*.2} 0H{w*.2}L{w*.16} {-h*.16}H{-w*.16}Z', b) + path(f'M{-w*.5} {-h}C{-w*.46} {-h*.3} {-w*.24} {-h*.12} 0 {-h*.12}C{w*.24} {-h*.12} {w*.46} {-h*.3} {w*.5} {-h}Z', b)
    o += ''.join(at(x * w, -h * (.52 - abs(x) * .1), petal(12, 5, '#2F7A68'), r=180) + circ(x * w, -h * .62, 1.7, '#1E6A59') for x in (-.32, -.16, 0, .16, .32))
    o += ell(0, -h, w * .5, w * .12, '#E9F2EE') + ell(0, -h + 1, w * .45, w * .098, '#F9EFD8')
    for i in range(34): t = r.uniform(0, 6.28); q = r.uniform(.05, .8); x, y = math.cos(t) * q * w * .42, -h + math.sin(t) * q * w * .085; o += line(f'M{x-7:.1f} {y:.1f}q4 {r.uniform(-4,4):.1f} 7 0t7 {r.uniform(-2,2):.1f}', r.choice(('#E3BE7A', '#C98F45', '#F2D9A2')), 1.2)
    for i in range(13): t = i * 2.4; q = .15 + .055 * i; o += at(math.cos(t) * q * w * .42, -h + math.sin(t) * q * w * .08, (ell(0, 0, 4, 1.7, '#7FA84A'), ell(0, 0, 4.6, 2, '#FFF6E2', stroke='#C79A5E', sw=.5), ell(0, 0, 4.2, 2.6, '#6E2B16'))[i % 3], r=i * 47 % 60 - 30)
    return o + line(f'M{w*.2} {-h-2}L{w*.56} {-h*1.75}', '#C9D8D2', 3) + g('steam', *(line(f'M{x} {-h-8}q-9 -14 0 -28t0 -28', '#F2F7F4', 2.6, o=.5) for x in (-22, 0, 20)))
def dates(a, w=54):
    o = shadow(w * .5, 4, .25, '#01110f') + path(f'M{-w/2} -12Q0 10 {w/2} -12Z', a.lin('#F2F7F4', '#6F8D83', a=0)) + ell(0, -12, w / 2, 6, '#DCE8E3')
    return o + ''.join(at(x, y, ell(0, 0, 8, 4.6, a.rad('#A8542A', '#4A1A0C', cx=.35, cy=.25, r=.9)), r=q) for x, y, q in ((-14, -14, -18), (13, -14, 22), (0, -12, 4), (-6, -20, 12), (8, -21, -14), (0, -26, 6)))
def city(a, y):   # three depths of rooftops
    o = at(200, y, mosque(a, 268, '#0C4238', '#F3D48C')); W = ''
    for x, w, h, c, e, cols, rows, dm in ((-6, 74, 176, '#0F4A40', '#0A3831', 2, 2, False), (332, 76, 196, '#0F4A40', '#0A3831', 2, 2, False), (-22, 62, 118, '#072F29', '#04211D', 1, 2, True), (356, 66, 128, '#072F29', '#04211D', 1, 2, True)):
        p, q = house(a, w, h, c, e, a.lin('#FFF0BF', '#F0B04A'), cols, rows, dm, jh=cols > 1); o += at(x, y, p); W += at(x, y, q)
    return o, W
def terrace(a, y, H):
    tile = a.tile(50, 50, rect(0, 0, 50, 50, '#0B3D35') + star8(20, 'none', stroke='#2E7D6B', sw=1.2, t='translate(25 25)') + star8(9, '#14574A', t='translate(25 25)') + ''.join(circ(x, z, 6, 'none', stroke='#2E7D6B', sw=1) for x in (0, 50) for z in (0, 50)))
    o = rect(0, y, 400, H - y, '#0B3D35') + f'<g transform="translate(200 {y}) scale(1.35 .5)">{rect(-200, 0, 400, 480, tile)}</g>' + rect(0, y, 400, H - y, a.lin(('#03201D', 0, .75), ('#03201D', .35, .1), ('#03201D', 1, .85)))
    lat = a.tile(20, 20, line('M10 0L20 10L10 20L0 10Z', '#8FB3A7', 1.6) + circ(10, 10, 3, 'none', stroke='#8FB3A7', sw=1.4))
    o += rect(0, y - 34, 400, 34, '#05271F', o=.72) + rect(0, y - 34, 400, 34, lat) + rect(0, y - 40, 400, 8, a.lin('#CFE0D9', '#6F9488')) + rect(0, y - 3, 400, 7, a.lin('#7FA396', '#33584E'))
    return o + ''.join(rect(x - 8, y - 52, 16, 56, a.lin('#4F786C', '#C3D8D0', '#4F786C', a=0)) + at(x, y - 52, path('M-9 0C-12 -10 -4 -14 0 -21C4 -14 12 -10 9 0Z', '#B4CDC4')) for x in (28, 142, 258, 372))
def scene():
    a = Art(400, 820); H = 820
    a.add(rect(0, 0, 400, H, a.lin(('#021A18', 0), ('#053029', .25), ('#0D5547', .5), ('#4D947F', .66), ('#E2CFA0', .74))), stars(a, 70, h=400, c='#EAF5F0'))
    a.add(g('halo', at(200, 292, glow(a, 170, '#DFF5EC', .55))), g('moon', at(200, 292, glow(a, 74, '#EAF7F1', .5) + moon(a, 50))))
    a.add(g('back', at(200, 508, bank(a, 330, ('#A9D3C3', '#6FAE9A'), 4, 13))))
    c, W = city(a, 590); a.add(c, g('win', W))
    a.add(g('cl', at(96, 470, bank(a, 270, ('#F4FAF7', '#A9CDBF', '#5D9C8A'), 11))), g('cr', at(306, 484, bank(a, 280, ('#F4FAF7', '#A9CDBF', '#5D9C8A'), 23))))
    a.add(bulbs(a, -5, 452, 405, 440, 34, 15), terrace(a, 604, H))
    for x, y, h in ((44, 212, 104), (356, 256, 116)): a.add(line(f'M{x} -5V{y+3}', '#8FB3A7', 1.3), g('fan f' + ('a' if x < 200 else 'b'), at(x, y, fanous(a, h, SIL, ('#FFF3C9', '#F0A93C')))))
    cloth = a.lin('#F5EFE0', '#CFC6AC')
    a.add(ell(200, 706, 186, 44, '#011512', o=.5), ell(200, 694, 176, 40, cloth), ell(200, 694, 164, 35, 'none', stroke='#1E6A59', sw=1.6), g('lace', ''.join(at(200 + math.cos(t) * 170, 694 + math.sin(t) * 37.5, circ(0, 0, 2.4, '#1E6A59')) for t in (i * math.pi / 22 for i in range(44)))))
    a.add(at(92, 698, dates(a)), at(306, 700, dates(a, 46)), at(200, 708, sevai(a, 132)))
    a.save(OUT + 'scene.svg')
def cover(H=820, name='cover.svg'):   # tall for phones, 400 x 500 for laptops
    a = Art(400, H, 9); m = 128 if H > 600 else 150
    a.add(rect(0, 0, 400, H, a.lin(('#04231F', 0), ('#073B33', .55), ('#0B4A3F', .76), ('#2C7362', .9))), stars(a, 60, h=H - 260, c='#EAF5F0'), at(200, m, glow(a, 170, '#DFF5EC', .42) + moon(a, 58)))
    for x, y, h in ((40, 60, 92), (362, 96, 104)): a.add(line(f'M{x} -5V{y+3}', '#8FB3A7', 1.3), at(x, y, fanous(a, h, SIL, ('#FFF3C9', '#F0A93C'))))
    a.add(at(200, H - 94, bank(a, 380, ('#3F8672', '#1E6656'), 5, 13)))
    c, W = city(a, H - 20); a.add(at(0, 0, c + W), bulbs(a, -5, H - 130, 405, H - 144, 26, 15), at(70, H + 16, bank(a, 300, ('#5FA08D', '#0A3F36'), 8, 12)), at(330, H + 18, bank(a, 270, ('#5FA08D', '#0A3F36'), 13, 11)), rect(0, H - 40, 400, 40, a.lin(('#0A3F36', 0, 0), ('#0A3F36', 1))))
    a.save(OUT + name)
def divider():
    a = Art(240, 44); s = SIL[0]
    a.add(line('M14 22H84M156 22H226', '#9DBDB1', 1.3), *(at(x, 22, star8(r, '#9DBDB1')) for x, r in ((14, 3), (92, 5), (148, 5), (226, 3))), at(118, 22, moon(a, 17)), at(136, 12, star5(5, s))); a.save(OUT + 'divider.svg')
scene(); cover(); cover(500, 'wide.svg'); divider()
