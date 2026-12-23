"""Baptism (baptism-001), Roman Catholic, Goa: a silver shell rests on a stone font; at a touch it lifts, tips and pours, the water rings
out, the baptismal candle is lit. Cover: the white garment, the candle and lilies."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/baptism-001/assets/')
SV = ('#FFFFFF', '#DDE7EC', '#9FB3BF', '#6B838F')
def shell(a, r=70):   # scallop: hinge at (0,0), fan opening upward
    n = 11; out = ''; P0 = []
    for i in range(n + 1): P0.append(pt(r, -90 - 74 + 148 * i / n))
    d = f'M-9 4L{P0[0][0]:.1f} {P0[0][1]:.1f}' + ''.join(f'A{r*.125:.1f} {r*.125:.1f} 0 0 1 {x:.1f} {y:.1f}' for x, y in P0[1:]) + 'L9 4Z'
    out += path(f'M-24 4Q-26 -10 -14 -12L0 -4L14 -12Q26 -10 24 4Q0 12 -24 4Z', a.lin(SV[0], SV[2]), stroke=SV[3], sw=.8) + path(d, a.rad((SV[2], .0), (SV[1], .5), (SV[0], .85), (SV[2], 1), cx=.5, cy=1, r=1.05), stroke=SV[3], sw=1)
    for i in range(n):
        m = -90 - 74 + 148 * (i + .5) / n; x, y = pt(r * 1.03, m); x1, y1 = P0[i]; out += line(f'M0 0Q{x*.5+ (2 if x>0 else -2):.1f} {y*.52:.1f} {x:.1f} {y:.1f}', '#FFFFFF', 2.4, o=.85) + (line(f'M0 0L{x1*.98:.1f} {y1*.98:.1f}', SV[3], .9, o=.7) if i else '')
    for q in (.5, .74): out += line('M' + ' '.join(f'{"L" if i else ""}{pt(r*q, -90-70+140*i/20)[0]:.1f} {pt(r*q, -90-70+140*i/20)[1]:.1f}' for i in range(21)), SV[3], .7, o=.35)
    return out + ell(0, 2, 7, 4, SV[0], stroke=SV[3], sw=.7)
def dove(s=1, c='#FFFFFF', e='#A9C6D3'):   # descending dove, wings spread, seen from the front, tail up
    w = 'M0 -6C-14 -26 -44 -34 -74 -26C-66 -22 -64 -19 -62 -15C-56 -15 -54 -12 -52 -8C-46 -8 -43 -5 -41 -1C-34 -1 -30 3 -27 7C-18 9 -8 9 0 6Z'
    f = 'M-8 -12L-17 -44Q-9 -48 -6 -42Q0 -50 6 -42Q9 -48 17 -44L8 -12Z'
    b = path(f, c, stroke=e, sw=.8) + line('M-6 -42L-3 -16M6 -42L3 -16', e, .8) + path(w, c, stroke=e, sw=.8) + at(0, 0, path(w, c, stroke=e, sw=.8), sx=-1) + ''.join(line(f'M{x*52} -8Q{x*36} -18 {x*16} -10M{x*41} -1Q{x*28} -10 {x*12} -3M{x*62} -15Q{x*44} -26 {x*20} -16', e, .8) for x in (-1, 1))
    return at(0, 0, b + path('M-11 -8C-13 8 -9 18 -6 24Q0 34 6 24C9 18 13 8 11 -8Q0 -16 -11 -8Z', c, stroke=e, sw=.6) + path('M-2.500 28L0 36L2.500 28Z', '#E2A33C') + circ(-3, 23, .9, '#4A6472') + circ(3, 23, .9, '#4A6472'), s=s)
def lily(a, r=26):
    f = a.lin('#FFFFFF', '#E4F0EC', a=270); return a.sym(ring(3, 0, petal(r, r * .4, f, stroke='#B9D0CB', sw=.6), 30) + ring(3, 0, petal(r * 1.05, r * .46, f, stroke='#B9D0CB', sw=.6), 90) + ''.join(at(0, 0, line(f'M0 0V{-r*.75}', '#D6E3C9', .6), r=k * 60) for k in range(6)) + ring(6, r * .52, ell(0, 0, 1.4, 2.6, '#E2A33C')) + circ(0, 0, r * .1, '#C9DDA8'))
def breath(a, h=60): r = a.rng; return ''.join(line(f'M0 0Q{x*.3} {-h*.5} {x} {-y}', '#9DB9A0', .8) + circ(x, -y, 2.6, '#FFFFFF', stroke='#CFE0E4', sw=.5) for x, y in ((r.uniform(-h * .5, h * .5), r.uniform(h * .5, h)) for _ in range(16)))
def lilies(a, s=1): return at(0, 0, ''.join(at(x, y, leaf(62, 9, '#7FA88A', '#4B7A62'), r=t) for x, y, t in ((0, 0, -60), (0, 0, 58), (-6, -4, -28), (8, -4, 26))) + breath(a, 84) + ''.join(at(x, y, lily(a, r), r=t) for x, y, r, t in ((-24, -34, 24, 0), (22, -40, 23, 25), (0, -66, 25, 10), (0, -14, 20, 40))), s=s)
def bcandle(a, h):   # baptismal candle with a gold cross and a white ribbon
    o = shadow(26, 5, .2, '#234A5A') + path('M-24 0Q-22 -9 -9 -11V-17H9V-11Q22 -9 24 0Z', a.lin('#8A6420', '#F3D584', '#B58A34', a=0)) + rect(-8, -h, 16, h - 16, a.lin('#D8E3E6', '#FFFFFF', '#E9EFF0', a=0), 3) + line(f'M0 {-h*.8}V{-h*.55}M-4.500 {-h*.72}H4.500', '#D09A35', 2)
    return o + line(f'M0 {-h}v-6', '#4a3a34', 1.5) + g('bpf', at(0, -h - 5, glow(a, 74, '#FFDf9A', .85) + flame(26)))
def font_(a):   # octagonal stone font; the rim is centred on (0,0)
    s = a.lin('#B9CAD0', '#F7FAFA', '#E2EAEC', '#A9BDC5', a=0)
    o = ell(8, 226, 118, 18, '#234A5A', o=.18) + path('M-76 226L-62 200H62L76 226Z', s) + path('M-60 202Q-34 188 -30 130H30Q34 188 60 202Z', s) + path('M-126 12Q-118 92 -34 124H34Q118 92 126 12Z', s) + rect(-40, 122, 80, 12, s, 5)
    o += ''.join(path(f'M{x} 26Q{x*.86:.0f} 78 {x*.36:.0f} 118', 'none', stroke='#9DB3BC', sw=1.1, so=.8) for x in (-84, -30, 30, 84)) + ''.join(at(x, 66, s_) for x, s_ in ((-56, a.sym(at(0, 14, path(pointed(24, 40), 'none', stroke='#9DB3BC', sw=1.2)))), (56, a.sym(at(0, 14, path(pointed(24, 40), 'none', stroke='#9DB3BC', sw=1.2)))))) + line('M0 40V84M-14 55H14', '#C9A24B', 4)
    o += ell(0, 10, 134, 27, '#A9BDC5') + ell(0, 4, 134, 27, a.lin('#FFFFFF', '#DCE6E9', a=20)) + ell(0, 4, 112, 20, '#8FA8B3') + ell(0, 7, 110, 17.5, a.rad('#CBEAF3', '#6FB6D0', '#3E8DB0', r=.6))
    return o
def scene():
    a = Art(400, 820, 6); a.add(rect(0, 0, 400, 820, a.lin('#D6E9F0', '#EAF4F7', '#F6FAFA')))
    a.add(rect(0, 690, 400, 130, a.lin('#D3E1E6', '#B7CBD3')), *(line(f'M{200+(x-200)*.62:.0f} 690L{200+(x-200)*1.7:.0f} 820', '#fff', 1.4, o=.7) for x in range(-160, 600, 60)), line('M0 736H400M0 782H400', '#fff', 1.2, o=.6), rect(0, 682, 400, 9, '#F9FCFC'))
    win = pointed(232, 334); a.add(at(200, 566, path(pointed(272, 364), '#FFFFFF') + path(pointed(256, 352), '#C3D6DD') + path(win, a.lin('#6FB1CC', '#A9D8E6', '#E6F4F1'))))
    cl = a.clip(at(200, 566, f'<path d="{win}"/>').replace('<g', '<g')) if False else a._d(lambda i: f'<clipPath id="{i}"><path d="{win}" transform="translate(200 566)"/></clipPath>')
    pane = ''.join(path(f'M200 330L{200+math.cos(t)*420:.0f} {330+math.sin(t)*420:.0f}L{200+math.cos(t+.196)*420:.0f} {330+math.sin(t+.196)*420:.0f}Z', c, o=.55) for t, c in ((k * .3927, ('#FFFFFF', '#F9E3AE', '#BFE3EE', '#FFFFFF')[k % 4]) for k in range(16)))
    lead = ''.join(circ(200, 330, r, 'none', stroke='#5E8CA0', sw=1.6, so=.6) for r in (62, 118, 180, 250)) + ''.join(line(f'M{200+math.cos(k*.3927)*62:.0f} {330+math.sin(k*.3927)*62:.0f}L{200+math.cos(k*.3927)*300:.0f} {330+math.sin(k*.3927)*300:.0f}', '#5E8CA0', 1.2, o=.45) for k in range(16))
    a.add(f'<g clip-path="{cl}">{pane}{g("bprays", at(200, 330, glow(a, 270, "#FFF1C4", 1)))}{lead}{circ(200, 330, 62, a.rad("#FFFBEA", "#F6DC9C"))}</g>', at(200, 566, path(win, 'none', stroke='#8FA9B5', sw=3)))
    a.add(at(200, 334, g('bpdove', dove(.98))))
    a.add(path('M130 566L-40 820H440L270 566Z', a.lin(('#FFF6D8', 0, .55), ('#FFF6D8', 1, 0))))
    a.add(at(58, 716, bcandle(a, 172)), at(344, 716, shadow(40, 6, .2, '#234A5A') + path('M-24 0Q-34 -34 -20 -52H20Q34 -34 24 0Z', a.lin('#C9D9DE', '#FFFFFF', '#B9CCD3', a=0)) + ell(0, -52, 20, 4, '#9DB3BC') + at(0, -50, lilies(a, 1.05))))
    a.add(at(200, 584, font_(a)))
    rip = ''.join(g(f'bprip r{i}', ell(168, 591, 34 + i * 27, 5.2 + i * 4, 'none', stroke='#FFFFFF', sw=1.8)) for i in range(3)); a.add(rip)
    a.add(g('bpstream', path('M158 468C164 500 163 550 160 592Q168 597 177 592C176 550 178 500 172 462Z', a.lin(('#E9F8FC', 0, .95), ('#9AD3E6', 1, .9))) + line('M164 474C168 510 167 560 166 588M170 470C173 510 172 556 172 586', '#FFFFFF', 1.6, o=.9)))
    a.add(g('bpsplash', *(circ(168 + x, 586 - y, q, '#E9F8FC', stroke='#7FBFD6', sw=.6) for x, y, q in ((-24, 8, 3), (-13, 17, 2.4), (15, 15, 2.8), (27, 7, 2.2), (3, 24, 2), (-34, 2, 1.8), (37, 1, 2)))))
    a.add(g('bpshell', at(200, 600, circ(0, -36, 62, '#fff', fo=0) + at(2, 3, path('M-9 4L-66 -18Q-60 -66 0 -72Q60 -66 66 -18L9 4Z', '#234A5A', o=.12)) + shell(a, 70)), svg_origin=True))
    a.add(path('M66 588A134 27 0 0 0 334 588L312 588A112 20 0 0 1 88 588Z', a.lin('#DCE6E9', '#FFFFFF', '#CBD9DE', a=0)))
    a.save(OUT + 'scene.svg')
def gown(a):   # christening gown on a small padded hanger; neck near (0,0)
    f = a.lin('#FFFFFF', '#F6FAFB', '#DFEAEE'); sh = '#C4D6DD'; o = line('M0 -34V-46Q12 -48 9 -58Q4 -66 -5 -60', '#C9A24B', 3) + path('M-74 6Q-40 -30 0 -38Q40 -30 74 6Q40 -12 0 -16Q-40 -12 -74 6Z', '#CFE4EC')
    o += at(5, 8, path('M-60 70L-132 330Q0 360 132 330L60 70Z', '#6E9DB0', o=.16)) + path('M-50 -20Q-92 -10 -106 36Q-90 56 -66 56L-50 24L-50 76L-128 326Q-64 346 0 346T128 326L50 76V24L66 56Q90 56 106 36Q92 -10 50 -20Q26 -4 0 -2Q-26 -4 -50 -20Z', f, stroke=sh, sw=1.2)
    o += ''.join(line(f'M{x*.42} 84Q{x*.7} 190 {x} {338-abs(x)*.07:.0f}', sh, 1.2, o=.8) for x in (-104, -74, -44, -14, 16, 46, 76, 106)) + ''.join(line(f'M{x} 6V72', sh, .8) for x in range(-20, 21, 8))
    lace = lambda y, w, n: ''.join(at(-w + 2 * w * (i + .5) / n, y - abs(i - n / 2 + .5) ** 2 * .1, a.sym(circ(0, 0, w / n * 1.02, '#FFFFFF', stroke=sh, sw=1) + ring(5, w / n * .5, circ(0, 0, 1.1, '#9EC4D3')) + circ(0, 0, 1.6, '#9EC4D3'))) for i in range(n))
    o += lace(334, 124, 17) + line('M-116 292Q0 316 116 292', '#9ACBDD', 5) + ''.join(at(x, 306 - abs(x) * .115, circ(0, 0, 2, '#C9A24B')) for x in range(-100, 101, 20))
    o += ring(13, 0, '') + ''.join(at(*q, circ(0, 0, 5, '#fff', stroke=sh, sw=.8)) for q in ((-42, -13), (-32, -7), (-22, -3), (-11, -1), (0, 0), (11, -1), (22, -3), (32, -7), (42, -13)))
    return o + path('M-52 70H52V84H-52Z', '#9ACBDD') + path('M0 77C-14 58 -40 60 -36 78C-34 92 -12 90 0 77C14 58 40 60 36 78C34 92 12 90 0 77Z', '#B9DDE9', stroke='#7FB4C8', sw=1) + line('M-3 80Q-14 112 -10 140M3 80Q16 110 12 146', '#9ACBDD', 6) + circ(0, 77, 6, '#9ACBDD')
def cover():
    a = Art(400, 480, 9); a.add(rect(0, 0, 400, 480, a.lin('#CFE5ED', '#E6F2F6', '#F4FAFB')))
    a.add(at(200, 196, ''.join(circ(0, 0, r, 'none', stroke='#FFFFFF', sw=9 - r / 40, so=.65) for r in (40, 78, 120, 166, 216, 270)) + glow(a, 230, '#FFFFFF', .9)))
    a.add(at(200, 106, gown(a)), at(74, 470, bcandle(a, 250)), at(334, 462, lilies(a, 1.35)), at(326, 70, dove(.62), r=24)); a.save(OUT + 'cover.svg')
os.makedirs(OUT, exist_ok=True); scene(); cover()
a = Art(240, 46); a.add(at(120, 41, shell(a, 32)), line('M10 30q10 -8 20 0t20 0t20 0M170 30q10 -8 20 0t20 0t20 0', '#6FB0C8', 2)); a.save(OUT + 'divider.svg')
