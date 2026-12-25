"""Batch 2 of the 2026-12 upgrade: full cover scenes for the next designs. Each continues the design's own opening (same objects, same colours).
    python3 scripts/art/upgrade_batch2.py [name …]"""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from stagecraft import *

# ── shared pieces ──
def snow(a, n, w, h, seed=3, y0=0): r = random.Random(seed); return ''.join(circ(r.uniform(0, w), r.uniform(y0, h), r.choice((1.2, 1.7, 2.4, 3.2)), '#fff', o=round(r.uniform(.45, .95), 2)) for _ in range(n))
def pine(a, h, c=('#2C6B4A', '#123F2C'), snowy=True, tiers=5):
    o = rect(-h * .035, -h * .1, h * .07, h * .12, '#5A3A20'); f = a.lin(c[0], c[1])
    for i in range(tiers):
        t = i / tiers; y = -h * (.08 + .19 * i); w = h * (.33 - .055 * i); o += path(f'M{-w:.1f} {y:.1f}Q{-w*.5:.1f} {y-h*.02:.1f} 0 {y-h*.27:.1f}Q{w*.5:.1f} {y-h*.02:.1f} {w:.1f} {y:.1f}Q{w*.66:.1f} {y+h*.035:.1f} {w*.33:.1f} {y:.1f}Q0 {y+h*.04:.1f} {-w*.33:.1f} {y:.1f}Q{-w*.66:.1f} {y+h*.035:.1f} {-w:.1f} {y:.1f}Z', f)
        if snowy: o += path(f'M{-w*.42:.1f} {y-h*.075:.1f}Q{-w*.2:.1f} {y-h*.12:.1f} 0 {y-h*.27:.1f}Q{w*.2:.1f} {y-h*.12:.1f} {w*.42:.1f} {y-h*.075:.1f}Q{w*.24:.1f} {y-h*.05:.1f} {w*.12:.1f} {y-h*.09:.1f}Q0 {y-h*.05:.1f} {-w*.14:.1f} {y-h*.09:.1f}Q{-w*.28:.1f} {y-h*.05:.1f} {-w*.42:.1f} {y-h*.075:.1f}Z', '#F4F9FF', o=.94)
    return o
def bauble(a, r, c, cap='#E8C063'): return line(f'M0 {-r*1.7}V{-r*1.1}', '#E8C063', 1.2) + rect(-r * .22, -r * 1.22, r * .44, r * .3, cap, 1) + circ(0, 0, r, a.rad((c[0], 0), (c[1], .55), (c[2], 1), cx=.35, cy=.3, r=.85)) + ell(-r * .35, -r * .42, r * .2, r * .13, '#fff', o=.75)
def wreath(a, r): return ''.join(at(*pt(r, i * 10), a.sym(leaf(-r * .5, r * .17, '#3F8A55', '#1C5135')), r=i * 10 + (40 if i % 2 else 140)) for i in range(36)) + ''.join(circ(*pt(r * (.9 + .2 * (i % 2)), i * 30 + 8), r * .09, '#D8344A') for i in range(12)) + at(0, r * .98, bow(a, r * .9))
def bow(a, w, c=('#E23B4E', '#8E1226')): f = a.lin(c[0], c[1]); return path(f'M0 0C{-w*.2} {-w*.36} {-w*.62} {-w*.34} {-w*.56} {-w*.02}C{-w*.6} {w*.24} {-w*.2} {w*.2} 0 0ZM0 0C{w*.2} {-w*.36} {w*.62} {-w*.34} {w*.56} {-w*.02}C{w*.6} {w*.24} {w*.2} {w*.2} 0 0Z', f) + path(f'M{-w*.06} 0L{-w*.32} {w*.62}L{-w*.16} {w*.54}L{-w*.04} {w*.64}L{w*.03} 0ZM{w*.06} 0L{w*.32} {w*.62}L{w*.16} {w*.54}L{w*.04} {w*.64}L{-w*.03} 0Z', c[1]) + ell(0, 0, w * .11, w * .13, c[0])

# ── Christmas & New Year ──
def enchanted():   # the parlour on Christmas Eve: the lit tree, a fire with stockings, snow at the window, presents on the rug
    a = Art(400, 480); a.add(rect(0, 0, 400, 480, a.lin('#173A33', '#235247')), rect(0, 0, 400, 392, a.tile(40, 60, at(20, 20, petal(12, 4, '#2F6A59')) + at(20, 20, petal(9, 3, '#2F6A59'), r=50) + at(20, 20, petal(9, 3, '#2F6A59'), r=-50) + line('M20 20V34', '#2F6A59', 1)), o=.7), rect(0, 300, 400, 92, a.lin('#12302A', '#0F2823')), *(rect(x, 312, 56, 68, 'none', 2, stroke='#2C5A4C', sw=2) for x in range(8, 400, 66)), rect(0, 296, 400, 7, '#3A6C5C'))
    a.add(rect(0, 390, 400, 90, a.lin('#8A5230', '#5E341C')), *(line(f'M{200+(x-200)*.8:.0f} 390L{200+(x-200)*1.3:.0f} 480', '#4A2814', 1.2, o=.6) for x in range(-60, 480, 44)), ell(200, 448, 190, 34, '#A8283A'), ell(200, 448, 178, 29, 'none', stroke='#F2D59A', sw=2.4, dash='6 5'))
    # window with snow
    a.add(at(74, 210, rect(-52, -150, 104, 158, '#F4EAD8', 4) + rect(-44, -142, 88, 140, a.lin('#16264E', '#3C5A92')) + path('M-44 -30Q-20 -52 6 -34T44 -40V-2H-44Z', '#DCE8F8') + at(-20, -22, pine(a, 46)) + at(22, -24, pine(a, 58)) + circ(20, -116, 10, '#FFF1C4') + at(-44, -142, snow(a, 34, 88, 130)) + rect(-2.5, -142, 5, 140, '#F4EAD8') + rect(-44, -76, 88, 5, '#F4EAD8') + rect(-58, 4, 116, 9, '#FFFaf0', 2)), at(16, 46, drape(a, 0, 0, 30, 190, ('#A8283A', '#D84A5C', '#741424'), 3, -4)), at(132, 46, drape(a, -30, 0, 30, 190, ('#A8283A', '#D84A5C', '#741424'), 3, 4)), rect(4, 40, 140, 7, '#E8C063', 3))
    # fireplace
    a.add(at(326, 398, rect(-74, -156, 148, 156, bricks(a, 148, 156, '#B0523A', '#7A3022')) + rect(-86, -170, 172, 18, a.lin('#8A5230', '#5E341C'), 3) + path('M-44 0V-74Q0 -112 44 -74V0Z', '#1A0D0A') + at(0, -40, glow(a, 80, '#FF9A3A', .95)) + at(0, -4, fire(a, 56)) + rect(-52, -6, 104, 8, '#3A1C12', 2) + ''.join(at(x, -150, path('M-9 0H9V26Q9 34 18 36Q22 46 10 48H0Q-9 46 -9 34Z', c) + rect(-11, -2, 22, 10, '#FFF6E6', 4)) for x, c in ((-58, '#D8344A'), (44, '#2F7A55'))) + ''.join(at(x, -170, candle(a, h, ('#FFF1D8', '#FFF1D8'))) for x, h in ((-66, 26), (-52, 36), (66, 30))) + garland(a, -80, -168, 80, -168, 13, 27, lambda i: at(0, 0, a.sym(leaf(-15, 5, '#3F8A55', '#1C5135')), r=(i % 5 - 2) * 26) + (circ(0, 5, 3, '#D8344A') if i % 3 == 0 else '')) + at(0, -214, wreath(a, 26))))
    a.add(at(326, 330, glow(a, 130, '#FFB35A', .55)))
    # tree
    r = random.Random(4); T = [at(0, 0, pine(a, 292, ('#2E7A50', '#0F3F2A'), False, 5)), at(0, -326, glow(a, 60, '#FFE27A', .95)), at(0, -328, star5(17, '#FFD75A'))]
    for i in range(5): y, w = -292 * (.12 + .19 * i), 292 * (.29 - .055 * i); T.append(line(f'M{-w:.0f} {y-6:.0f}Q0 {y+26:.0f} {w:.0f} {y-14:.0f}', '#F2C95A', 2, o=.75, dash='1 6'))
    for i in range(34): t = r.random() ** .8; y = -292 * (.1 + .86 * t); w = 292 * .27 * (1 - t); T.append(at(r.uniform(-w, w), y, bauble(a, r.uniform(4.6, 7.4), r.choice((('#FF9AA0', '#D8283E', '#7A0E1E'), ('#FFF1B8', '#E8B23A', '#8A5A12'), ('#BFE6F5', '#4A9AC0', '#1E4E6E'), ('#fff', '#F2D8C0', '#B98F6A'))))))
    for i in range(46): t = r.random() ** .8; y = -292 * (.08 + .9 * t); w = 292 * .28 * (1 - t); T.append(at(r.uniform(-w, w), y, a.sym(glow(a, 9, '#FFE9A8', .95) + circ(0, 0, 2, '#FFF8DC'))))
    a.add(at(186, 440, shadow(100, 14, .35) + ''.join(T)))
    a.add(at(124, 458, gift(a, 52, ('#D8344A', '#8E1226'), '#FFE9B0')), at(164, 470, gift(a, 38, ('#F4E6CC', '#D8BE94'), '#2F7A55')), at(236, 464, gift(a, 48, ('#2F7A55', '#174A32'), '#FFE27A')), at(278, 470, gift(a, 32, ('#E8B23A', '#A8701A'), '#D8344A')))
    out('enchanted-christmas-001', 'cover.svg', a)

