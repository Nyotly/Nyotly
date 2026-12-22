"""Mundan by the Ganga (mundan-001): draw the haldi cloth aside; the first curl, tied in mauli on a peepal leaf, floats out on the river as the sun and the temple bell wake."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/mundan-001/assets/')
BR = ('#7A4C0E', '#F9DA7C', '#C48A24', '#8A5A12')
def peepal(a, l):   # heart-shaped leaf with the long drip tip, centre at (0,0), tip to the left
    d = f'M{l*.46} 0C{l*.56} {-l*.34} {l*.2} {-l*.5} {-l*.08} {-l*.36}C{-l*.32} {-l*.24} {-l*.4} {-l*.06} {-l*.78} {l*.03}C{-l*.4} {l*.08} {-l*.32} {l*.26} {-l*.08} {l*.38}C{l*.2} {l*.5} {l*.56} {l*.32} {l*.46} 0Z'
    v = ''.join(line(f'M{x*l:.1f} 0Q{(x-.1)*l:.1f} {s*l*.12:.1f} {(x-.2)*l:.1f} {s*l*q:.1f}', '#D5EBA0', 1, o=.75) for x, q in ((.36, .33), (.2, .31), (.04, .26), (-.12, .18), (-.26, .1)) for s in (-1, 1))
    return path(d, a.lin('#7CC05A', '#4B9A45', '#2F7A3C'), stroke='#2A6A34', sw=1) + v + line(f'M{l*.46} 0Q{-l*.2} {-l*.02} {-l*.74} {l*.03}', '#E6F3BC', 2) + line(f'M{l*.46} 0q{l*.14} {-l*.02} {l*.24} {-l*.1}', '#8A6A35', 3)
def curl(s=1):   # a small lock of birth hair: waves from the red mauli knot (right) into soft ringlets (left)
    S = (('M14 -3C2 -14 -10 -2 -20 -9C-31 -17 -42 -9 -38 -1C-35 4 -28 1 -30 -4', 4.2), ('M14 0C2 -6 -8 6 -20 0C-30 -5 -40 4 -46 1', 4.6), ('M14 3C4 10 -8 4 -18 10C-28 17 -40 14 -39 7C-38 2 -31 3 -32 8', 4.2))
    o = ''.join(line(d, '#2E1B11', w + 1.6) for d, w in S) + ''.join(line(d, '#5A3822', w) for d, w in S) + ''.join(line(d, '#A87650', 1.1, o=.9) for d, w in S)
    o += line('M14 -3C20 -7 26 -6 30 -9M14 0H31M14 3C20 7 26 5 30 8', '#4A2D1B', 3)
    return at(0, 0, o + line('M12 -6V7M16 -6V7', '#D22B2B', 3.4) + line('M14 -6V7', '#F6C445', 1.2) + line('M14 7q-6 7-12 6M14 7q5 8 12 8', '#D22B2B', 1.8), s=s)
def boat(a, l): return at(0, 0, f'<g transform="scale(1 .62)">{peepal(a, l)}</g>') + at(-l * .02, -l * .02, curl(l / 118)) + at(l * .36, -l * .09, marigold(a, l * .075)) + at(l * .33, l * .06, marigold(a, l * .06))
def thali(a, r): return ell(0, r * .1, r * 1.02, r * .36, '#3b2412', o=.35) + ell(0, r * .04, r, r * .34, a.lin(*BR, a=0)) + ell(0, 0, r, r * .33, a.lin('#C48A24', '#FBE59B', '#C48A24', a=0)) + ell(0, 0, r * .9, r * .28, a.rad('#FCE8A2', '#D29A32', r=.7)) + ell(0, 0, r * .84, r * .255, 'none', stroke='#8A5A12', sw=1, so=.6)
def katori(a, w, f, hi): return shadow(w * .4) + ell(0, -w * .36, w * .5, w * .15, '#F3CB62') + ell(0, -w * .35, w * .42, w * .11, a.rad(hi, f)) + path(f'M{-w*.5} {-w*.36}Q{-w*.42} 0 {-w*.16} 0H{w*.16}Q{w*.42} 0 {w*.5} {-w*.36}Q0 {-w*.08} {-w*.5} {-w*.36}Z', a.lin(*BR, a=0))
def bank(a, w, y, k=1):   # far bank: hills, ghat temples, steps
    o = hills(w, y - 14 * k, 92 * k, '#A9CBD6', 3 if w < 900 else 6, 14 * k + 8) + hills(w, y - 8 * k, 58 * k, '#86B3C0', 4 if w < 900 else 7, 16, 1)
    n = round(w / (100 * k)); r = a.rng
    for i in range(n): x = (i + .5) * w / n; c = (('#F3D3A0', '#C98A4C'), ('#FBEBD0', '#CFA677'), ('#EDB48C', '#B8683C'))[i % 3]; o += rect(x + 22 * k, y - 26 * k, 40 * k, 28 * k, '#E9CFA6') + ''.join(at(x + (30 + 12 * j) * k, y - 2, path(pointed(7 * k, 15 * k), '#A96F42')) for j in range(3)) + at(x, y, shikhara(a, (74, 58, 66)[i % 3] * k, c, '#E8501E'))
    return o + ''.join(rect(0, y + j * 4 * k, w, 4 * k + .5, c) for j, c in enumerate(('#E3C89C', '#CDAF80', '#B5966A')))
def river(a, w, y, h, seed=3):
    r = random.Random(seed); o = rect(0, y, w, h, a.lin('#8FD0D6', '#3E9FB4', '#1F7C98', '#155F7C'))
    o += ''.join(ell(w * .5 + r.uniform(-1, 1) * (26 + 60 * i / 26), y + 6 + h * .6 * i / 26, r.uniform(16, 34), 1.8, '#FFF1B0', o=round(.75 - .02 * i, 2)) for i in range(26))
    return o + g('shim', *(line(f'M{r.uniform(-20, w):.0f} {y+10+h*(i/ (h/7))**1.3:.0f}q{9+i*.6:.0f} -4 {18+i*1.2:.0f} 0t{18+i*1.2:.0f} 0', '#DDF4F2', 1.3 + i * .03, o=round(r.uniform(.25, .6), 2)) for i in range(int(h / 7)) for _ in range(max(1, w // 260))))
def birds(ps): return ''.join(at(x, y, line('M-9 -3Q-4 -7 0 0Q4 -7 9 -3', '#2F6275', 1.8), s=s) for x, y, s in ps)
def cloth(a):   # haldi cotton with a red block-printed edge; it hides the thali
    f = a.lin('#E59A0C', '#FFD23F', '#F2B01E', '#FFDD63', '#E8A212', '#FFCF3A', '#D98F0A', a=0); buti = a.tile(30, 30, at(8, 9, ring(5, 1.5, petal(4, 1.5, '#D9562B')) ) + at(23, 24, ring(5, 1.5, petal(4, 1.5, '#D9562B'))))
    d = 'M40 640C36 606 78 588 128 580C170 562 232 560 274 578C326 586 366 606 362 640C372 676 384 700 380 724Q352 712 330 728Q300 712 272 730Q238 714 206 731Q172 714 140 730Q108 712 78 728Q50 714 22 724C18 698 30 672 40 640Z'
    o = path(d, '#3b2412', o=.3, t='translate(3 9)') + path(d, f) + path(d, buti, o=.75)
    o += ''.join(line(p, c, w, o=q) for p, c, w, q in (('M128 582C104 620 92 668 80 722', '#B97508', 3, .55), ('M172 570C160 620 148 676 142 724', '#B97508', 2.4, .45), ('M206 566C204 620 206 680 206 724', '#FFF0A8', 3, .6), ('M240 569C252 620 264 676 270 724', '#B97508', 2.4, .45), ('M274 580C300 620 318 668 328 722', '#B97508', 3, .55), ('M58 612C130 588 270 588 344 612', '#FFF0A8', 2.4, .6)))
    e = 'M21 706Q50 698 78 712Q108 696 140 714Q172 698 206 715Q238 698 272 714Q300 696 330 712Q352 696 381 706'
    return o + line(e, '#C22B24', 13) + line(e, '#FFD23F', 1.6, dash='.1 8') + ''.join(line(f'M{x} {y}v9', '#C22B24', 1.6) for x, y in ((30, 721), (54, 716), (78, 727), (108, 717), (140, 729), (172, 719), (206, 730), (238, 719), (272, 729), (300, 717), (330, 727), (356, 716), (374, 721)))
def steps(a, w, y, h, n=4):
    o = ''
    for i in range(n): t = y + h * (i / n) ** 1.1; b = y + h * ((i + 1) / n) ** 1.1; o += rect(0, t, w, b - t + 1, a.lin('#F0D3A4', '#DDB57F')) + rect(0, b - (b - t) * .3, w, (b - t) * .3 + 1, a.lin('#B98552', '#98683B')) + line(f'M0 {t+1:.1f}H{w}', '#FFEBC6', 1.6, o=.8)
    return o
def scene():
    a = Art(seed=21); a.add(rect(0, 0, 400, 420, a.lin('#9BD3E4', '#CDE9E6', '#FFF0C0', '#FFD98A')), g('mist', rect(0, 0, 400, 420, a.lin('#7FB9CF', '#B7DCE2', '#E9EFD9'))))
    a.add(g('sun', at(200, 300, sun(a, 36, ('#FFFBE0', '#FFC63A')))), at(60, 232, cloud(100, '#fff', .75)), at(250, 206, cloud(80, '#fff', .6)), bank(a, 400, 388), river(a, 400, 400, 170), g('birds', birds(((120, 262, 1), (146, 248, .8), (98, 246, .7)))))
    a.add(*(g(f'dip d{i}', at(x, y, diya(a, w))) for i, (x, y, w) in enumerate(((58, 452, 20), (326, 446, 18), (276, 494, 27), (38, 522, 32)))))
    a.add(steps(a, 400, 552, 268, 3))
    # bell post on the ghat
    a.add(rect(364, 236, 12, 330, a.lin('#6B3A1C', '#A8683A', '#54290F', a=0), 3), rect(306, 244, 74, 9, a.lin('#A8683A', '#6B3A1C'), 3), line('M364 288L336 253', '#6B3A1C', 6), path('M370 236V206L340 214L370 224Z', '#E8501E'), line('M370 238V204', '#54290F', 2.6), g('bell', at(324, 252, line('M0 0V12', '#7A4C0E', 2) + at(0, 10, bell(a, 50)) + line('M0 58q-5 12 1 22', '#C22B24', 2.4) + circ(1, 82, 4, '#C22B24'))))
    a.add(at(200, 650, thali(a, 138)), at(98, 654, katori(a, 40, '#E9A514', '#FFE27A')), at(300, 654, katori(a, 40, '#D9A566', '#F9E3BB')))
    a.add(*(at(x, y, marigold(a, r)) for x, y, r in ((128, 676, 10), (150, 683, 8), (276, 677, 10), (254, 684, 8))), at(200, 687, rose(a, 8)), at(142, 624, a.sym(jasmine(a, 7))), at(256, 624, a.sym(jasmine(a, 7))))
    a.add(g('leaf', at(208, 646, boat(a, 100))), g('cloth', cloth(a)))
    a.add(at(40, 772, matki_lota(a, 58)), at(352, 790, marigold(a, 15)), at(372, 776, marigold(a, 11)))
    a.save(OUT + 'scene.svg')
def matki_lota(a, h): m = a.lin(*('#7A3A14', '#F0A46A', '#C46A30', '#8A4418'), a=0); return shadow(h * .4) + path(f'M{-h*.2} 0H{h*.2}Q{h*.5} {-h*.12} {h*.44} {-h*.42}Q{h*.36} {-h*.66} {h*.2} {-h*.72}L{h*.32} {-h*.88}H{-h*.32}L{-h*.2} {-h*.72}Q{-h*.36} {-h*.66} {-h*.44} {-h*.42}Q{-h*.5} {-h*.12} {-h*.2} 0Z', m) + ell(0, -h * .88, h * .32, h * .06, '#5B2508') + ell(0, -h * .875, h * .26, h * .04, '#8FD0D6') + line(f'M{-h*.43} {-h*.44}Q0 {-h*.32} {h*.43} {-h*.44}', '#C22B24', 3)
def ripples(rs, c='#DDF4F2'): return ''.join(ell(0, 6, r, r * .24, 'none', stroke=c, sw=1.6, so=o) for r, o in rs)
def cover():
    a = Art(400, 820, 5); a.add(rect(0, 0, 400, 600, a.lin('#FFE08A', '#FFF0C4', '#F3F6E4', '#D6EDEE')), at(200, 0, glow(a, 230, '#FFFBE0', .9)))
    a.add(birds(((96, 492, .9), (118, 480, .7), (76, 482, .6))), bank(a, 400, 580, .92), river(a, 400, 590, 232, 8))
    a.add(at(70, 640, diya(a, 26)), at(330, 634, diya(a, 24)), at(352, 704, diya(a, 38)), at(204, 712, ripples(((112, .6), (142, .4), (172, .25))) + boat(a, 158)), at(48, 748, marigold(a, 13)), at(74, 762, marigold(a, 9)))
    a.save(OUT + 'cover.svg')
def wide():
    a = Art(1440, 900, 5); a.add(rect(0, 0, 1440, 700, a.lin('#FFE08A', '#FFF0C4', '#F3F6E4', '#D6EDEE')), at(330, 330, glow(a, 420, '#FFF3B0', .9)), at(330, 430, sun(a, 74, ('#FFFBE0', '#FFC63A'))))
    a.add(birds(((470, 190, 1.8), (520, 160, 1.4), (430, 150, 1.2), (150, 230, 1.4))), at(140, 150, cloud(210, '#fff', .7)), at(640, 110, cloud(150, '#fff', .55)), bank(a, 1440, 676, 1.35), river(a, 1440, 692, 208, 8))
    a.add(at(120, 758, diya(a, 44)), at(640, 748, diya(a, 36)), at(1300, 766, diya(a, 44)), at(960, 830, diya(a, 58)), at(350, 806, ripples(((180, .6), (230, .4), (285, .25))) + boat(a, 250)), at(690, 846, marigold(a, 20)), at(730, 862, marigold(a, 14)), at(1160, 850, marigold(a, 18)))
    a.save(OUT + 'wide.svg')
scene(); cover(); wide()
a = Art(260, 48); w = lambda x1, x2, y: line(f'M{x1} {y}' + f'q8 -6 16 0t16 0' + 't16 0' * int((x2 - x1 - 32) / 16), '#2E8CA6', 1.8); a.add(w(8, 88, 30), w(176, 256, 30), at(136, 24, boat(a, 62))); a.save(OUT + 'divider.svg')
