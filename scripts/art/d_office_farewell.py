"""Office farewell (office-farewell-001): the last afternoon. The guest packs five desk things into a cardboard box; then the team's doodles appear on it."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/office-farewell-001/assets/')
DK, TEAL, MID, AQ, K1, K2, K3, COR, MUS, WH = '#0C3B40', '#11696D', '#2C9A98', '#BFE5E0', '#E3B27A', '#C98F52', '#A66E37', '#E8674A', '#F3B73E', '#FFFFFF'
def mug(a, h=62): return line(f'M{h*.4} {-h*.76}Q{h*.86} {-h*.8} {h*.76} {-h*.42}Q{h*.66} {-h*.14} {h*.36} {-h*.2}', '#B9432A', 7) + path(f'M{-h*.44} {-h}V{-h*.14}Q{-h*.44} 0 {-h*.26} 0H{h*.26}Q{h*.44} 0 {h*.44} {-h*.14}V{-h}Z', a.lin('#C9502F', '#F58A6B', '#C9502F', a=0)) + ell(0, -h, h * .44, h * .09, '#FFD8CC') + ell(0, -h, h * .37, h * .065, '#5B2A1C') + rect(-h * .44, -h * .62, h * .88, h * .16, '#fff', o=.85)
def plant(a, h=120):   # a money plant in a white pot
    k = h / 120; hrt = lambda s, c, d: path(f'M0 0C{-s*.9} {-s*.2} {-s*.8} {-s*1.1} 0 {-s*1.5}C{s*.8} {-s*1.1} {s*.9} {-s*.2} 0 0Z', a.lin(c, d)) + line(f'M0 {-s*.1}V{-s*1.15}', '#fff', .9, o=.4)
    o = ''.join(line(f'M0 -44Q{x*.4:.0f} {y*.8:.0f} {x} {y}', '#2F7F55', 2.2) for x, y in ((-34, -74), (-18, -98), (6, -108), (26, -92), (38, -68), (0, -78)))
    o += ''.join(at(x, y + 10, hrt(s, c, d), r=q) for x, y, s, q, c, d in ((-34, -70, 17, -58, '#6CC58C', '#2B8A5C'), (38, -64, 17, 62, '#6CC58C', '#2B8A5C'), (-19, -90, 18, -28, '#8AD69C', '#3B9E68'), (26, -84, 18, 30, '#7CCB90', '#2F8F5F'), (6, -100, 18, 4, '#9BE0A6', '#46A971'), (0, -66, 19, -8, '#5DB980', '#237A50')))
    return at(0, 0, o + path('M-23 -50H23L16 0H-16Z', a.lin('#FFFFFF', '#C8DAD8', a=0)) + rect(-26, -56, 52, 10, '#F5FAF9', 3), s=k)
def frame(a, w=74, h=92):   # a framed photograph of the team's hill trip: hills and three small figures would be guesswork, so a tent and a sun
    c = a.clip(rect(-w/2 + 8, -h + 8, w - 16, h - 16, '#000')); return rect(-w/2, -h, w, h, a.lin('#8C5A2E', '#5F3A1B'), 3) + rect(-w/2 + 6, -h + 6, w - 12, h - 12, '#fff') + f'<g clip-path="{c}">' + rect(-w/2, -h, w, h, a.lin('#FFD9A8', '#FFF1DA')) + circ(12, -h + 32, 9, COR) + path(f'M{-w/2} -34L-16 -62L2 -40L18 -56L{w/2} -32V0H{-w/2}Z', MID) + path(f'M{-w/2} -22Q0 -36 {w/2} -20V0H{-w/2}Z', TEAL) + path('M-14 -14L0 -36L14 -14Z', MUS) + path('M-5 -14L0 -28L5 -14Z', DK) + '</g>'
def book(a, w=54, h=84): return rect(-w/2, -h, w, h, a.lin(TEAL, '#0B4A50', a=20), 4) + rect(-w/2, -h, 9, h, DK, 3, o=.5) + rect(w/2 - 13, -h, 5, h, MUS) + rect(-w/2 + 16, -h + 14, 20, 13, '#fff', 2, o=.9) + line(f'M{-w/2+20} {-h+20.5}h12', TEAL, 1.6) + path(f'M6 {-h}v-11l4 4l4 -4v11Z', COR)
def phones(a, r=40):   # headphones, hanging open
    return path(f'M{-r*.86} 0A{r} {r} 0 1 1 {r*.86} 0', 'none', stroke=a.lin('#F7CC63', '#DE9A1C', a=0), sw=8, cap='round') + ''.join(rect(x - 9, -12, 18, 36, a.lin(DK, '#1D5B60', a=0), 8) + rect(x - 9 + (13 if x < 0 else -3), -8, 8, 28, '#062528', 4) for x in (-r * .86, r * .86))
D = {'heart': 'M0 10C-14 0 -11 -10 -5 -10Q0 -10 0 -4Q0 -10 5 -10C11 -10 14 0 0 10Z', 'smile': 'M-11 0A11 11 0 1 0 11 0A11 11 0 1 0 -11 0M-4 -4V-2.5M4 -4V-2.5M-5.5 3Q0 8 5.5 3', 'star': 'M' + 'L'.join('%.1f %.1f' % pt(11 if i % 2 == 0 else 5, -90 + i * 36) for i in range(10)) + 'Z', 'plane': 'M-12 2L12 -9L4 10L-1 3ZM-1 3L12 -9M-1 3L-3 10', 'cup': 'M-8 -5H5V4Q5 8 1 8H-4Q-8 8 -8 4ZM5 -3Q11 -4 10 1Q9 4 5 3M-4 -9q-2 -2 0 -4M1 -9q-2 -2 0 -4',
     'cake': 'M-11 10H11V1H-11ZM-8 1V-4H8V1M0 -4V-8M-11 5q3 3 5.5 0t5.5 0t5.5 0t5.5 0', 'sign1': 'M-22 4q5 -16 8 -4t6 -2t5 1t6 -5q3 -9 2 2t9 -2q5 -3 8 -1', 'sign2': 'M-20 0q2 -12 6 -8t-4 11t12 -7t2 6t8 -5t4 3t10 -3M-14 9H18', 'sign3': 'M-18 -6V7M-18 -6q12 0 7 7t-7 1M-6 6q1 -9 6 -8t0 8t6 -7q4 2 1 7t9 -4t4 -3'}
def carton(a, W=210, Hh=168, part='front'):   # part: back (inside and rear flaps) or front (face, front flaps); stands on (0,0)
    w = W / 2; ins = a.lin('#8F5C2C', '#6E431C')
    if part == 'back': return path(f'M{-w} {-Hh}L{-w-34} {-Hh-34}L{-w-22} {-Hh+36}L{-w} {-Hh+34}Z', K2) + path(f'M{w} {-Hh}L{w+34} {-Hh-34}L{w+22} {-Hh+36}L{w} {-Hh+34}Z', K3) + path(f'M{-w+12} {-Hh-26}H{w-12}L{w+4} {-Hh-62}H{-w-4}Z', a.lin(K1, K2)) + path(f'M{-w} {-Hh}L{-w+12} {-Hh-26}H{w-12}L{w} {-Hh}V{-Hh+40}H{-w}Z', ins)
    return shadow(w * 1.12, 10, .3, DK) + rect(-w, -Hh, W, Hh, a.lin('#EBC08C', K1, '#D09A5E'), 2) + path(f'M{-w} {-Hh}H{w}L{w-6} {-Hh+36}H{-w+6}Z', a.lin('#F3D0A2', '#E3B27A')) + line(f'M{-w} {-Hh}H{w}', '#FFE6C4', 2) + path(f'M{-w+6} {-Hh+36}H{w-6}L{w-8} {-Hh+42}H{-w+8}Z', DK, o=.12) + ''.join(line(f'M{x} {-Hh+44}V-3', K3, .8, o=.22) for x in range(int(-w) + 14, int(w), 14))
BX, BY = 200, 626
def marks(a):   # the doodles the team leaves on the face of the box
    P = (('heart', -72, -96, COR, 1.25, -10), ('sign1', -22, -92, DK, 1.15, -4), ('star', 40, -96, TEAL, 1.2, 10), ('cup', 80, -92, COR, 1.15, 6), ('smile', -76, -46, TEAL, 1.2, 8), ('sign2', -28, -44, COR, 1.1, 3), ('plane', 28, -48, DK, 1.25, -6), ('sign3', 74, -44, TEAL, 1.1, -5), ('cake', 0, -19, DK, 1.15, 0))
    return ''.join(g(f'mk k{i}', at(BX + x, BY + y, line(D[k], c, 2.6), s=s * 1.12, r=q)) for i, (k, x, y, c, s, q) in enumerate(P))
def scene():
    a = Art(400, 820)
    a.add(rect(0, 0, 400, 640, a.lin('#CDECE8', '#B4DDD8', '#8FC7C2')))
    # window with the evening coming in: blinds up, soft hills of a city
    c = a.clip(rect(36, 214, 328, 218, '#000', 4)); a.add(rect(26, 204, 348, 238, '#F7FCFB', 6), f'<g clip-path="{c}">', rect(36, 214, 328, 218, a.lin('#FFDDB0', '#FFC58E', '#FFAE86')), at(118, 330, sun(a, 24, ('#FFF6D8', '#FFD36B'))), at(36, 432, skyline(a, 328, 0, '#5FA6A5', '#FFE4B0', 9, 120)), at(270, 262, cloud(70, '#fff', .55)), '</g>', line('M200 208V438', '#F7FCFB', 8), rect(18, 438, 364, 12, '#FFFFFF', 3), rect(18, 449, 364, 5, DK, o=.14))
    a.add(g('warm', rect(0, 0, 400, 640, a.rad(('#FFE9B8', 0, .85), ('#FFE9B8', 1, 0), cx=.5, cy=.56, r=.6))))
    a.add(rect(0, 540, 400, 280, a.lin('#F0F6F5', '#D5E5E3')), rect(0, 534, 400, 8, '#fff'), rect(0, 542, 400, 4, DK, o=.1), rect(0, 776, 400, 60, TEAL), rect(0, 776, 400, 5, DK, o=.35))
    a.add(at(212, 742, circ(0, 0, 17, 'none', stroke='#B98A5E', sw=2.6, o=.4)), at(298, 746, pencil(a, 92, ('#F3B73E', '#D18E0C')), r=-78), at(166, 748, line('M0 0h16a5 5 0 0 0 0 -10h-18a7 7 0 0 0 0 14h14', COR, 1.8), r=-18))
    a.add(at(BX, BY, carton(a, part='back')))
    # five things: final place in the box is where they are drawn; --x/--y is where they wait on the desk
    T = [('frame', frame(a), 136, 512, -8, (72, 602), 44, -46), ('plant', plant(a, 116), 206, 500, 0, (320, 612), 46, -56), ('book', book(a), 266, 508, 9, (124, 712), 42, -42), ('mug', mug(a, 62), 172, 496, -5, (60, 700), 42, -30), ('phones', phones(a, 36), 244, 474, 9, (322, 678), 46, -14)]
    for i, (n, art, x, y, q, (sx, sy), rr, cy) in enumerate(T):
        a.add(g(f'it i{i}', g('sh', at(x, y, shadow(30, 5, .25, DK))), g('iy', g('ir', at(x, y, art, r=q)), circ(x, y + cy, rr - 6, '#fff', fo=0)), tap=True, st=f'--x:{sx-x}px;--y:{sy-y}px;--t:{-q}deg'))
    a.add(at(BX, BY, carton(a)), marks(a)); a.save(OUT + 'scene.svg')
def cover():   # the packed box from above, with the card everybody signed
    a = Art(400, 480); a.add(rect(0, 0, 400, 480, a.lin('#11696D', '#11696D')), at(200, 220, glow(a, 250, '#2C9A98', .8)))
    a.add(at(200, 236, rect(-140, -112, 288, 246, '#052B2E', 6, o=.35, t='translate(6 12)')))
    fl = lambda d, c: path(d, c) ; a.add(at(200, 226, fl('M-132 -110H132L120 -168H-124Z', a.lin(K1, '#D9A567')) + fl('M-132 116H132L122 178H-120Z', a.lin('#D9A567', K1)) + fl('M-132 -110V116L-186 104V-96Z', a.lin('#DDA96C', K2, a=0)) + fl('M132 -110V116L184 100V-100Z', a.lin(K2, '#DDA96C', a=0)) + rect(-132, -110, 264, 226, '#6E431C') + path('M-132 -110H132L118 -96H-118V102L-132 116Z', '#4E2D10', o=.8) + rect(-118, -96, 236, 198, '#8F5C2C')))
    # things inside, seen from above
    a.add(at(120, 176, rect(-34, -42, 74, 92, '#3E230C', 4, o=.5) + at(0, 46, frame(a, 74, 92)), r=-6))
    a.add(at(276, 172, circ(5, 7, 40, '#3E230C', o=.5) + circ(0, 0, 36, a.lin('#fff', '#D5E2E0')) + circ(0, 0, 30, '#5A3A20') + ring(7, 6, leaf(44, 14, '#7CCB90', '#2B8A5C'), 10) + ring(5, 2, leaf(28, 10, '#A6E3B0', '#46A971'), 40)))
    a.add(at(122, 284, rect(-38, -26, 84, 60, '#3E230C', 4, o=.5) + rect(-42, -30, 84, 58, a.lin(TEAL, '#0B4A50', a=20), 4) + rect(-42, -30, 9, 58, DK, 3, o=.5) + rect(26, -30, 5, 58, MUS) + rect(-22, -18, 28, 14, '#fff', 2, o=.9), r=5))
    a.add(at(286, 290, circ(4, 6, 29, '#3E230C', o=.5) + rect(18, -7, 26, 14, '#C9502F', 7) + circ(0, 0, 27, '#F58A6B') + circ(0, 0, 22, '#FFD8CC') + circ(0, 0, 19, '#5B2A1C') + path('M0 9C-11 1 -9 -8 -4 -8Q0 -8 0 -3Q0 -8 4 -8C9 -8 11 1 0 9Z', '#E3B27A')))
    # the card
    crd = rect(-62, -80, 132, 170, '#3E230C', 4, o=.5) + rect(-66, -86, 132, 170, a.lin('#FFFFFF', '#EEF6F5'), 4) + ''.join(at(x, y, line(D[k], c, 2.4), s=s, r=q) for k, x, y, c, s, q in (('heart', -36, -58, COR, 1.2, -8), ('sign1', 18, -58, DK, 1.1, -4), ('star', -40, -20, MUS, 1.2, 10), ('sign2', 14, -22, TEAL, 1.15, 3), ('plane', 38, 14, COR, 1.25, -8), ('sign3', -28, 14, DK, 1.15, -5), ('smile', -40, 52, TEAL, 1.25, 6), ('sign1', 8, 52, COR, 1.1, 3), ('cup', 48, 54, DK, 1.1, 0)))
    a.add(at(200, 236, crd, r=4), at(330, 392, pencil(a, 120, ('#F3B73E', '#D18E0C')), r=62))
    a.save(OUT + 'cover.svg')
def divider():
    a = Art(240, 40)
    for i, (k, c) in enumerate((('heart', COR), ('sign2', TEAL), ('cup', DK), ('sign3', COR), ('plane', TEAL))): a.add(at(24 + i * 48, 21, line(D[k], c, 2.2)))
    a.save(OUT + 'divider.svg')
scene(); cover(); divider()