def manor():   # the snow has stopped and every window of the manor is lit; a lamp-lit drive between the firs
    def scene(a, w, h, c, gy, k):
        a.add(rect(0, 0, w, h, a.lin(('#0E1E3E', 0), ('#274672', .5), ('#7A8DB8', gy / h - .06), ('#E8C9B8', gy / h), ('#fff', gy / h + .01))), stars(a, int(w / 5), w, h * .5), at(c + 150 * k, 74 if w < 500 else 130, glow(a, 66 * k, '#FFF3D0', .7) + circ(0, 0, 19 * k, '#FFF6DC')))
        a.add(hills(w, gy - 24 * k, 60 * k, '#A9BAD8', 4 if w < 500 else 7), hills(w, gy - 4 * k, 34 * k, '#C9D6EC', 3 if w < 500 else 8, seed=1)); r = random.Random(5)
        a.add(*(at(x, gy + r.uniform(0, 14) * k, pine(a, r.uniform(90, 150) * k, ('#2B5A4C', '#133A34'))) for x in range(-6, int(w) + 20, int(44 * k)) if abs(x - c) > 118 * k), rect(0, gy + 8 * k, w, h - gy, a.lin('#EAF1FC', '#C6D4EC')))
        wall = a.lin('#F3E4CC', '#D9C09C'); roof = a.lin('#55627E', '#333F5A'); lit = a.lin('#FFF1B0', '#FFB84A')
        win = a.sym(rect(-8.5, -15, 17, 30, '#FFFdf5', 1) + rect(-6.5, -13, 13, 26, lit) + line('M0 -13V13M-6.5 -2H6.5', '#FFFdf5', 1.5) + path('M-10 -17Q0 -22 10 -17V-13H-10Z', '#fff')); cw = a.sym(win + at(0, 4, circ(0, 0, 4.6, 'none', stroke='#2F6A48', sw=2.6) + circ(0, 4.6, 1.6, '#D8344A')))
        H = [shadow(134, 12, .25, '#2A3A60'), rect(-124, -92, 248, 92, wall), rect(-46, -132, 92, 132, a.lin('#FBF0DC', '#E2CBA8')), path('M-134 -90L-112 -130H112L134 -90Z', roof), path('M-134 -90L-124 -106Q-90 -96 -60 -106T0 -104T60 -106T124 -106L134 -90Q110 -84 90 -90T40 -88T-40 -88T-90 -90T-134 -90Z', '#fff'), path('M-58 -130L0 -172L58 -130Z', '#FBF0DC'), path('M-64 -127L0 -174L64 -127L54 -126L0 -163L-54 -126Z', '#fff'), circ(0, -142, 8, lit), circ(0, -142, 8, 'none', stroke='#fff', sw=2)]
        for x in (-92, 92): H += [rect(x - 9, -166, 18, 42, '#B0523A'), rect(x - 12, -172, 24, 8, '#fff', 3), path(f'M{x} -176C{x-14} -196 {x+16} -206 {x+2} -230', 'none', stroke='#E8EEF8', sw=9, so=.35, cap='round')]
        for x in (-104, -78, 78, 104): H += [at(x, -64, cw), at(x, -24, win)]
        for x in (-28, 0, 28): H.append(at(x, -104, cw))
        H += [rect(-50, -82, 100, 7, '#fff', 2), *(rect(x - 4, -76, 8, 76, '#FFFDF8') for x in (-42, -22, 22, 42)), path('M-13 0V-50Q0 -64 13 -50V0Z', '#8E1226'), at(0, -34, wreath(a, 6.4)), rect(-54, -4, 108, 6, '#fff', 2), at(-32, -24, win), at(32, -24, win), garland(a, -122, -88, -50, -88, 9, 13, lambda i: circ(0, 0, 2, '#FFE27A')), garland(a, 50, -88, 122, -88, 9, 13, lambda i: circ(0, 0, 2, '#FFE27A'))]
        a.add(at(c, gy + 14 * k, glow(a, 210 * k, '#FFC46A', .45)), at(c, gy + 16 * k, ''.join(H), s=k * 1.06))
        a.add(path(f'M{c-17*k} {gy+16*k}C{c-20*k} {gy+90*k} {c-96*k} {gy+120*k} {c-120*k} {h}H{c+90*k}C{c+60*k} {gy+140*k} {c+26*k} {gy+90*k} {c+17*k} {gy+16*k}Z', a.lin('#F4D9B0', '#B9C6E0'), o=.85))
        for x, y, s in ((-74, 70, .8), (62, 66, .8), (-136, 128, 1.15), (112, 122, 1.15)):
            a.add(at(c + x * k, gy + y * k, glow(a, 50, '#FFD27A', .8).replace('cy="0"', 'cy="-62"') + shadow(14, 4) + rect(-2, -56, 4, 56, '#26324A') + path('M-7 -56H7L9 -72H-9Z', lit) + path('M-11 -72H11L0 -84Z', '#26324A') + ell(0, -80, 8, 4, '#fff') + at(0, -46, bow(a, 14)), s=round(s * k, 2)))
        for x, y, s in ((-176, 176, 150), (168, 170, 170)): a.add(at(c + x * k, min(h + 8, gy + y * k), shadow(s * .3 * k, 8 * k, .2, '#2A3A60') + pine(a, s * k)))
        a.add(snow(a, int(w / 5), w, h, 9))
    a = Art(400, 820); scene(a, 400, 820, 200, 640, 1); out('manor-christmas-001', 'cover.svg', a)
    a = Art(1440, 900); scene(a, 1440, 900, 400, 690, 1.7); out('manor-christmas-001', 'wide.svg', a)

def soiree():   # emerald velvet, a champagne tower and gold baubles under a fir garland
    a = Art(400, 480); a.add(rect(0, 0, 400, 480, a.lin('#0B2B24', '#14493C')), at(0, 0, drape(a, 0, -10, 400, 400, ('#0A2A22', '#1E6652', '#061C17'), 13, 0)), at(200, 230, glow(a, 230, '#FFE0A0', .6)), bokeh(a, 26, 400, 360, ('#FFE9A8', '#FFD27A', '#fff'), 4, 14, 40, .4))
    a.add(rect(0, 384, 400, 96, a.lin('#C98B22', '#6B430C')), rect(0, 384, 400, 5, '#FCE9A2'), ell(200, 424, 150, 22, '#FCE9A2', o=.25))
    cup = a.sym(ell(0, 0, 12, 2.4, '#fff', o=.6) + line('M0 0V-17', '#fff', 1.8, o=.85) + path('M-15 -30Q-13 -17 0 -16Q13 -17 15 -30Z', a.lin('#FFF6D0', '#F2BE4A')) + ell(0, -30, 15, 3.4, '#FFFBE8') + path('M-15 -31Q-13 -17 0 -16', 'none', stroke='#fff', sw=1.2, so=.9))
    for row in range(6):
        n = 6 - row
        a.add(*(at(200 + (i - (n - 1) / 2) * 31, 420 - row * 30, cup) for i in range(n)))
    a.add(at(200, 248, path('M-3 0C-14 30 -30 60 -44 100M3 0C14 30 30 60 44 100', 'none', stroke='#FFE9A8', sw=2, so=.7, cap='round')), *(circ(200 + x, 250 - y, q, '#FFF6D0', o=.8) for x, y, q in ((-4, 16, 2), (6, 26, 1.5), (-9, 38, 1.4), (3, 48, 2), (12, 60, 1.4), (-6, 70, 1.2))))
    B = (('#FFF6D0', '#E8B23A', '#7A4C0E'), ('#7FD6B4', '#1E7A5C', '#0A3A2A'), ('#fff', '#EADFC8', '#A89468'), ('#FFC9B0', '#C9603A', '#6E2412'))
    a.add(*(line(f'M{x} 20V{l-r*1.6:.0f}', '#E8C063', 1.2) + at(x, l, bauble(a, r, B[c]) + (ring(8, r * .5, petal(r * .34, r * .14, '#FCE9A2')) if r > 17 else '')) + (at(x, l - r * 1.5, bow(a, r * 1.1, ('#FCE9A2', '#A8701A'))) if r > 17 else '') for x, l, r, c in ((58, 150, 26, 0), (104, 92, 15, 1), (30, 86, 13, 2), (146, 124, 12, 3), (258, 116, 12, 0), (296, 84, 15, 3), (344, 146, 26, 1), (376, 82, 13, 2))))
    a.add(garland(a, -16, 6, 416, 6, 20, 52, lambda i: at(0, 0, a.sym(leaf(-34, 7, '#3F8A62', '#14452F')), r=(i % 7 - 3) * 19) + (circ(0, 8, 4, '#FCE9A2') if i % 4 == 0 else '')))
    a.add(at(74, 434, bauble(a, 24, B[0]) + ''), at(44, 446, bauble(a, 15, B[3])), at(330, 436, bauble(a, 22, B[1])), at(362, 448, bauble(a, 14, B[0])), *(at(x, y, a.sym(leaf(-40, 8, '#3F8A62', '#14452F')), r=q) for x, y, q in ((20, 462, 70), (100, 458, 80), (300, 460, -80), (388, 462, -70), (60, 466, 100), (344, 466, -100))))
    out('soiree-christmas-001', 'cover.svg', a)

def gold():   # one minute to twelve on the great clock, gold art-deco towers and fireworks beneath it
    a = Art(400, 480); a.add(rect(0, 0, 400, 480, a.lin('#0A0F14', '#101A20', '#1E1A10')), ''.join(at(200, 196, path('M0 0L-9 -420H9Z', '#D9A63A', o=.13 if q % 30 else .26), r=q) for q in range(0, 360, 15)), at(200, 196, glow(a, 230, '#FFD98A', .6)))
    m = brass(a); D = []
    for x, w, h in ((-190, 50, 120), (-146, 40, 176), (-104, 44, 134), (104, 44, 144), (146, 40, 190), (190, 50, 128)):
        D.append(at(200 + x, 480, rect(-w / 2, -h, w, h, a.lin('#2A2412', '#14110A')) + rect(-w * .34, -h - 14, w * .68, 14, '#2A2412') + rect(-w * .18, -h - 28, w * .36, 14, '#2A2412') + line(f'M0 {-h-28}V{-h-52}', '#E8C063', 1.6) + line(f'M{-w/2} 0V{-h}H{w/2}V0M{-w*.34} {-h}V{-h-14}H{w*.34}V{-h}', '#C98B22', 1.2) + ''.join(rect(-w * .3 + i * w * .22, -h + 12 + j * 15, w * .12, 9, '#FFDF8A' if (i * 3 + j * 5 + int(h)) % 4 else '#4A3C18') for i in range(3) for j in range(int(h / 15) - 1))))
    a.add(*D)
    C = [circ(0, 0, 150, m), circ(0, 0, 141, '#14110A'), circ(0, 0, 137, 'none', stroke='#E8C063', sw=1.4), ring(60, 128, rect(-.8, -4, 1.6, 8, '#E8C063')), circ(0, 0, 116, a.rad(('#20303A', 0), ('#0C1218', 1))), circ(0, 0, 116, 'none', stroke=m, sw=4), ring(24, 84, petal(26, 5, '#C98B22', o=.4)), ring(12, 58, petal(30, 9, '#E8C063', o=.5)), circ(0, 0, 40, '#0E151B'), circ(0, 0, 40, 'none', stroke='#E8C063', sw=1.6)]
    N = 'XII I II III IIII V VI VII VIII IX X XI'.split()
    C += [at(*pt(100, -90 + i * 30), ''.join(rect(-len(n) * 2.6 + j * 5.4, -9, 2.4, 18, '#FCE9A2') if ch == 'I' else (path(f'M{-len(n)*2.6+j*5.4-1:.1f} -9l4 18l4 -18', 'none', stroke='#FCE9A2', sw=2.2) if ch == 'V' else path(f'M{-len(n)*2.6+j*5.4-1:.1f} -9l8 18m0 -18l-8 18', 'none', stroke='#FCE9A2', sw=2.2)) for j, ch in enumerate(n)), r=i * 30) for i, n in enumerate(N)]
    C += [g('hh', at(0, 0, path('M-5 12L-3 -56L-9 -64L0 -84L9 -64L3 -56L5 12Z', m), r=-4)), g('mh', at(0, 0, path('M-4 16L-2.4 -84L-6 -90L0 -108L6 -90L2.4 -84L4 16Z', '#FFF1C4'), r=-7)), circ(0, 0, 9, m), circ(0, 0, 3.4, '#14110A')]
    a.add(at(200, 196, ''.join(C)), at(200, 40, path('M-34 6Q0 -30 34 6Q0 -4 -34 6Z', m) + star5(11, '#FFF1C4')))
    for x, y, q in ((40, 60, 34), (362, 74, 38), (54, 268, 24), (352, 282, 22)): a.add(at(x, y, ring(18, 0, line(f'M0 {-q*.3}V{-q}', '#FFDF8A', 1.4, o=.9) + circ(0, -q - 2, 1.6, '#fff'))))
    for x, s in ((92, 1), (120, .86), (282, .86), (312, 1)): a.add(at(x, 478, glass(a, 92), s=s))
    a.add(confetti(a, 46, 400, 420, ('#FCE9A2', '#E8C063', '#fff', '#C98B22')))
    out('midnight-gold-nye-001', 'cover.svg', a)

