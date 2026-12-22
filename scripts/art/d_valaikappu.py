"""Valaikappu (valaikappu-001): glass bangles leave the brass thattu one set at a time and slide on to a brass bangle stand; a Kanjivaram behind."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/valaikappu-001/assets/')
BR = ('#7A4C0E', '#F6D36B', '#C98B22', '#8A5A12')
RED, GRN, YEL = ('#C9122F', '#FF8A8F', '#7A0A1D'), ('#0E8A4A', '#8DEBAF', '#064D29'), ('#E9A514', '#FFF1B0', '#93600A')
RX, RY = 45, 15.5
def half(front, y, c, w=5):   # one glass bangle lying flat: the near or the far half
    s = 0 if front else 1; d = lambda k=0: f'M{-RX} {y+k}A{RX} {RY} 0 0 {s} {RX} {y+k}'
    t = lambda a1, a2: 'M%.1f %.1fA%s %s 0 0 %s %.1f %.1f' % (math.cos(a1)*RX, y+math.sin(a1)*RY, RX, RY, s, math.cos(a2)*RX, y+math.sin(a2)*RY)
    out = line(d(1), c[2], w + 1) + line(d(), c[0], w)
    return out + (line(t(2.7, 1.9), c[1], 1.8, o=.95) + line(t(1.0, .75), c[1], 1.6, o=.8) + line(d(), '#FFE08A', 1.3, dash='.1 7', o=.9) if front else line(t(-2.2, -1.2), c[1], 1.4, o=.6))
def neem(front):   # veppilai kaappu: the neem twig bangle that goes on first
    s = 1 if front else -1; o = line(f'M{-RX} 0A{RX} {RY} 0 0 {0 if front else 1} {RX} 0', '#6B4A1E', 3)
    for i in range(9): t = math.pi * (i + .5) / 9; x, y = math.cos(t) * RX, s * math.sin(t) * RY; o += at(x, y, leaf(17, 4.2, '#4FA045', '#2A6A30'), r=(-60 if i % 2 else -118) + (0 if front else 8))
    return o
SETS = [None, (GRN, GRN, YEL, GRN), (RED, YEL, RED, RED), (GRN, RED, GRN, YEL), (RED, RED, YEL, RED)]
def pile(i, front): return neem(front) if SETS[i] is None else ''.join(half(front, -k * 6.5, c) for k, c in enumerate(SETS[i]))
def bowl(a, w, fill, hi):   # small brass kinnam with a mound of paste or powder
    return shadow(w * .5) + ell(0, -w * .42, w * .5, w * .13, '#6B430C') + path(f'M{-w*.42} {-w*.42}Q{-w*.2} {-w*.86} 0 {-w*.84}Q{w*.2} {-w*.86} {w*.42} {-w*.42}Q0 {-w*.26} {-w*.42} {-w*.42}Z', a.rad(hi, fill, cx=.35, cy=.2, r=.9)) + path(f'M{-w*.5} {-w*.42}Q0 {-w*.2} {w*.5} {-w*.42}Q{w*.42} {-w*.06} {w*.2} 0H{-w*.2}Q{-w*.42} {-w*.06} {-w*.5} {-w*.42}Z', a.lin(*BR, a=0))
def sombu(a, h):   # panneer sombu, the rose-water sprinkler
    m = a.lin('#8C929C', '#FFFFFF', '#B9C0CA', '#767C88', a=0)
    return shadow(h * .16) + path(f'M{-h*.13} 0H{h*.13}L{h*.06} {-h*.07}C{h*.26} {-h*.12} {h*.24} {-h*.36} {h*.05} {-h*.42}L{h*.022} {-h*.84}H{-h*.022}L{-h*.05} {-h*.42}C{-h*.24} {-h*.36} {-h*.26} {-h*.12} {-h*.06} {-h*.07}Z', m) + ell(0, -h * .46, h * .062, h * .018, m) + path(f'M{-h*.022} {-h*.84}Q{-h*.09} {-h*.92} {-h*.055} {-h*.97}Q0 {-h*1.02} {h*.055} {-h*.97}Q{h*.09} {-h*.92} {h*.022} {-h*.84}Z', m) + ''.join(circ(x * h, -h * .95, h * .008, '#4a4f59') for x in (-.03, -.01, .01, .03)) + ''.join(line(f'M{x*h} {-h*.1}Q{x*h*1.7} {-h*.24} {x*h*.7} {-h*.4}', '#8C929C', .8) for x in (-.1, -.04, .04, .1))
def malli(a, l, step=9): return ''.join(at((-3 if i % 2 else 3), i * step, a.sym(ell(-3, 0, 4.4, 3, '#FFFDF2', stroke='#C9CBA8', sw=.5) + ell(4, 1, 4.4, 3, '#FFFFFF', stroke='#C9CBA8', sw=.5))) for i in range(int(l / step))) + at(0, l, rose(a, 7))
def border(a, h):   # Kanjivaram korvai border on the left edge
    zig = ''.join(path(f'M34 {y}L50 {y+9}L34 {y+18}Z', '#A3122B') for y in range(0, h, 18)); d = a.sym(path('M0 -8L6 0L0 8L-6 0Z', '#F3C24B') + circ(0, 0, 1.6, '#A3122B'))
    return rect(0, 0, 34, h, '#A3122B') + zig + rect(4, 0, 2.4, h, '#F3C24B') + rect(28, 0, 2.4, h, '#F3C24B') + ''.join(at(17, y, d) for y in range(12, h, 24)) + ''.join(circ(39, y + 9, 1.7, '#F3C24B') for y in range(0, h, 18))
def mango_toran(a, w=400): return line(f'M0 4Q{w/2} 26 {w} 4', '#7A4C0E', 2) + garland(a, 0, 4, w, 4, 11, 20, lambda i: at(0, 0, a.sym(leaf(-34, 8, '#4C9A3F', '#256B2E')), r=(-1) ** i * 6) if i % 4 else marigold(a, 9))
def scene():
    a = Art(); chk = a.tile(40, 40, line('M0 20H40M20 0V40', '#F9D66B', 1.2, o=.8) + line('M0 24H40M24 0V40', '#C98412', .6, o=.35))
    a.add(rect(0, 0, 400, 820, a.lin('#FFCB45', '#F6B02C', '#EFA01E')), rect(0, 0, 400, 560, chk), at(200, 170, glow(a, 230, '#FFE79A', .95)))
    a.add(border(a, 560), f'<g transform="translate(400 0) scale(-1 1)">{border(a, 560)}</g>', mango_toran(a))
    # table: green silk with a zari edge
    a.add(rect(0, 548, 400, 272, a.lin('#0F6B41', '#0A4D30', '#073A24')), rect(0, 548, 400, 5, '#F3C24B'), rect(0, 556, 400, 1.6, '#F3C24B', o=.7), rect(0, 716, 400, 104, '#A3122B'), rect(0, 716, 400, 4, '#F3C24B'), ''.join(path(f'M{x} 716L{x+10} 700L{x+20} 716Z', '#A3122B') for x in range(0, 400, 20)))
    a.add(''.join(circ(x + 10, 711, 1.6, '#F3C24B') for x in range(0, 400, 20)))
    # behind the tray: lamps, sprinkler, sandal, kungumam
    a.add(at(200, 566, g('halo', at(0, -96, glow(a, 110, '#FFF1B0', .9))) + lamp_samai(a, 128)), at(118, 566, sombu(a, 116)), at(272, 566, bowl(a, 46, '#D9A566', '#F7DDB0')), at(318, 572, bowl(a, 40, '#B30E26', '#F0485A')))
    a.add(at(84, 572, leaf(40, 13, '#5FAE4A', '#2F7034'), r=-66), at(88, 574, leaf(36, 12, '#4C9A3F', '#256B2E'), r=-34))
    # thattu
    a.add(ell(200, 652, 168, 56, '#052a19', o=.5), ell(200, 642, 166, 54, a.lin(*BR, a=0)), ell(200, 638, 156, 48, a.rad('#FBE08C', '#C98B22', r=.7)), ell(200, 639, 146, 43, 'none', stroke='#8A5A12', sw=1, so=.6))
    P = [(104, 634), (200, 616), (296, 634), (150, 668), (250, 668)]
    a.add(*(g(f'vsh h{i}', ell(x, y + 5, 50, 14, '#7A4C0E', o=.35)) for i, (x, y) in enumerate(P)))
    a.add(*(g(f'bk b{i}', at(x, y, circ(0, 0, 48, '#fff', fo=0) + pile(i, False))) for i, (x, y) in enumerate(P)))
    # stand
    m, mv = a.lin(*BR, a=0), a.lin(*BR); post = lambda: path('M-22 0H22L14 -9H8L7 -30Q13 -36 7 -42L5 -120Q12 -128 5 -136L5 -206H-5L-5 -136Q-12 -128 -5 -120L-7 -42Q-13 -36 -7 -30L-8 -9H-14Z', m) + ell(0, -211, 10, 6, m) + path('M0 -258C-13 -240 -12 -222 0 -216C12 -222 13 -240 0 -258Z', m) + line('M0 -254V-218', '#8A5A12', .8)
    a.add(at(62, 560, shadow(26) + post()), at(338, 560, shadow(26) + post()), rect(56, 329, 288, 10, mv, 5), rect(66, 331, 268, 2, '#FFF3C4', o=.8), at(56, 334, circ(0, 0, 8, mv)), at(344, 334, circ(0, 0, 8, mv)))
    a.add(at(62, 352, malli(a, 78)), at(338, 352, malli(a, 78)))
    a.add(g('ring r1', circ(200, 366, 60, 'none', stroke='#A3122B', sw=2.4)), g('ring r2', circ(200, 366, 60, 'none', stroke='#0F6B41', sw=2)), g('ring r3', circ(200, 366, 60, 'none', stroke='#FFFDF2', sw=2.4)))
    a.add(*(g(f'ft f{i}', at(x, y, circ(0, 0, 48, '#fff', fo=0) + pile(i, True)), tap=False) for i, (x, y) in enumerate(P)))
    a.body[-5:] = [s.replace('<g class="ft', '<g data-tap="" class="ft') for s in a.body[-5:]]
    a.save(OUT + 'scene.svg')
def hoop(r, c, w=6): return circ(0, 1.4, r, 'none', stroke=c[2], sw=w + 1) + circ(0, 0, r, 'none', stroke=c[0], sw=w) + line('M%.1f %.1fA%s %s 0 0 1 %.1f %.1f' % (*pt(r, 200), r, r, *pt(r, 262)), c[1], 2) + line('M%.1f %.1fA%s %s 0 0 1 %.1f %.1f' % (*pt(r, 20), r, r, *pt(r, 48)), c[1], 1.6, o=.8) + circ(0, 0, r, 'none', stroke='#FFE08A', sw=1.5, dash='.1 8', cap='round')
def cover():   # the thattu from above, ready to carry round
    a = Art(400, 480, 3); chk = a.tile(40, 40, line('M0 20H40M20 0V40', '#FFF1C4', 1.4, o=.8))
    a.add(rect(0, 0, 400, 480, a.lin(('#FFC639', 0), ('#FFD765', .55), ('#FFE79E', .9), ('#FFE79E', 1))), rect(0, 0, 400, 360, chk), rect(0, 0, 400, 26, '#A3122B'), ''.join(path(f'M{x} 26L{x+10} 42L{x+20} 26Z', '#A3122B') for x in range(0, 400, 20)), rect(0, 5, 400, 2.4, '#F3C24B'), rect(0, 19, 400, 2.4, '#F3C24B'), *(at(x + 10, 12, path('M-7 0L0 -4L7 0L0 4Z', '#F3C24B')) for x in range(0, 400, 20)))
    C = (200, 246); a.add(ell(200, 262, 172, 166, '#8A5208', o=.28), circ(*C, 168, a.lin(*BR, a=30)), circ(*C, 158, a.rad('#FFEFB0', '#E0A93A', '#B8791F', r=.6)), circ(*C, 149, 'none', stroke='#8A5A12', sw=1.2, so=.6))
    a.add(at(*C, ring(40, 153.5, circ(0, 0, 2.4, '#FFF3C4'))))
    for ang in (150, 30, 270): x, y = pt(88, ang); a.add(*(at(C[0] + x, C[1] + y, at(0, 34, leaf(76, 26, '#4C9A3F', '#256B2E')), r=ang + 90 + d) for d in (-24, 24)))   # betel leaves
    a.add(at(*C, ring(34, 128, a.sym(ell(-3.4, 0, 6, 4, '#FFFDF2', stroke='#C9CBA8', sw=.6) + ell(4.6, 2, 6, 4, '#FFFFFF', stroke='#C9CBA8', sw=.6)))))
    for x, y, r, c in ((-52, -34, 50, GRN), (-40, -26, 50, RED), (54, -32, 46, RED), (44, -22, 46, YEL), (56, -14, 46, GRN), (-8, 50, 52, RED), (4, 44, 52, GRN), (0, 58, 52, RED)): a.add(at(C[0] + x, C[1] + y, hoop(r, c)))
    top = lambda r, f, hi: circ(0, 3, r, '#7A4C0E', o=.4) + circ(0, 0, r, a.lin(*BR, a=30)) + circ(0, 0, r * .82, a.rad(hi, f, cx=.38, cy=.34, r=.8))
    a.add(at(C[0] - 48, C[1] - 32, top(25, '#D9A566', '#FBE6BE')), at(C[0] + 50, C[1] - 26, top(23, '#A90B22', '#F0485A')), at(C[0] - 2, C[1] + 50, rose(a, 23, ('#FF9DAE', '#E2405F', '#9E1F48'))))
    a.add(*(at(C[0] + math.cos(t) * 128, C[1] + math.sin(t) * 128, rose(a, 11)) for t in (math.radians(d) for d in (-30, 90, 210))), at(330, 420, marigold(a, 17)), at(356, 398, marigold(a, 11)), at(64, 422, rose(a, 13)), at(42, 404, at(0, 0, a.sym(jasmine(a, 10)))))
    a.save(OUT + 'cover.svg')
scene(); cover()
a = Art(260, 40); a.add(line('M6 20H84M176 20H254', '#A3122B', 1.6), *(at(x, 20, path('M0 -5L5 0L0 5L-5 0Z', '#0E7A43')) for x in (84, 176)), *(at(x, 20, hoop(13, c, 3.4)) for x, c in ((112, RED), (148, RED), (130, GRN)))); a.save(OUT + 'divider.svg')
