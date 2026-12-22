"""Jagran (jagran-001): one whole night. While the guest holds, the moon crosses the sky over the Trikuta hills, the akhand jyot
grows, and stars turn to dawn."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/jagran-001/assets/')
BR = ('#8A5A12', '#FBE08A', '#C98B22', '#7A4C0E')
def ridge(pts, y, c, H=400): return path(f'M-10 {y+H}L' + 'L'.join(f'{x} {q}' for x, q in pts) + f'L410 {y+H}Z', c, join='round')
def rough(a, pts, n, amp):                    # a mountain edge with small breaks
    r = a.rng; o = []
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        for i in range(n): t = i / n; o.append((round(x1 + (x2 - x1) * t + (r.uniform(-3, 3) if i else 0), 1), round(y1 + (y2 - y1) * t + (r.uniform(-amp, amp) if i else 0), 1)))
    return o + [pts[-1]]
def pine(a, h, c): return path(''.join(f'M0 {-h*(1-.2*i):.1f}L{h*(.1+.07*i):.1f} {-h*(.72-.2*i):.1f}H{-h*(.1+.07*i):.1f}Z' for i in range(4)) + f'M{-h*.03} 0V{-h*.14}H{h*.03}V0Z', c)
def harmonium(a, w=120):                      # hand-pumped harmonium, three-quarter front
    wd = a.lin('#B5652E', '#7A3A16', '#4A1F0A'); o = shadow(w * .56, 9, .5) + path(f'M{-w*.46} {-w*.42}L{-w*.38} {-w*.74}H{w*.38}L{w*.46} {-w*.42}Z', a.lin('#8A4A20', '#5A2A10')) + ''.join(line(f'M{-w*(.45-.013*i)} {-w*(.46+.05*i)}H{w*(.45-.013*i)}', '#2E1206' if i % 2 else '#C98B52', 2.2) for i in range(6))
    o += rect(-w * .5, -w * .42, w, w * .42, wd, 4) + rect(-w * .47, -w * .4, w * .94, w * .15, '#FFF8E8', 2) + ''.join(line(f'M{-w*.47+w*.94*i/16:.1f} {-w*.4}V{-w*.25}', '#8a7a68', .8) for i in range(1, 16)) + ''.join(rect(-w * .47 + w * .94 * i / 16 - 2, -w * .4, 4.2, w * .085, '#1D1210', 1) for i in range(1, 16) if i % 7 not in (3, 0))
    return o + rect(-w * .44, -w * .2, w * .88, w * .13, '#2E1206', 3) + ''.join(circ(-w * .36 + i * w * .12, -w * .135, w * .03, a.rad('#FFF1B0', '#A8701A', cx=.35, cy=.3)) for i in range(7)) + ''.join(rect(s * w * .46 - 3, -w * .42, 6, w * .42, a.lin(*BR, a=0)) for s in (-1, 1))
def manjira(a, r=15): return line(f'M{-r*1.1} {-r*.9}Q0 {-r*2.4} {r*1.2} {-r*.5}', '#E4305F', 2.4) + ''.join(at(x, y, ell(0, r * .22, r * 1.06, r * .5, '#1a0d08', o=.35) + ell(0, 0, r, r * .5, a.lin(*BR, a=0)) + ell(0, -r * .1, r * .42, r * .24, '#FFF1B0') + circ(0, -r * .18, r * .1, '#E4305F'), r=q) for x, y, q in ((-r * 1.1, 0, -8), (r * 1.2, r * .3, 10)))
def chimta(a, l=120):                         # long tongs with pairs of small cymbals
    m = a.lin('#E8ECF4', '#8790A6'); o = path(f'M0 0L{l} {-l*.09}V{-l*.05}L0 5Z', m) + path(f'M0 0L{l} {l*.12}V{l*.08}L0 -5Z', m) + circ(0, 0, l * .07, 'none', stroke='#B8C0D4', sw=3)
    return o + ''.join(at(x * l, y * l * x, ell(0, 0, 3, 7, a.lin(*BR, a=0)) + ell(4, 0, 2.4, 6, '#C98B22')) for x in (.36, .54, .72, .9) for y in (-.07, .1))
def dholak(a, w=110):                         # barrel drum with ropes and a ring at each pair
    o = shadow(w * .5, 8, .45) + path(f'M{-w*.46} {-w*.5}Q0 {-w*.72} {w*.46} {-w*.5}V{-w*.1}Q0 {w*.1} {-w*.46} {-w*.1}Z', a.lin('#E07A3A', '#A8431A', '#5E1E08')) + ''.join(line(f'M{-w*.44+w*.88*i/7:.1f} {-w*(.5+.09*(1-abs(i-3.5)/3.5)):.1f}L{-w*.44+w*.88*(i+.5)/7:.1f} {-w*(.1-.1*(1-abs(i-3)/3.5)):.1f}L{-w*.44+w*.88*(i+1)/7:.1f} {-w*(.5+.09*(1-abs(i-2.5)/3.5)):.1f}', '#FFE9C8', 1.6) for i in range(7))
    return o + ''.join(ell(s * w * .46, -w * .3, w * .1, w * .21, '#F8EBD3', stroke='#7A2E12', sw=3) for s in (-1, 1)) + ell(-w * .46, -w * .3, w * .045, w * .1, '#3b2a24')
def jyot(a, h=170):                           # the akhand jyot: a wide brass bowl on a stepped stand, tied with chunri and flowers
    m = a.lin(*BR, a=0); o = shadow(h * .46, 11, .5) + path(f'M{-h*.36} 0V{-h*.06}H{-h*.28}V{-h*.12}H{-h*.1}Q{-h*.05} {-h*.2} {-h*.07} {-h*.3}H{h*.07}Q{h*.05} {-h*.2} {h*.1} {-h*.12}H{h*.28}V{-h*.06}H{h*.36}V0Z', m) + line(f'M{-h*.36} {-h*.06}H{h*.36}M{-h*.28} {-h*.12}H{h*.28}', '#7A4C0E', 1.2, o=.6)
    o += path(f'M{-h*.44} {-h*.54}Q{-h*.36} {-h*.27} 0 {-h*.27}Q{h*.36} {-h*.27} {h*.44} {-h*.54}Z', m) + path(f'M{-h*.42} {-h*.47}Q0 {-h*.36} {h*.42} {-h*.47}L{h*.385} {-h*.4}Q0 {-h*.28} {-h*.385} {-h*.4}Z', '#C3143F') + line(f'M{-h*.42} {-h*.47}Q0 {-h*.36} {h*.42} {-h*.47}M{-h*.385} {-h*.4}Q0 {-h*.28} {h*.385} {-h*.4}', '#FFE08A', 2)
    return o + ell(0, -h * .54, h * .44, h * .075, '#5A3A0A') + ell(0, -h * .535, h * .385, h * .055, '#F4D37A') + ell(0, -h * .53, h * .2, h * .03, '#FFF3C4', o=.8)
def hills(a, y, dawn):                        # Trikuta, the hill with three peaks, and the lit path up to the Bhawan
    P = [(-10, y - 60), (50, y - 118), (80, y - 104), (106, y - 150), (136, y - 184), (162, y - 158), (182, y - 190), (204, y - 214), (228, y - 180), (246, y - 160), (274, y - 178), (300, y - 132), (324, y - 98), (352, y - 112), (410, y - 50)]
    far = ridge(rough(a, [(-10, y - 96), (60, y - 150), (120, y - 110), (190, y - 168), (300, y - 130), (350, y - 158), (410, y - 118)], 5, 5), y, '#6A4F92' if dawn else '#1C2460')
    pts = rough(a, P, 6, 4.4); f = a.lin('#5C3A7A', '#2E1E58') if dawn else a.lin('#151B50', '#0C1038'); o = far + ridge(pts, y, f)
    for px, py, w, h in ((204, y - 214, 34, 78), (136, y - 184, 26, 60), (274, y - 178, 26, 56), (50, y - 118, 20, 40)): o += path(f'M{px} {py}L{px+w} {py+h}L{px+w*.4} {py+h*.72}L{px+w*.2} {py+h*1.1}L{px-w*.1} {py+h*.5}Z', '#F0907A' if dawn else '#3A4796', o=.4)
    zig = [(56, y - 8), (150, y - 26), (92, y - 44), (186, y - 62), (134, y - 80), (212, y - 96), (172, y - 112), (222, y - 126)]
    lamp = a.sym(circ(0, 0, 4.6, a.rad(('#FFD27A', 0, .85), ('#FFD27A', 1, 0))) + circ(0, 0, 1.3, '#FFF3C4')); L = ''
    for (x1, y1), (x2, y2) in zip(zig, zig[1:]):
        for i in range(8): t = i / 8; L += at(x1 + (x2 - x1) * t, y1 + (y2 - y1) * t - 5 * math.sin(math.pi * t), lamp)
    b = at(228, y - 126, glow(a, 30, '#FFD27A', .8) + rect(-20, -13, 40, 13, '#FFF3E0') + rect(-14, -21, 28, 9, '#F6E2C4') + path('M-6 -21Q-7 -34 0 -38Q7 -34 6 -21Z', '#FFF8EA') + line('M0 -38V-46', '#E8B04A', 1.2) + path('M0 -46l9 2.6l-9 2.8Z', '#E4305F') + ''.join(rect(x, -9, 4, 9, '#F29A3A') for x in (-16, -9, -2, 5, 12)))
    return o + L + b
def stage(a, y, H):                           # white durrie and red carpet with a border, seen low
    return rect(0, y, 400, H - y, a.lin('#5A1240', '#2A0A2E')) + path(f'M34 {y+14}H366L430 {H}H-30Z', a.lin('#C3143F', '#6E0A34')) + path(f'M50 {y+22}H350L404 {H}H-4Z', 'none', stroke='#FFD98A', sw=2.6) + path(f'M58 {y+28}H342L392 {H}H8Z', 'none', stroke='#FFD98A', sw=1, dash='3 6')
def pandal(a, H):                             # the open tent we look out of: poles, swags, marigold
    c = a.lin('#F0355E', '#8E0A3C'); o = ''.join(path(f'M{x} 0H{x+100}Q{x+50} 72 {x} 0Z', c) + line(f'M{x} 0Q{x+50} 72 {x+100} 0', '#FFD98A', 4) + line(f'M{x+14} 0Q{x+50} 46 {x+86} 0', '#5A0620', 2, o=.4) for x in (0, 100, 200, 300))
    return o + ''.join(at(x, 4, string_of(a, 56 if x in (100, 300) else 34, 12, marigold(a, 6.4))) for x in (100, 200, 300))
def band(a, y):                               # what a jagran sits around: harmonium, dholak, chimta, manjira
    return at(78, y, harmonium(a, 112)) + at(326, y + 4, dholak(a, 100)) + at(286, y + 52, chimta(a, 84), r=-5) + at(98, y + 50, manjira(a, 14))
def scene(a, cover=False):
    H, y = (480, 330) if cover else (820, 584)
    dawn = a.lin(('#2C3A86', 0), ('#6A569E', .27), ('#D9738A', .56), ('#FFB870', .82), ('#FFE3A0', 1))
    if cover:
        a.add(rect(0, 0, 400, y + 2, dawn), at(100, y - 118, glow(a, 210, '#FFF0B8', .95) + circ(0, 0, 34, a.rad('#FFFBE6', '#FFD36A')) + ring(20, 46, path('M-1.6 0L0 -96L1.6 0Z', '#FFF3C4', o=.35))), *(path(f'M{x} {q}q{w*.2} -7 {w*.4} -3q{w*.2} -8 {w*.6} 3q-{w*.3} 5 -{w} 0Z', '#FFD9C0', o=.75) for x, q, w in ((210, 96, 150), (-10, 60, 130), (250, 150, 120))))
        a.add(line('M282 74q7 -7 11 0q4 -7 11 0M306 92q5 -5 8 0q3 -5 8 0M262 96q5 -5 8 0q3 -5 8 0', '#5C3A7A', 1.6), hills(a, y, True), rect(0, y - 40, 400, 44, a.lin(('#FFB8A0', 0, 0), ('#FFB8A0', 1, .5))))
        a.add(stage(a, y, H), band(a, y + 72), at(200, y + 104, jyot(a, 150) + at(0, -80, glow(a, 120, '#FFC24A', .8) + flame(98))), pandal(a, H), rect(0, H - 70, 400, 70, a.lin(('#141044', 0, 0), ('#141044', 1, 1))))
        return
    a.add(rect(0, 0, 400, y + 2, a.lin('#070A2C', '#121A5C', '#2A2E80')), g('dawn', rect(0, 0, 400, y + 2, dawn)), g('ssun', at(84, y - 70, glow(a, 190, '#FFF0B8', .95) + circ(0, 0, 32, a.rad('#FFFBE6', '#FFD36A')))), g('rays', at(84, y - 140, ring(18, 42, path('M-1.8 0L0 -150L1.8 0Z', '#FFF3C4', o=.4)))))
    a.add(g('tara', stars(a, 90, 400, 470, cls='st1'), *(at(x, q, path('M0 -7L1.3 -1.3L7 0L1.3 1.3L0 7L-1.3 1.3L-7 0L-1.3 -1.3Z', '#FFF8E0')) for x, q in ((70, 250), (322, 214), (268, 330), (40, 390), (180, 236), (356, 372)))))
    moon = glow(a, 110, '#CFD8FF', .55) + circ(0, 0, 27, a.rad('#FFFFFF', '#E3E4F4', '#BFC4E4', cx=.4, cy=.38, r=.7)) + ''.join(circ(mx, my, r, '#AEB4D8', o=.45) for mx, my, r in ((-8, -7, 5.4), (6, 4, 7), (-5, 12, 3.6), (12, -10, 3.4), (-15, 5, 2.8)))
    a.add(g('moon', at(200, 252, moon), svg_origin=True))
    a.rng.seed(7); a.add(g('hnight', hills(a, y, False))); a.rng.seed(7); a.add(g('hday', hills(a, y, True)))
    r = a.rng; a.add(*(at(x, y + 6, pine(a, r.uniform(26, 54), '#0A0C30')) for x in [i * 15 + r.uniform(-4, 4) for i in range(28)] if not 128 < x < 272))
    a.add(g('haze', rect(0, y - 60, 400, 70, a.lin(('#FFB8A0', 0, 0), ('#FFB8A0', 1, .55)))))
    a.add(stage(a, y, H), g('pool', at(200, 690, f'<g transform="scale(1 .36)">{glow(a, 230, "#FFB24A", .75)}</g>')), band(a, y + 74))
    a.add(g('nightfall', rect(0, y, 400, H - y, '#0A0828', o=.4)))
    a.add(at(200, 702, jyot(a, 150) + g('jg', at(0, -80, glow(a, 150, '#FFC24A', .85))) + g('jot', at(0, -80, flame(92)))))
    for x, q, s in ((36, 742, .9), (364, 746, .9)): a.add(at(x, q, diya(a, 34 * s), sx=1 if x < 200 else -1))
    a.add(garland(a, 146, 706, 254, 706, 8, 14, lambda i: marigold(a, 5.4)), pandal(a, H))
for n, c in (('scene', False), ('cover', True)): a = Art(400, 480 if c else 820); scene(a, c); a.save(OUT + n + '.svg')
a = Art(240, 40)                              # the night in small: moon, stars, jyot, sunrise
a.add(line('M10 30Q120 -14 230 30', '#8E95D8', 1.4, dash='.1 5'), at(24, 24, circ(0, 0, 7, '#E3E4F4') + circ(-2, -2, 1.6, '#AEB4D8')), *(at(x, q, path('M0 -4L.8 -.8L4 0L.8 .8L0 4L-.8 .8L-4 0L-.8 -.8Z', '#FFF3C4')) for x, q in ((66, 12), (94, 20), (148, 20), (176, 12))), at(120, 36, path('M-13 -9Q0 7 13 -9Z', '#E8B04A') + at(0, -8, flame(22))), at(216, 24, circ(0, 0, 6, '#FFC24A') + ring(10, 8.6, rect(-.7, -3.6, 1.4, 3.6, '#FFC24A', 1)))); a.save(OUT + 'divider.svg')