def gala():   # the ballroom before midnight: the great chandelier, tall windows on the city, a mirror-bright floor
    def scene(a, w, h, c, fy, k):
        a.add(rect(0, 0, w, h, a.lin('#0B1230', '#1B2658', '#33306E')), at(c, 250 * k, glow(a, 330 * k, '#FFE0A0', .75)))
        n = int(w / (108 * k)) + 2
        for i in range(-n, n + 1):
            x = c + i * 118 * k
            if -80 * k < x < w + 80 * k: a.add(at(x, fy, path(pointed(78, 300), '#D9B36A') + path(pointed(70, 294), a.lin('#0A1436', '#2A3E86', '#7A5A9A')) + at(-35, 0, skyline(a, 70, 0, '#101A40', '#FFD98A', hmax=90)) + line('M0 0V-292M-35 -60H35M-35 -120H35M-35 -180H35', '#D9B36A', 2.4), s=k), at(x + 59 * k, fy, pillar(a, 330 * k, 22 * k, ('#B9975A', '#FFF1CC', '#8A6A34'))))
        a.add(rect(0, fy - 340 * k, w, 16 * k, '#D9B36A'), rect(0, fy - 324 * k, w, 4 * k, '#8A6A34'), rect(0, fy, w, h - fy, a.lin('#4A3E7A', '#1A1640')), *(path(f'M{c+(x*46-24)*k:.0f} {fy}L{c+(x*46-24)*2.6*k:.0f} {h}h{60*k}L{c+(x*46-1)*k:.0f} {fy}Z', '#FFE9C0', o=.1) for x in range(-22, 24, 2) if -300 < c + x * 46 * 2.6 * k < w + 300), rect(0, fy, w, 4 * k, '#FFE0A0', o=.7), at(c, fy + 60 * k, ell(0, 0, 190 * k, 60 * k, a.rad(('#FFE9B8', 0, .7), ('#FFE9B8', 1, 0)))))
        m = brass(a); cr = a.sym(path('M0 0L2.6 6L0 14L-2.6 6Z', '#F4FAFF') + path('M0 0L2.6 6L0 14Z', '#B9D4F2')); H = [line('M0 -240V-92', '#E8C063', 3), ell(0, -92, 12, 6, m)]
        for y, r, nn, s in ((-70, 46, 7, .7), (-20, 88, 11, .86), (40, 130, 15, 1)):
            H += [ell(0, y, r, r * .2, 'none', stroke=m, sw=6), garland(a, -r, y, r, y, r * .32, int(r / 4), lambda i: at(0, 0, cr)), *(line(f'M0 {y-46}Q{x*.7:.0f} {y-34} {x:.0f} {y}', '#E8C063', 1.4, o=.8) for x in (-r, r))]
            for i in range(nn): t = -1 + 2 * i / (nn - 1); x, yy = r * t, y - r * .2 * math.sqrt(max(0, 1 - t * t)) * (1 if i % 2 else -1); H.append(at(x, yy, g('flame', a.sym(glow(a, 20, '#FFE9A8', .95).replace('cy="0"', 'cy="-18"'))) + rect(-2.4, -13, 4.8, 13, '#FFF8E8') + g('flame', at(0, -13, flame(11))) + at(0, 2, cr), s=s))
        H += [garland(a, -60, 62, 60, 62, 34, 15, lambda i: at(0, 0, cr)), at(0, 100, circ(0, 0, 11, a.rad('#fff', '#9FC0EA', cx=.35, cy=.3)) + at(0, 10, cr))]
        a.add(at(c, 190 * k, ''.join(H), s=k * 1.12))
        for sx in (-1, 1): a.add(at(c + sx * 200 * k, 0, drape(a, -46, -6, 92, fy / k + 6, ('#5A1F5E', '#9A3F8E', '#33103A'), 5, sx * -8, '#E8C063'), s=k))
        a.add(*(at(c + x * k, fy + y * k, shadow(34 * k, 6 * k) + ell(0, -40 * k, 36 * k, 9 * k, '#FFFDF6') + path(f'M{-36*k} {-40*k}L{-30*k} 0H{30*k}L{36*k} {-40*k}Q0 {-28*k} {-36*k} {-40*k}Z', a.lin('#F6EEDD', '#C9B894')) + at(-10 * k, -42 * k, glass(a, 34 * k)) + at(8 * k, -42 * k, glass(a, 34 * k)) + at(0, -44 * k, rose(a, 7 * k)) + at(-16 * k, -44 * k, rose(a, 5 * k))) for x, y in ((-132, 74), (138, 88))), bokeh(a, int(w / 16), w, fy, ('#FFE9A8', '#fff'), 2, 7, 60, .35))
    a = Art(400, 480); scene(a, 400, 480, 200, 392, 1); out('midnight-gala-nye-001', 'cover.svg', a)

# ── birthdays ──
def sidea():   # the record is on: a big turntable on a teak cabinet, sleeves pinned behind, the needle just down
    a = Art(400, 480); a.add(rect(0, 0, 400, 480, a.lin('#F6B23A', '#F08A2E')), ''.join(at(200, 250, path(f'M0 0L-34 -480H34Z', ('#E4572E', '#1F8A83')[i % 2], o=.9), r=i * 30 + 15) for i in range(12)), at(200, 250, glow(a, 210, '#FFE9B0', .7)))
    def sleeve(c, d): return rect(-44, -44, 90, 90, '#7A2E12', 2, o=.3) + rect(-46, -46, 90, 90, c[0], 2) + d
    a.add(at(68, 92, sleeve(('#FFF3DC',), ''.join(circ(0, 0, 36 - i * 9, ('#E4572E', '#F6B23A', '#1F8A83', '#FFF3DC')[i]) for i in range(4))), r=-9), at(334, 88, sleeve(('#1F8A83',), ''.join(rect(-46, -30 + i * 16, 90, 8, ('#F6B23A', '#FFF3DC', '#E4572E', '#FFF3DC')[i]) for i in range(4))), r=8), at(202, 66, sleeve(('#C2405A',), at(0, 0, ring(8, 4, petal(34, 12, '#FFD9A0')) + circ(0, 0, 9, '#7A1E34'))), r=2))
    a.add(rect(0, 372, 400, 108, a.lin('#8E4A22', '#5A2A10')), rect(0, 372, 400, 6, '#C27A42'), *(line(f'M0 {y}Q100 {y-5} 200 {y}T400 {y}', '#6E3616', 1.4, o=.7) for y in (396, 414, 436, 458)))
    P = [shadow(168, 18, .35), rect(-160, -62, 320, 60, a.lin('#C9803F', '#8A4A1E'), 8), rect(-160, -62, 320, 7, '#E8B074', 4), path('M-150 -60L-128 -190H128L150 -60Z', a.lin('#F9E6C4', '#E2BF8A')), path('M-150 -60L-128 -190H128L150 -60Z', 'none', stroke='#B9763A', sw=3)]
    P += [ell(-18, -122, 118, 57, '#2A1A18'), ell(-18, -126, 118, 57, a.lin('#3A2622', '#120A0A'))] + [ell(-18, -126, 118 * t, 57 * t, 'none', stroke='#5A423C', sw=1, o=.9) for t in (.92, .84, .76, .68, .6, .52)] + [path('M-18 -126L70 -164A118 57 0 0 1 92 -146ZM-18 -126L-106 -88A118 57 0 0 1 -128 -106Z', '#fff', o=.14), ell(-18, -126, 46, 22, '#E4572E'), ell(-18, -126, 46, 22, 'none', stroke='#F6B23A', sw=3), ell(-18, -126, 30, 14, '#FFF3DC'), ell(-18, -126, 5, 2.6, '#2A1A18')]
    P += [circ(116, -152, 14, brass(a)), g('arm', line('M116 -152L104 -96L58 -92', '#E9E2D6', 6), line('M116 -152L104 -96L58 -92', '#8A7E70', 1.4), rect(44, -99, 24, 12, '#2A1A18', 3)), *(at(x, -30, circ(0, 0, 12, brass(a)) + line('M0 -2V-10', '#5A2A10', 2.6)) for x in (-126, -92)), *(rect(20 + i * 16, -44, 9, 28 - (i % 3) * 5, ('#E4572E', '#F6B23A', '#1F8A83')[i % 3], 2) for i in range(7))]
    a.add(at(200, 452, ''.join(P)))
    note = lambda c: path('M0 0V-40L26 -47V-8', 'none', stroke=c, sw=4.4) + path('M0 -40L26 -47V-36L0 -29Z', c) + ell(-6, 0, 8, 6, c) + ell(20, -7, 8, 6, c)
    a.add(at(48, 246, note('#5A1F12'), r=-10), at(330, 214, note('#5A1F12'), s=.86, r=12), at(290, 172, note('#C2405A'), s=.6, r=-6), at(108, 190, note('#0F5A55'), s=.64, r=10))
    out('side-a-birthday-001', 'cover.svg', a)

def lanterns():   # hundreds of paper lanterns rising over the lake palace, each one twice, in the sky and in the water
    def scene(a, w, h, c, hy, k):
        a.add(rect(0, 0, w, h, a.lin(('#070B26', 0), ('#141B52', .4), ('#4A2E72', hy / h - .06), ('#E88A5A', hy / h))), rect(0, hy, w, h - hy, a.lin('#241F5A', '#070B26')), stars(a, int(w / 4), w, hy * .7), hills(w, hy, 46 * k, '#1E1B4A', 4 if w < 500 else 9, h=1))
        pc, lit = a.lin('#F2C98A', '#B9744A'), '#FFE9A0'; aw = a.sym(path(pointed(9, 17), lit) + path(pointed(9, 17), 'none', stroke='#8A4A2A', sw=1))
        dome = lambda r: path(f'M{-r} 0C{-r*1.2} {-r*.7} {-r*.4} {-r} 0 {-r*1.5}C{r*.4} {-r} {r*1.2} {-r*.7} {r} 0Z', '#FFE3B0') + line(f'M0 {-r*1.5}V{-r*1.9}', '#FFE9A0', 1.6)
        def block(x, ww, hh, n, d): return rect(x - ww / 2, -hh, ww, hh, pc) + rect(x - ww / 2 - 3, -hh - 4, ww + 6, 5, '#FFE3B0') + ''.join(at(x - ww / 2 + ww * (i + .5) / n, -6 - 24 * j, aw) for i in range(n) for j in range(int(hh / 24))) + (at(x, -hh - 4, dome(d)) if d else '') + ''.join(at(x + sx * ww * .44, -hh - 4, dome(d * .36 + 2)) for sx in (-1, 1))
        P = block(-84, 62, 40, 5, 9) + block(84, 62, 40, 5, 9) + block(-36, 40, 62, 3, 9) + block(36, 40, 62, 3, 9) + block(0, 44, 88, 3, 16) + rect(-124, -9, 248, 9, '#8A4A2A')
        a.add(at(c, hy, glow(a, 210 * k, '#FFB86A', .7)), at(c, hy + 2 * k, P, s=k * 1.16), at(c, hy + 5 * k, P, s=k * 1.16).replace('scale(', 'scale(1 -.62) scale(').replace('<g ', '<g opacity=".34" ', 1))
        r = random.Random(8); a.add(*(line(f'M{r.uniform(0,w):.0f} {hy+12+(h-hy-12)*r.random():.0f}h{r.uniform(8,44)*k:.0f}', r.choice(('#FFC98A', '#FFE9B0', '#8A7AD0')), 1.4 * k, o=round(r.uniform(.2, .7), 2)) for _ in range(int(w / 4))))
        lamp = a.sym(glow(a, 40, '#FFB04A', .75) + path('M-13 -18Q0 -26 13 -18L9.5 16Q0 20 -9.5 16Z', a.lin('#FFE9A8', '#FF9A3A', '#D8542A')) + ell(0, 15, 9, 2.6, '#FFF6C8') + line('M-4 -21L-3 17M4 -21L3 17', '#D8742A', .7, o=.6)); tiny = a.sym(circ(0, 0, 6, '#FFB04A', o=.25) + rect(-2, -3, 4, 6, '#FFD98A', 1.4))
        big = ((-150, .2, 1.7), (158, .3, 1.9), (-164, .5, 1.3), (128, .56, 1.1), (-96, .64, .9), (60, .68, .8), (164, .12, 1.2), (-70, .8, .6), (110, .8, .62), (-128, .02, 1.1))
        a.add(*(at(c + x * k, hy * (.04 + .82 * t), lamp, s=round(s * k, 2), r=(i % 3 - 1) * 5) for i, (x, t, s) in enumerate(big)), *(at(x, y, tiny, s=q) for x, y, q in ((r.uniform(0, w), hy * r.uniform(.1, .92), round(r.uniform(.6, 1.6) * k, 2)) for _ in range(int(w / 6))) if (x < 760 or y > hy * .72) and not (w < 500 and abs(x - c) < 150 and y < hy * .66)), *(at(r.uniform(0, w), r.uniform(hy + 14, h - 8), tiny, s=round(r.uniform(.5, 1.1) * k, 2)) for _ in range(int(w / 22))))
        bt = lambda s: at(0, 0, path('M-40 0Q0 14 40 0L32 12Q0 20 -32 12Z', '#2A1440') + path('M-14 0V-20Q0 -32 14 -20V0Z', '#C2405A') + rect(-15, -3, 30, 3, '#FFE3B0') + at(0, -8, lamp, s=.3), s=s)
        a.add(at(c - 96 * k, hy + (h - hy) * .56, bt(k)), at(c + 104 * k, hy + (h - hy) * .34, bt(.7 * k)))
    a = Art(400, 820); scene(a, 400, 820, 200, 670, 1); out('midnight-lanterns-birthday-001', 'cover.svg', a)
    a = Art(1440, 900); scene(a, 1440, 900, 390, 690, 1.6); out('midnight-lanterns-birthday-001', 'wide.svg', a)

