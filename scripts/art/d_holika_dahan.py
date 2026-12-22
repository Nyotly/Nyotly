"""Holika Dahan (holika-dahan-001): the holi (wood, straw, cow-dung garlands) stands in the village square under the full moon; press and
hold and the fire climbs. Own motifs here: the pyre, dung-cake garland (badkulla), barley ears on a stick, puja thali with coconut, haveli row."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/holika-dahan-001/assets/')
def moon(a, r):
    o = circ(0, 0, r * 2.7, a.rad(('#FFE9BE', 0, .5), ('#F6C98A', .37, .3), ('#C98A6A', .6, .1), ('#C98A6A', 1, 0))) + circ(0, 0, r, a.rad('#FFFBEA', ('#FBE9C2', .7), '#E9C58E', cx=.4, cy=.36, r=.72))
    return o + ''.join(ell(x * r, y * r, w * r, h * r, '#C99A66', o=q) for x, y, w, h, q in ((-.36, -.3, .25, .19, .3), (-.08, -.42, .16, .13, .24), (.2, -.2, .22, .17, .25), (-.42, .1, .17, .22, .24), (.05, .1, .14, .1, .16), (.4, .16, .14, .19, .2), (-.12, .48, .2, .1, .16)))
def log(a, x1, y1, x2, y2, w, k=0, lit=False):   # a length of wood with bark and a cut end
    L = math.hypot(x2 - x1, y2 - y1); d = math.degrees(math.atan2(y2 - y1, x2 - x1)); c = [('#2B1A16', '#7A4A30', '#3A221A'), ('#32201A', '#8C5A3A', '#432A1E'), ('#241512', '#66402C', '#301C16')][k % 3]
    if lit: c = [('#3A1408', '#C9581E', '#5A1E0C'), ('#451A0A', '#DE6E26', '#6A260E'), ('#2E1008', '#A8461A', '#4A180A')][k % 3]
    o = path(f'M0 {-w/2}Q{L*.3} {-w*.62} {L} {-w*.42}V{w*.42}Q{L*.5} {w*.6} 0 {w/2}Z', a.lin(*c)) + ''.join(line(f'M{L*p} {w*q}q{L*.1} {w*.08} {L*.2} 0', c[0], .9, o=.8) for p, q in ((.06, -.2), (.34, .12), (.62, -.12), (.2, .28), (.72, .22)))
    return at(x1, y1, o + ell(L, 0, w * .2, w * .43, '#C08A5C' if not lit else '#FFB45A') + ell(L, 0, w * .1, w * .24, 'none', stroke='#7A4A30', sw=.8), r=d)
def badkulla(a, lit=False): c = ('#9A7A52', '#5E4428') if not lit else ('#E8A05A', '#8A4A1E'); return a.sym(circ(0, 0, 7.6, a.rad(c[0], c[1], cx=.35, cy=.3)) + circ(0, 0, 2.6, '#241512') + ''.join(circ(*pt(5.2, i * 60), .7, c[1]) for i in range(6)))
def pyre(a, lit=False):   # stands on (0,0), about 250 high
    r = random.Random(4); o = ''; straw = ('#8A6A3A', '#A8844A', '#6E522C') if not lit else ('#F2B04A', '#FFD27A', '#D9782A')
    o += line('M0 0L3 -262', '#2B1A16' if not lit else '#6A260E', 7) + line('M2 0L4 -262', '#6E4630' if not lit else '#DE6E26', 2)
    for i in range(46): x = r.uniform(-58, 58); y = -r.uniform(4, 60); o += line(f'M{x} {y}L{x*.5+r.uniform(-9,9):.1f} {y-r.uniform(44,96):.1f}', r.choice(straw), 1.3, o=.9)
    ang = [(-96, -30, 10), (92, -26, 11), (-78, -18, 12), (76, -22, 11), (-58, -12, 12), (60, -14, 13), (-36, -20, 12), (38, -10, 12), (-15, -14, 13), (19, -20, 12)]
    for i, (x, tx, w) in enumerate(ang): o += log(a, x, 2 - abs(x) * .05, tx * (-.35 if x > 0 else .35) * -1 + (-12 if x > 0 else 12), -196 + abs(x) * .5, w, i, lit)
    for i in range(24): x = r.uniform(-34, 34); o += line(f'M{x} {-150-r.uniform(0,30):.0f}L{x*.4+r.uniform(-14,14):.1f} {-206-r.uniform(0,26):.0f}', r.choice(straw), 1.2)
    def gar(x1, y1, x2, y2, sag, n): return line(f'M{x1} {y1}Q{(x1+x2)/2} {(y1+y2)/2+sag*2} {x2} {y2}', '#B8322A', 1.4) + garland(a, x1, y1, x2, y2, sag, n, lambda i: badkulla(a, lit))
    o += gar(-34, -150, 36, -146, 22, 7) + gar(-54, -104, 58, -100, 26, 9) + gar(-74, -56, 78, -52, 26, 11)
    o += line('M-15 -188Q2 -178 20 -188M-15 -183Q2 -173 20 -183', '#D43A2E', 2.4) + line('M-15 -178Q2 -168 20 -178', '#F2B632', 2)
    return o
def barley(a, l=90, c=('#E8C878', '#B98A3E'), n=9):   # one ear with its beard, grows up from (0,0)
    o = line(f'M0 0Q{l*.05} {-l*.3} 0 {-l*.56}', c[1], 1.8); e = path('M0 0C-3.4 -2 -3.2 -7 0 -9.4C3.2 -7 3.4 -2 0 0Z', a.lin(c[0], c[1]))
    for i in range(n):
        y = -l * (.5 + .036 * i * (9 / n) * 1.0)
        for s in (-1, 1): o += line(f'M{s*2} {y-6}Q{s*7} {y-l*.16} {s*(9+i*.3)} {y-l*.34}', c[0], .7, o=.8) + at(s * 1.8, y, e, r=s * 22)
    return o + at(0, -l * .84, e) + line(f'M0 {-l*.9}V{-l*1.16}', c[0], .7)
def haveli(a, w, h, c, lit):   # flat-roofed Rajasthani house with chhatri
    o = rect(-w / 2, -h, w, h, c) + ''.join(path(f'M{-w/2+i*w/6} {-h}v-5q{w/12} -8 {w/6} 0v5Z', c) for i in range(6)) + rect(-w / 2 - 2, -h * .56, w + 4, 3, '#0D0A12', o=.5)
    o += at(w * .26, -h - 4, rect(-9, -15, 2.4, 15, c) + rect(6.6, -15, 2.4, 15, c) + path('M-12 -15Q-10 -27 0 -30Q10 -27 12 -15Z', c) + line('M0 -29v-7', c, 1.6))
    return o + ''.join(at(-w * .33 + i * w * .22, -h * f, path(pointed(w * .11, h * .24), '#F2A24A' if (i * 3 + k * 5 + int(w)) % 4 == lit else '#120D18')) for i in range(4) for k, f in enumerate((.64, .1)))
FL = 'M0 0C-30 -8 -62 -30 -58 -76C-56 -104 -36 -118 -34 -150C-22 -138 -20 -122 -22 -108C-6 -128 -10 -170 4 -210C10 -176 30 -160 26 -122C36 -132 38 -146 36 -160C56 -136 62 -104 58 -72C56 -34 32 -8 0 0Z'
def tongue(a, w, h, c, flip=1): return at(0, 0, f'<g transform="scale({w/116*flip:.3f} {h/210:.3f})">' + path(FL, a.lin((c[0], 0, 0), (c[0], .16, .85), (c[1], .55), (c[2], 1), a=90)) + '</g>')
RED, ORG, YEL = ('#A81E08', '#E8431A', '#D92A0C'), ('#E8501E', '#FF8A1E', '#FF7A14'), ('#FFA62B', '#FFD34E', '#FFF0A0')
def fire(a, k=1):   # layered tongues; each group flickers on its own
    G = lambda n, *x: g(f'fl {n}', *x)
    return (G('f1', at(-62 * k, 4, tongue(a, 108 * k, 190 * k, RED)), at(64 * k, 4, tongue(a, 112 * k, 206 * k, RED, -1)), at(0, 4, tongue(a, 176 * k, 330 * k, RED))), f'<g opacity=".9">' + G('f2', at(-52 * k, 4, tongue(a, 70 * k, 158 * k, ORG, -1)), at(54 * k, 4, tongue(a, 66 * k, 140 * k, ORG)), at(4, 4, tongue(a, 92 * k, 262 * k, ORG, -1))) + G('f3', at(-30 * k, 4, tongue(a, 44 * k, 96 * k, YEL)), at(34 * k, 4, tongue(a, 42 * k, 84 * k, YEL, -1)), at(2, 4, tongue(a, 56 * k, 160 * k, YEL))) + '</g>')
def thali(a, w=120):
    m = a.lin('#8A4A1E', '#F2B46A', '#B8682E', '#7A3E16', a=0); o = ell(2, 6, w * .52, w * .11, '#07050A', o=.6) + ell(0, 0, w * .5, w * .115, m) + ell(0, -3, w * .44, w * .085, '#6E3A18')
    o += at(-w * .02, -w * .13, coconut(a, w * .15)) + line(f'M{-w*.14} {-w*.12}Q{-w*.02} {-w*.07} {w*.1} {-w*.12}', '#D43A2E', 2.4)
    o += at(w * .24, -3, path(f'M{-w*.13} 0Q{-w*.04} {-w*.15} 0 {-w*.15}Q{w*.05} {-w*.15} {w*.13} 0Q0 {w*.05} {-w*.13} 0Z', a.lin('#FF6A9A', '#C2185B'))) + ''.join(at(-w * .27 + x, -4 + y, circ(0, 0, 3, '#E8A21C')) for x, y in ((0, 0), (7, 2), (-7, 2), (3, -4), (-4, -4), (0, 5)))
    return o + at(w * .1, w * .02, circ(0, 0, 6, '#F0C23A') + circ(0, 0, 2, '#B8741A')) + at(-w * .12, w * .03, marigold(a, 7))
def scene():
    a = Art(400, 820); r = a.rng
    a.add(rect(0, 0, 400, 820, a.lin('#0C0D18', ('#191627', .3), ('#3A2333', .62), '#120C12')), stars(a, 55, 400, 300, '#FFEFD6'), at(292, 330, moon(a, 58)))
    a.add(hills(400, 560, 46, '#241A28', 3))
    a.add(*(at(x, 580, haveli(a, w, h, c, k)) for x, w, h, c, k in ((22, 84, 92, '#1C1422', 0), (102, 70, 66, '#221827', 1), (312, 74, 72, '#1F1624', 2), (382, 86, 104, '#19121F', 3))), at(350, 582, tree(a, 96, ('#1A131E', '#130E17'), '#100B12')), at(60, 584, tree(a, 64, ('#1A131E', '#130E17'), '#100B12')))
    a.add(rect(0, 576, 400, 244, a.lin('#33222A', '#1A1116', '#0C080B')), ''.join(ell(r.uniform(0, 400), r.uniform(590, 815), r.uniform(6, 26), r.uniform(1, 3), '#5A3C3A', o=.35) for _ in range(40)))
    a.add(g('wash', rect(-160, 200, 720, 720, a.rad(('#FF8A2E', 0, .62), ('#E8501E', .4, .28), ('#E8501E', 1, 0))), ell(200, 668, 260, 70, a.rad(('#FFB45A', 0, .7), ('#E8501E', .6, .2), ('#E8501E', 1, 0)))))
    # chalk ring and gulal round the pyre
    a.add(ell(200, 672, 142, 34, 'none', stroke='#EADBC8', sw=3, o=.75, dash='16 5'), ell(200, 672, 128, 29, 'none', stroke='#D0356E', sw=4, o=.7, dash='3 9'), ell(200, 672, 116, 23, '#07050A', o=.55))
    bk, fr = fire(a); a.add(g('blaze', at(200, 676, bk)), g('raw', at(200, 674, pyre(a))), g('ember', at(200, 674, pyre(a, True))), g('blaze', at(200, 680, fr)))
    a.add(g('front', *(at(x, y, log(a, 0, 0, dx, dy, 11, k)) for x, y, dx, dy, k in ((112, 684, 70, -7, 0), (218, 678, 74, 8, 1), (164, 692, 76, 1, 2)))))
    for x, y, d, l in ((22, 818, 13, 176), (40, 824, 21, 158), (6, 822, 4, 190), (378, 818, -13, 172), (360, 824, -22, 154), (394, 822, -4, 186)): a.add(at(x, y, barley(a, l, ('#C9A25A', '#8A6430')), r=d))
    a.add(at(92, 742, thali(a, 104)), at(312, 746, matki(a, 44, ('#C9602E', '#5E240E')) + ell(0, -34, 11, 2.6, '#6E8FB0')))
    a.save(OUT + 'scene.svg')
def cover():   # close to the fire: new barley is held in the flames to roast
    a = Art(400, 480); BG = '#171116'; a.add(rect(0, 0, 400, 480, a.lin('#0F0E18', ('#2B1A24', .55), BG)), stars(a, 40, 400, 200, '#FFEFD6'), at(318, 86, moon(a, 40)), rect(0, 0, 400, 480, a.rad(('#FF8A2E', 0, .7), ('#E8501E', .45, .28), ('#E8501E', 1, 0), cx=.46, cy=.72, r=.62)))
    bk, fr = fire(a, 1.2); a.add(at(184, 448, bk), at(184, 446, f'<g transform="scale(1.12)">{pyre(a, True)}</g>'), at(184, 452, fr), *(at(x, y, log(a, 0, 0, dx, dy, 17, k, True)) for x, y, dx, dy, k in ((40, 452, 130, -10, 0), (200, 444, 140, 12, 1), (110, 464, 130, 2, 2))))
    for i, (x, y, d) in enumerate(((398, 372, -58), (404, 330, -66), (396, 410, -50))): a.add(at(x, y, barley(a, 196, ('#FFE09A', '#C98A3A'), 12), r=d))
    r = a.rng; a.add(*(circ(r.uniform(40, 330), r.uniform(20, 330), r.uniform(.8, 2.2), r.choice(('#FFD34E', '#FF8A1E', '#FFF0A0')), o=round(r.uniform(.5, 1), 2)) for _ in range(60)))
    a.add(rect(0, 446, 400, 34, a.lin((BG, 0, 0), (BG, .8, 1), (BG, 1, 1)))); a.save(OUT + 'cover.svg')
scene(); cover()
a = Art(240, 44); a.add(at(112, 38, barley(a, 86, ('#F2CE84', '#C08A3E')), r=-90), at(128, 38, barley(a, 86, ('#F2CE84', '#C08A3E')), r=90), at(120, 42, flame(34))); a.save(OUT + 'divider.svg')
