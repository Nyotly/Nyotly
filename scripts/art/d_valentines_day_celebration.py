"""Valentine's Day (valentines-day-celebration-001): three heart padlocks on a river bridge at dusk; each key clicks one shut."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/valentines-day-celebration-001/assets/')
def heart(s, f, **k): return path(f'M0 {s*.92:.1f}C{-s*1.55:.1f} {-s*.05:.1f} {-s*.8:.1f} {-s*1.12:.1f} 0 {-s*.42:.1f}C{s*.8:.1f} {-s*1.12:.1f} {s*1.55:.1f} {-s*.05:.1f} 0 {s*.92:.1f}Z', f, **k)
def key(a, c=('#FFE3B0', '#C9853A')):   # blade in the keyhole at (0,0), bow hanging below
    m = a.lin(c[0], c[1], a=0)
    return rect(-3, 0, 6, 40, m, 2) + rect(3, 9, 7, 4, c[1], 1) + rect(3, 17, 5, 4, c[1], 1) + rect(-5.5, 34, 11, 4, m, 2) + at(0, 52, heart(15, m) + heart(7, '#6E1238', o=.85)) + line('M-9 47Q-7 41 -3 43', '#fff', 1.5, o=.7)
def shackle(a, s, c=('#F5D9DF', '#8C5A6E')): return line(f'M{-s*.42} {-s*.4}V{-s*.95}A{s*.42} {s*.42} 0 0 1 {s*.42} {-s*.95}V{-s*.4}', c[1], s * .21) + line(f'M{-s*.45} {-s*.4}V{-s*.95}A{s*.42} {s*.42} 0 0 1 {s*.3} {-s*1.2}', c[0], s * .07)
def body(a, s, c):
    return at(2, 5, heart(s, '#2A0720', o=.4)) + heart(s, a.lin(c[0], c[1], a=60)) + heart(s * .84, 'none', stroke=c[2], sw=1.6, o=.75) + path(f'M{-s*.72} {-s*.12}C{-s*.74} {-s*.55} {-s*.42} {-s*.66} {-s*.2} {-s*.52}', stroke='#fff', sw=s * .07, cap='round', o=.6) + ''.join(circ(x * s, y * s, s * .045, c[2]) for x, y in ((-.6, .06), (.6, .06), (0, .62)))
def hole(s): return circ(0, -s * .06, s * .13, '#2A0720') + path(f'M{-s*.05} 0L{-s*.09} {s*.26}H{s*.09}L{s*.05} 0Z', '#2A0720')
def small(a, x, y, i):   # the older locks of other couples
    c = (('#D98BA0', '#8E3A5C'), ('#C9A0B8', '#6B3F66'), ('#E8B08A', '#A85A4A'))[i % 3]
    s = a.sym(line('M-5 -7V-13A5 5 0 0 1 5 -13V-7', '#D9B8C4', 2.6) + rect(-9, -8, 18, 16, a.lin(*c), 3) + circ(0, -1, 2, '#3A0E2A') + rect(-.8, -1, 1.6, 5, '#3A0E2A'))
    return at(x, y, s, r=(-14, 8, 18, -6)[i % 4])
def bridge(a, y, hz):
    o = path(f'M-5 {y+10}Q200 {y-22} 405 {y+10}V{hz+12}H-5Z', '#4A1036')
    m = ''
    for cx, rr in ((34, 26), (112, 33), (200, 38), (288, 33), (366, 26)): o += path(f'M{cx-rr} {hz+13}V{hz-2}A{rr} {rr*.8} 0 0 1 {cx+rr} {hz-2}V{hz+13}Z', '#E98A94'); m += circ(cx, hz + 13, 1, '#fff', o=0)
    o += line(f'M-5 {y+9}Q200 {y-23} 405 {y+9}', '#7E2A56', 3)
    for x in (72, 156, 244, 328):
        yy = y - 7 if x in (156, 244) else y; o += line(f'M{x} {yy}V{yy-24}', '#4A1036', 2) + g('vlamp', at(x, yy - 27, glow(a, 26, '#FFD08A', .9))) + circ(x, yy - 27, 3.4, '#FFE9BE')
    return o
def rail(a, y, W=400, h=360):
    net = a.tile(44, 44, line('M0 0L44 44M44 0L0 44', '#3A0E2A', 4) + line('M1 -1L45 43', '#8A4468', 1))
    o = rect(0, y + 14, W, h, net)
    o += rect(-4, y, W + 8, 17, a.lin('#8A3A62', '#3A0E2A'), 5) + rect(-4, y + 2, W + 8, 3, '#E8A0B0', 2, o=.6) + rect(-4, y + 26, W + 8, 7, '#3A0E2A') + rect(-4, y + 26, W + 8, 1.6, '#A8587C')
    return o
def lantern(a, x, foot, top):
    return at(x, 0, rect(-5, top + 30, 10, foot - top - 30, a.lin('#6E2A50', '#2A0720', a=0)) + g('vlamp', at(0, top + 8, glow(a, 74, '#FFC98A', .85))) + path(f'M-15 {top-10}L-10 {top+26}H10L15 {top-10}Z', a.lin('#FFF0C9', '#FFB878')) + line(f'M-15 {top-10}L-10 {top+26}H10L15 {top-10}ZM0 {top-10}V{top+26}', '#2A0720', 2.4) + path(f'M-19 {top-10}Q0 {top-34} 19 {top-10}Z', '#2A0720') + circ(0, top - 25, 3.6, '#2A0720') + rect(-12, top + 25, 24, 6, '#2A0720', 2))
def water(a, y, h, n=26):
    r = a.rng; o = rect(0, y, 400, h, a.lin('#E98A94', '#B8446E', '#5E1748')) + ''.join(rect(200 - w + (i % 3 - 1) * 5, y + 3 + i * 8, w * 2, 3.4, '#FFF0DC', 2, o=round(.85 - i * .035, 2)) for i, w in enumerate([30 + (j * 17) % 22 - j * .6 for j in range(20)]))
    return o + ''.join(line(f'M{x:.0f} {yy:.0f}h{w:.0f}', c, 2, o=.55) for x, yy, w, c in ((r.uniform(0, 380), y + 8 + (h * .7) * (i / n), r.uniform(14, 56), r.choice(('#FFD9C8', '#F7A9A8', '#7A2350'))) for i in range(n)))
CS = (('#FF8FA6', '#B8204F', '#FFD9DF'), ('#F2436F', '#8E0F3C', '#FFC2CC'), ('#FFB59A', '#C9405A', '#FFE6DA'))
def scene():
    a = Art(400, 820, 5); hz = 412
    a.add(rect(0, 0, 400, 430, a.lin(('#3E1240', 0), ('#7A1F55', .3), ('#C9456F', .62), ('#F29A92', .85), ('#FBC9A8', 1))), stars(a, 34, 400, 190, '#FFE3D0'))
    a.add(at(200, 312, glow(a, 120, '#FFE0C0', .8) + circ(0, 0, 40, a.rad('#FFF8EC', '#FFDDBE'))))
    a.add(''.join(path(f'M{x} {y}q{w*.3} -9 {w*.5} -3t{w*.5} 3q{-w*.5} 6 {-w} 0Z', '#FFB9A8', o=.5) for x, y, w in ((20, 262, 110), (270, 246, 120), (240, 342, 90), (52, 330, 84))))
    a.add(water(a, hz, 410), path(f'M0 {hz}V{hz-66}Q60 {hz-96} 130 {hz-72}T270 {hz-84}T400 {hz-60}V{hz}Z', '#A03A66', o=.75), bridge(a, 374, hz))
    a.add(rail(a, 488), lantern(a, 34, 500, 326), lantern(a, 366, 500, 326))
    for i, (x, y) in enumerate(((22, 552), (142, 556), (258, 554), (380, 560), (56, 686), (144, 690), (252, 692), (338, 684), (24, 724), (108, 736), (300, 738), (204, 716), (376, 640), (20, 640))): a.add(small(a, x, y, i))
    s = 47
    for i, (x, y) in enumerate(((84, 612), (200, 624), (316, 612))):
        a.add(g(f'lock l{i}', circ(x, y, 56, '#fff', fo=0), at(x, y, g('vshk', shackle(a, s)) + body(a, s, CS[i]) + g('vglow', glow(a, 62, '#FFE3B0', .85)) + hole(s) + at(0, -2, g('vkey', circ(0, 0, 58, '#fff', fo=0), at(0, 0, key(a), s=.86))) ) , g('vup', at(x, y - 40, heart(11, '#FFD9DF'))), tap=True))
    a.save(OUT + 'scene.svg')
def cover():
    a = Art(400, 480, 9); r = a.rng
    a.add(rect(0, 0, 400, 480, a.lin(('#5E1748', 0), ('#B8386A', .42), ('#F29A92', .8), ('#FBD3BC', 1))), stars(a, 20, 400, 110, '#FFE3D0'))
    a.add(at(322, 84, glow(a, 80, '#FFE0C0', .8) + circ(0, 0, 26, '#FFF3E4')))
    a.add(*(circ(r.uniform(0, 400), r.uniform(150, 290), r.uniform(9, 24), r.choice(('#FFD08A', '#FFB0A0', '#FFE9C8')), o=.3) for _ in range(26)))
    a.add(rail(a, 116, 400, 400)); 
    for i, (x, y) in enumerate(((40, 196), (92, 250), (356, 186), (320, 262), (30, 320), (374, 330), (70, 400), (336, 404), (140, 420), (262, 424))): a.add(at(x, y, small(a, 0, 0, i), s=1.35))
    a.add(at(156, 262, shackle(a, 70) + body(a, 70, CS[0]) + hole(70), r=-9), at(252, 280, shackle(a, 70) + body(a, 70, CS[1]) + hole(70), r=9))
    rb = a.lin('#FFF3EA', '#F7C6C0')   # one ribbon through both shackles
    a.add(path('M126 172Q196 206 282 188L284 200Q196 220 124 184Z', rb), path('M200 200Q160 166 150 190Q152 214 200 206Q246 222 252 196Q246 172 200 200Z', rb), path('M196 206Q186 250 168 282L186 276L194 290Q206 250 206 206Z', rb), path('M203 206Q212 246 236 268L238 252L254 250Q222 226 210 204Z', '#F2B4B4'), ell(201, 203, 9, 8, '#FFF8F2'))
    for x, y, s in ((66, 344, 27), (106, 372, 22), (344, 350, 25), (304, 380, 20)): a.add(at(x, y, leaf(s * 1.9, s * .5, '#5E7F5A', '#35543C'), r=-70 if x < 200 else 70), at(x, y, leaf(s * 1.8, s * .5, '#5E7F5A', '#35543C'), r=150 if x < 200 else 210), at(x, y, rose(a, s, ('#FFB5C0', '#E2476F', '#9E1F48'))))
    a.save(OUT + 'cover.svg')
scene(); cover()
a = Art(240, 40); a.add(line('M8 20H92M148 20H232', '#C2476E', 1.4), *(at(x, 20, line('M-3 -4V-8A3 3 0 0 1 3 -8V-4', '#8E3A5C', 1.8) + rect(-5.5, -4.5, 11, 10, '#D9809A', 2)) for x in (54, 186)), at(110, 22, line('M-6 -7V-13A6 6 0 0 1 6 -13V-7', '#8E3A5C', 2.6) + heart(14, '#B3174D'), r=-8), at(131, 22, line('M-6 -7V-13A6 6 0 0 1 6 -13V-7', '#8E3A5C', 2.6) + heart(14, '#E86A86'), r=8)); a.save(OUT + 'divider.svg')