# ── weddings ──
def patrika():   # the red patrika laid out: kalash in a lotus arch, two elephants with raised trunks, haldi-kumkum thali
    a = Art(400, 480); m = brass(a); a.add(rect(0, 0, 400, 480, a.rad(('#C21E2E', 0), ('#8A0E1E', .7), ('#5E0814', 1), r=.75)), rect(0, 0, 400, 480, a.tile(44, 44, ring(8, 3, petal(10, 3, '#E8B04A', o=.28)) .replace('<g transform="', '<g transform="translate(22 22) ', 1) + ''.join(circ(x, y, 1.4, '#E8B04A', o=.5) for x in (0, 44) for y in (0, 44)))))
    a.add(rect(14, 14, 372, 452, 'none', 8, stroke=m, sw=3), rect(22, 22, 356, 436, 'none', 5, stroke='#E8C063', sw=1.2), *(at(x, y, lotus_top(a, 22), s=1) for x, y in ((22, 22), (378, 22))))
    a.add(at(200, 428, path(cusped(236, 356, 9), '#3E0610', o=.4), s=1.04), at(200, 424, path(cusped(236, 356, 9), m)), at(200, 424, path(cusped(220, 342, 9), a.lin('#FFF3D6', '#FFDFA0', '#F2A84A'))), at(200, 250, ring(24, 60, path('M-3 0L0 -52L3 0Z', '#E8902A', o=.4)) + glow(a, 120, '#fff', .9)))
    a.add(at(200, 354, kalash(a, 150)), at(200, 92, toran(a, 200, 0, 13, 10).replace('<g', '<g transform="translate(-100 0)"', 1) if 0 else ''), at(100, 88, toran(a, 200, 2, 13, 12)))
    el = lambda: path('M-46 0V-34C-50 -70 -20 -80 8 -74C22 -86 46 -80 50 -62C56 -44 50 -34 46 -30C52 -18 66 -20 66 -34C66 -46 74 -50 78 -44C82 -22 66 0 48 -8C44 -10 42 -14 40 -18L36 0H20V-22H-16V0Z', a.lin('#8A93A8', '#5A6378')) + path('M6 -70C-10 -60 -6 -30 14 -30C28 -34 30 -60 20 -72Z', '#A4ACBE') + path('M-34 -72H4L10 -34Q-14 -24 -42 -34Z', '#A8142A') + path('M-34 -72H4L10 -34Q-14 -24 -42 -34Z', 'none', stroke='#F6D36B', sw=2.4) + at(-15, -52, ring(8, 3, petal(8, 3, '#F6D36B'))) + ''.join(circ(-40 + i * 8.4, -31 + abs(i - 3) * -.6, 2.2, '#F6D36B') for i in range(7)) + circ(38, -62, 2.4, '#1A1420') + path('M44 -32Q58 -34 60 -44Q52 -38 44 -40Z', '#FFF8E6') + path('M26 -78Q40 -84 50 -66L36 -70Z', '#F6D36B') + line('M-46 -40Q-56 -26 -52 -14', '#5A6378', 3) + ''.join(rect(x, -5, 16, 5, '#F6D36B', 2) for x in (-46, -32, 20)) + at(78, -50, lotus(a, 18))
    a.add(at(92, 428, shadow(60, 7) + el(), s=1.02), at(308, 428, at(0, 0, shadow(60, 7) + el(), sx=-1), s=1.02))
    a.add(rect(0, 426, 400, 54, a.lin('#B0182C', '#6E0A18')), rect(0, 426, 400, 4, m), garland(a, -6, 440, 406, 440, 14, 24, lambda i: at(0, 0, marigold(a, 9 if i % 2 else 11, ('#FFC83A', '#F08A14', '#C9560C') if i % 2 else ('#FFE27A', '#F6B21A', '#D98A0C')))), at(200, 468, diya(a, 46)), at(150, 470, rose(a, 11)), at(250, 470, rose(a, 11)))
    a.add(petals(20, 400, 40, 420, ('#FFC83A', '#F58CA6', '#fff'), 3, .8)); out('patrika-wedding-001', 'cover.svg', a)

# ── babies ──
def kantha():   # grandmother's quilt: running stitch on old cotton, fish, elephant, sun and boats in red, blue, ochre and leaf
    a = Art(400, 480); R_, B_, O_, G_ = '#C23A35', '#27548E', '#D9902A', '#3F7D4E'
    a.add(rect(0, 0, 400, 480, '#FBF3E2'), rect(0, 0, 400, 480, a.tile(12, 7, line('M1 2H7M7 5.5H12M0 5.5H1', '#D9C7A4', .9))))
    st = lambda d, c, w=2.6, q='7 4': line(d, c, w, dash=q); fl = lambda d, c, f: path(d, f) + st(d, c, 2.2, '5 3')
    a.add(rect(10, 10, 380, 460, 'none', 6, stroke=R_, sw=3, dash='9 5'), rect(17, 17, 366, 446, 'none', 5, stroke=B_, sw=2, dash='5 4'), *(at(x, 34, path('M-11 9L0 -9L11 9Z', c) + line('M-7 6L0 -5L7 6Z', '#FBF3E2', 1.2, dash='3 2')) for i, x in enumerate(range(38, 380, 27)) for c in ((R_, O_, B_, G_)[i % 4],)), *(at(x, 446, path('M-11 -9L0 9L11 -9Z', c) + line('M-7 -6L0 5L7 -6Z', '#FBF3E2', 1.2, dash='3 2')) for i, x in enumerate(range(38, 380, 27)) for c in ((R_, O_, B_, G_)[i % 4],)))
    a.add(at(200, 236, circ(0, 0, 104, '#F9E7C4') + ''.join(circ(0, 0, q, 'none', stroke=c, sw=2.4, dash=d) for q, c, d in ((104, R_, '9 5'), (96, B_, '5 4'), (62, O_, '7 4'), (34, R_, '5 3'))) + ring(12, 34, petal(27, 9, R_)) + ring(12, 34, line('M0 -4V-21', '#FBF3E2', 1.3, dash='4 3')) + ring(12, 34, petal(19, 6, O_), a0=15) + ring(24, 78, petal(16, 5, B_)) + ring(8, 0, petal(28, 9, O_)) + ring(8, 0, line('M0 -7V-22', '#8A4A12', 1.2, dash='4 3')) + circ(0, 0, 9, R_) + circ(0, 0, 4, '#FBF3E2')))
    fish = lambda c, d: fl('M-42 0C-24 -24 14 -24 34 0C14 24 -24 24 -42 0Z', '#fff', c) + path('M34 0L58 -18Q50 0 58 18Z', d) + line('M40 0H52M42 -4L52 -10M42 4L52 10', '#FBF3E2', 1.2, dash='3 2') + ''.join(line(f'M{x} -13Q{x+9} 0 {x} 13', '#FBF3E2', 1.6, dash='4 3') for x in (-14, 0, 14)) + circ(-28, -4, 3.6, '#FBF3E2') + circ(-28, -4, 1.6, '#2A1A10')
    a.add(at(74, 92, fish(R_, O_), r=-18), at(326, 92, fish(B_, G_), r=198 - 360), at(76, 380, fish(G_, O_), r=16), at(322, 384, fish(R_, B_), r=164))
    elp = path('M-40 26V-4C-42 -30 -16 -36 8 -30C22 -40 42 -30 40 -12C46 0 50 16 40 26L34 24C40 12 34 4 28 4V26H14V8H-18V26Z', B_) + line('M-32 -8C-26 -24 -4 -26 6 -22M-32 2H4M-30 12H-24M18 12V22M-34 18V22', '#FBF3E2', 1.4, dash='4 3') + path('M-26 -26H2V-4H-26Z', O_) + line('M-22 -22H-2V-8H-22Z', '#fff', 1.2, dash='3 2') + circ(28, -16, 2.2, '#FBF3E2')
    a.add(at(200, 86, elp, s=.94), at(200, 392, path('M-52 0Q0 26 52 0L38 20H-38Z', R_) + line('M-40 8H40M-34 14H34', '#FBF3E2', 1.4, dash='5 3') + path('M0 -4V-48L34 -8Z', O_) + path('M-5 -4V-40L-28 -8Z', G_) + line('M4 -12L24 -10M4 -20L18 -18M4 -28L12 -27', '#FBF3E2', 1.3, dash='4 3')))
    for x in (54, 346): a.add(at(x, 236, st('M0 74V-60', G_, 3) + ''.join(at(0, y, path('M0 0C10 -4 22 -14 24 -28C10 -26 1 -14 0 0Z', G_) + path('M0 0C-10 -4 -22 -14 -24 -28C-10 -26 -1 -14 0 0Z', G_)) for y in (64, 34, 4, -26)) + at(0, -66, ring(8, 3, petal(15, 5, R_)) + circ(0, 0, 4.6, O_))))
    a.add(*(at(x, y, ring(8, 5, line('M0 -4V-10', c, 2.2)) + circ(0, 0, 4, c)) for x, y, c in ((138, 126, O_), (262, 126, R_), (130, 352, B_), (270, 350, O_), (140, 60, G_), (262, 56, O_), (134, 420, R_), (266, 422, G_))))
    out('kantha-baby-001', 'cover.svg', a)

