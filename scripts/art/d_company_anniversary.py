"""Company anniversary (company-anniversary-001): pull a woven timeline past five milestones; with each one a tree slice grows a ring."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/company-anniversary-001/assets/')
F, FD, BR, BL, LINEN = '#1F4D3A', '#0F2C21', '#A8692B', '#E0A560', '#F1EBDD'
def wob(r, k=1): return 'M' + 'L'.join('%.1f %.1f' % pt(r * (1 + k * (.016 * math.sin(3 * t + .6) + .011 * math.sin(5 * t + 2) + .008 * math.sin(11 * t))), math.degrees(t)) for t in (i * math.tau / 72 for i in range(72))) + 'Z'
RAD = (30, 58, 88, 118, 148)
def ringdisc(a, k, s=1):   # the slice as it was at milestone k: only its newest wood shows once the next disc lies behind it
    r, r0 = RAD[k] * s, (RAD[k - 1] * s if k else 0); f = a.rad(('#F3D3A0', 0), ('#E2B377', .55), ('#C88F50', 1)); o = path(wob(r), f) + path(wob(r), 'none', stroke='#5A3516', sw=5 * s) + path(wob(r), 'none', stroke=BL, sw=1.6 * s)
    q = r0 + 6 * s
    while q < r - 4 * s: o += path(wob(q), 'none', stroke='#9A6430', sw=(.8 + .6 * ((q * 7) % 3 > 1.6)) * s, o=.55); q += 5.4 * s
    return o
def slice_(a, s=1, wrap=True): return ''.join(g(f'grow r{k}', ringdisc(a, k, s)) if wrap else ringdisc(a, k, s) for k in range(4, -1, -1)) + circ(0, 0, 3.4 * s, '#7A4716') + line(f'M0 0L{17*s} {-9*s}M0 0L{-13*s} {12*s}', '#7A4716', 1.1 * s, o=.7)
def pin(a, r=5): return circ(1, 2, r, '#2A1708', o=.35) + circ(0, 0, r, a.rad('#FFE3B4', '#C07C32', '#7A4716', cx=.35, cy=.3, r=.8))
PINS = ((0, -62), (1, -20), (2, 32), (3, 118), (4, 205))
def pins(a, s=1): return ''.join(at(*pt(RAD[k] * s, d), pin(a, 5.2 * s)) for k, d in PINS)
def wreath(a, r, span, l, seed=4):   # young leaves along the bark, from the foot up both sides
    o = ''; R_ = random.Random(seed)
    for sgn in (-1, 1):
        for i in range(span): d = 90 + sgn * (6 + i * 9.5); k = 1 - i / span * .45; o += at(*pt(r, d), leaf(l * k, l * .27 * k, *(('#7FB08A', '#3F7A55') if i % 2 else ('#4F8F68', '#1F5A3E'))), r=d + 90 + sgn * (52 if i % 2 else -28))
    return o
def trunk(x, w, h0, h1, c, hi): return path(f'M{x-w/2} {h1}Q{x-w*.36} {(h0+h1)/2} {x-w*.4} {h0}H{x+w*.4}Q{x+w*.36} {(h0+h1)/2} {x+w/2} {h1}Z', c) + line(f'M{x-w*.36} {h0}Q{x-w*.32} {(h0+h1)/2} {x-w*.44} {h1}', hi, 1.4, o=.5)
def forest(a, w, h, seed=3):
    r = random.Random(seed); a.add(rect(0, 0, w, h, a.lin('#0C241B', '#1C4636', '#2A5B45', '#123327')))
    for n, c, hi, ww in ((9, '#1B4333', '#2D6049', 16), (6, '#14362A', '#2A5743', 28)): a.add(*(trunk((i + .5) * w / n + r.uniform(-14, 14), ww * r.uniform(.7, 1.2), -5, h, c, hi) for i in range(n)))
# ── milestones, each about 110 wide, standing on (0,0), printed in two inks ──
def windows(x, y, n, m, w, h, gx, gy, c): return ''.join(rect(x + i * gx, y + j * gy, w, h, c) for i in range(n) for j in range(m))
def shed(): return rect(-36, -36, 72, 36, F) + path('M-44 -34L0 -62L44 -34Z', BR) + rect(-9, -26, 18, 26, FD) + rect(-29, -27, 13, 11, BL) + rect(16, -27, 13, 11, BL) + line('M52 0V-20M52 -20q-9 -2 -9 -11M52 -14q8 -2 9 -10', F, 2)
def van(): return rect(-46, -46, 60, 38, F, 3) + path('M16 -36H32L46 -20V-8H16Z', BR) + path('M22 -31H30L39 -20H22Z', LINEN) + rect(-46, -12, 92, 6, FD) + ''.join(circ(x, -6, 9, FD) + circ(x, -6, 4, BL) for x in (-28, 28)) + line('M-62 -30H-52M-66 -20H-52', BR, 2) + rect(-38, -37, 20, 15, BL) + line('M-28 -37V-22M-38 -30H-18', F, 1.2)
def gear(r, n, c, h): return ring(n, r * .94, rect(-r * .15, -r * .24, r * .3, r * .32, c, 1)) + circ(0, 0, r, c) + circ(0, 0, r * .62, LINEN) + circ(0, 0, r * .46, h)
def gears(): return at(-16, -32, gear(24, 12, F, BL)) + at(23, -21, gear(16, 9, BR, F)) + rect(-48, -4, 96, 4, FD)
def factory(): return path('M-52 0V-34L-30 -48V-34L-8 -48V-34L14 -48V0Z', F) + rect(14, -28, 40, 28, BR) + rect(26, -70, 9, 44, FD) + rect(40, -60, 9, 34, FD) + windows(-45, -26, 4, 1, 9, 9, 14, 0, BL) + windows(21, -20, 3, 1, 7, 7, 10, 0, LINEN) + rect(-20, -12, 14, 12, FD)
def campus(): return rect(-22, -72, 34, 72, F) + rect(12, -48, 40, 48, BR) + rect(-52, -38, 30, 38, FD) + windows(-17, -65, 3, 6, 6, 6, 9, 11, BL) + windows(18, -41, 4, 3, 5, 6, 8.4, 12, LINEN) + windows(-47, -31, 2, 2, 8, 6, 12, 12, BL) + ''.join(line(f'M{x} 0V-12', FD, 2) + ell(x, -18, 7, 10, '#4F8F68') for x in (-62, 62))
def ribbon(a):
    n = 5; gap = 190; x0 = 200; W = x0 + gap * (n - 1) + 220
    o = rect(-20, 556, W + 20, 132, a.lin('#FBF7EC', LINEN, '#DDD2B8')) + rect(-20, 556, W + 20, 132, a.tile(4, 4, line('M0 0H4M0 0V4', '#8A7A56', .4, o=.35))) + ''.join(rect(-20, y, W + 20, 5, BR) + line(f'M-20 {y+2.5}H{W}', BL, .9, dash='6 4') for y in (561, 678))
    o += line(f'M0 652H{W}', F, 2) + line(''.join(f'M{x} 652v{9 if i%5==0 else 5}' for i, x in enumerate(range(x0 - 190, W, 38))), F, 1.3)
    return g('ribbon', o, *(at(x0 + i * gap, 652, m) + at(x0 + i * gap, 652, circ(0, 0, 6.5, LINEN, stroke=F, sw=2) + circ(0, 0, 3, BR)) for i, m in enumerate((shed(), van(), gears(), factory(), campus()))))
def roller(a, x): w = a.lin('#4A2C12', '#C98C4A', '#8A5424', '#3A210C', a=0); return rect(x - 13, 546, 26, 152, w, 3) + rect(x - 17, 538, 34, 13, w, 3) + rect(x - 17, 693, 34, 13, w, 3) + rect(x - 6, 526, 12, 13, w, 3)
def fern(l, c): return line(f'M0 0Q{l*.1} {-l*.6} {l*.45} {-l}', c, 1.8) + ''.join(at(l * .45 * (i / 9) ** 2 + l * .03, -l * i / 9, leaf(l * .3 * (1 - i / 11), l * .055, c, c), r=s * 62 + 14) for i in range(1, 9) for s in (-1, 1))
def scene():
    a = Art(400, 820); forest(a, 400, 820)
    a.add(g('sunray', *(path(f'M{x} 0L{x-150} 600H{x-90}L{x+34} 0Z', a.lin(('#F6E3A8', 0, .3), ('#F6E3A8', 1, 0))) for x in (190, 290, 400))))
    a.add(at(200, 376, g('aura', glow(a, 214, '#F2C77E', .6)) + g('sprout', wreath(a, 146, 13, 34)) + ell(5, 8, 150, 150, '#06160F', o=0) + slice_(a) + ''.join(g(f'pin n{k}', at(*pt(RAD[k], d), pin(a, 6))) for k, d in PINS)))
    a.add(rect(0, 690, 400, 130, a.lin('#12331F', '#081A12')), rect(0, 682, 400, 14, '#06160F', o=.45)); a.add(ribbon(a), roller(a, 26), roller(a, 374))
    a.add(*(at(x, 826, fern(l, c), sx=s) for x, l, c, s in ((24, 96, '#2F6B4C', 1), (64, 74, '#1F5A3E', -1), (112, 60, '#2F6B4C', 1), (300, 64, '#1F5A3E', -1), (346, 84, '#2F6B4C', 1), (388, 100, '#1F5A3E', -1))))
    a.save(OUT + 'scene.svg')
def cover():
    a = Art(400, 480); forest(a, 400, 480, 8); a.add(*(path(f'M{x} 0L{x-170} 480H{x-90}L{x+40} 0Z', a.lin(('#F6E3A8', 0, .28), ('#F6E3A8', 1, 0))) for x in (230, 380)))
    a.add(at(200, 262, glow(a, 270, '#F2C77E', .55) + wreath(a, 176, 16, 46) + slice_(a, 1.22, False) + pins(a, 1.22)))
    a.add(*(at(x, 486, fern(l, c), sx=s) for x, l, c, s in ((6, 150, '#2F6B4C', 1), (50, 100, '#3F7A55', 1), (394, 150, '#2F6B4C', -1), (350, 100, '#3F7A55', -1)))); a.save(OUT + 'cover.svg')
scene(); cover()
a = Art(190, 34); a.add(line('M4 17H72M118 17H186', F, 1.6), *(circ(x, 17, 3.4, BR) for x in (20, 46, 144, 170)), at(95, 17, path(wob(15), '#E2B377', stroke='#5A3516', sw=2) + ''.join(path(wob(r), 'none', stroke='#8A5424', sw=1) for r in (4, 7.5, 11)))); a.save(OUT + 'divider.svg')
