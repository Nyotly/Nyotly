"""Awards Night (awards-night-001): the gold winner's envelope on a plinth above the red carpet; the guest pulls out the card."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/awards-night-001/assets/')
G1, G2, G3, CR, CD, BK = '#FFF0BE', '#E2B04A', '#8A5A14', '#B3122E', '#5E0A1B', '#0E0709'
def gold(a, ang=0): return a.lin('#7A4C0E', '#F0CB73', '#FFF3C9', '#C98F2C', '#7A4C0E', a=ang)
def star3d(a, r):   # a faceted star, light from the left
    p = [pt(r if i % 2 == 0 else r * .42, -90 + i * 36) for i in range(10)]; sh = ('#C08427', '#FFF6D2', '#8A5A14', '#F2C766', '#6E430C', '#B9791F', '#E8B955', '#8A5A14', '#FFE9A8', '#FFF9E0')
    return ''.join(path(f'M0 0L{p[i][0]:.1f} {p[i][1]:.1f}L{p[(i+1)%10][0]:.1f} {p[(i+1)%10][1]:.1f}Z', sh[i], stroke=sh[i], sw=.4) for i in range(10))
def award(a, h=200):   # our own statuette: a folded gold blade that carries a faceted star
    m = a.lin('#6E430C', '#D9A23C', '#FFF3C9'); w = h * .1
    return ell(0, 2, h * .2, h * .03, '#000', o=.5) + path(f'M{-h*.16} 0L{-h*.13} {-h*.12}H{h*.13}L{h*.16} 0Z', a.lin('#3A2A2C', '#120A0C')) + rect(-h * .08, -h * .085, h * .16, h * .045, gold(a), 1.5) + rect(-h * .13, -h * .14, h * .26, h * .022, gold(a)) + path(f'M{-w} {-h*.14}L{-w*.34} {-h*.72}L0 {-h*.66}V{-h*.14}Z', a.lin('#FFF6D6', '#E2B04A', '#A86F1C')) + path(f'M{w} {-h*.14}L{w*.34} {-h*.72}L0 {-h*.66}V{-h*.14}Z', a.lin('#C98F2C', '#8A5A14', '#5E390A')) + path(f'M0 {-h*.14}L{-w*.5} {-h*.14}L{-w*.17} {-h*.69}Z', '#fff', o=.4) + at(0, -h * .8, star3d(a, h * .2))
def beam(a, x, y, ang, l, w, o, c='#FFE7B0'): return at(x, y, path(f'M-5 0L{-w} {-l}H{w}L5 0Z', a.lin((c, 0, 0), (c, 1, o))), r=ang)
def post(a, h=120): b = gold(a); return ell(0, 0, h * .17, h * .05, '#000', o=.5) + ell(0, -h * .02, h * .155, h * .045, b) + path(f'M{-h*.12} {-h*.03}Q{-h*.03} {-h*.06} {-h*.026} {-h*.12}H{h*.026}Q{h*.03} {-h*.06} {h*.12} {-h*.03}Z', b) + rect(-h * .024, -h * .86, h * .048, h * .8, b) + rect(-h * .045, -h * .87, h * .09, h * .035, b, 2) + rect(-h * .036, -h * .77, h * .072, h * .025, b, 2) + circ(0, -h * .93, h * .06, a.rad(G1, G3, cx=.35, cy=.3, r=.8))
def rope(x1, y1, x2, y2, s, w): d = f'M{x1} {y1}Q{(x1+x2)/2} {(y1+y2)/2+s} {x2} {y2}'; return line(d, CD, w) + line(d, '#E03A54', w * .35, t=f'translate(0 {-w*.2:.1f})')
def drape(a, x, w, h, flip=1):   # one tied-back stage curtain
    f = a.lin('#3A0510', '#A5142F', '#6B0B1E', '#C21B3A', '#560817', '#8E1028', '#2E040D', a=0)
    d = f'M0 0H{w}C{w*.98} {h*.3} {w*.7} {h*.5} {w*.34} {h*.66}Q{w*.44} {h*.82} {w*.5} {h}H0Z'
    return at(x, 0, path(d, f) + ''.join(line(f'M{w*k} 0C{w*k*.98} {h*.32} {w*(k*.66)} {h*.52} {w*k*.36} {h*.66}Q{w*k*.46} {h*.82} {w*k*.52} {h}', '#2E040D', 1.6, o=.5) for k in (.2, .38, .56, .74, .9)) + path(f'M-2 {h*.645}Q{w*.18} {h*.69} {w*.37} {h*.645}L{w*.38} {h*.672}Q{w*.18} {h*.72} -2 {h*.672}Z', gold(a)), sx=flip)
def valance(a, w, h, n):   # scalloped top cloth
    s = w / n; f = a.lin('#C21B3A', '#6B0B1E', '#3A0510'); return ''.join(path(f'M{i*s-6} 0H{(i+1)*s+6}Q{(i+.5)*s} {h*2.1} {i*s-6} 0Z', f) + ''.join(line(f'M{(i+.5)*s+(k)*s*.13} 0Q{(i+.5)*s+k*s*.1} {h*.6} {(i+.5)*s+k*s*.05} {h*(1.02-.05*abs(k))}', '#3A0510', 1.2, o=.5) for k in (-2, -1, 0, 1, 2)) + line(f'M{i*s-6} 0Q{(i+.5)*s} {h*2.1} {(i+1)*s+6} 0', G2, 2.4) for i in range(n))
def bokeh(a, pts): return ''.join(circ(x, y, r, G2, o=o) for x, y, r, o in pts)
def carpet(a, y0, w0, y1, w1, cx=200):
    return path(f'M{cx-w0} {y0}H{cx+w0}L{cx+w1} {y1}H{cx-w1}Z', a.lin('#8E0E25', '#D01F3F', '#B3122E')) + path(f'M{cx-w0} {y0}L{cx-w1} {y1}h{w1*.05:.0f}L{cx-w0*.93:.1f} {y0}ZM{cx+w0} {y0}L{cx+w1} {y1}h{-w1*.05:.0f}L{cx+w0*.93:.1f} {y0}Z', G2, o=.9)
def scene(a):
    a.add(rect(0, 0, 400, 820, a.rad(('#4A0D1C', 0), ('#220810', .5), (BK, 1), cy=.55, r=.75)))
    a.add(*(g(f'aw-beam aw-b{i}', beam(a, x, 660, r, 760, 52, .42)) for i, (x, r) in enumerate(((60, -8), (130, -14), (270, 14), (340, 8)))), g('aw-top', *(beam(a, 200, 640, r, 700, 34, .5) for r in (-32, -16, 0, 16, 32))))
    a.add(bokeh(a, [(a.rng.uniform(50, 350), a.rng.uniform(420, 640), a.rng.uniform(1.4, 5), round(a.rng.uniform(.1, .4), 2)) for _ in range(34)]))
    a.add(drape(a, 0, 96, 700), drape(a, 400, 96, 700, -1), valance(a, 400, 26, 5))
    # stage steps, carpet, plinth
    for y, w in ((668, 150), (690, 176), (716, 206)): a.add(rect(200 - w, y, w * 2, 28, a.lin('#33191F', '#160B0E')), rect(200 - w, y, w * 2, 2.4, G2))
    a.add(rect(0, 744, 400, 76, a.lin('#1D0E12', '#0A0506')), at(200, 742, f'<g transform="scale(1 .16)">{glow(a, 210, "#FFD27A", .5)}</g>'))
    for y, w in ((668, 74), (690, 80), (716, 87)): a.add(rect(200 - w, y, w * 2, 28, a.lin('#D01F3F', '#7D0C20')), rect(200 - w, y, w * 2, 3, '#F0566F'), rect(200 - w, y, 5, 28, G2), rect(195 + w, y, 5, 28, G2))
    a.add(carpet(a, 744, 88, 822, 128))
    a.add(ell(200, 668, 74, 8, '#000', o=.4), path('M138 612H262L268 668H132Z', a.lin('#120A0C', '#4B363A', '#1C1013', '#0B0607', a=0)), rect(128, 604, 144, 9, gold(a), 2), rect(130, 661, 140, 7, gold(a), 1), at(200, 638, star3d(a, 15)))
    a.add(rope(54, 652, 26, 700, 40, 7), rope(346, 652, 374, 700, 40, 7), at(54, 742, post(a, 106)), at(346, 742, post(a, 106)), at(18, 806, post(a, 130)), at(382, 806, post(a, 130)))
    # the envelope: back and open flap, card, front pocket
    a.add(g('aw-halo', at(200, 440, glow(a, 230, '#FFD27A', .6))))
    a.add(path('M60 424L186 322Q200 312 214 322L340 424Z', a.lin('#F9DE97', '#C98F2C')), path('M74 424L190 331Q200 324 210 331L326 424Z', a.lin('#D01F3F', '#7D0C20')), rect(60, 422, 280, 186, a.lin('#7D0C20', '#3A0510'), 6))
    for k in range(5): a.add(line(f'M{98+k*22} {424-k*1}L200 {340+k*17}L{302-k*22} {424-k*1}', G2, 1, o=.55))
    card = rect(77, 388, 246, 220, '#000', 5, o=.25, t='translate(0 3)') + rect(76, 386, 248, 220, a.lin('#FFFDF4', '#F6EAD0'), 5) + rect(84, 394, 232, 204, 'none', 2, stroke=G2, sw=2.2) + rect(89, 399, 222, 194, 'none', 1, stroke=G2, sw=.8) + at(200, 408, star3d(a, 15)) + line('M112 408H178M222 408H288', G2, 1.4)
    a.add(g('aw-card', card))
    e = a.lin('#FBE3A0', '#E2B04A', '#BE8428'); a.add(path('M60 424L200 478L340 424V602Q340 610 332 610H68Q60 610 60 602Z', '#000', o=.28, t='translate(0 -4)'), path('M60 426L182 536V610H68Q60 610 60 602Z', a.lin('#F4D07A', '#D19A36', a=0)), path('M340 426L218 536V610H332Q340 610 340 602Z', a.lin('#C98F2C', '#F0C76C', a=0)))
    a.add(path('M61 607L184 506Q200 494 216 506L339 607Q337 610 332 610H68Q63 610 61 607Z', '#5E390A', o=.35, t='translate(0 -3)'), path('M61 607L184 508Q200 496 216 508L339 607Q337 610 332 610H68Q63 610 61 607Z', e), line('M62 606L184 508Q200 496 216 508L338 606', '#FFF6D6', 1.6), line('M60 427L176 531M340 427L224 531', '#FFF6D6', 1.6))
    a.add(at(200, 544, circ(0, 3, 33, '#5E390A', o=.4) + path('M' + 'L'.join('%.1f %.1f' % pt(33 if i % 2 else 30, i * 7.5) for i in range(48)) + 'Z', a.rad('#D01F3F', '#7D0C20', cx=.38, cy=.32, r=.8)) + circ(0, 0, 24, 'none', stroke='#F0566F', sw=1.4) + star3d(a, 17)))
    a.add(g('aw-pull', line('M200 372V352M192 360l8 -9l8 9', '#FFF3C9', 3)))
    for i, (x, y, r) in enumerate(((36, 566, 26), (366, 548, 30), (20, 640, 20), (384, 628, 22), (92, 598, 18), (312, 590, 20))): a.add(g(f'aw-fl aw-f{i%3}', at(x, y, glow(a, r * 1.6, '#FFFFFF', .8) + path(f'M0 {-r}Q2 -2 {r} 0Q2 2 0 {r}Q-2 2 {-r} 0Q-2 -2 0 {-r}Z', '#fff'))))
def steps(a, cx, y, k):   # flight of stairs with the carpet running up, awards on the top landing
    o = ''
    for i in range(5): w, yy, h = (70 + i * 26) * k, y + i * 20 * k, 20 * k; W = w * 2.6; o += rect(cx - W, yy, W * 2, h + .6, a.lin('#3A1D24', '#170B0E')) + rect(cx - W, yy, W * 2, 1.6 * k, '#9C7130') + rect(cx - w, yy, w * 2, h + .6, a.lin('#D01F3F', '#7D0C20')) + rect(cx - w, yy, w * 2, 2.4 * k, '#F0566F') + rect(cx - w, yy, 4 * k, h, G2) + rect(cx + w - 4 * k, yy, 4 * k, h, G2)
    return o
def cover(a):   # full screen: words in the dark above, awards at the head of the stairs below
    a.add(rect(0, 0, 400, 820, a.lin('#1A080D', '#2A0A13', '#3A0D1A')), *(beam(a, 200, 860, r, 900, 40, .22) for r in (-26, -13, 0, 13, 26)))
    a.add(rect(0, 90, 400, 540, a.lin(('#14070B', 0, 0), ('#14070B', .3, .8), ('#14070B', .8, .8), ('#14070B', 1, 0))), valance(a, 400, 26, 5))
    a.add(at(200, 716, glow(a, 200, '#FFC24A', .55)), steps(a, 200, 742, .85))
    a.add(at(200, 746, award(a, 132)), at(128, 746, award(a, 98)), at(272, 746, award(a, 98)))
    a.add(rope(30, 706, 70, 684, 34, 6), rope(370, 706, 330, 684, 34, 6), at(70, 780, post(a, 104)), at(330, 780, post(a, 104)), at(26, 816, post(a, 124)), at(374, 816, post(a, 124)))
def wide(a):   # laptop: stage on the left, dark on the right for the words
    a.add(rect(0, 0, 1440, 900, a.lin('#4A0D1C', '#260912', '#14070B', '#14070B', a=0)), *(beam(a, 380, 940, r, 1100, 70, .34) for r in (-34, -17, 0, 17, 34)))
    a.add(rect(620, 0, 820, 900, a.lin(('#14070B', 0, 0), ('#14070B', .3, 1), a=0)), at(-20, 0, valance(a, 1480, 58, 9)), drape(a, 0, 170, 880))
    a.add(at(380, 600, glow(a, 420, '#FFC24A', .55)), steps(a, 380, 700, 1.9).replace('x="-', 'x="-'), rect(870, 690, 570, 210, a.lin(('#14070B', 0, 0), ('#14070B', .4, 1), a=0)))
    a.add(at(380, 706, award(a, 400)), at(222, 706, award(a, 280)), at(538, 706, award(a, 280)), rope(96, 632, 30, 700, 90, 13), rope(664, 632, 748, 700, 90, 13), at(96, 860, post(a, 250)), at(664, 860, post(a, 250)), at(748, 940, post(a, 270)))
    a.add(bokeh(a, [(a.rng.uniform(150, 700), a.rng.uniform(150, 640), a.rng.uniform(2, 8), round(a.rng.uniform(.1, .35), 2)) for _ in range(40)]))
for f, W, H, d in ((scene, 400, 820, 'scene'), (cover, 400, 820, 'cover'), (wide, 1440, 900, 'wide')): a = Art(W, H); f(a); a.save(OUT + d + '.svg')
a = Art(240, 36); a.add(path('M8 18L98 16.6V19.4ZM232 18L142 16.6V19.4Z', G2), at(120, 19, star3d(a, 16))); a.save(OUT + 'divider.svg')