def moon():   # a moon for a cradle, clouds for a bed: the baby asleep, a mobile of stars, the little town asleep below
    def scene(a, w, h, c, cy, k, by):
        a.add(rect(0, 0, w, h, a.lin(('#1E2A5E', 0), ('#4A5A9E', .5), ('#B9A6D8', .8), ('#FFD9CF', 1))), stars(a, int(w / 4), w, h * .8), at(c, cy, glow(a, 210 * k, '#FFF0C0', .85)))
        a.add(*(at(x * w, y * h, cloud(q * k, '#DCE0F8', .5)) for x, y, q in ((.06, .3, 120), (.94, .22, 130), (.84, .56, 100))))
        for x, l, s in ((-150, -96, 9), (-118, -40, 7), (134, -84, 8), (160, -20, 10), (-166, 10, 6)): a.add(line(f'M{c+x*k:.0f} 0V{cy+(l-s)*k:.0f}', '#FFE9B0', 1, o=.6), at(c + x * k, cy + l * k, star5(s * 1.5 * k, '#FFE27A')))
        M = [path('M-104 -34C-112 60 -40 112 34 100C92 90 124 40 116 -26C100 30 56 56 6 54C-46 52 -86 16 -104 -34Z', a.rad(('#FFF8DC', 0), ('#FFE08A', .6), ('#E8AE4A', 1), cx=.4, cy=.3, r=.9)), *(circ(x, y, q, '#F2C96A', o=.55) for x, y, q in ((-60, 46, 8), (-20, 78, 11), (40, 78, 7), (84, 40, 6))), path('M-104 -34Q-60 -150 6 -166M116 -26Q80 -140 6 -166', 'none', stroke='#FFE9B0', sw=2.4), at(6, -168, star5(15, '#FFE27A'))]
        M += [path('M-88 -6C-60 28 -20 40 8 40C48 40 84 18 104 -10C96 34 56 58 8 56C-40 54 -76 32 -88 -6Z', '#fff', o=.9), ell(6, 20, 82, 26, '#FFF6EE'), path('M-30 12C-20 -14 60 -22 88 2C92 24 60 44 10 42C-16 40 -34 30 -30 12Z', a.lin('#9CC4EC', '#6A93CC')), *(star5(4.4, '#FFF1B8') and at(x, y, star5(5, '#FFF1B8')) for x, y in ((0, 14), (24, 4), (44, 20), (66, 4), (20, 28))), path('M-32 10C-24 -4 0 -8 14 -10L10 2C-6 4 -20 10 -30 20Z', '#fff'), circ(-46, 4, 21, '#E8B48C'), circ(-65, 6, 4.6, '#E8B48C'), path('M-64 -4C-62 -24 -34 -26 -27 -8C-38 -16 -52 -14 -64 -4Z', '#3A2420'), line('M-56 6q4 4 8 0M-42 6q4 4 8 0', '#5A3024', 1.8), line('M-50 13q4 3 8 0', '#B5503C', 1.8), circ(-57, 11, 3.4, '#F08A7A', o=.55), circ(-35, 11, 3.4, '#F08A7A', o=.55)]
        a.add(at(c, cy, ''.join(M), s=k), *(at(c + x * k, cy + y * k, cloud(q * k, '#fff', .95)) for x, y, q in ((-84, 108, 110), (6, 126, 150), (98, 104, 120))))
        r = random.Random(6); a.add(hills(w, by, 40 * k, '#6E6AAE', 4 if w < 500 else 9)); hx = 10
        while hx < w:
            ww, hh = r.uniform(26, 40) * k, r.uniform(24, 44) * k; col = r.choice(('#4E4E92', '#5A5AA2', '#46468A')); a.add(rect(hx, by + 34 * k - hh, ww, hh + 90, col), path(f'M{hx-4*k:.0f} {by+34*k-hh:.0f}L{hx+ww/2:.0f} {by+34*k-hh-18*k:.0f}L{hx+ww+4*k:.0f} {by+34*k-hh:.0f}Z', '#3A3A78'), rect(hx + ww * .3, by + 34 * k - hh + 9 * k, 7 * k, 9 * k, r.choice(('#FFE08A', '#FFE08A', '#5A5AA2')), 1)); hx += ww + r.choice((0, 3, 14)) * k
        a.add(hills(w, by + 52 * k, 26 * k, '#353672', 3 if w < 500 else 8, seed=1))
    a = Art(400, 480); scene(a, 400, 480, 200, 196, 1, 404); out('moon-cradle-baby-001', 'cover.svg', a)

# ── pujas ──
def aangan():   # the courtyard at dusk: carved pillars round a red floor, the white kolam drawn and ringed with diyas
    a = Art(400, 480); a.add(rect(0, 0, 400, 480, a.lin('#3A1A3E', '#8E3A4A', '#E88A4A')), at(200, 150, glow(a, 200, '#FFD08A', .7)))
    a.add(rect(0, 60, 400, 172, a.lin('#D98A52', '#A8522E')), *(at(x, 232, path(cusped(62, 118, 7), '#4A1A14') + at(0, 0, path(cusped(62, 118, 7), a.lin(('#FFC46A', 0, .2), ('#FFC46A', 1, .55)))) + at(0, -84, line('M0 -30V0', '#E8C063', 1.4) + fanous(a, 34))) for x in (50, 150, 250, 350)), path('M-10 62L24 26H376L410 62Z', a.lin('#8E3A22', '#5E2214')), *(line(f'M{x} 62L{24+(x+10)*.838:.0f} 26', '#4A1A10', 1.4, o=.7) for x in range(0, 410, 14)), rect(0, 58, 400, 7, '#F2C98A'))
    a.add(*(at(x, 234, pillar(a, 172, 20, ('#B9764A', '#F6DCB0', '#8A4A2A'))) for x in (0, 100, 200, 300, 400)), at(0, 0, swag(a, 0, 74, 100, 74, 16, 13, 6)), swag(a, 100, 74, 200, 74, 16, 13, 6), swag(a, 200, 74, 300, 74, 16, 13, 6), swag(a, 300, 74, 400, 74, 16, 13, 6))
    a.add(rect(0, 232, 400, 248, a.lin('#9E3E22', '#6E2412')), rect(0, 232, 400, 5, '#D98A52'), *(line(f'M{200+(x-200)*.7:.0f} 236L{200+(x-200)*1.7:.0f} 480', '#5A1C0E', 1.2, o=.5) for x in range(-160, 600, 60)), *(line(f'M0 {y}H400', '#5A1C0E', 1.2, o=.5) for y in (258, 292, 340, 406)))
    K = [circ(0, 0, 150, '#5A1C0E', o=.35)]; n = 4
    for i in range(-n, n + 1):
        for j in range(-n, n + 1):
            K.append(circ((i - j) * 13, (i + j) * 13, 2.8, '#FFF8EA'))
    for i in range(-n, n):
        for j in range(-n, n):
            x, y = (i - j) * 13, (i + j + 1) * 13; K.append(path(f'M{x-13} {y-7}C{x-4} {y-7} {x+4} {y+7} {x+13} {y+7}M{x-13} {y+7}C{x-4} {y+7} {x+4} {y-7} {x+13} {y-7}', 'none', stroke='#FFF8EA', sw=2.2, cap='round'))
    K += [circ(0, 0, 146, 'none', stroke='#FFF8EA', sw=2.4), ring(28, 146, petal(18, 7, '#FFF8EA')), ring(28, 146, petal(10, 4, '#D8402E'))]
    a.add(at(200, 358, glow(a, 220, '#FFB04A', .4)), at(200, 358, ''.join(K)).replace('translate(200 358)', 'translate(200 358) scale(1.06 .56)'), *(at(200 + 172 * math.cos(math.radians(t)), 362 + 96 * math.sin(math.radians(t)), diya(a, 30)) for t in range(0, 360, 30)))
    a.add(at(24, 300, pot_plant(a, 96, c=('#4E9A4A', '#1F5A30'))), at(378, 300, pot_plant(a, 96, c=('#4E9A4A', '#1F5A30'), seed=3)), at(40, 470, bowl(a, 62)), *(at(40 + x, 464 - y, marigold(a, 9)) for x, y in ((-14, 0), (0, 4), (14, 0), (6, -3)))); out('aangan-kolam-puja-001', 'cover.svg', a)

def pothi():   # the old pothi open on its carved rehal, a lamp either side, sunrise through the temple arch behind
    a = Art(400, 480); m = brass(a); a.add(rect(0, 0, 400, 480, a.lin('#7A2214', '#A83A1C', '#6A1C10')), rect(0, 0, 400, 480, jaali(a, 40, '#C9562A', 1.2), o=.5))
    a.add(at(200, 356, path(cusped(290, 336, 11), m)), at(200, 356, path(cusped(272, 320, 11), a.lin('#FFE9B0', '#FFC46A', '#F28A3A'))), at(200, 210, sun(a, 58, rays=0)), at(200, 210, ring(32, 74, path('M-2.4 0L0 -46L2.4 0Z', '#fff', o=.55))), at(136, 356, shikhara(a, 120, ('#E89A5A', '#B0562E'), '#D8402E')), at(264, 356, shikhara(a, 120, ('#E89A5A', '#B0562E'), '#D8402E')), at(200, 356, shikhara(a, 176, ('#F2B070', '#C2663A'), '#D8402E')))
    a.add(toran(a, 400, 2, 15, 14), strings(a, [22, 42, 358, 378], 10, [130, 90, 90, 130]))
    a.add(rect(0, 352, 400, 128, a.lin('#8E1E22', '#5A0E14')), rect(0, 352, 400, 5, m), at(200, 440, rangoli(a, 176, ('#F2B84A', '#FFF1D0', '#D8402E', '#FFE3A0'), .24)))
    a.add(at(200, 436, shadow(130, 15, .4) + path('M-96 0L58 -62L74 -52L-70 6ZM96 0L-58 -62L-74 -52L70 6Z', a.lin('#A8622E', '#5E2E12')) + ring(1, 0, '') + g('book', path('M-150 -92Q-74 -118 0 -84Q74 -118 150 -92V-62Q74 -88 0 -54Q-74 -88 -150 -62Z', '#8E1E22') + path('M-144 -100Q-74 -124 0 -92V-60Q-74 -92 -144 -68Z', a.lin('#FFF3D0', '#E8CC94', a=0)) + path('M144 -100Q74 -124 0 -92V-60Q74 -92 144 -68Z', a.lin('#E8CC94', '#FFF3D0', a=0)) + ''.join(line(f'M{s*(134-j*2)} {-92+j*7.4:.1f}Q{s*74} {-114+j*7.4:.1f} {s*12} {-86+j*7.4:.1f}', '#7A2E12' if j else '#C23A35', 2, dash='9 3 5 3 13 3') for s in (-1, 1) for j in range(4)) + path('M-4 -90H4V-20L0 -28L-4 -20Z', '#D8402E'))))
    a.add(at(48, 446, lamp_samai(a, 170)), at(352, 446, lamp_samai(a, 170)), at(120, 462, diya(a, 34)), at(280, 462, diya(a, 34)), *(at(x, 466, marigold(a, 11)) for x in (164, 184, 200, 216, 236)), petals(18, 400, 380, 474, ('#FFC83A', '#F58CA6'), 4, .8)); out('pothi-path-puja-001', 'cover.svg', a)

def aarti():   # aarti time in the temple niche: the five-flame lamp raised, bells above, smoke curling through marigolds
    a = Art(400, 480); m = brass(a); st_ = a.lin('#F2DDB4', '#D9B67E'); a.add(rect(0, 0, 400, 480, st_), rect(0, 0, 400, 480, a.tile(80, 40, line('M0 0H80M0 20H80M20 0V20M60 20V40', '#C39C62', 1.2)), o=.7))
    a.add(at(200, 430, path(cusped(312, 420, 11), '#A87C42')), at(200, 430, path(cusped(300, 408, 11), m)), at(200, 430, path(cusped(276, 386, 11), a.rad(('#A82A1E', 0), ('#6A1410', .6), ('#3A0A0A', 1), cy=.6, r=.8))), at(200, 268, glow(a, 200, '#FFB04A', .95)))
    for x in (30, 370): a.add(at(x, 430, pillar(a, 330, 34, ('#C99A5A', '#FFF1CC', '#A87C42'))))
    a.add(at(200, 190, ring(20, 0, path('M-4 -58L0 -150L4 -58Z', '#FFD27A', o=.35))), at(200, 196, pendant_om('#FFE3A0', 84)))
    for x, l, s in ((120, 74, 40), (160, 50, 32), (240, 50, 32), (280, 74, 40)): a.add(line(f'M{x} 0V{l}', '#8A5A12', 2.4), at(x, l, bell(a, s)))
    a.add(strings(a, [66, 84, 316, 334], 30, [190, 130, 130, 190]), toran(a, 400, 2, 15, 14)); a.add(rect(0, 426, 400, 54, a.lin('#D9B67E', '#A87C42')), rect(0, 426, 400, 5, '#FFF1CC'))
    fl_ = ''.join(at(x, y, g('flame', glow(a, 34, '#FFB04A', .9)) + at(0, 4, bowl(a, 24, 10)) + g('flame', flame(38))) for x, y in ((-66, -8), (-34, -22), (0, -30), (34, -22), (66, -8)))
    a.add(at(200, 372, path('M-14 10C-10 40 -30 46 -34 58H34C30 46 10 40 14 10Z', m) + path('M-78 -2Q0 34 78 -2Q60 26 14 24H-14Q-60 26 -78 -2Z', m) + fl_), at(200, 434, ell(0, 0, 118, 17, m) + ell(0, -3, 104, 12, '#7A4C0E')), *(at(200 + x, 432 + y, art) for x, y, art in ((-78, -2, rose(a, 10)), (-58, 2, marigold(a, 11)), (62, 2, marigold(a, 11)), (82, -2, rose(a, 10)), (-28, 5, bowl(a, 26, 9, None, '#B0182C')), (28, 5, bowl(a, 26, 9, None, '#F2B21A')))))
    a.add(line('M112 420C92 370 132 340 108 290S140 226 118 180', '#fff', 7, o=.16), line('M290 420C312 374 272 340 296 292S262 232 286 184', '#fff', 6, o=.16), *(at(x, 470, marigold(a, 12)) for x in range(14, 400, 31))); out('diya-aarti-puja-001', 'cover.svg', a)

