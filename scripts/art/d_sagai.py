"""Sagai (sagai-001): two halves of a pierced-gold pendant meet in a haveli niche; a rose opens and holds the ring."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/sagai-001/assets/')
RANI, RD, RL, EM, ED, EL, STN = '#B5135F', '#7C0A40', '#F06AA0', '#0E6B4F', '#063B2C', '#3FAE86', '#FBE4DC'
def gold(a, ang=50): return a.lin('#FFF1B8', '#D9A136', '#8A5711', '#F0CB6B', '#A8701A', a=ang)
def pearl(a, r=4): return a.sym(circ(.6, 1, r, '#2A0A1A', o=.3) + circ(0, 0, r, a.rad('#FFFFFF', '#F3E6E2', '#B99CA0', cx=.36, cy=.32, r=.75)) + circ(-r * .32, -r * .36, r * .22, '#fff'))
def stone(a, l, w, c): return path(f'M0 {l*.5}C{-w} {l*.2} {-w*.7} {-l*.35} 0 {-l*.5}C{w*.7} {-l*.35} {w} {l*.2} 0 {l*.5}Z', gold(a)) + at(0, 0, path(f'M0 {l*.5}C{-w} {l*.2} {-w*.7} {-l*.35} 0 {-l*.5}C{w*.7} {-l*.35} {w} {l*.2} 0 {l*.5}Z', a.lin(*c, a=60)) + path(f'M{-w*.3} {l*.12}Q{-w*.34} {-l*.14} {-w*.04} {-l*.32}', 'none', stroke='#fff', sw=1, so=.75, cap='round'), s=.76)
EMS, RUB, POL = ('#6FE0B4', '#0F7A58', '#04402F'), ('#FF9CC0', '#D01F68', '#7C0A40'), ('#FFFFFF', '#E9EEF2', '#B9C6D0')
def medallion(a, R0=88):   # pierced (jali) gold, kundan emeralds and rubies, pearl rim, drops below; the rose enamel in the middle
    G = gold(a); o = ''.join(at(*pt(R0 * 1.02, d), line(f'M0 0V{l}', '#C98F2E', 1.4) + at(0, l * .45, pearl(a, 3.4)) + at(0, l + 7, stone(a, 20, 8, c)) + at(0, l + 21, pearl(a, 4))) for d, l, c in ((138, 8, EMS), (118, 14, RUB), (97, 20, EMS), (83, 20, EMS), (62, 14, RUB), (42, 8, EMS)))
    o += circ(2, 5, R0 * 1.02, '#02140E', o=.35) + ring(28, R0 * .94, a.sym(circ(0, 0, R0 * .105, G))) + circ(0, 0, R0 * .95, G) + ring(28, R0 * .955, pearl(a, 4.2)) + circ(0, 0, R0 * .87, '#7C4E10') + circ(0, 0, R0 * .855, gold(a, 230))
    o += circ(0, 0, R0 * .82, ED) + ring(14, R0 * .705, a.sym(stone(a, R0 * .23, R0 * .1, EMS))) + ring(14, R0 * .76, pearl(a, 2.4), 360 / 28) + ring(14, R0 * .65, a.sym(circ(0, 0, 2.2, gold(a))), 360 / 28)
    o += circ(0, 0, R0 * .585, 'none', stroke=G, sw=3.4) + circ(0, 0, R0 * .57, a.rad(('#E2498A', 0), ('#8A0C48', 1)))
    j = ''.join(at(0, 0, path(f'M0 {-R0*.57}C{R0*.2} {-R0*.42} {R0*.2} {-R0*.26} 0 {-R0*.12}C{-R0*.2} {-R0*.26} {-R0*.2} {-R0*.42} 0 {-R0*.57}Z', 'none', stroke='#F2CB68', sw=2), r=i * 30) for i in range(12))
    o += j + circ(0, 0, R0 * .4, 'none', stroke='#F2CB68', sw=1.6) + ring(12, R0 * .5, a.sym(circ(0, 0, 2.6, a.lin(*POL))), 15)
    return o + circ(0, 0, R0 * .27, G) + ring(8, R0 * .19, a.sym(stone(a, 14, 6.6, RUB))) + circ(0, 0, R0 * .1, G) + circ(0, 0, R0 * .07, a.rad('#FFFFFF', '#C9D6DE'))
CUT = 'C20 -92 20 -70 0 -58C-20 -46 -20 -28 0 -18C20 -8 20 12 0 22C-20 32 -20 54 0 66C14 76 14 92 0 104V160'
def half(a, left):
    s = -1 if left else 1; c = a.clip(path('M0 -104' + CUT + f'H{s*150}V-104Z', '#000'))
    return g('', medallion(a), g('', line('M0 -104' + CUT, '#5E3A08', 3.6), line('M0 -104' + CUT, '#FFE9A6', 1.6), cp=a.clip(circ(0, 0, 90, '#000'))), cp=c)
def strand(a, x0, y0, cx, cy, x1, y1, n, r=4.2, bead=None):
    o = line(f'M{x0} {y0}Q{cx} {cy} {x1} {y1}', '#8A5711', .9)
    for i in range(n + 1): t = i / n; x = (1-t)**2*x0 + 2*t*(1-t)*cx + t*t*x1; y = (1-t)**2*y0 + 2*t*(1-t)*cy + t*t*y1; o += at(x, y, bead if bead and i % 6 == 3 else pearl(a, r))
    return o
def necklace(a, s):   # one family's half of the necklace, running up behind the arch
    em = a.sym(circ(0, 0, 6.4, gold(a)) + circ(0, 0, 4.7, a.rad('#6FE0B4', '#04402F', cx=.35, cy=.3)))
    return at(0, 0, strand(a, 8, -92, 70, -170, 250, -245, 30, bead=em) + strand(a, 14, -89, 90, -158, 262, -225, 30, 3.4) + at(9, -92, circ(0, 0, 7, gold(a)) + circ(0, 0, 4.4, a.rad('#FF9CC0', '#7C0A40', cx=.35, cy=.3))), sx=s)
def bloom(a, r=62, parts=True):   # a full rose from above, petals in rings
    cs = (('#8F0B46', '#C41A66'), ('#A80F54', '#DB3A80'), ('#C41A66', '#EE6C9F'), ('#D93679', '#F793B8'), ('#C41A66', '#F06AA0')); o = ''
    for k, (n, d, w) in enumerate(((7, .5, .6), (6, .42, .52), (5, .3, .44), (4, .2, .34), (3, .1, .24))):
        f = a.lin(cs[k][1], cs[k][0]); p = a.sym(path(f'M0 {r*.12}C{-r*w*.9} {r*.05} {-r*w} {-r*w*1.02} {-r*w*.2} {-r*w*1.08}Q0 {-r*w*1.18} {r*w*.25} {-r*w*1.06}C{r*w} {-r*w*.98} {r*w*.9} {r*.05} 0 {r*.12}Z', f, stroke='#FFC4DA', sw=.8, so=.75))
        o += g(f'rs r{k}', ring(n, r * d * .62, p, k * 23)) if parts else ring(n, r * d * .62, p, k * 23)
    return o + (g('rs r5', circ(0, 0, r * .12, '#8F0B46')) if parts else '')
def ring_em(a, r=30):   # ring standing on (0,0): an emerald in a halo of diamonds
    y = -r; m = gold(a, 30); d = a.sym(circ(0, 0, r * .085, '#fff', stroke='#9DB4C0', sw=.5)); o = circ(1.5, y + 2, r, 'none', stroke='#3A0418', sw=r * .19, so=.35) + circ(0, y, r, 'none', stroke=m, sw=r * .18) + circ(0, y, r * 1.07, 'none', stroke='#FFF6D0', sw=.8) + ''.join(at(*(pt(r, q)[0], y + pt(r, q)[1]), d) for q in (-140, -132, -124, -56, -48, -40))
    w, h = r * .5, r * .62; k = r * .16; e = f'M{-w+k} {-h}H{w-k}L{w} {-h+k}V{h-k}L{w-k} {h}H{-w+k}L{-w} {h-k}V{-h+k}Z'
    s = path(e, m, t='scale(1.42)') + ''.join(at(x, yy, d) for x, yy in [(i * r * .2 - r * .5, v) for i in range(6) for v in (-h * 1.2, h * 1.2)] + [(v, i * r * .2 - r * .5) for i in range(6) for v in (-w * 1.24, w * 1.24)])
    return o + at(0, y - r * 1.25, s + path(e, a.lin('#7FF0C4', '#12996C', '#045039', a=55)) + path(e, 'none', stroke='#D9FFF0', sw=.8, so=.8, t='scale(.7)') + path(f'M{-w+k} {-h}L{-w*.5} {-h*.55}M{w-k} {-h}L{w*.5} {-h*.55}M{-w+k} {h}L{-w*.5} {h*.55}M{w-k} {h}L{w*.5} {h*.55}', 'none', stroke='#D9FFF0', sw=.7, so=.6) + path(f'M{-w*.5} {h*.4}L{w*.1} {-h*.6}H{w*.4}L{-w*.2} {h*.5}Z', '#fff', o=.3))
def floor(a, y, H, W=400, vx=200, vy=430, c=(STN, '#0E5540')):
    o = rect(0, y, W, H - y, c[0]); n = 5; ys = [y + (H - y) * (i / n) ** 1.25 for i in range(n + 1)]; w = W * .11; d = ''
    for j in range(n):
        for i in range(-16, 16):
            if (i + j) % 2: continue
            X = lambda q, yy: vx + (q * w) * (yy - vy) / (y - vy)
            d += f'M{X(i, ys[j]):.1f} {ys[j]:.1f}H{X(i+1, ys[j]):.1f}L{X(i+1, ys[j+1]):.1f} {ys[j+1]:.1f}H{X(i, ys[j+1]):.1f}Z'
    return o + path(d, c[1]) + rect(0, y, W, H - y, a.lin(('#3A0418', 0, .5), ('#3A0418', .5, 0)))
def niche(a, w, h, y, cx=200, box=(-260, -760, 520, 940), n=9):   # painted wall with a carved, cusped opening; standing on (cx,y)
    x0, y0, bw, bh = box; W = f'M{x0} {y0}H{x0+bw}V{y0+bh}H{x0}Z'
    buti = a.tile(46, 46, at(23, 25, ring(5, 0, petal(5, 2.2, '#F48DB5', o=.4)) + path('M0 0V9M0 6Q-5 5 -6 1M0 6Q5 5 6 1', 'none', stroke='#F48DB5', sw=.8, so=.4)))
    o = path(W + cusped(w, h, n), a.lin(RANI, '#9A0D50', RD), rule='evenodd') + path(W + cusped(w, h, n), buti, rule='evenodd')
    o += path(cusped(w + 44, h + 24, n) + cusped(w, h, n), a.lin('#FFF3EC', STN, '#DDB2A8', a=30), rule='evenodd', stroke='#5E0830', sw=.8, so=.4) + path(cusped(w + 26, h + 14, n), 'none', stroke=RANI, sw=1.4, dash='1.5 5', cap='round') + path(cusped(w + 52, h + 28, n), 'none', stroke='#F2CB68', sw=1.6) + path(cusped(w, h, n), 'none', stroke='#C98F2E', sw=2.6)
    return at(cx, y, o)
def back(a, x, y, w, h, cx=.5, cy=.5):
    return rect(x, y, w, h, a.rad(('#1C9470', 0), (EM, .4), (ED, 1), cx=cx, cy=cy, r=.62)) + rect(x, y, w, h, jaali(a, 34, '#5FC7A2', 1.1), o=.3)
def urli(a, w=170):   # brass bowl of roses and floating lamps, standing on (0,0)
    m = a.lin('#7A4C0E', '#F6D36B', '#B8791F', '#FFE9A0', '#7A4C0E', a=0); rr = random.Random(3); y = -w * .3
    o = shadow(w * .5, 9, .4) + ell(0, -3, w * .22, 6, m) + path(f'M{-w*.5} {y}C{-w*.46} {-w*.06} {-w*.2} {-w*.02} 0 {-w*.02}C{w*.2} {-w*.02} {w*.46} {-w*.06} {w*.5} {y}Z', m) + ell(0, y, w * .53, w * .1, m) + ell(0, y, w * .47, w * .075, '#3A0418')
    o += ''.join(at(rr.uniform(-.4, .4) * w, y + rr.uniform(-6, 5), rose(a, rr.choice((10, 12, 13)), rr.choice((('#F58CB0', '#D22A73', '#8F0B46'), ('#FFE3EC', '#F7A8C4', '#D22A73'), ('#F58CB0', '#D22A73', '#8F0B46'))))) for _ in range(20))
    return o + ''.join(at(x * w, y - 5, diya(a, 26)) for x in (-.3, .3)) + line(f'M{-w*.44} {y+w*.09}Q0 {y+w*.25} {w*.44} {y+w*.09}', '#7A4C0E', 1.2, dash='2 4')
def gajra(a, l, step=9): j = a.sym(at(-3, 0, jasmine(a, 6.4)) + at(3.4, 4, jasmine(a, 6.4))); return ''.join(at(0, i * step, j) for i in range(int(l / step))) + at(0, l + 6, rose(a, 11, ('#F58CB0', '#E8457F', '#8F0B46'))) + at(0, l + 24, jasmine(a, 6))
def rays(a, R0=170, n=24): return ring(n, 60, path(f'M-3 0L{-R0*.07} {-R0}H{R0*.07}L3 0Z', a.lin(('#FFF3C4', 0, 0), ('#FFE9A6', 1, .5))))
def scene():
    a = Art(400, 820); cx, cy = 200, 446
    a.add(back(a, 30, 200, 340, 520, cy=.48), g('rays', at(cx, cy, rays(a, 210))), g('lit', at(cx, cy, glow(a, 210, '#FFF0B0', .85))))
    a.add(g('hl', at(cx, cy, necklace(a, -1) + half(a, True))), g('hr', at(cx, cy, necklace(a, 1) + half(a, False))))
    a.add(g('flash', at(cx, cy, circ(0, 0, 92, 'none', stroke='#FFF6D0', sw=5))), at(cx, cy, bloom(a, 53)), g('ringup', at(cx, cy + 8, ring_em(a, 29))))
    a.add(niche(a, 306, 408, 704), floor(a, 700, 820), rect(0, 696, 400, 7, a.lin('#FFF3EC', '#C99A90')))
    a.add(*(at(x, 0, gajra(a, l)) for x, l in ((14, 138), (32, 102), (50, 66), (350, 66), (368, 102), (386, 138)))); a.add(at(200, 726, urli(a, 168)), at(60, 734, diya(a, 40)), at(340, 734, diya(a, 40), sx=-1))
    a.save(OUT + 'scene.svg')
def frame(W, H, name, s=1):   # the haveli wall as a border; words stand in the pale arch
    a = Art(W, H, 4); cx = W / 2; w, h = (330, 716) if W < H else (880, 742); y = H - 18
    a.add(rect(0, 0, W, H, '#EFF7F0'), niche(a, w, h, y, cx, (-W, -2 * H, 2 * W, 3 * H), 9 if W < H else 11))
    k = 1 if W < H else 1.35; top = y - h; r_ = 40 * k
    a.add(*(at(cx, top + 58 * k, strand(a, 3, -40 * k, 12 * k, -70 * k, 16 * k, -92 * k, 9, 2.6 * k), sx=q) for q in (-1, 1)), at(cx, top + 58 * k, medallion(a), s=.46 * k))
    a.add(at(cx, top + 58 * k, bloom(a, 28 * k, False)))
    rr = random.Random(6)
    for q in (-1, 1):
        for i in range(17 if W < H else 34):
            t = rr.random(); x = cx + q * (cx - 4 - abs(rr.gauss(0, 1)) * 26 * k * (1.4 - t)); yy = H - 6 - t * 118 * k; a.add(at(x, yy, leaf(26 * k, 7 * k, '#2F9A74', '#0A4A36'), r=rr.randint(-80, 80)))
        for i in range(13 if W < H else 28):
            t = rr.random(); x = cx + q * (cx - 2 - abs(rr.gauss(0, 1)) * 22 * k * (1.4 - t)); yy = H - 4 - t * 104 * k; a.add(at(x, yy, rose(a, rr.choice((10, 13, 16)) * k, rr.choice((('#F58CB0', '#D22A73', '#8F0B46'), ('#FFE3EC', '#F7A8C4', '#D22A73'), ('#FFF6F0', '#FBDCD6', '#E39AA8'))))))
        for j, (dx, l) in enumerate(((8, 120), (22, 78)) if W < H else ((30, 330), (64, 250), (98, 170), (132, 100))): a.add(at(cx + q * (cx - dx), 0, gajra(a, l / k), s=k))
    t = a.svg(); a.svg = lambda: t.replace('<svg ', '<svg preserveAspectRatio="none" ', 1); a.save(OUT + name)
def divider():
    a = Art(240, 46); a.add(*(at(120, 23, strand(a, 24, 0, 60, 9, 100, 0, 13, 3), sx=q) for q in (-1, 1)), at(120, 23, bloom(a, 24, False))); a.save(OUT + 'divider.svg')
scene(); frame(400, 820, 'cover.svg'); frame(1440, 900, 'wide.svg'); divider()
