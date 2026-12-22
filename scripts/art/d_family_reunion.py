"""Family reunion (family-reunion-001): a patchwork family tree with five little houses; every window lit is one branch come home."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/family-reunion-001/assets/')
BG = '#1D3B2F'; CR = '#FBF0D9'; BR = '#B5482E'; MU = '#EDB548'
GR = [('#4E8A4B', 'dot'), ('#6FA355', 'stripe'), ('#2F6B44', 'leaf'), ('#8DB565', 'check'), ('#3C7A52', 'plain'), ('#A9BF63', 'dot'), ('#5B9560', 'cross'), ('#C99A3C', 'dot')]
def fab(a, c, kind, k='#fff', s=12):   # a printed cotton
    base = rect(0, 0, s, s, c); o = .32
    art = dict(plain='', dot=circ(s*.25, s*.25, s*.11, k, o=o) + circ(s*.75, s*.75, s*.11, k, o=o), stripe=rect(0, 0, s*.28, s, k, o=o*.75), check=rect(0, 0, s/2, s, k, o=o*.55) + rect(0, 0, s, s/2, k, o=o*.55),
               cross=line(f'M{s/2} {s*.3}V{s*.7}M{s*.3} {s/2}H{s*.7}', k, 1.1, o=o*1.3), leaf=path(f'M{s*.2} {s*.8}Q{s*.2} {s*.2} {s*.8} {s*.2}Q{s*.8} {s*.8} {s*.2} {s*.8}Z', k, o=o*.7))[kind]
    return a.tile(s, s, base + art)
def st(d, c=CR, w=1.3, o=.75): return line(d, c, w, dash='4 3.4', o=o)
def hexp(r): return 'M' + 'L'.join('%.1f %.1f' % pt(r, 30 + i*60) for i in range(6)) + 'Z'
def hexa(a, i, r=19): c, k = GR[i % len(GR)]; return a.sym(path(hexp(r), fab(a, c, k), stroke='#1F4A33', sw=1.6, join='round') + path(hexp(r - 4), 'none', stroke=CR, sw=1, dash='3 2.8', o=.6))
def thing(k):   # what stands in each window, as a shape against the light
    d = '#5A2A1A'
    return dict(pot=path('M-7 0L-9 -9H9L7 0Z', d) + at(0, -9, ring(5, 0, leaf(14, 4, d, d), -160, 90) if False else ''.join(at(0, 0, leaf(14, 3.6, d, d), r=r) for r in (-55, -25, 5, 32, 60))),
        kettle=path('M-9 0Q-13 -12 0 -14Q13 -12 9 0Z', d) + line('M-7 -12Q0 -25 7 -12', d, 2.2) + path('M9 -6L18 -13L15 -4L9 0Z', d) + circ(0, -15, 2, d),
        cat=path('M-8 0C-11 -11 -6 -15 -5 -16L-6 -24L-2 -20H2L6 -24L5 -16C8 -12 9 -5 8 0Z', d) + line('M8 -2Q18 -2 14 -13', d, 2.4),
        books=rect(-14, -5, 28, 5, d, 1) + rect(-11, -10, 24, 4.4, d, 1) + rect(-13, -15, 22, 4.4, d, 1) + circ(2, -20, 4, d),
        radio=rect(-14, -16, 28, 16, d, 3) + circ(-5, -8, 4.6, '#FFD36B') + rect(3, -12, 8, 2, '#FFD36B') + rect(3, -7, 8, 2, '#FFD36B') + line('M8 -16L15 -26', d, 1.6))[k]
def house(a, i, wall, kw, roof, kr, obj, w=78):   # stands on (0,0)
    h = 50; o = line(f'M{-w*.36} 4L-4 30M{w*.36} 4L4 30', '#5B3A22', 5)
    o += rect(-w/2, -h, w, h, fab(a, wall, kw)) + rect(w/2 - 12, -h, 12, h, '#2a1208', o=.16) + st(f'M{-w/2+4} -3H{w/2-4}M{-w/2+4} -3V{-h+4}M{w/2-4} -3V{-h+4}')
    o += rect(w*.22, -h - 34, 10, 22, BR) + rect(w*.22 - 2, -h - 36, 14, 5, '#7C2D1B', 1)
    o += path(f'M{-w/2-9} {-h+4}L{-w*.3} {-h-26}H{w*.3}L{w/2+9} {-h+4}Z', fab(a, roof, kr), stroke='#4a1c10', sw=1, join='round') + st(f'M{-w/2-2} {-h}L{-w*.28} {-h-22}H{w*.28}L{w/2+2} {-h}Z')
    win = path('M-19 0V-22Q0 -38 19 -22V0Z', '%s')
    o += at(0, -8, path('M-23 3V-24Q0 -44 23 -24V3Z', CR) + win % '#2B3A35' + g('fr-lit', win % a.lin('#FFE9A3', '#FFB83F'), thing(obj)) + line('M0 -31V-24M-19 -20H19', CR, 1.6) + rect(-26, 0, 52, 5, '#7C2D1B', 1.5))
    o += rect(-w/2 - 8, 0, w + 16, 7, a.lin('#A8713F', '#6E4524'), 2) + ''.join(line(f'M{x} 1V6', '#54321A', 1) for x in range(int(-w/2), int(w/2), 13))
    return g(f'fr-h h{i}', circ(0, -30, 50, '#fff', fo=0) + g('fr-lit', at(0, -28, glow(a, 70, '#FFD36B', .95))) + o + g('fr-lit', at(0, -26, glow(a, 40, '#FFD36B', .28))), tap=True)
def scallop_hill(a, d, c, k, s): return path(d, fab(a, c, k, s=s))
def suitcase(a, w, h, c, k, b='#6E4524'): return line(f'M{-w*.16} {-h}V{-h-8}H{w*.16}V{-h}', b, 3.4) + rect(-w/2, -h, w, h, fab(a, c, k), 5, stroke='#3a1c10', sw=1) + rect(-w*.34, -h, 6, h, b) + rect(w*.34 - 6, -h, 6, h, b) + rect(-w*.34 - 1, -h*.6, 8, 7, MU, 1) + rect(w*.34 - 7, -h*.6, 8, 7, MU, 1)
def lantern(a, h=44): return line(f'M0 {-h*.4}V0', '#3c2414', 1.2) + path(f'M{-h*.2} {h*.14}L0 0L{h*.2} {h*.14}Z', '#7C2D1B') + rect(-h*.18, h*.14, h*.36, h*.44, a.lin('#FFE9A3', '#FFB83F'), 3, stroke='#7C2D1B', sw=2) + line(f'M0 {h*.14}V{h*.58}', '#7C2D1B', 1.4) + rect(-h*.22, h*.56, h*.44, h*.09, '#7C2D1B', 2)
def sky(a, h):
    a.add(rect(0, 0, 400, h, a.lin('#17352F', '#23514A', '#3C6B57')), rect(0, 0, 400, h, a.tile(64, 64, line('M32 0L64 32L32 64L0 32Z', CR, 1, dash='4 4', o=.17))))
    for x, y, r in ((44, 70, 8), (352, 96, 9), (92, 196, 6), (318, 190, 6), (30, 236, 6), (372, 226, 7)): a.add(at(x, y, star5(r, MU, .85), r=x % 30 - 15))
def scene(a):
    sky(a, 820)
    a.add(scallop_hill(a, 'M0 606Q90 566 200 600T400 590V820H0Z', '#2E5B44', 'check', 26), st('M0 616Q90 576 200 610T400 600', o=.5))
    # trunk and branches
    b = a.lin('#8A5932', '#6B4024', '#4E2C17', a=0)
    for d, w in (('M196 560Q170 500 96 476', 24), ('M206 560Q236 500 306 476', 24), ('M200 540Q196 430 200 340', 30), ('M190 620Q160 590 104 590', 20), ('M210 630Q250 600 300 600', 20)): a.add(line(d, '#6B4024', w), line(d, '#8A5932', w*.45))
    a.add(path('M150 716Q178 676 172 610Q168 540 184 500H216Q232 540 228 610Q222 676 252 716Q226 706 200 712Q174 706 150 716Z', b))
    # canopy of hexagon patches
    blobs = ((200, 322, 158, 98), (92, 402, 92, 74), (308, 402, 92, 74), (200, 440, 110, 52)); r = 19; n = 0
    for row in range(18):
        for col in range(-1, 14):
            x, y = col*r*1.732 + (row % 2)*r*.866, 222 + row*r*1.5
            if any(((x-cx)/rx)**2 + ((y-cy)/ry)**2 < 1 for cx, cy, rx, ry in blobs): n += 1; a.add(at(x, y, hexa(a, (col*3 + row*5 + (row*col) % 3) % 8, r)))
    a.add(g('fr-warm', at(200, 420, glow(a, 260, '#FFC85A', .5))))
    # door in the trunk
    a.add(at(200, 704, path('M-20 0V-44Q0 -66 20 -44V0Z', '#3A1D0F') + g('fr-lit2', path('M-16 0V-43Q0 -60 16 -43V0Z', a.lin('#FFE9A3', '#FFB83F'))) + g('fr-door', path('M-16 0V-43Q0 -60 16 -43V0Z', fab(a, BR, 'stripe')) + circ(10, -22, 2.4, MU) + st('M-12 -2V-42Q0 -54 12 -42V-2'))))
    # one string of lights through every house
    pts = [(28, 500), (92, 352), (200, 262), (308, 352), (374, 500)]
    # ground quilt
    P = [('#B5482E', 'dot'), ('#EDB548', 'check'), ('#4E8A4B', 'leaf'), ('#FBF0D9', 'cross'), ('#8C3A26', 'stripe'), ('#6FA355', 'plain')]
    clip = a.clip(path('M0 726Q110 690 200 704T400 716V820H0Z', '#000')); q = ''
    for j in range(5):
        for i in range(12): c, k = P[(i*2 + j*3 + i*j % 2) % 6]; q += at(i*38 - 24, 676 + j*38, rect(0, 0, 38, 38, fab(a, c, k, '#5A2A1A' if c in ('#FBF0D9', '#EDB548') else '#fff')) + a.sym(st('M4 4H34V34H4Z', o=.6)))
    a.add(f'<g clip-path="{clip}">{q}</g>', g('fr-path', path('M184 704H216L262 820H138Z', a.lin(('#FFE08A', 0, .85), ('#FFE08A', 1, 0)))))
    a.add(at(94, 726, shadow(56, 8, .3)), at(84, 724, suitcase(a, 76, 46, '#8C3A26', 'plain')), at(88, 678, suitcase(a, 56, 32, '#EDB548', 'check')))
    a.add(g('fr-swing', line('M306 604V700M342 604V700', '#D9B57A', 2.4), rect(296, 698, 56, 8, '#A8713F', 2), rect(302, 690, 44, 8, fab(a, BR, 'dot'), 3)))
    for i, (x, y, *k) in enumerate(((200, 372, BR, 'dot', '#7C2D1B', 'stripe', 'radio'), (84, 462, MU, 'check', BR, 'plain', 'pot'), (316, 462, '#F0DFC0', 'cross', '#5B7F3C', 'dot', 'cat'), (88, 590, '#D9774A', 'stripe', '#E9C46A', 'dot', 'kettle'), (312, 596, '#C7D08A', 'leaf', '#8C3A26', 'cross', 'books'))): a.add(at(x, y, house(a, i, *k)))
    seg = [(200, 286, 84, 376, 14), (200, 286, 316, 376, 14), (84, 376, 88, 504, 0), (316, 376, 312, 510, 0), (88, 540, 312, 546, 34)]
    def run(x1, y1, x2, y2, s, n): return line(f'M{x1} {y1}Q{(x1+x2)/2} {(y1+y2)/2+s*2} {x2} {y2}', '#F6DFA6', 1.6) + garland(a, x1, y1, x2, y2, s, n, lambda i: at(0, 6, a.sym(glow(a, 15, '#FFE08A', .8) + circ(0, 0, 4, '#FFF3C4'))))
    a.add(g('fr-s s1', run(200, 292, 40, 386, 18, 8), run(200, 292, 360, 386, 18, 8)), g('fr-s s2', run(40, 420, 40, 512, 0, 3), run(360, 420, 360, 516, 0, 3)), g('fr-s s3', run(130, 552, 270, 556, 22, 7)))
def flower(a, r, cs): return path(hexp(r), fab(a, cs[0], 'dot')) + ''.join(at(*pt(r*1.732, i*60), path(hexp(r), fab(a, cs[1 + i % 2], 'dot' if i % 2 else 'plain'), stroke=CR, sw=1)) for i in range(6)) + path(hexp(r*.75), 'none', stroke=CR, sw=1, dash='3 2.6')
def cover(a):
    sky(a, 480); a.add(rect(0, 300, 400, 180, a.lin((BG, 0, 0), (BG, .8), (BG, 1))))
    a.add(line('M-10 74Q200 106 410 74', '#D9B57A', 3), at(200, 250, glow(a, 230, '#FFC85A', .35)))
    S = 84; x0, y0 = 200 - S*1.5, 112
    q = rect(-S*1.5 - 20, -20, S*3 + 40, S*3 + 40, fab(a, BR, 'dot'), 4) + st(f'M{-S*1.5-12} -12H{S*1.5+12}V{S*3+12}H{-S*1.5-12}Z', w=1.8) + rect(-S*1.5 - 5, -5, S*3 + 10, S*3 + 10, MU)
    def hb(w, k, r, kr, obj): return at(0, 22, house(a, 9, w, k, r, kr, obj).replace(' data-tap=""', ''), s=.66) 
    B = [('#EFE0BF', 'cross', at(0, 26, tree(a, 62))), ('#2F6B44', 'dot', hb('#EDB548', 'check', BR, 'plain', 'pot')), ('#F3D9A0', 'plain', flower(a, 13, (MU, BR, '#4E8A4B'))),
         ('#D9774A', 'stripe', hb('#F0DFC0', 'cross', '#2F6B44', 'dot', 'cat')), (CR, 'plain', path('M0 28C-46 -2 -26 -36 0 -13C26 -36 46 -2 0 28Z', fab(a, BR, 'check')) + st('M0 20C-34 -3 -20 -26 0 -6C20 -26 34 -3 0 20Z')), ('#6FA355', 'leaf', hb(BR, 'dot', '#F3D9A0', 'stripe', 'radio')),
         ('#F3D9A0', 'plain', ring(8, 0, petal(33, 9, fab(a, '#2F6B44', 'plain'))) + ring(8, 0, petal(20, 5, MU), 22) + circ(0, 0, 6, BR)), ('#EDB548', 'check', hb('#D9774A', 'stripe', '#5B2A1A', 'dot', 'kettle')), ('#2F6B44', 'cross', at(0, 28, suitcase(a, 56, 38, '#D9774A', 'plain', '#5B2A1A')))]
    for i, (c, k, art) in enumerate(B): q += at((i % 3 - 1)*S, (i//3)*S + S/2, rect(-S/2 + 1.5, -S/2 + 1.5, S - 3, S - 3, fab(a, c, k, '#8C3A26' if c in ('#EFE0BF', '#EDB548') else '#fff')) + st(f'M{-S/2+6} {-S/2+6}H{S/2-6}V{S/2-6}H{-S/2+6}Z', '#8C3A26' if c in (CR, '#EFE0BF', '#F3D9A0', '#EDB548') else CR) + art)
    a.add(at(206, y0 + 8, rect(-S*1.5 - 20, -20, S*3 + 40, S*3 + 40, '#0c1d17', 4, o=.4)), at(200, y0, q))
    for x in (76, 158, 242, 324): a.add(at(x, 92, rect(-3.5, -14, 7, 28, '#E2B574', 2) + rect(-3.5, -2, 7, 3, '#8A5932')))
    for x, y in ((28, 90), (372, 90)): a.add(at(x, y + 40, glow(a, 62, '#FFD36B', .7)), at(x, y, lantern(a, 66)))
for n, f, h in (('scene', scene, 820), ('cover', cover, 480)): a = Art(400, h); f(a); a.save(OUT + n + '.svg')
a = Art(240, 40); a.add(st('M6 22H80M160 22H234', '#EDB548', 1.8, 1), *(at(x, 21, path(hexp(11), fab(a, c, k), stroke=CR, sw=1)) for x, c, k in ((101, '#4E8A4B', 'dot'), (120, BR, 'check'), (139, '#C99A3C', 'stripe')))); a.save(OUT + 'divider.svg')