# ── new homes ──
def threshold():   # the drawing becomes the house: drafting paper above, the finished villa and its garden below
    a = Art(400, 480); a.add(rect(0, 0, 400, 480, a.lin('#EAF2EC', '#D3E6DC')), rect(0, 0, 400, 480, a.tile(20, 20, line('M0 0H20M0 0V20', '#A9CBBB', .7)), o=.9), rect(0, 0, 400, 480, a.tile(100, 100, line('M0 0H100M0 0V100', '#8AB5A2', 1.1))))
    g_, ink = 392, '#2F6A5A'; a.add(at(318, 74, circ(0, 0, 26, '#FFE3A0') + circ(0, 0, 34, 'none', stroke=ink, sw=1, dash='4 4')), at(78, 78, cloud(84, '#fff')), at(262, 112, cloud(60, '#fff')))
    a.add(line(f'M34 {g_-226}H366M34 {g_-232}V{g_-220}M366 {g_-232}V{g_-220}M200 {g_-232}V{g_-220}M18 {g_-150}V{g_}M12 {g_-150}H24M12 {g_}H24', ink, 1.3, o=.8), line(f'M200 {g_-218}V{g_}M40 {g_-100}H360', ink, .9, dash='8 4 2 4', o=.5))
    a.add(at(40, g_, tree(a, 150, ('#7DB27A', '#3F7D52'))), at(366, g_, tree(a, 170, ('#7DB27A', '#3F7D52'))), at(330, g_, palm(a, 170)))
    w1 = a.lin('#FFF9EC', '#E8DCC2'); rf = a.lin('#D2694A', '#9E3E28'); gl = a.lin('#BFE0EA', '#7DB0C4'); H = [shadow(160, 9, .2), rect(-138, -96, 276, 96, w1), rect(-72, -150, 144, 150, w1), path('M-154 -92L-128 -128H128L154 -92Z', rf), path('M-88 -146L0 -206L88 -146Z', rf), *(line(f'M{x} {-94}L{x*.84:.0f} -127', '#8A3420', 1, o=.6) for x in range(-148, 150, 11) if abs(x) > 74), path('M-60 -148L0 -190L60 -148Z', '#FFF9EC'), circ(0, -164, 9, gl), circ(0, -164, 9, 'none', stroke='#2F6A5A', sw=2)]
    W_ = a.sym(rect(-17, -23, 34, 46, '#2F6A5A', 2) + rect(-14, -20, 28, 40, gl) + line('M0 -20V20M-14 -2H14', '#2F6A5A', 2.4) + path('M-12 -18H-3V-8Z', '#fff', o=.6) + rect(-21, 23, 42, 5, '#fff') + ''.join(circ(-14 + i * 7, 22, 4, ('#E4572E', '#F2B632', '#D8436E')[i % 3]) for i in range(5)))
    H += [at(x, -48, W_) for x in (-106, 106)] + [at(x, -118, W_, s=.72) for x in (-38, 38)] + [rect(-60, -84, 120, 7, '#fff'), *(rect(x - 4, -78, 8, 78, '#fff') for x in (-54, 54)), rect(-24, -66, 48, 66, '#6E3A1C', 1), rect(-20, -62, 19, 62, a.lin('#A8622E', '#7A4018')), rect(1, -62, 19, 62, a.lin('#A8622E', '#7A4018')), circ(-4, -30, 2, '#F2C14E'), circ(4, -30, 2, '#F2C14E'), at(-32, -78, toran(a, 64, 0, 7, 5)), *(rect(-36 - i * 7, -6 + i * 6, 72 + i * 14, 6, ('#fff', '#E8DCC2')[i % 2]) for i in range(2))]
    a.add(at(200, g_, ''.join(H))); a.add(rect(0, g_, 400, 88, a.lin('#A6CC8E', '#6FA56A')), path(f'M176 {g_+4}H224L262 480H138Z', '#F2E3C4'), *(line(f'M{176-i*9} {g_+12+i*18}H{224+i*9}', '#D9C49A', 1.4) for i in range(5)), at(200, g_ + 16, rangoli(a, 26, ('#D8436E', '#fff', '#F2B632', '#2F6A5A'), .3)))
    a.add(*(at(x, y, a.sym(ell(0, -8, 20, 14, '#4E8F5A') + ell(-12, -4, 13, 10, '#3F7D4E') + ell(13, -4, 13, 10, '#5EA066') + ''.join(circ(q, p, 2.6, c) for q, p, c in ((-8, -12, '#fff'), (4, -15, '#F28BAE'), (12, -8, '#fff'), (-14, -4, '#F28BAE'), (0, -5, '#F2B632'))))) for x, y in ((36, 420), (92, 412), (308, 412), (364, 422), (66, 456), (334, 458))), at(150, 452, diya(a, 24)), at(250, 452, diya(a, 24)))
    a.add(at(330, 206, rect(-3, -44, 7, 62, '#F2B632', 1, o=1) + path('M-3 18L.5 28L4 18Z', '#F2D3A8') + rect(-3, -50, 7, 7, '#D8436E', 1), r=34)); out('green-threshold-housewarming-001', 'cover.svg', a)

def neel():   # one house pulled from the indigo vat: resist-print border, sun, birds and trees in blue, white and madder
    a = Art(400, 480); I, L, M, C_ = '#1E3A7A', '#5A7FC2', '#B83A32', '#FBF6EA'; a.add(rect(0, 0, 400, 480, a.lin('#234488', '#162C62')), rect(0, 0, 400, 480, a.tile(26, 26, circ(6, 6, 1.3, C_, o=.35) + circ(19, 19, 1.3, C_, o=.35) + at(19, 6, ring(4, 0, petal(4.4, 1.6, C_, o=.3))))))
    a.add(rect(12, 12, 376, 456, 'none', stroke=C_, sw=2), rect(38, 38, 324, 404, 'none', stroke=C_, sw=2), *(at(x, y, a.sym(ring(8, 2, petal(9, 3, C_)) + circ(0, 0, 2.6, M))) for x in range(25, 400, 25) for y in (25, 455)), *(at(x, y, a.sym(ring(8, 2, petal(9, 3, C_)) + circ(0, 0, 2.6, M))) for y in range(50, 440, 25) for x in (25, 375)))
    a.add(at(200, 176, circ(0, 0, 58, C_) + ring(28, 62, path('M-4 0L0 -20L4 0Z', C_)) + circ(0, 0, 50, M) + ring(16, 0, petal(46, 7, C_, o=.9)) + circ(0, 0, 14, C_) + circ(0, 0, 8, M)))
    bird = lambda: path('M-22 4C-14 -12 6 -14 16 -4L28 -2L16 4C8 14 -8 14 -16 8L-34 14Z', C_) + path('M-8 0C0 -20 14 -26 22 -26C18 -12 8 0 -2 4Z', L) + circ(13, -2, 1.8, I)
    a.add(at(98, 98, bird()), at(302, 98, bird(), sx=-1), at(82, 190, bird(), s=.76), at(318, 190, bird(), s=.76).replace('scale(0.76)', 'scale(-.76 .76)'))
    pat = a.tile(18, 18, at(9, 9, ring(4, 0, petal(7, 2.6, I))) + circ(0, 0, 1.6, M) + circ(18, 18, 1.6, M) + circ(0, 18, 1.6, M) + circ(18, 0, 1.6, M))
    H = [rect(-92, -104, 184, 104, C_), rect(-92, -104, 184, 104, pat), path('M-108 -100L0 -182L108 -100Z', M), path('M-88 -107L0 -173L88 -107Z', 'none', stroke=C_, sw=2, dash='6 4'), *(line(f'M{-70+i*20} {-112+abs(i-3.5)*-1:.0f}v8', C_, 2) for i in range(8)), at(0, -128, circ(0, 0, 13, C_) + ring(8, 2, petal(9, 3, I))), rect(-94, -106, 188, 9, I), *(circ(-86 + i * 12.3, -101.5, 2.6, C_) for i in range(15)), at(0, 0, path(cusped(56, 82, 7), I) + path(cusped(44, 70, 7), a.lin('#FFD98A', '#F2A84A'))), at(0, -2, diya(a, 24)), *(at(x, -22, path(pointed(28, 46), I) + path(pointed(21, 38), '#FFD98A') + line('M0 -2V-36M-10 -14H10', I, 2)) for x in (-62, 62)), rect(-104, -6, 208, 8, I)]
    a.add(at(200, 402, ''.join(H)))
    for x, s in ((74, 1), (326, 1)): a.add(at(x, 404, line('M0 0V-112', C_, 4) + ''.join(at(0, -22 - i * 19, path('M0 0C10 -2 26 -8 30 -24C14 -22 2 -12 0 0Z', (C_, L)[i % 2]) + path('M0 0C-10 -2 -26 -8 -30 -24C-14 -22 -2 -12 0 0Z', (C_, L)[i % 2])) for i in range(5)) + at(0, -118, ring(8, 3, petal(14, 5, M)) + circ(0, 0, 4, C_)), s=s))
    a.add(path('M38 402H362V442H38Z', C_), *(path(f'M{44+i*21.2:.1f} 440q10.6 -30 21.2 0Z', (I, M)[i % 2]) for i in range(15))); out('neel-housewarming-001', 'cover.svg', a)

def chaabi():   # the first key: a teal door studded with brass, the great lock open on its hasp, key and tassel in hand
    a = Art(400, 480); m = brass(a); wd = a.lin('#0E5A5C', '#1F8482', '#0C4C4E', a=0); a.add(rect(0, 0, 400, 480, '#E9C48A'), rect(0, 0, 400, 480, jaali(a, 34, '#C9945A', 1.3), o=.7), rect(34, 34, 332, 446, '#5E3416', 4), rect(44, 44, 312, 436, a.lin('#8E5626', '#6A3A18')), rect(56, 58, 141, 422, wd), rect(203, 58, 141, 422, wd), rect(196, 58, 8, 422, '#083638'))
    pn = lambda x, y, h: rect(x, y, 113, h, '#0A4648', 4) + rect(x + 4, y + 4, 105, h - 8, a.lin('#1A7674', '#0F5E5E'), 3) + at(x + 56.5, y + h / 2, ring(16, 10, petal(min(h, 113) * .32, 8, '#2F9C98')) + ring(8, 0, petal(min(h, 113) * .22, 7, m)) + circ(0, 0, 6, '#0A4648') + circ(0, 0, 3.6, '#F6D36B'))
    a.add(*(pn(x, y, h) for x in (70, 217) for y, h in ((74, 112), (334, 150))), *(at(x, y, circ(0, 1.5, 6.4, '#063032') + circ(0, 0, 6, a.rad('#FFF1B8', '#D9A63A', '#7A4C0E', cx=.35, cy=.3, r=.8))) for x in (64, 188, 212, 336) for y in range(72, 480, 26)), *(rect(56, y, 288, 13, m, 2) for y in (200, 318)))
    a.add(at(0, 0, toran(a, 400, 6, 15, 14)), strings(a, [44, 60, 340, 356], 20, [150, 96, 96, 150]))
    a.add(at(200, 262, circ(0, 0, 96, '#062E30', o=.0) + glow(a, 150, '#FFE9A8', .5) + path('M-34 -14V-44A34 38 0 0 1 34 -44V-30', 'none', stroke='#3A2408', sw=20, o=.35, cap='round') + path('M-34 -14V-46A34 38 0 0 1 34 -46V-34', 'none', stroke=m, sw=15, cap='round') + rect(-66, -10, 132, 112, '#2A1804', 20, o=.35) + rect(-64, -16, 128, 112, m, 20) + rect(-55, -7, 110, 94, 'none', 14, stroke='#7A4C0E', sw=2) + ring(12, 34, petal(13, 5, '#8A5A12', o=.7)).replace('<g', '<g transform="translate(0 40)"><g', 1) + '</g>' + at(0, 40, circ(0, 0, 25, '#FFF1B8') + circ(0, 0, 25, 'none', stroke='#8A5A12', sw=2) + circ(0, -5, 7.5, '#2A1804') + path('M-4 -2L-7 16H7L4 -2Z', '#2A1804')) + ''.join(circ(x, y, 3.4, '#7A4C0E') for x in (-50, 50) for y in (0, 80))))
    a.add(at(286, 402, path('M-3 0C-20 20 -10 40 -22 62M3 0C18 24 6 42 20 64', 'none', stroke='#C2405A', sw=3) + at(0, 0, circ(0, -26, 24, 'none', stroke=m, sw=9) + ring(3, 0, circ(0, -12, 0.1, '#fff')) + rect(-5, -6, 10, 0.1, m) + rect(-5, -140, 10, 92, m, 3) + path('M5 -138H26V-126H18V-120H26V-108H5Z', m) + rect(-9, -58, 18, 8, m, 3) + rect(-9, -50, 18, 5, '#7A4C0E', 2)) + ''.join(at(x, 62, path('M-8 0H8L6 30L2 26L0 32L-3 26L-6 30Z', c) + rect(-8, -4, 16, 6, '#F6D36B', 2)) for x, c in ((-22, '#D8436E'), (20, '#C2405A'))), r=-24)); out('pehli-chaabi-housewarming-001', 'cover.svg', a)

