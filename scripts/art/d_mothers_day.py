"""Mother's Day (mothers-day-001): a rosewood dressing table; the guest pulls the drawer and finds every letter she kept."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/mothers-day-001/assets/')
W1, W2, W3 = '#A65546', '#7C3530', '#4E1D20'   # rosewood
def grain(a, x, y, w, h, n=7, c='#4E1D20'):
    r = a.rng; return ''.join(line(f'M{x} {y+h*(i+.5)/n+r.uniform(-2,2):.1f}q{w*.25} {r.uniform(-4,4):.1f} {w*.5} 0t{w*.5} {r.uniform(-3,3):.1f}', c, .9, o=.28) for i in range(n))
def carnation(a, r=20, c=('#FFC2B5', '#F0846F', '#C44F45')):   # ruffled head seen from the side, calyx at (0,0)
    def fr(rx, ry, n, f, k):
        d = f'M0 {r*.1:.1f}'; pts = [pt(1, 200 + i * 140 / n) for i in range(n + 1)]
        for i, (x, y) in enumerate(pts): q = 1 if i % 2 else .87; d += f'L{x*rx*q:.1f} {y*ry*q - r*.18:.1f}'
        return path(d + 'Z', f, stroke=k, sw=.7, join='round')
    o = fr(r * 1.08, r * 1.25, 20, c[2], c[2]) + fr(r * 1.12, r * .95, 18, c[1], c[2]) + fr(r * .9, r * 1.02, 16, c[0], c[1]) + fr(r * .86, r * .66, 14, c[1], c[2]) + fr(r * .54, r * .74, 12, c[0], c[1])
    return a.sym(o + path(f'M{-r*.24} {-r*.05}Q{-r*.22} {r*.5} 0 {r*.62}Q{r*.22} {r*.5} {r*.24} {-r*.05}Q0 {r*.12} {-r*.24} {-r*.05}Z', '#7FA071'))
PK = ('#FFC2B5', '#F0846F', '#C44F45'); CR = ('#FFF8EE', '#F8DCC8', '#DDAE98'); RS = ('#F3A0AC', '#C8485F', '#8E2440')
def bunch(a, s=1):   # carnations in a glass jar, standing on (0,0)
    o = ''
    st = ((-46, -118, 17, PK), (-20, -142, 20, CR), (12, -150, 21, PK), (44, -124, 18, RS), (-34, -88, 19, RS), (30, -92, 20, CR), (-2, -108, 23, PK))
    for x, y, r, c in st: o += line(f'M{x*.12:.0f} -14Q{x*.3:.0f} {y*.5:.0f} {x} {y}', '#6E9163', 2.4)
    for x, y, q in ((-58, -84, -62), (-30, -64, -44), (56, -90, 58), (32, -62, 44), (-8, -160, -10), (30, -150, 24)): o += at(x * .5, y * .6, leaf(46, 7, '#92B384', '#5E8456'), r=q)
    for x, y, r, c in st: o += at(x, y, carnation(a, r, c), r=x * .5)
    o += path('M-21 -58Q-25 -56 -24 -46L-22 -6Q-22 0 -15 0H15Q22 0 22 -6L24 -46Q25 -56 21 -58Z', a.lin('#FFFFFF', '#DCEBEA', '#BCD5D6', a=0), o=.72) + rect(-22, -32, 44, 31, '#CFE3E0', 6, o=.7) + line('M-15 -50L-13 -8', '#fff', 3, o=.9) + path('M-24 -48Q0 -40 24 -48V-41Q0 -33 -24 -41Z', '#C8485F') + path('M0 -42Q-15 -54 -17 -42Q-15 -34 0 -39Q15 -34 17 -42Q15 -54 0 -42Z', '#E27A86')
    return at(0, 0, o, s=s)
def teacup(a, s=1):
    c = a.lin('#FFFFFF', '#F6DCD0', a=0); sm = ''.join(line(f'M{x} -44q7 -9 0 -18t2 -16', '#fff', 2.6, o=.6) for x in (-7, 7))
    return at(0, 0, g('steam', sm) + ell(0, -2, 38, 7, '#E8B9A8') + ell(0, -4, 36, 6, '#FFF6F0') + path('M22 -30Q40 -32 37 -20Q34 -10 18 -12', stroke='#F6DCD0', sw=4.6) + path('M-25 -36Q-24 -8 -10 -5H10Q24 -8 25 -36Z', c) + ell(0, -36, 25, 6, '#FFF9F4') + ell(0, -35.4, 21.5, 4.4, '#B4633A') + line('M-24.4 -27Q0 -19 24.4 -27', '#E27A86', 1.6) + ''.join(circ(x, y, 2.4, '#C8485F') for x, y in ((-12, -17), (0, -15), (12, -17))), s=s)
def bottle(a, s=1): return at(0, 0, rect(-20, -34, 40, 34, a.lin('#F9C9B8', '#E89A88', a=0), 9) + rect(-15, -20, 30, 15, '#C8604F', 5, o=.45) + rect(-7, -42, 14, 9, '#E9C27C') + circ(0, -50, 10, a.rad('#FFF0C8', '#D29A4A', cx=.35, cy=.3)) + line('M-14 -28V-10', '#fff', 3, o=.7), s=s)
def letter(a, w, h, c, k=0):   # an envelope, lower edge at (0,0): k picks its mark
    o = rect(-w / 2, -h, w, h, c, 3) + path(f'M{-w/2} {-h}L0 {-h*.42}L{w/2} {-h}Z', '#fff', o=.42) + line(f'M{-w/2+1} {-h+1}L0 {-h*.42}L{w/2-1} {-h+1}', '#8E4A40', 1, o=.55) + line(f'M{-w/2} 0L{-w*.1} {-h*.5}M{w/2} 0L{w*.1} {-h*.5}', '#8E4A40', .8, o=.3)
    if k == 1: o += at(0, -h * .43, path('M0 9C-15 -1 -8 -11 0 -4C8 -11 15 -1 0 9Z', '#B92F45'))
    if k == 2: o += at(0, -h * .43, circ(0, 0, 10, '#A8324A') + circ(0, 0, 7, 'none', stroke='#E27A86', sw=1.2) + ring(5, 0, petal(5, 2, '#F3A0AC')))
    return o
def drawing(a, w=74, h=92):   # a child's crayon drawing: two figures under a sun
    f = lambda x, s, c: at(x, -14, path('M-8 0L-4 -20H4L8 0Z', c) + circ(0, -26, 7, 'none', stroke='#4E1D20', sw=1.6) + line('M-2.5 -25q2.5 3 5 0M-3 0V7M3 0V7M-5 -15L-13 -9', '#4E1D20', 1.5) + circ(-2.4, -28, .9, '#4E1D20') + circ(2.4, -28, .9, '#4E1D20'), s=s)
    return rect(-w / 2, -h, w, h, '#FFFDF8', 2) + at(w * .27, -h * .8, circ(0, 0, 7, '#F4B544') + ring(8, 9, line('M0 0V-4', '#F4B544', 1.6))) + f(-14, 1.15, '#E2705F') + f(13, .8, '#5B8E8A') + line('M-5 -26L4 -21', '#4E1D20', 1.5) + line(f'M{-w*.42} -6q8 -5 16 0t16 0t16 0t14 0', '#7FA071', 2) + path('M0 5C-9 -1 -5 -7 0 -3C5 -7 9 -1 0 5Z', '#C8485F', t=f'translate(-4 {-h*.78:.0f}) scale(1.2)')
def front(a, x, y, w, h):   # a drawer front with shell-shaped brass pull
    return rect(x, y, w, h, a.lin('#B56251', '#8B3E36'), 6) + grain(a, x + 6, y + 6, w - 12, h - 12, 6) + rect(x + 9, y + 9, w - 18, h - 18, 'none', 4, stroke='#5E2526', sw=1.6, o=.7) + rect(x + 10.5, y + 10.5, w - 21, h - 21, 'none', 4, stroke='#D98B76', sw=.9, o=.6)
def pull(a, x, y, s=1): m = a.lin('#FFE9B4', '#C98F3F', '#8E5C1E'); return at(x, y, ell(1, 13, 27, 6, '#3A1014', o=.35) + path('M-28 -9H28Q27 14 0 15Q-27 14 -28 -9Z', m) + ''.join(line(f'M{i*7} -8Q{i*6} 6 {i*3.4} 12', '#8E5C1E', .9, o=.7) for i in range(-3, 4)) + rect(-31, -14, 62, 7, m, 3) + line('M-26 -11.5H20', '#fff', 1.3, o=.8), s=s)
def mirror(a, cx, cy, rx, ry):
    m = a.lin('#C67462', '#7C3530', '#4E1D20', a=30); cl = a.clip(ell(cx, cy, rx, ry, '#fff'))
    return ell(cx + 4, cy + 7, rx + 15, ry + 15, '#C98A74', o=.35) + ell(cx, cy, rx + 14, ry + 14, m) + ell(cx, cy, rx + 9, ry + 9, 'none', stroke='#E3A08C', sw=1.2, o=.8) + ell(cx, cy, rx, ry, a.lin('#FFF6EE', '#F8D9C8', '#EDB9A4')) + f'<g clip-path="{cl}">' + path(f'M{cx-rx} {cy+ry*.2}L{cx+rx*.3} {cy-ry}H{cx+rx*.75}L{cx-rx} {cy+ry}Z', '#fff', o=.4) + path(f'M{cx-rx*.2} {cy+ry}L{cx+rx} {cy-ry*.35}V{cy-ry*.12}L{cx+rx*.1} {cy+ry}Z', '#fff', o=.3) + '</g>'
def scene():
    a = Art(400, 820, 3)
    pat = a.tile(56, 64, at(14, 22, line('M0 10Q-1 0 0 -8', '#E9A58F', 1) + at(0, 4, leaf(9, 2.6, '#E9A58F', '#E9A58F'), r=52) + at(0, 7, leaf(9, 2.6, '#E9A58F', '#E9A58F'), r=-52) + circ(0, -9, 2.6, '#F0B09C')) + at(42, 54, line('M0 10Q-1 0 0 -8', '#E9A58F', 1) + at(0, 4, leaf(9, 2.6, '#E9A58F', '#E9A58F'), r=52) + circ(0, -9, 2.6, '#F0B09C')))
    a.add(rect(0, 0, 400, 520, a.lin('#FFE4D3', '#FBCDB6')), rect(0, 214, 400, 306, pat, o=.42), path('M-10 470L170 0H330L70 520H-10Z', '#FFF6EC', o=.4))   # window light on the wall
    a.add(rect(0, 700, 400, 120, a.lin('#E6A48E', '#C97E6B')))
    a.add(rect(66, 462, 12, 42, W2), rect(322, 462, 12, 42, W2), rect(72, 392, 8, 90, W2, 3), rect(320, 392, 8, 90, W2, 3), at(76, 388, circ(0, 0, 7, W1)), at(324, 388, circ(0, 0, 7, W1)))
    a.add(mirror(a, 200, 358, 104, 126), g('mglow', at(200, 350, glow(a, 170, '#FFF3DC', .95))))
    a.add(at(172, 474, g('reflect', bunch(a, .62)), 1, 0, -1))
    # table: top, frieze, legs
    a.add(rect(40, 504, 320, 176, a.lin(W2, W3)), path('M52 676L62 820H88L92 676Z', W2), path('M348 676L338 820H312L308 676Z', W2), path('M92 680H308Q300 706 200 706Q100 706 92 680Z', W3))
    a.add(rect(22, 486, 356, 9, '#CF7F6B', 4), rect(18, 493, 364, 17, a.lin(W1, W2), 5), grain(a, 24, 494, 350, 14, 2), rect(40, 510, 320, 8, '#3A1014', o=.35))
    a.add(at(92, 488, shadow(40, 5)), at(92, 488, bunch(a, 1.0)), at(306, 488, shadow(40, 5)), at(306, 488, teacup(a)), at(238, 488, shadow(22, 4)), at(238, 488, bottle(a, .9)))
    a.add(g('low', front(a, 56, 626, 288, 46), pull(a, 124, 648, .62), pull(a, 276, 648, .62)))
    # the drawer: inside, letters, front
    x, y, w, h = 56, 524, 288, 92
    a.add(rect(x, y, w, h, '#2E0D12', 4))
    a.add(g('inside', path(f'M{x+8} {y}H{x+w-8}L{x+w} {y+h}H{x}Z', a.lin('#5E2A26', '#E9B79E')), rect(x, y, w, 26, a.lin(('#1E070B', 0, .75), ('#1E070B', 1, 0)))))
    L = (('ml m1', 104, 74, 52, '#FBE3CF', 0, -13), ('ml m2', 296, 76, 52, '#F6C9BC', 1, 12), ('ml m3', 158, 74, 0, '', 9, -5), ('ml m4', 246, 80, 56, '#FFF3E2', 2, 6), ('ml m5', 200, 84, 58, '#F9D7A8', 1, -2))
    a.add(f'<g clip-path="{a.clip(rect(0, 0, 400, y + h, "#fff"))}">', *(g(c, at(cx, y + h + 2, drawing(a) if k == 9 else letter(a, lw, lh, col, k), r=rot)) for c, cx, lw, lh, col, k, rot in L), '</g>')
    a.add(g('drawer', rect(x + 2, y + h - 2, w - 4, 14, a.lin(('#1E070B', 0, .5), ('#1E070B', 1, 0))), front(a, x, y, w, h), pull(a, 200, y + h / 2)))
    a.save(OUT + 'scene.svg')
def cover():
    a = Art(400, 480, 11); BG = '#FFEFE4'
    a.add(rect(0, 0, 400, 480, a.lin(('#FBD0BB', 0), ('#FFE3D2', .5), (BG, .86))), path('M-10 300L120 0H290L40 400H-10Z', '#FFF8F0', o=.5))
    a.add(ell(200, 404, 186, 22, '#D99A84', o=.35), ell(200, 392, 182, 34, a.lin('#C67462', '#7C3530')), ell(200, 385, 172, 28, a.lin('#A65546', '#C67462')), ell(200, 385, 160, 24, 'none', stroke='#E3A08C', sw=1.2, o=.7))
    a.add(line('M26 384Q2 380 14 398M374 384Q398 380 386 398', '#D9A24E', 6))
    a.add(at(84, 330, letter(a, 100, 70, '#F6C9BC', 0), r=-16), at(148, 376, bunch(a, 1.72)), at(300, 388, teacup(a, 1.45)))
    a.add(at(218, 402, letter(a, 104, 70, '#FFF6EA', 1), r=-7), at(94, 404, carnation(a, 17, RS), r=-70), line('M88 405Q56 408 38 400', '#6E9163', 2.4))
    a.add(at(262, 210, drawing(a, 84, 104), r=9), circ(272, 113, 4.6, '#C8485F'), circ(270.6, 111.4, 1.4, '#fff'))
    a.save(OUT + 'cover.svg')
scene(); cover()
a = Art(240, 40); a.add(line('M10 24H84M156 24H230', '#C98A74', 1.3), at(120, 36, letter(a, 40, 28, '#FFFDF8', 1)), rect(100, 8, 40, 28, 'none', 3, stroke='#C98A74', sw=1), at(74, 25, carnation(a, 10, PK), r=-90), at(166, 25, carnation(a, 10, PK), r=90)); a.save(OUT + 'divider.svg')
