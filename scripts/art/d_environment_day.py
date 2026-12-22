"""Environment Day (environment-day-001): the ground cut open; hold to rain on a seed until it is a tree full of birds. Cut recycled paper."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/environment-day-001/assets/')
def paper(a, W, H, n=150, c=('#5B3A20', '#FFFFFF', '#3C6E47')):   # flecks and fibres of recycled paper
    r = a.rng; return g('fleck', *(line(f'M{r.uniform(0,W):.0f} {r.uniform(0,H):.0f}q{r.uniform(-5,5):.0f} {r.uniform(-4,4):.0f} {r.uniform(-9,9):.0f} {r.uniform(-7,7):.0f}', r.choice(c), .9, o=.24) for _ in range(n)))
def soil(a, W, y, H):   # four torn-paper layers, each with its own life
    r = a.rng; o = ''
    for i, (dy, c, e) in enumerate(((0, '#7A4A28', '#9A6338'), (74, '#A4643A', '#C08050'), (150, '#C98B55', '#E0AC78'), (222, '#8E8F86', '#B4B5AA'))):
        n = int(W / 25); d = ''.join(f'L{W*k/n:.0f} {y+dy+(r.uniform(-5,5) if i else r.uniform(-2.5,2.5)):.1f}' for k in range(n + 1)); o += path(f'M0 {y+dy+8}{d}V{H}H0Z', e, t='translate(0 -4)') + path(f'M0 {y+dy+8}{d}V{H}H0Z', c)
    k = W / 400
    o += ''.join(ell(r.uniform(0, W), y + r.uniform(84, 142), r.uniform(3, 9), r.uniform(2.5, 6), r.choice(('#8A5230', '#D9A877', '#7D7E78'))) for _ in range(int(20 * k)))
    o += ''.join(ell(r.uniform(0, W), y + r.uniform(236, 330), r.uniform(9, 24), r.uniform(6, 13), r.choice(('#A6A79C', '#777970', '#C3C4B8'))) for _ in range(int(20 * k))) + ''.join(circ(r.uniform(0, W), y + r.uniform(160, 216), r.uniform(1, 2.4), '#A86E3C') for _ in range(int(40 * k)))
    return o
def worm(c='#E98F86'): return line('M-20 2C-12 -9 -5 9 3 0S16 -6 21 1', c, 6) + line('M-3 4l2 -5M2 3l1 -5', '#C86B63', 1.4) + circ(20, 0, .9, '#5B2A20')
def beetle(): return line('M-6 -5L-10 -9M0 -6V-11M6 -5L10 -9M-6 5L-10 9M0 6V11M6 5L10 9', '#2A2320', 1.4) + ell(0, 0, 10, 7, '#D8452F') + circ(10, 0, 4, '#2A2320') + line('M-10 0H7', '#2A2320', 1.2) + ''.join(circ(x, y, 1.7, '#2A2320') for x, y in ((-4, -3), (2, -3), (-4, 3), (2, 3)))
def bird(b, w, k='#F0A22E'):   # small cut-paper bird, faces right, perched on (0,0)
    return line('M-2 0V-4M3 0V-4', '#5B3A20', 1.3) + path('M-24 -6L-10 -12C-8 -24 6 -28 14 -22C22 -16 18 -4 4 -3C-6 -2 -14 -5 -24 -6Z', b) + path('M-10 -12C-4 -20 6 -18 7 -10C2 -5 -8 -6 -16 -7Z', w) + path('M17 -19L25 -16L17 -13Z', k) + circ(12, -18, 1.6, '#1E2A22')
def leafy(a, W, H, c, n, seed, ls=11):   # a paper-cut crown: many flat leaves in a rounded cloud
    r = random.Random(seed); L = [a.sym(leaf(ls * 1.6, ls * .52, x, y)) for x, y in c]; o = ''
    P = sorted(((r.uniform(-1, 1), r.uniform(-1, 1)) for _ in range(n * 2)), key=lambda p: p[1]); P = [p for p in P if p[0] ** 2 + p[1] ** 2 < .84]
    for i, (x, y) in enumerate(P): o += at(x * W, y * H, L[min(len(L) - 1, int((y + 1) / 2 * len(L) + r.uniform(-.6, .6)) if (y + 1) / 2 * len(L) > .6 else 0)], r=r.uniform(-75, 75))
    return ell(0, 0, W * .93, H * .92, c[1][1]) + o
GR = (('#C6DE6B', '#8DB63C'), ('#97C754', '#5E9A3A'), ('#5FA94E', '#3A7D3C'), ('#3F8A47', '#25602F'))
def roots(l=1): return ''.join(line(d, '#E9C79A', w) for d, w in (('M0 0C2 40 -4 70 0 118', 6), ('M-1 22C-26 40 -50 42 -78 66', 4.4), ('M1 26C28 42 44 50 82 60', 4.4), ('M-1 60C-18 78 -30 92 -40 124', 3), ('M0 66C16 84 34 90 46 128', 3), ('M-46 48C-58 66 -66 78 -92 92', 2.4), ('M48 50C62 68 74 80 102 86', 2.4), ('M0 96C-6 118 -10 130 -6 150', 2.2), ('M-30 38C-36 52 -34 62 -46 78', 1.8), ('M34 46C40 60 38 72 50 84', 1.8)))
def trunk(a, h, w): return path(f'M{-w} 4C{-w*.45} {-h*.14} {-w*.4} {-h*.4} {-w*.34} {-h*.62}L{-w*1.7} {-h*.98}L{-w*1.35} {-h}L{-w*.1} {-h*.74}L{w*.1} {-h*1.06}L{w*.5} {-h*1.05}L{w*.36} {-h*.72}L{w*1.6} {-h*.94}L{w*1.9} {-h*.91}L{w*.44} {-h*.58}C{w*.42} {-h*.36} {w*.5} {-h*.14} {w} 4Z', a.lin('#9A6338', '#7A4A28', '#5B3A20', a=0)) + line(f'M{-w*.12} -8C{-w*.05} {-h*.2} {-w*.16} {-h*.36} {-w*.06} {-h*.56}M{w*.2} -10C{w*.12} {-h*.16} {w*.24} {-h*.3} {w*.12} {-h*.5}', '#5B3A20', 1.4, o=.6)
def tree_full(a, s=1): return at(0, 0, a.sym(path('M-20 2C-10 10 -5 16 -3 34H3C5 16 10 10 20 2Z', '#D9B07C') + trunk(a, 180, 23) + at(-70, -168, leafy(a, 62, 50, GR, 70, 3)) + at(72, -160, leafy(a, 62, 50, GR, 70, 4)) + at(0, -214, leafy(a, 84, 62, GR, 120, 5)) + at(0, -148, leafy(a, 58, 30, GR[1:], 44, 6))), s=s)
def grass(a, W, y, n, cs=('#5FA94E', '#8DB63C', '#3F8A47')): r = a.rng; b = [a.sym(line(f'M-4 0Q-5 -7 -8 -12M0 0V-15M4 0Q5 -7 9 -11', c, 2.2)) for c in cs]; return ''.join(at(r.uniform(0, W), y, b[i % 3], s=round(r.uniform(.7, 1.3), 2)) for i in range(n))
def raincloud(a): return ''.join(ell(x, y, rx, ry, '#FFFFFF') for x, y, rx, ry in ((-52, 4, 36, 25), (-14, -14, 44, 38), (32, -6, 38, 30), (62, 8, 28, 19), (0, 14, 84, 16))) + path('M-84 14C-40 26 40 26 88 12C80 32 -76 32 -84 14Z', '#BFD9E2')
def drop(s=1): return path(f'M0 {-9*s}C{5*s} {-2*s} {5.5*s} {5*s} 0 {5.5*s}C{-5.5*s} {5*s} {-5*s} {-2*s} 0 {-9*s}Z', '#3C93BE')
def scene(a):
    G = 512; a.add(rect(0, 0, 400, 820, a.lin('#BFE3E6', '#E4F2DC')), at(0, 0, hills(400, 470, 60, '#B5D9A4', 3, 120)), at(0, 0, hills(400, 498, 46, '#93C67C', 2, 60)))
    for x, s in ((34, .5), (366, .58)): a.add(at(x, 492, trunk(a, 120, 12) + at(0, -128, leafy(a, 52, 60, (('#B7DA8C', '#93C67C'), ('#9CCB78', '#6FAE62'), ('#7DB868', '#5A9A54')), 46, 8 + x)), s=s))
    a.add(soil(a, 400, G, 820), grass(a, 400, G + 1, 46))
    a.add(at(66, 632, worm(), r=-8), at(336, 566, beetle(), r=-25), at(338, 648, worm('#D97F8C'), r=170))
    a.add(at(70, 720, ring(9, 0, path('M0 -5Q9 -10 18 -4', 'none', stroke='#F2EFDF', sw=2.4)) + circ(0, 0, 5, '#F2EFDF')), at(334, 712, path('M-15 10C-18 -14 14 -18 16 2C17 14 0 16 -2 5C-3 -3 7 -4 7 2', 'none', stroke='#F2EFDF', sw=3.4, cap='round')))
    a.add(at(200, G + 26, circ(0, 0, 60, '#fff', fo=0)))
    a.add(at(200, G + 22, g('roots', roots())))
    a.add(g('seed', at(200, G + 34, ell(0, 0, 21, 27, '#5B3417', o=.75) + path('M0 -17C14 -12 15 12 0 17C-15 12 -14 -12 0 -17Z', a.rad('#F6D28A', '#D99A3C', '#A8661F', cx=.38, cy=.3, r=.9)) + line('M0 -14C6 -4 6 6 0 14', '#A8661F', 1.4) + ell(-5, -5, 2.4, 5, '#FFF3CF', o=.8))))
    a.add(at(200, G + 4, g('sprout', path('M-2.500 22C-3 0 2 -20 -2 -58H3C6 -20 3 0 2.500 22Z', '#7DB53F') + at(0, -56, leaf(40, 13, '#A9D65B', '#6FA935'), r=-58) + at(0, -56, leaf(40, 13, '#97C754', '#5E9A3A'), r=56) + at(1, -28, leaf(22, 7, '#A9D65B', '#6FA935'), r=62))))
    a.add(at(200, G + 6, g('tree', tree_full(a, .98))))
    a.add(*(g(f'bd b{i}', at(x, y, b, sx=sx, s=1.05)) for i, (x, y, b, sx) in enumerate(((118, 322, bird('#1F78A8', '#6FB7D8'), 1), (284, 318, bird('#D8452F', '#F29A5C'), -1), (188, 286, bird('#7A5BC4', '#C9B4F0', '#F0B23A'), 1), (252, 416, bird('#F0B23A', '#8A5A1E', '#D8452F'), -1)))))
    a.add(at(158, G - 1, g('fl f0', at(0, 0, line('M0 0V-22', '#3F8A47', 2.2) + at(0, -24, ring(7, 0, petal(10, 4, '#F29A1C')) + circ(0, 0, 3.4, '#8A3D16'))))), at(258, G, g('fl f1', line('M0 0V-17', '#3F8A47', 2.2) + at(0, -19, ring(6, 0, petal(9, 4, '#E8508A')) + circ(0, 0, 3, '#FFE08A')))), at(96, G, g('fl f0', line('M0 0V-15', '#3F8A47', 2.2) + at(0, -17, ring(6, 0, petal(8, 3.6, '#fff')) + circ(0, 0, 2.6, '#F2B632')))), at(312, G, g('fl f1', line('M0 0V-21', '#3F8A47', 2.2) + at(0, -23, ring(7, 0, petal(9, 3.6, '#7A5BC4')) + circ(0, 0, 3, '#FFE08A')))))
    a.add(g('cl', at(200, 262, raincloud(a))), g('rain', *(g(f'dr d{i%6}', at(x, y, drop())) for i, (x, y) in enumerate((x, 312 + (i * 47) % 150) for i, x in enumerate(range(136, 268, 10))))))
    a.add(paper(a, 400, 820))
def cover(a, W=400, H=820, wide=False):   # the grown tree, the sky left quiet for the words, the soil below
    G = 720 if not wide else 726; bg = '#E4F2DC'
    a.add(rect(0, 0, W, H, bg)); S = 1440 / 400 if wide else 1
    a.add(at(0, 0, hills(W, G - 20, 60, '#CBE5B9', 3 if not wide else 5, 120)), soil(a, W, G, H), grass(a, W, G + 1, 34 if not wide else 120))
    if wide:
        for x, s in ((250, 1.72), (1206, 1.6)): a.add(at(x, G + 28, roots(), s=1.0), at(x, G + 6, tree_full(a, s)))
        a.add(at(150, 372, bird('#1F78A8', '#6FB7D8'), s=1.8), at(372, 318, bird('#D8452F', '#F29A5C'), s=1.7, sx=-1), at(1102, 392, bird('#F0B23A', '#8A5A1E', '#D8452F'), s=1.7), at(1290, 336, bird('#1F78A8', '#6FB7D8'), s=1.6, sx=-1))
        for x, s in ((486, .34), (590, .22), (986, .3), (880, .2)): a.add(at(x, G + 2, tree_full(a, s)))
        a.add(at(620, 800, worm(), s=1.2), at(860, 770, beetle(), s=1.2, r=-20)); xs = (470, 560, 650, 760, 840, 930, 40, 1400, 1030)
    else:
        a.add(at(200, G + 14, roots(), s=.62), at(200, G + 6, tree_full(a, .86))); a.add(at(56, G + 3, tree_full(a, .3)), at(352, G + 3, tree_full(a, .36)))
        a.add(at(116, 540, bird('#1F78A8', '#6FB7D8')), at(288, 552, bird('#D8452F', '#F29A5C'), sx=-1), at(196, 482, bird('#F0B23A', '#8A5A1E', '#D8452F')), at(84, 768, worm(), r=-8), at(322, 760, beetle(), r=-20)); xs = (22, 98, 132, 262, 300, 386)
        for x, y, s in ((36, 60, .5), (366, 96, .42)): a.add(at(x, y, raincloud(a), s=s))
    for i, x in enumerate(xs): c = ('#F29A1C', '#E8508A', '#7A5BC4', '#FFFFFF')[i % 4]; a.add(at(x, G, line('M0 0V-20', '#3F8A47', 2.2) + at(0, -22, ring(7, 0, petal(10, 4, c)) + circ(0, 0, 3.2, '#F2B632' if c != '#F29A1C' else '#8A3D16')), s=1.4 if wide else 1))
    a.add(paper(a, W, H, 90 if not wide else 220))
a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg')
a = Art(400, 820, 11); cover(a); a.save(OUT + 'cover.svg')
a = Art(1440, 900, 11); cover(a, 1440, 900, True); a.save(OUT + 'wide.svg')
a = Art(240, 52); a.add(path('M20 38Q60 33 120 37T220 38L214 44Q120 50 26 44Z', '#7A4A28'), at(60, 38, at(0, 4, ell(0, 0, 5, 6, '#D99A3C'))), at(100, 38, line('M0 0V-12', '#6FA935', 2) + at(0, -11, leaf(11, 4, '#A9D65B', '#6FA935'), r=-55) + at(0, -11, leaf(11, 4, '#97C754', '#5E9A3A'), r=55)), at(140, 38, line('M0 0V-22', '#6FA935', 2.4) + ''.join(at(0, y, leaf(13, 4.6, '#97C754', '#5E9A3A'), r=r) for y, r in ((-21, 0), (-18, 55), (-18, -55), (-9, 60), (-9, -60)))), at(184, 38, rect(-2, -16, 4, 16, '#7A4A28') + circ(0, -22, 13, '#5FA94E') + circ(-5, -26, 7, '#97C754'))); a.save(OUT + 'divider.svg')