def royal():   # the ivory page now sits in a carved burgundy arch, a gold palace and garden roses at its foot (arch stretches, the foot keeps its shape)
    a = Art(400, 820); arch = 'M30 820V262C30 206 74 168 122 144C164 122 186 98 200 62C214 98 236 122 278 144C326 168 370 206 370 262V820'
    tl = a.tile(40, 40, at(20, 20, ring(8, 4, petal(9, 3, '#C9954A'))) + ''.join(circ(x, y, 1.5, '#E9C06A') for x in (0, 40) for y in (0, 40)))
    a.add(path('M0 0H400V820H0Z' + arch + 'Z', a.lin('#7E1631', '#650D25', '#4A0A1C'), rule='evenodd'), path('M0 0H400V820H0Z' + arch + 'Z', tl, rule='evenodd', o=.5))
    n = dict(join='round'); a.add(*(path(arch, 'none', stroke=c, sw=w, **{'vector-effect': 'non-scaling-stroke'}, **n) for c, w in (('#8A5A12', 9), ('#E9C06A', 6), ('#FFF1C4', 1.6))), path('M42 820V266C42 216 84 180 128 156C168 134 188 114 200 88C212 114 232 134 272 156C316 180 358 216 358 266V820', 'none', stroke='#C9954A', sw=1.2, **{'vector-effect': 'non-scaling-stroke'}))
    a.save(f'{T}royal-burgundy-wedding-001/assets/arch.svg'); p_ = f'{T}royal-burgundy-wedding-001/assets/arch.svg'; t = open(p_).read(); open(p_, 'w').write(t.replace('<svg ', '<svg preserveAspectRatio="none" ', 1))
    a = Art(400, 300); gd = a.lin('#F6DC9A', '#D9A64A', '#A8701E'); lt = a.lin('#FFF6DC', '#F2D08A')
    dome = lambda r: path(f'M{-r} 0C{-r*1.25} {-r*.75} {-r*.4} {-r} 0 {-r*1.6}C{r*.4} {-r} {r*1.25} {-r*.75} {r} 0Z', gd) + line(f'M0 {-r*1.6}V{-r*2.05}', '#A8701E', 1.6) + circ(0, -r * 2.1, 1.8, '#C98B2E')
    aw = a.sym(path(pointed(11, 21), '#8E1F3A') + path(pointed(11, 21), 'none', stroke='#FFF1C4', sw=1.3))
    def block(x, w, h, n, d): return rect(x - w / 2, -h, w, h, lt, stroke='#C99544', sw=1) + rect(x - w / 2 - 3, -h - 5, w + 6, 6, gd) + ''.join(at(x - w / 2 + w * (k + .5) / n, -7 - 28 * j, aw) for k in range(n) for j in range(int(h / 28))) + (at(x, -h - 5, dome(d)) if d else '') + ''.join(at(x + sx * w * .43, -h - 5, dome(d * .36 + 2)) for sx in (-1, 1))
    a.add(at(200, 232, glow(a, 170, '#F6C96A', .5)), at(200, 262, block(-92, 60, 48, 4, 10) + block(92, 60, 48, 4, 10) + block(-44, 44, 74, 3, 10) + block(44, 44, 74, 3, 10) + block(0, 50, 104, 3, 19) + rect(-136, -6, 272, 10, gd)), path('M0 262Q100 246 200 258T400 262V300H0Z', '#4A0A1C'), path('M0 262Q100 246 200 258T400 262', 'none', stroke='#E9C06A', sw=1.6))
    R1, R2, R3 = ('#E8506E', '#B0183A', '#6E0A20'), ('#FFE3DA', '#F2A9A6', '#C9566E'), ('#FFF6E6', '#F3D9B0', '#C99544')
    for sx in (-1, 1):
        o = ''.join(at(x, y, a.sym(leaf(-l, l * .28, '#5E8A4E', '#2A5232')), r=q) for x, y, l, q in ((40, 214, 46, -30), (70, 232, 44, 20), (96, 252, 42, 48), (20, 196, 44, -60), (120, 266, 36, 66), (56, 250, 40, 0), (12, 240, 40, -84)))
        o += ''.join(at(x, y, a.sym(rose(a, 20, c)), s=s_) for x, y, s_, c in ((22, 236, 1.5, R1), (60, 256, 1.35, R2), (30, 280, 1.5, R2), (96, 274, 1.1, R1), (66, 288, 1.1, R3), (12, 204, .85, R3), (126, 286, .8, R3), (50, 224, .7, R3)))
        a.add(at(200, 0, at(-200, 0, o), sx=-sx) if 0 else at(0 if sx < 0 else 400, 0, o, sx=1 if sx < 0 else -1))
    a.add(garland(a, 112, 288, 288, 288, 7, 15, lambda k: at(0, 0, a.sym(rose(a, 9, R1 if k % 3 == 0 else R3 if k % 3 == 1 else R2))))); a.save(f'{T}royal-burgundy-wedding-001/assets/foot.svg')
    a = Art(400, 480); a.add(rect(0, 0, 400, 480, '#FBF6EE')); out('royal-burgundy-wedding-001', 'cover-ground.svg', a) if 0 else None

def velvet():   # the stage dressed: a swagged gold-fringed valance above, footlights and a drift of roses below
    a = Art(400, 96); v = a.lin('#B3203A', '#7E0A1E', '#4E0613'); m = brass(a); o = rect(0, 0, 400, 40, v)
    for k in range(5): x = k * 80; o += path(f'M{x} 26Q{x+40} 112 {x+80} 26Z', v) + ''.join(line(f'M{x+40+q*30:.0f} 28Q{x+40+q*20:.0f} 58 {x+40+q*8:.0f} {66-abs(q)*8:.0f}', '#3E0410', 1.6, o=.55) for q in (-1, -.5, 0, .5, 1)) + line(f'M{x+2} 29Q{x+40} 108 {x+78} 29', '#F2D08A', 3.4) + line(f'M{x+4} 33Q{x+40} 113 {x+76} 33', '#C98B2E', 5, dash='1.6 2.6')
    o += rect(0, 20, 400, 9, m) + rect(0, 0, 400, 4, '#3E0410', o=.5) + ''.join(at(x, 28, circ(0, 0, 6, m) + path('M-4 4H4L6 24Q0 28 -6 24Z', m) + line('M-4 25V32M0 26V34M4 25V32', '#E9C06A', 1.4)) for x in (0, 80, 160, 240, 320, 400))
    a.add(o); a.save(f'{T}velvet-stage-wedding-001/assets/valance.svg')
    a = Art(400, 150); a.add(ell(200, 128, 230, 60, a.rad(('#FFD98A', 0, .5), ('#FFD98A', 1, 0))), path('M0 104H400V150H0Z', a.lin('#5A3018', '#2A120A')), rect(0, 102, 400, 4, m := brass(a)), *(line(f'M{200+(x-200)*.8:.0f} 106L{200+(x-200)*1.2:.0f} 150', '#1E0A06', 1.2, o=.6) for x in range(-20, 440, 34)))
    a.add(*(at(x, 112, at(0, -14, glow(a, 34, '#FFE9A8', .8)) + path('M-11 0Q-12 -15 0 -16Q12 -15 11 0Z', m) + ell(0, -11, 7, 4, '#FFF6D0')) for x in range(26, 400, 58)))
    r = random.Random(4); RS = (('#F0587A', '#C2183E', '#7A0A24'), ('#FFE3DA', '#F2A9A6', '#C9566E'), ('#E8304A', '#9E0E26', '#5A0614'))
    st = lambda c, q: line('M0 0Q14 5 44 2', '#3E6A3A', 2.4) + at(26, 3, leaf(-13, 4, '#6DA05A', '#2F6B34'), r=60) + at(0, 0, a.sym(rose(a, 10, c)))
    a.add(*(at(x, y, st(RS[k % 3], 0), r=q, sx=sx) for k, (x, y, q, sx) in enumerate(((46, 128, -8, 1), (108, 136, 10, 1), (168, 126, -14, 1), (232, 138, 6, -1), (290, 126, 12, -1), (352, 134, -6, -1), (200, 144, 0, 1))))); a.add(petals(26, 400, 112, 146, ('#C2183E', '#F0587A', '#FFD9CC'), 6, .7)); a.save(f'{T}velvet-stage-wedding-001/assets/footlights.svg')

