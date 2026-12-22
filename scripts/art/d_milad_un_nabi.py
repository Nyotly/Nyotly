"""Milad-un-Nabi (milad-un-nabi-001): a mohalla lane dressed in green and white lights; at its end, the Green Dome and a white minaret of Madinah."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/milad-un-nabi-001/assets/')
VX, VY, LW = 200, 560, 290
def P(s, z, h): return VX + s * LW / z, VY - h / z          # a point on the left (s=-1) or right (s=1) side of the lane, z deep, h high
def poly(pts, f, **k): return path('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + 'Z', f, **k)
ARCH = [(0, 0), (0, .6), (.06, .74), (.2, .87), (.36, .94), (.5, 1), (.64, .94), (.8, .87), (.94, .74), (1, .6), (1, 0)]
def parch(s, z0, z1, h0, h1, f, **k): return poly([P(s, z0 + (z1 - z0) * u, h0 + (h1 - h0) * v) for u, v in ARCH], f, **k)
def pt_on(p, q, t, sag=0): return p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t + sag * 4 * t * (1 - t)
class Lights:
    def __init__(s, a): s.a, s.wire, s.on = a, '', {}; s.B = [a.sym(circ(0, 0, 9, a.rad((c, 0, .75), (c, .4, .25), (c, 1, 0))) + circ(0, 0, 2.5, w)) for c, w in (('#FFF6D6', '#FFFFFF'), ('#4BE08A', '#C9FFDD'), ('#FF8FAE', '#FFE3EA'))]
    def run(s, seg, pts, k=1, cs=(0, 1), dot=True):
        for i, (x, y) in enumerate(pts): s.wire += circ(x, y, 1.5 * k, '#6E9C82') if dot else ''; s.on.setdefault(seg, []).append(at(x, y, s.B[cs[i % len(cs)]], s=k))
    def rope(s, seg, p, q, n, sag=0, k=1, cs=(0, 1)): s.wire += line(f'M{p[0]:.1f} {p[1]:.1f}Q{(p[0]+q[0])/2:.1f} {(p[1]+q[1])/2+2*sag:.1f} {q[0]:.1f} {q[1]:.1f}', '#3B6B51', .9); s.run(seg, [pt_on(p, q, (i + .5) / n, sag) for i in range(n)], k, cs)
    def layers(s): return s.wire + ''.join(g(f'lt l{k}', *v) for k, v in sorted(s.on.items()))
def dome(a, r=58, base=60):   # the Green Dome on its drum, springing line at (0,0)
    G = a.lin('#0B5632', '#2FA063', '#7FD8A0', '#1F8350', '#0A4A2B', a=0); W = a.lin('#8FA79B', '#F7FBF7', '#C9D8CF', '#7E988B', a=0)
    d = f'M{-r} 0C{-r*1.06} {-r*.52} {-r*.72} {-r*1.02} {-r*.12} {-r*1.3}Q0 {-r*1.36} {r*.12} {-r*1.3}C{r*.72} {-r*1.02} {r*1.06} {-r*.52} {r} 0Z'
    o = rect(-r * 1.06, 0, r * 2.12, r * .4, W) + ''.join(at(x * r, r * .36, path(pointed(r * .13, r * .26), '#3E6B55')) for x in (-.88, -.63, -.38, -.13, .13, .38, .63, .88)) + rect(-r * 1.12, -r * .03, r * 2.24, r * .08, '#EDF5EF', 2) + path(d, G)
    o += ''.join(path(f'M{x*r} 0C{x*r*1.06} {-r*.52} {x*r*.72} {-r*1.02} {x*r*.12} {-r*1.3}', 'none', stroke='#063D22', sw=.8, so=.45) for x in (-.8, -.55, -.28, 0, .28, .55, .8))
    return o + at(0, -r * 1.31, rect(-1.4, -r * .42, 2.8, r * .42, '#E9C869') + circ(0, -r * .08, r * .06, '#E9C869') + circ(0, -r * .2, r * .042, '#E9C869') + at(0, -r * .47, path(f'M{-r*.07} {-r*.05}A{r*.08} {r*.08} 0 1 0 {r*.07} {-r*.05}A{r*.075} {r*.075} 0 0 1 {-r*.07} {-r*.05}Z', '#E9C869')))
def minaret(a, h=330):   # stands on (0,0): square foot, two balconies, slender top
    W = a.lin('#8FA79B', '#FFFFFF', '#D5E2DA', '#7E988B', a=0); w = h * .085
    def balc(y, r): return path(f'M{-w*r*.6} {y+h*.03}L{-w*r} {y}H{w*r}L{w*r*.6} {y+h*.03}Z', W) + rect(-w * r, y - h * .022, 2 * w * r, h * .022, '#EDF5EF') + ''.join(line(f'M{-w*r+2*w*r*i/7:.1f} {y-h*.02}v{h*.018}', '#6F9280', .8) for i in range(1, 7))
    o = rect(-w * .78, -h * .42, w * 1.56, h * .42, W) + rect(-w * .6, -h * .66, w * 1.2, h * .24, W) + rect(-w * .4, -h * .84, w * .8, h * .18, W) + balc(-h * .42, 1.12) + balc(-h * .66, .92) + path(f'M{-w*.44} {-h*.84}C{-w*.62} {-h*.88} {-w*.2} {-h*.91} 0 {-h*.96}C{w*.2} {-h*.91} {w*.62} {-h*.88} {w*.44} {-h*.84}Z', '#2FA063') + line(f'M0 {-h*.955}V{-h}', '#E9C869', 1.8)
    return o + ''.join(at(0, -h * y, path(pointed(w * .34, h * .055), '#3E6B55')) for y in (.5, .3, .72))
def madinah(a, y, s=1): # dome, minaret and the white wall in front, ground at (200,y)
    W = a.lin('#EAF3EC', '#A9C2B3'); o = at(200 + 74 * s, y, minaret(a, 300 * s)) + at(200 - 6 * s, y - 176 * s, dome(a, 60 * s)) + rect(200 - 88 * s, y - 153 * s, 196 * s, 153 * s, W) + rect(200 - 92 * s, y - 157 * s, 204 * s, 7 * s, '#F7FBF7')
    return o + ''.join(at(200 + x * s, y - 156 * s, path(f'M{-11*s} 0C{-12*s} {-12*s} {-3*s} {-15*s} 0 {-20*s}C{3*s} {-15*s} {12*s} {-12*s} {11*s} 0Z', '#DDE9E1')) for x in (-72, -46, -20, 6, 32, 88)) + ''.join(at(200 + x * s, y, path(pointed(30 * s, 104 * s), '#5E8F76') + path(pointed(22 * s, 94 * s), '#FFE9B0')) for x in (-66, -28, 10, 48, 86))
def facade(a, s, z0, z1, H, wall, trim, L, seg, n):
    o = poly([P(s, z0, -230), P(s, z0, H), P(s, z1, H), P(s, z1, -230)], wall) + poly([P(s, z0, H + 16), P(s, z0, H - 6), P(s, z1, H - 6), P(s, z1, H + 16)], trim)
    d = z1 - z0; zz = lambda u: z0 + d * u
    for u in (.12, .56):
        o += parch(s, zz(u - .03), zz(u + .35), 150, 336, trim) + parch(s, zz(u + .02), zz(u + .3), 158, 316, '#F6D98E', o=.85) + poly([P(s, zz(u - .05), 156), P(s, zz(u - .05), 136), P(s, zz(u + .37), 136), P(s, zz(u + .37), 156)], trim)
        o += parch(s, zz(u - .02), zz(u + .34), -230, 84, '#06291A') + parch(s, zz(u + .02), zz(u + .3), -230, 60, '#C98B3C', o=.55)
        L.run(seg, [P(s, zz(u - .03 + .38 * q), 150 + 196 * v) for q, v in ((0, .1), (0, .4), (.04, .7), (.24, .9), (.5, 1), (.76, .9), (.96, .7), (1, .4), (1, .1))], 1.5 / z0, (1,))
    o += poly([P(s, z0, 118), P(s, z0, 100), P(s, z1, 100), P(s, z1, 118)], trim)
    L.rope(seg, P(s, z0, H - 12), P(s, z1, H - 12), n, 3, 1.7 / z0); L.rope(seg, P(s, z0, 104), P(s, z1, 104), n, 2, 1.5 / z0, (0, 2))
    for u in (.5,):
        p, q = P(s, zz(u), H - 14), P(s, zz(u), 130); L.run(seg, [pt_on(p, q, i / 7) for i in range(1, 7)], 1.3 / z0, (0,))
    return o
def rosebush(a, n=15, w=70, seed=1):   # roses and leaves in a low heap, standing on (0,0)
    r = random.Random(seed); R = [a.sym(rose(a, 10, c)) for c in (('#F7A3B8', '#DB4F78', '#97264B'), ('#FFFFFF', '#F6E3E4', '#D9A9B2'), ('#F58CA6', '#C9365F', '#7F1C3C'))]; o = ''.join(at(r.uniform(-w / 2, w / 2), r.uniform(-20, 0), a.sym(leaf(17, 6, '#3E9A5E', '#17603A')), r=r.uniform(-100, 100)) for _ in range(n + 8))
    return o + ''.join(at(-w / 2 + w * (i + .5) / n, -9 + (i % 3 - 1) * 8, R[i % 3], s=r.uniform(.8, 1.1)) for i in range(n))
def sherbet(a, h=44):   # a glass of rose sherbet, stands on (0,0)
    w = h * .3; return shadow(w * 1.3, 3, .3, '#04180f') + path(f'M{-w} {-h*.82}L{-w*.74} {-h*.04}Q0 {h*.03} {w*.74} {-h*.04}L{w} {-h*.82}Z', a.lin('#FFB3C4', '#E2486F', '#B82A52')) + ell(0, -h * .82, w, h * .05, '#FFC9D6') + path(f'M{-w*1.05} {-h}L{-w*.76} 0Q0 {h*.06} {w*.76} 0L{w*1.05} {-h}Z', '#fff', o=.16, stroke='#fff', sw=1) + line(f'M{-w*.72} {-h*.9}L{-w*.52} {-h*.14}', '#fff', 2, o=.6) + ''.join(ell(x, -h * .82, 2.8, 1.3, '#2F8F55') for x in (-4, 3))
def tray(a):
    m = a.lin('#8A5A12', '#F6D36B', '#B8791F', '#8A5A12', a=0); o = shadow(98, 13, .35, '#04180f') + ell(0, -5, 94, 15, m) + ell(0, -8, 86, 12, '#C99431')
    return o + at(0, -9, s=.86, art=path('M-27 -16C-24 0 24 0 27 -16Z', a.lin('#EAF3EC', '#9DB8A8')) + ''.join(at(x, y, ell(0, 0, 7.4, 4.2, a.rad('#A8542A', '#4A1A0C', cx=.35, cy=.25, r=.9)), r=q) for x, y, q in ((-16, -18, -14), (0, -17, 6), (15, -18, 18), (-8, -23, 10), (8, -24, -12), (0, -29, 4)))) + ''.join(at(x, -8, sherbet(a, 40)) for x in (-65, -37, 37, 65))
def sky(a, h): return rect(0, 0, 400, h, a.lin(('#04170F', 0), ('#07301F', .3), ('#0F5638', .55), ('#3F9068', .8))) + stars(a, 46, h=h * .42, c='#EAFBF0')
def scene():
    a = Art(400, 820); L = Lights(a)
    a.add(sky(a, 660), g('noor', at(196, 440, glow(a, 230, '#D9FFE4', .75))), g('mad', madinah(a, 622)), g('madlit', at(194, 420, glow(a, 110, '#EFFFF3', .5))))
    a.add(poly([P(-1, 1, -230), P(-1, 3.6, -230), P(1, 3.6, -230), P(1, 1, -230)], a.lin('#4E8468', '#1E4C36', '#0E3222')), rect(0, 788, 400, 40, '#0E3222'))
    for z in (3.2, 2.8, 2.45, 2.15, 1.9, 1.7, 1.5, 1.35, 1.2): (x0, y0), (x1, y1) = P(-1, z, -230), P(1, z, -230); a.add(line(f'M{x0:.0f} {y0:.1f}H{x1:.0f}', '#0C2E1F', 2.4 / z, o=.5))
    a.add(''.join(line(f'M{VX+q*LW/3.6:.0f} {VY+230/3.6:.0f}L{VX+q*LW:.0f} {VY+230}', '#0C2E1F', 1, o=.4) for q in (-.75, -.5, -.25, 0, .25, .5, .75)))
    a.add(g('road', at(200, 700, f'<g transform="scale(1 .3)">{circ(0, 0, 190, a.rad(("#CFFFDD", 0, .4), ("#CFFFDD", 1, 0)))}</g>')))
    for i, (z0, z1, hl, hr) in enumerate(((2.8, 3.6, 470, 400), (2.2, 2.8, 392, 474), (1.68, 2.2, 474, 410), (1.2, 1.68, 420, 470))):
        for s, H in ((-1, hl), (1, hr)): k = (i + (s > 0)) % 2; a.add(facade(a, s, z0, z1, H, ('#1D5A40', '#17493A')[k] if i < 2 else ('#12432F', '#0F3A2C')[k], ('#0C3324', '#0A2B21')[k], L, 3 - i + 2, 8))
    p0, q0 = P(-1, 3.6, -230), P(1, 3.6, -230); w = q0[0] - p0[0]   # the gate of lights at the end of the lane
    L.run(6, [(200 - w / 2, 624 - i * 11) for i in range(12)] + [(200 + w / 2, 624 - i * 11) for i in range(12)], .72, (0, 1), False)
    a.add(''.join(rect(200 + s * w / 2 - 4, 494, 8, 132, '#DCEBE1') + circ(200 + s * w / 2, 490, 6, '#E9C869') for s in (-1, 1)))
    for k, (y0, x, sg) in enumerate(((222, 4, 26), (262, 22, 30), (300, 42, 26))): L.rope(1 + (k > 0), (x, y0), (400 - x, y0 + (8, -6, 4)[k]), (17, 15, 13)[k], sg, (1.15, 1, .85)[k])
    a.add(''.join(at(*pt_on((22, 262), (378, 256), (i + .5) / 16, 30), path('M-8 2H8L0 19Z', '#1F8350' if i % 2 else '#F2F8F3')) for i in range(16)), L.layers())
    a.add(path('M34 690H366L404 724H-4Z', a.lin('#23784F', '#2F9463')), rect(-6, 722, 412, 100, a.lin('#1B6A44', '#0C3F28')), path('M-6 722H406V730' + ''.join(f'q-12.9 14 -25.75 0' for _ in range(16)) + 'Z', '#F4FAF5'), line('M36 693H364L396 720', '#F4FAF5', 1.2, o=.7), line('M36 693L4 720', '#F4FAF5', 1.2, o=.7))
    a.add(''.join(at(12.9 + i * 25.75, 730, circ(0, 0, 2, '#1B6A44')) for i in range(-1, 16)))
    a.add(at(52, 716, rosebush(a, 11, 84, 2)), at(348, 716, rosebush(a, 11, 84, 6)), at(200, 714, tray(a))); a.save(OUT + 'scene.svg')
def cover():
    a = Art(400, 480, 5); L = Lights(a)
    a.add(sky(a, 480), at(196, 250, glow(a, 230, '#D9FFE4', .6)), madinah(a, 480, 1.22))
    for y0, x, sg, n in ((20, -6, 26, 19), (52, -6, 34, 19)): L.rope(1, (x, y0), (400 - x, y0 + 8), n, sg, 1.15)
    for s in (0, 1): L.run(2, [((18 + k * 17) if not s else 400 - 18 - k * 17, 60 + k * 9 + i * 15) for k in range(4) for i in range(21 - k * 5)], .9, (0, 1), False)
    a.add(L.layers(), at(44, 452, rosebush(a, 14, 130, 3), s=1.2), at(356, 452, rosebush(a, 14, 130, 8), s=1.2), at(200, 470, rosebush(a, 16, 210, 5), s=1.1), rect(0, 460, 400, 20, '#0C3F28')); a.save(OUT + 'cover.svg')
def divider():
    a = Art(240, 40); R = rose(a, 11, ('#F7A3B8', '#DB4F78', '#97264B')); a.add(line('M6 14Q60 34 108 20M132 20Q180 34 234 14', '#14593A', 1.3), *(circ(x, y, 3, c) for x, y, c in ((20, 19, '#2F9463'), (40, 23, '#fff'), (60, 25.5, '#2F9463'), (80, 25, '#fff'), (160, 25, '#fff'), (180, 25.5, '#2F9463'), (200, 23, '#fff'), (220, 19, '#2F9463'))), *(circ(x, y, 3, 'none', stroke='#14593A', sw=1) for x, y in ((40, 23), (80, 25), (160, 25), (200, 23))), at(110, 22, leaf(18, 6), r=-70), at(130, 22, leaf(18, 6), r=70), at(120, 20, R)); a.save(OUT + 'divider.svg')
scene(); cover(); divider()
