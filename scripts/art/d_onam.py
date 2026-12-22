"""Onam (onam-001): a ten-ring pookalam laid flower by flower in a Kerala courtyard, a chundan vallam on the backwater behind,
and for the page a sadya on a banana leaf over kasavu cloth."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/onam-001/assets/')
GOLD, DG = '#C99A2E', '#8A6312'
def band(a, r0, r1, cs, n, w, seed, base):   # one ring of loose petals between two radii
    r = random.Random(seed); l = (r1 - r0); syms = [a.sym(petal(l * .62, w, c, stroke='#00000022'.replace('22', ''), sw=0) if 0 else petal(l * .62, w, c)) for c in cs]; o = circ(0, 0, r1, base)
    for row, q in ((0, .98), (1, .66), (2, .34)):
        m = int(n * (r0 + l * q) / r1) + 1
        for i in range(m): x, y = pt(r0 + l * q - l * .3, i * 360 / m + row * 5 + r.uniform(-1.5, 1.5)); o += at(x, y, r.choice(syms), r=i * 360 / m + row * 5 + 90 + r.uniform(-14, 14))
    return o
def pook(a, R=160, cls=True):   # ten rings, drawn from the outside in; every ring is its own group
    ks = [1, .9, .8, .7, .6, .5, .41, .32, .22, .12]; rr = [k * R for k in ks] + [0]; out = []
    def sc(r, n, c, k=.17): return ring(n, r, ell(0, 0, r * k, r * k * .8, c))
    mg = a.sym(marigold(a, R * .056)); my = a.sym(marigold(a, R * .05, ('#FFE96B', '#FFCF2E', '#D99A0E'))); vd = a.sym(circ(0, 0, R * .03, '#8E1A66') + ring(7, R * .018, circ(0, 0, R * .013, '#D94BA6'))); th = a.sym(ring(5, 0, petal(R * .05, R * .018, '#FFFFFF')) + circ(0, 0, R * .009, '#E9D36B')); ch = a.sym(ring(4, 0, petal(R * .036, R * .017, '#F0392B')) + circ(0, 0, R * .007, '#FFB03A'))
    out.append(ring(40, rr[0] - R * .035, mg) + circ(0, 0, rr[0] - R * .05, '#D9731A'))                                                    # 10 marigold
    out.append(band(a, rr[2], rr[1], ('#FFFFFF', '#F4F6EA', '#E6EDD8'), 84, R * .03, 2, '#DDE6CC'))                                            # 9 white petals
    out.append(circ(0, 0, rr[2], '#3E8E41') + ring(48, rr[3], at(0, 0, leaf(R * .11, R * .03, '#5FAE4A', '#2C6B34')), 0) + ring(48, rr[3] - R * .04, leaf(R * .1, R * .028, '#3E8E41', '#245E2B'), 3.7))   # 8 leaves
    out.append(band(a, rr[4], rr[3], ('#F0459A', '#D92A80', '#FF7DB8'), 62, R * .032, 4, '#B71C69'))                                           # 7 rose
    out.append(circ(0, 0, rr[4], '#E7B90F') + ring(34, rr[4] - R * .035, my) + ring(28, rr[4] - R * .095, my, 5))                             # 6 yellow
    out.append(path('M' + 'L'.join('%.1f %.1f' % pt(rr[5] * (1.13 if i % 2 == 0 else .84), i * 18 - 90) for i in range(20)) + 'Z', '#5B2A9A') + ring(10, rr[5] * .80, at(0, 0, petal(R * .15, R * .045, '#7E4BC4')) + at(0, 0, petal(R * .11, R * .026, '#A884E0')))+ circ(0, 0, rr[5] * .84, '#6B35AE'))   # 5 a ten-pointed star
    out.append(circ(0, 0, rr[6], '#C2521A') + band(a, rr[7], rr[6], ('#FF9A2E', '#F47A14', '#FFB85C'), 46, R * .026, 6, '#C2521A'))              # 4 orange
    out.append(circ(0, 0, rr[7], '#fff') + ring(26, rr[7] - R * .035, th) + ring(20, rr[7] - R * .085, th, 6))                                 # 3 thumba
    out.append(circ(0, 0, rr[8], '#A81E16') + ring(24, rr[8] - R * .022, ch) + ring(18, rr[8] - R * .062, ch, 6))                            # 2 chethi
    out.append(circ(0, 0, rr[9], '#8E1A66') + ring(12, rr[9] - R * .02, vd) + ring(7, rr[9] * .45, vd) + vd)                                 # 1 vadamalli
    return ''.join(g(f'on-r r{9-i}', x) if cls else x for i, x in enumerate(out))
def vilakku(a, h=130, lit=True):   # nilavilakku, the standing Kerala lamp
    b = a.lin('#7A4C0E', '#FCE28A', '#C98B22', '#6B430C', a=0); o = ell(0, 2, h * .3, h * .05, '#071a14', o=.5) + path(f'M{-h*.24} 0C{-h*.23} {-h*.06} {-h*.1} {-h*.08} {-h*.035} {-h*.17}H{h*.035}C{h*.1} {-h*.08} {h*.23} {-h*.06} {h*.24} 0Z', b) + rect(-h * .024, -h * .74, h * .048, h * .6, b)
    for y, r in ((.2, .07), (.3, .042), (.44, .062), (.56, .042), (.66, .055)): o += ell(0, -h * y, h * r, h * .022, b)
    o += path(f'M{-h*.23} {-h*.77}Q0 {-h*.63} {h*.23} {-h*.77}Z', b) + ell(0, -h * .77, h * .23, h * .04, '#8A5A12') + ell(0, -h * .772, h * .19, h * .027, '#4a2a08') + path(f'M{-h*.03} {-h*.77}C{-h*.05} {-h*.86} {-h*.012} {-h*.88} 0 {-h}C{h*.012} {-h*.88} {h*.05} {-h*.86} {h*.03} {-h*.77}Z', b)
    return o + (g('flame', at(0, -h * .8, glow(a, h * .4, o=.6)), *(at(h * x, -h * .76, flame(h * .12)) for x in (-.2, -.09, .09, .2))) if lit else '')
def vallam(a, L=330):   # chundan vallam: low bow on the right, the stern rising high on the left
    hull = path(f'M{-L*.5} -62C{-L*.47} -30 {-L*.4} -6 {-L*.3} 0H{L*.36}Q{L*.46} -1 {L*.53} -9Q{L*.45} 11 {L*.34} 12H{-L*.3}C{-L*.44} 8 {-L*.5} -26 {-L*.525} -58Z', a.lin('#4A2A18', '#1E0F0A')) + line(f'M{-L*.505} -58C{-L*.475} -28 {-L*.41} -4 {-L*.3} 2H{L*.36}Q{L*.45} 1 {L*.52} -7', '#F2C14E', 2) + ''.join(circ(-L * (.497 - .012 * i), -50 + i * 11, 2.3, '#FCE28A') for i in range(4)) + path(f'M{-L*.525} -58q-7 -9 0 -16q9 4 8 13Z', '#D42B3A')
    man = a.sym(path('M-5 2C-6 -7 -4 -13 0 -14C5 -13 6 -6 6 2Z', '#6B3A20') + rect(-6, -2, 13, 5, '#FFFDF4', 2) + circ(2.5, -18, 3.7, '#5B2E18') + path('M-1.500 -19Q2 -25 6.300 -19.500Z'.replace('00', ''), '#FFFDF4') + line('M1 -11L11 -5', '#6B3A20', 3) + line('M7 -16L15 13', '#D9A24E', 1.8) + ell(15.5, 14, 2, 5, '#B9801C'))
    um = line('M0 0V-44', '#8A6312', 1.6) + path('M-20 -40Q-17 -56 0 -58Q17 -56 20 -40Q15 -36 10 -40Q5 -36 0 -40Q-5 -36 -10 -40Q-15 -36 -20 -40Z', '#D42B3A') + line('M-20 -40Q-17 -56 0 -58Q17 -56 20 -40', '#FFD75E', 1.6) + ''.join(circ(x, -36, 1.6, '#FFD75E') for x in (-15, -5, 5, 15)) + line('M0 -58V-63', '#FFD75E', 2)
    st = at(0, 0, path('M-5 2L-4 -14H5L6 2Z', '#FFFDF4') + path('M-5 -13C-6 -24 5 -26 6 -13Z', '#6B3A20') + circ(1, -28, 4, '#5B2E18') + line('M4 -21L12 -33', '#6B3A20', 3))
    return ''.join(at(-L * .27 + i * L * .037, 3, man) for i in range(17) if i != 8) + at(L * .026, 2, um) + at(-L * .34, -4, st) + hull + ''.join(line(f'M{-L*.3+i*46} 15q12 -5 24 0t18 0', '#fff', 1.8, o=.8) for i in range(6))
def poovatti(a, s=1):   # a small woven basket of flowers
    wv = a.tile(10, 8, rect(0, 0, 10, 8, '#C98F45') + rect(0, 0, 5, 4, '#EBC47E') + rect(5, 4, 5, 4, '#EBC47E'))
    fl = ''.join(at(x, y, f) for x, y, f in ((-20, -26, marigold(a, 9)), (18, -27, marigold(a, 9, ('#FFE96B', '#FFCF2E', '#D99A0E'))), (0, -34, hibiscus(a, 12)), (-8, -27, jasmine(a, 7)), (8, -26, rose(a, 8)), (-27, -23, jasmine(a, 6)), (27, -23, rose(a, 6))))
    return at(0, 0, ell(0, 2, 34, 6, '#071a14', o=.45) + fl + path('M-32 -24H32Q30 0 18 2H-18Q-30 0 -32 -24Z', wv, stroke='#8A5A22', sw=1) + line('M-32 -24H32', '#F2D59A', 4.5) + line('M-32 -24H32', '#A8652A', 4.5, dash='2 5'), s=s)
def scene(a):
    W, H = 400, 820
    a.add(rect(0, 0, W, 330, a.lin(('#8FD0BF', 0), ('#C6E8D3', .4), ('#FFF3CF', .8), ('#FFE3A0', 1))), at(200, 268, glow(a, 200, '#FFF6D0', .95)))
    r = random.Random(4); a.add(''.join(at(x, 292, palm(a, h, ('#6FB28E', '#4A9478'))) for x, h in ((96, 62), (128, 78), (158, 56), (246, 60), (282, 80), (312, 58))), hills(W, 294, 16, '#5FA688', 5, 14), rect(0, 292, W, 80, a.lin('#9FDCCB', '#3F9C8C', '#1F7168')), ''.join(line(f'M{r.uniform(0,380):.0f} {r.uniform(300,352):.0f}q8 -3 16 0t16 0', '#EFFFF4', 1.2, o=.6) for _ in range(16)))
    a.add(g('on-boat', at(196, 338, vallam(a, 300))))
    a.add(*(at(x, 366, palm(a, h, ('#2F8A54', '#14523A')), sx=s) for x, h, s in ((14, 146, 1), (388, 158, -1))))
    a.add(path('M0 358Q100 351 200 357T400 354V380H0Z', '#2C7A48'), rect(0, 370, W, 450, a.lin('#23463A', '#17332B', '#0E231D')))
    a.add(rect(0, 366, W, 5, '#FFFDF2'), rect(0, 371, W, 9, a.lin('#FCE28A', '#C99A2E')), rect(0, 382, W, 2, '#FCE28A'), ''.join(line(f'M{x} 384L{200+(x-200)*2.1:.0f} 820', '#0B1D18', 1.4, o=.5) for x in range(-40, 460, 60)), ''.join(line(f'M0 {y}H400', '#0B1D18', 1.4, o=.5) for y in (420, 474, 545, 635, 745)))
    a.add(at(200, 556, f'<g transform="scale(1 .82)">' + circ(0, 0, 184, a.rad(('#6FAE8E', .6, .35), ('#6FAE8E', 1, 0))) + g('on-chalk', *(circ(0, 0, 168 * k, 'none', stroke='#F4F1E0', sw=1.2, dash='2 5', o=.6) for k in (1, .9, .8, .7, .6, .5, .41, .32, .22, .12))) + pook(a, 168) + '</g>'))
    a.add(at(40, 476, vilakku(a, 112)), at(360, 476, vilakku(a, 112)), at(52, 742, poovatti(a, 1.1)), at(350, 746, poovatti(a, 1.1)))
def heap(rx, ry, c, fl, n, seed=1, s=3): r = random.Random(seed); return ell(1.5, 2.5, rx, ry, '#0d2f18', o=.4) + ell(0, 0, rx, ry, c[0]) + ell(-rx * .1, -ry * .15, rx * .74, ry * .68, c[1]) + ''.join((lambda x, y: at(rx * x, ry * y, rect(-s, -s * .4, s * 2, s * .8, r.choice(fl), 1), r=r.randint(0, 180)))(*pt(math.sqrt(r.random()) * .86, r.uniform(0, 360))) for _ in range(n))
def pappad(a, r=30): q = random.Random(2); return circ(1.5, 3, r, '#0d2f18', o=.4) + circ(0, 0, r, a.rad('#FFE9A6', '#F0BE55', cx=.4, cy=.35, r=.7), stroke='#D99A2E', sw=1) + ''.join((lambda x, y: circ(x, y, q.uniform(1.4, 4), '#FFF6D0', stroke='#DBA542', sw=.7))(*pt(q.uniform(0, r * .85), q.uniform(0, 360))) for _ in range(26))
def pot(a, r, c, top=''): return circ(2, 4, r, '#0d2f18', o=.4) + circ(0, 0, r, a.lin('#FCE28A', '#B8791F', '#7A4C0E', a=30)) + circ(0, 0, r * .84, '#7A4C0E') + circ(0, .5, r * .8, c) + top
def cover(a):
    W, H = 400, 480
    kas = a.tile(8, 8, line('M0 4H8M4 0V8', '#EFE6CC', .8))
    a.add(rect(0, 0, W, H, '#FFFDF6'), rect(0, 0, W, H, kas), at(200, -52, pook(a, 176, False)))
    a.add(path('M-10 144H410V154H-10ZM-10 158H410V160H-10Z', a.lin('#FCE28A', '#C99A2E', '#FCE28A', a=0)))
    L = []
    # leaf, narrow tip on the diner's left
    L.extend((path('M24 330C44 262 110 212 220 206C300 202 380 210 420 214V450C360 458 270 462 200 452C110 440 46 396 24 330Z', '#0d2f18', o=.25, t='translate(3 8)')))
    leafp = 'M20 326C40 256 108 208 220 202C300 198 380 206 420 210V446C360 454 270 458 200 448C108 436 42 394 20 326Z'
    L.extend((path(leafp, a.lin('#5FB85A', '#3C9447', '#2A7A3C', a=80)), path(leafp, a.tile(9, 9, line('M2 0L4 9', '#C9EDA6', .8, o=.4))), path('M12 326Q210 316 420 326V333Q210 324 12 328Z', '#B9E08E'), line('M20 326C40 256 108 208 220 202C300 198 380 206 420 210M420 446C360 454 270 458 200 448C108 436 42 394 20 326', '#1F6B36', 2)))
    L.extend((at(82, 290, heap(14, 10, ('#A8301C', '#D9472A'), ('#6B1410', '#FFB03A', '#3E6B2B'), 12, 3)), at(112, 262, heap(19, 15, ('#D9B22E', '#F2D259'), ('#8A6312', '#FFF0B0', '#5E8E3A'), 14, 4)), at(152, 242, heap(24, 17, ('#6B9A3A', '#8FBF4E'), ('#FFFFFF', '#E9F0C9', '#2F6B2B'), 26, 5)), at(200, 234, heap(26, 20, ('#E3D9A2', '#F4EDC4'), ('#F08A3A', '#5E8E3A', '#FFFFFF', '#C9A94A'), 24, 6, 4.4)), at(250, 232, heap(25, 18, ('#F1EBDA', '#FFFDF4'), ('#C9D9A0', '#A8432A', '#8FAE5E'), 14, 7, 4)), at(300, 234, heap(24, 18, ('#D43A6B', '#F06C96'), ('#FFFFFF', '#8E1A3F'), 14, 8)), at(346, 238, heap(23, 17, ('#8A4A1E', '#B4682E'), ('#3a1a08', '#E9B864'), 16, 9))))
    L.extend((at(140, 290, heap(19, 12, ('#C98F2A', '#F2C74A'), ('#FFE58F', '#E0A020'), 20, 10, 4)), at(192, 290, heap(18, 12, ('#6B3412', '#9A5420'), ('#C98B45', '#3f1c08'), 14, 11, 3.6))))
    L.extend((at(100, 362, at(0, 0, path('M-34 4C-22 26 16 28 34 2L30 -4C14 12 -14 12 -28 -2Z', a.lin('#FFE07A', '#E9A92C'), stroke='#A8701A', sw=1) + path('M30 -4L37 -9L38 -3L34 2Z', '#5E300C')), r=8), at(158, 392, pappad(a, 33))))
    r = random.Random(8); rice = ''.join(at(*(lambda q: (q[0], q[1] * .72))(pt(math.sqrt(r.random()) * 62, r.uniform(0, 360))), rect(-3.6, -1.3, 7.2, 2.6, r.choice(('#FFFFFF', '#FBF3E2', '#EBDCC0', '#E9B9A0')), 1.3), r=r.randint(0, 180)) for _ in range(190))
    L.extend((at(256, 382, ell(3, 5, 72, 52, '#0d2f18', o=.4) + ell(0, 0, 70, 50, '#E3D2B4') + ell(-3, -4, 60, 41, '#FFF8EA') + rice + path('M-26 -8C-22 -26 20 -28 26 -8C30 8 10 18 -4 14C-20 14 -32 4 -26 -8Z', '#F0B52E') + path('M-16 -9C-12 -19 12 -20 16 -8C18 0 4 7 -4 5C-12 5 -20 0 -16 -9Z', '#FFD460') + circ(6, -8, 3, '#7A3A14') + line('M-10 0l6 3M2 4l7 -2', '#4E8E3A', 1.8))))
    L.extend((at(346, 300, pot(a, 25, '#C98B4E', ''.join(circ(x, y, 3, '#F6D9A0', stroke='#B9762E', sw=.8) for x, y in ((-7, -5), (6, 4), (3, -9), (-4, 8))) + ell(9, -3, 3, 2, '#6B2410'))), at(352, 392, pot(a, 25, '#D9611E', ''.join(circ(x, y, 2.6, '#8E2A10') for x, y in ((-6, 3), (7, -4))) + line('M-9 -6l7 2M3 8l6 -4', '#3E7A2B', 2)))))
    a.add(at(0, -36, ''.join(L)))
a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg'); a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
def mini(a, R): return ring(24, R * .94, circ(0, 0, R * .1, '#F08A14')) + ''.join(circ(0, 0, R * k, c) for k, c in ((.92, '#FFFDF6'), (.8, '#3E8E41'), (.7, '#E0338A'), (.58, '#FFCF2E'))) + ring(10, 0, petal(R * .56, R * .15, '#6B35AE')) + circ(0, 0, R * .34, '#F47A14') + ring(12, R * .22, petal(R * .12, R * .05, '#FFFFFF')) + circ(0, 0, R * .18, '#C21F1A') + circ(0, 0, R * .08, '#FFD75E')
a = Art(300, 44); z = a.lin('#FCE28A', '#C99A2E', '#FCE28A', a=0); a.add(rect(0, 17, 118, 7, z), rect(0, 27, 118, 2, z), rect(182, 17, 118, 7, z), rect(182, 27, 118, 2, z), at(150, 22, mini(a, 21))); a.save(OUT + 'divider.svg')
a = Art(200, 200); a.add(at(100, 100, mini(a, 98))); a.save(OUT + 'pookalam.svg')