def media():   # through the viewfinder on premiere night: searchlights, the big screen lit, a film camera and the director's chair in front
    def scene(a, w, h, c, gy, k):
        a.add(rect(0, 0, w, h, a.lin(('#05090C', 0), ('#0A1A20', .45), ('#12343A', .78), ('#0B1216', 1))))
        for x, q, col in ((-150, 17, '#5FE0DA'), (-60, -13, '#F59A4A'), (70, 12, '#5FE0DA'), (160, -18, '#F59A4A')): a.add(at(c + x * k, gy + 4 * k, path(f'M-5 0L{-62*k:.0f} {-gy}H{62*k:.0f}L5 0Z', a.lin((col, 0, 0), (col, .55, .1), (col, 1, .5))), r=q))
        a.add(stars(a, int(w / 9), w, h * .45), at(c, gy - 60 * k, glow(a, 230 * k, '#F5A85A', .5)))
        W_, H_ = 270 * k, 150 * k; x0, y0 = c - W_ / 2, gy - 196 * k; cl = a.clip(rect(x0, y0, W_, H_, '#fff', 4 * k))
        a.add(rect(x0 - 9 * k, y0 - 9 * k, W_ + 18 * k, H_ + 18 * k, '#20282C', 8 * k), rect(x0 - 5 * k, y0 - 5 * k, W_ + 10 * k, H_ + 10 * k, '#F59A4A', 6 * k, o=.9), f'<g clip-path="{cl}">' + rect(x0, y0, W_, H_, a.lin('#1E7F86', '#F7C27A', '#F27A3E')) + circ(c + 20 * k, y0 + 84 * k, 26 * k, '#FFF1C4') + path(f'M{x0} {y0+104*k}L{c-86*k} {y0+62*k}L{c-44*k} {y0+100*k}L{c+6*k} {y0+70*k}L{c+66*k} {y0+108*k}L{c+104*k} {y0+80*k}L{x0+W_} {y0+110*k}V{y0+H_}H{x0}Z', '#8E3F2A') + path(f'M{x0} {y0+124*k}Q{c} {y0+96*k} {x0+W_} {y0+126*k}V{y0+H_}H{x0}Z', '#4E1E1A') + path(f'M{c-8*k} {y0+H_}Q{c+2*k} {y0+126*k} {c+18*k} {y0+113*k}h{5*k}Q{c+20*k} {y0+130*k} {c+44*k} {y0+H_}Z', '#F2D3A0') + '</g>')
        a.add(rect(c - 124 * k, gy - 38 * k, 10 * k, 40 * k, '#20282C'), rect(c + 114 * k, gy - 38 * k, 10 * k, 40 * k, '#20282C'), rect(0, gy, w, h - gy, a.lin('#10252A', '#060A0C')), rect(0, gy, w, 2 * k, '#5FE0DA', o=.6), path(f'M{c-46*k} {gy}H{c+46*k}L{c+130*k} {h}H{c-130*k}Z', a.lin('#C2402E', '#6E1A14')), path(f'M{c-46*k} {gy}h{5*k}L{c-114*k} {h}h{-16*k}ZM{c+46*k} {gy}h{-5*k}L{c+114*k} {h}h{16*k}Z', '#F5B45A', o=.8))
        cam = line('M0 -70L-34 0M0 -70L34 0M0 -70V4', '#2E3A40', 6) + line('M0 -70L-34 0M0 -70L34 0M0 -70V4', '#5A6B72', 1.6) + rect(-34, -118, 68, 48, a.lin('#3A474E', '#151B1F'), 6) + rect(-34, -118, 68, 5, '#7A8C94', 3) + ''.join(circ(x, -138, 25, a.lin('#4A585F', '#1A2125')) + circ(x, -138, 25, 'none', stroke='#F59A4A', sw=2) + ring(5, 13, circ(0, 0, 5, '#0B1012')) + circ(x, -138, 4, '#F59A4A') for x in (-19, 25)) + path('M34 -108H48L66 -118V-74L48 -84H34Z', '#20282C') + ell(66, -96, 5, 22, a.lin('#8FF0EA', '#1E7F86')) + circ(-20, -82, 4, '#E8304A') + rect(-52, -106, 18, 16, '#20282C', 3)
        chair = line('M-30 0L30 -52M30 0L-30 -52', '#C98A4E', 6) + line('M-34 -52H34M-30 0V-3M30 0V-3', '#8A5428', 6) + line('M-32 -52V-108M32 -52V-108M-40 -72H-26M26 -72H40', '#C98A4E', 6) + rect(-33, -58, 66, 11, '#1E7F86', 4) + rect(-36, -106, 72, 26, a.lin('#2FA8A6', '#1A6E72'), 3) + star5(8, '#FFF1C4').replace('<path', '<path transform="translate(0 -93)"', 1)
        a.add(at(c - 128 * k, gy + 78 * k, shadow(46 * k, 7 * k, .5) + at(0, 0, cam, s=k * 1.02)), at(c + 130 * k, gy + 74 * k, shadow(44 * k, 7 * k, .5) + at(0, 0, chair, s=k * 1.0)))
        cb = rect(-32, -42, 64, 44, '#141A1D', 3) + line('M-26 -26H26M-26 -13H26M-8 -26V-2', '#5A6B72', 1.4) + at(-32, -44, rect(0, -10, 66, 10, '#fff', 1) + ''.join(path(f'M{x} -10h9l-6 10h-9Z', '#141A1D') for x in (9, 27, 45)), r=-14)
        a.add(at(c + 34 * k, gy + 104 * k, shadow(34 * k, 5 * k, .5) + at(0, 0, cb, s=.92 * k), r=0), bokeh(a, int(w / 18), w, h * .5, ('#5FE0DA', '#F5B45A'), 2, 6, 20, .5))
        m, L_ = 22 * k, 34 * k
        for x, y, sx, sy in ((m, m + 34, 1, 1), (w - m, m + 34, -1, 1), (m, h - m, 1, -1), (w - m, h - m, -1, -1)): a.add(line(f'M{x} {y+sy*L_}V{y}H{x+sx*L_}', '#EAF6F6', 2.4))
        a.add(circ(m + 18 * k, m + 52 * k, 5 * k, '#E8304A'), rect(w - m - 40 * k, m + 47 * k, 22 * k, 11 * k, 'none', 3, stroke='#EAF6F6', sw=1.6), rect(w - m - 38 * k, m + 49 * k, 13 * k, 7 * k, '#5FE0DA', 1), rect(w - m - 17 * k, m + 50 * k, 2.4 * k, 5 * k, '#EAF6F6'))
    a = Art(400, 820); scene(a, 400, 820, 200, 706, .98); out('media-launch-001', 'cover.svg', a)
    a = Art(1440, 900); scene(a, 1440, 900, 400, 736, 1.62); out('media-launch-001', 'wide.svg', a)

def dividers():   # small motifs between the parts, in each design's own language
    def row(slug, w, h, f): a = Art(w, h); f(a); out(slug, 'divider.svg', a)
    fir = lambda a, x, y, s, r_: at(x, y, a.sym(leaf(-24, 5, '#3F8A62', '#14452F')), r=r_, s=s)
    def sprigs(a, y, mid, berry, n=5):   # two fir twigs either side of a centrepiece
        for sx in (-1, 1): a.add(at(115, y, line('M22 0Q60 -7 100 2', '#5A4A2A', 1.4) + ''.join(at(28 + i * 11, -1 - 2 * math.sin(i / 7 * 3), a.sym(leaf(-15, 3.6, '#3F8A62', '#14452F')), r=q) for i in range(7) for q in (-62, -118)) + circ(46, 5, 2.8, berry) + circ(74, 5, 2.8, berry), sx=sx))
        a.add(mid)
    row('enchanted-christmas-001', 230, 44, lambda a: sprigs(a, 24, at(115, 24, star5(13, '#D9A63A')), '#C4283C'))
    row('manor-christmas-001', 240, 34, lambda a: a.add(*(at(x, 33, pine(a, h, ('#2B5A4C', '#133A34'))) for x, h in ((20, 20), (44, 28), (68, 22), (172, 22), (196, 28), (220, 20))), at(120, 33, rect(-22, -13, 44, 13, '#D9C09C') + path('M-26 -12L-14 -20H14L26 -12Z', '#333F5A') + rect(-4, -10, 8, 10, '#8E1226') + ''.join(rect(x, -9, 5, 6, '#FFB84A') for x in (-17, -11, 8, 14))), line('M4 33H236', '#A9BAD8', 1.6)))
    row('soiree-christmas-001', 220, 44, lambda a: a.add(line('M4 8Q55 22 110 8Q165 22 216 8', '#E8C063', 1.4), *(at(x, y, bauble(a, q, c)) for x, y, q, c in ((36, 26, 7, ('#7FD6B4', '#1E7A5C', '#0A3A2A')), (72, 28, 9, ('#FFF6D0', '#E8B23A', '#7A4C0E')), (110, 25, 11, ('#FFC9B0', '#C9603A', '#6E2412')), (148, 26, 9, ('#FFF6D0', '#E8B23A', '#7A4C0E')), (184, 25, 7, ('#7FD6B4', '#1E7A5C', '#0A3A2A'))))))
    row('midnight-gold-nye-001', 240, 40, lambda a: a.add(line('M4 20H84M156 20H236', '#C98B22', 1.4), *(path(f'M{x} 20l6 -5l6 5l-6 5Z', '#E8C063') for x in (84, 144)), circ(120, 20, 17, 'none', stroke='#E8C063', sw=2), ''.join(at(120, 20, rect(-.7, -14, 1.4, 4, '#E8C063'), r=q) for q in range(0, 360, 30)), line('M120 20V9M120 20L115 13', '#FFF1C4', 2.2)))
    row('midnight-gala-nye-001', 230, 44, lambda a: (lambda cr: a.add(line('M6 8Q60 34 115 12Q170 34 224 8', '#D9B36A', 1.4), *(at(x, y, cr, s=q) for x, y, q in ((26, 17, .8), (48, 23, 1), (70, 24, 1.1), (92, 19, .9), (115, 12, 1.7), (138, 19, .9), (160, 24, 1.1), (182, 23, 1), (204, 17, .8)))))(path('M0 0L4 8L0 19L-4 8Z', '#EAF4FF') + path('M0 0L4 8L0 19Z', '#A9C8EC')))
    row('side-a-birthday-001', 220, 22, lambda a: a.add(*(rect(0 + i * 15, 11 - h / 2, 8, h, c, 4) for i, h in enumerate((6, 12, 18, 9, 15, 21, 12, 18, 7, 15, 21, 10, 17, 12, 6)) for c in (('#E4572E', '#F6B23A', '#1F8A83')[i % 3],))))
    row('midnight-lanterns-birthday-001', 220, 46, lambda a: a.add(*(at(x, y, glow(a, 26, '#FFB04A', .6) + path('M-13 -18Q0 -26 13 -18L9.5 16Q0 20 -9.5 16Z', a.lin('#FFE9A8', '#FF9A3A', '#D8542A')), s=q) for x, y, q in ((24, 30, .36), (62, 18, .5), (110, 24, .78), (156, 16, .46), (196, 30, .4)))))
    st = lambda d, c, w=2, q='6 4': line(d, c, w, dash=q)
    row('kantha-baby-001', 240, 30, lambda a: a.add(st('M4 15H88M152 15H236', '#27548E'), *(at(x, 15, ring(8, 3, line('M0 -2V-6', c, 1.8)) + circ(0, 0, 2.4, c)) for x, c in ((44, '#D9902A'), (196, '#D9902A'))), at(120, 15, ring(8, 3, petal(11, 4, '#C23A35')) + circ(0, 0, 3.4, '#D9902A')), at(96, 15, path('M0 0C5 -6 11 -7 14 -4C11 0 5 1 0 0Z', '#3F7D4E')), at(144, 15, path('M0 0C-5 -6 -11 -7 -14 -4C-11 0 -5 1 0 0Z', '#3F7D4E'))))
    row('moon-cradle-baby-001', 200, 44, lambda a: a.add(*(line(f'M{x} 0V{y}', '#B7A2DC', 1) + at(x, y + 5, star5(q, '#E8AE4A')) for x, y, q in ((24, 14, 6), (56, 24, 7.5), (144, 24, 7.5), (176, 14, 6))), at(100, 22, path('M8 -17A18 18 0 1 0 16 8A14.500 14.500 0 0 1 8 -17Z', a.lin('#FFE08A', '#E8AE4A'))), at(118, 34, cloud(26, '#B9A6D8', .6))))
    row('aangan-kolam-puja-001', 230, 34, lambda a: a.add(*(circ(8 + i * 11.9, 17, 1.7, '#FFE3AE') for i in range(19)), *(path(f'M{19.9+i*47.6:.1f} 17q11.9 -22 23.8 0q11.9 22 23.8 0q-11.900 -22 -23.800 0q-11.9 22 -23.8 0', 'none', stroke='#FFF4E0', sw=1.9) for i in range(4))))
    row('diya-aarti-puja-001', 230, 44, lambda a: a.add(line('M6 32H224', '#C98B22', 1.4), *(at(x, 36, diya(a, w)) for x, w in ((40, 22), (76, 26), (112, 34), (150, 26), (186, 22)))))
    ink = '#2F6A5A'
    row('green-threshold-housewarming-001', 240, 36, lambda a: a.add(line('M6 18H88M152 18H234M6 12V24M234 12V24', ink, 1.3), line('M88 18H152', ink, 1, dash='6 4'), path('M102 28V15L120 5L138 15V28Z', '#fff', stroke=ink, sw=1.6), rect(115, 18, 10, 10, '#D2694A'), path('M98 16L120 4L142 16', 'none', stroke='#D2694A', sw=2.6)))
    row('pehli-chaabi-housewarming-001', 230, 32, lambda a: a.add(line('M6 16H82M150 16H224', '#B8791F', 1.4), *(circ(x, 16, 3, '#1F8482') for x in (82, 150, 44, 188)), at(92, 16, circ(10, 0, 9, 'none', stroke='#B8791F', sw=4) + rect(19, -2, 32, 4, '#B8791F', 1) + path('M40 2V10H45V6H48V10H51V2Z', '#B8791F'))))

ALL = 'enchanted manor soiree gold gala sidea lanterns patrika kantha moon aangan pothi aarti threshold neel chaabi royal velvet media dividers'.split()
if __name__ == '__main__':
    for n in sys.argv[1:] or ALL: globals()[n]()
