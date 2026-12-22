"""Kindergarten graduation (kindergarten-graduation-001): wooden A B C blocks in front of a child's crayon drawing. Touch each block; they stack up and a small cap lands on top."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/kindergarten-graduation-001/assets/')
RD, BL, YL, GR, OR, PU, PK, BR, NV = '#E8402F', '#2D7DD8', '#FFC61A', '#35A64B', '#FF8A1F', '#8A55CC', '#F56FA1', '#8A5A3A', '#22356B'
rn = random.Random(11)
def wob(pts, c, w=3.4, close=False, j=1.2, twice=True):   # a crayon line: smooth, unsteady, gone over twice
    out = ''
    for k in range(2 if twice else 1):
        q = [(x + rn.uniform(-j, j), y + rn.uniform(-j, j)) for x, y in pts] + ([pts[0]] if close else [])
        d = f'M{q[0][0]:.1f} {q[0][1]:.1f}' + ''.join(f'Q{q[i][0]:.1f} {q[i][1]:.1f} {(q[i][0]+q[i+1][0])/2:.1f} {(q[i][1]+q[i+1][1])/2:.1f}' for i in range(1, len(q) - 1)) + f'L{q[-1][0]:.1f} {q[-1][1]:.1f}'
        out += line(d, c, round(w * (1 if k == 0 else .6), 1), o=.92 if k == 0 else .7)
    return out
def oval(x, y, rx, ry, n=12): return [(x + rx * math.cos(i * 2 * math.pi / n), y + ry * math.sin(i * 2 * math.pi / n)) for i in range(n)]
def scrib(a, d, box, c, w=3.6, gap=4.2, ang=-32, o=.85):   # crayon filling: one long zigzag kept inside the shape
    x0, y0, x1, y1 = box; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; R_ = math.hypot(x1 - x0, y1 - y0) / 2 + 2; n = int(2 * R_ / gap); p = 'M'
    for i in range(n + 1): p += f'{"L" if i else ""}{(-R_ if i % 2 else R_)+rn.uniform(-2,2):.0f} {-R_+i*gap+rn.uniform(-1,1):.1f}'
    return f'<g clip-path="{a.clip(path(d, "#000"))}">' + path(d, c, o=.34) + at(cx, cy, line(p, c, w, o=o), r=ang) + '</g>'
def poly(pts): return 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + 'Z'
def shape(a, pts, c, edge=None, w=3, gap=4.2, ang=-32):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]; mid = [((pts[i][0] + pts[(i + 1) % len(pts)][0]) / 2, (pts[i][1] + pts[(i + 1) % len(pts)][1]) / 2) for i in range(len(pts))] if len(pts) < 8 else []
    full = [v for i in range(len(pts)) for v in ((pts[i], pts[i], mid[i]) if mid else (pts[i],))]
    return scrib(a, poly(pts), (min(xs), min(ys), max(xs), max(ys)), c, gap=gap, ang=ang) + wob(full, edge or c, w, True, .9)
def grain(a, bg='#fff'): return a.tile(70, 70, ''.join(circ(rn.uniform(0, 70), rn.uniform(0, 70), rn.choice((.5, .7, 1)), bg, o=round(rn.uniform(.45, .9), 1)) for _ in range(95)))
def rainbow(x, y, r): return ''.join(wob([(x + (r - i * 9.5 - k * 4) * math.cos(t), y - (r - i * 9.5 - k * 4) * math.sin(t)) for t in [math.pi * q / 26 for q in range(27)]], c, 5, j=.9) for i, c in enumerate((RD, OR, YL, GR, BL, PU)) for k in (0, 1))
def sun(a, x, y, r): return shape(a, oval(x, y, r, r), YL, OR, 3) + ''.join(wob([(x + q * math.cos(t), y + q * math.sin(t)) for q in (r + 6, r + 12, r + 18 + (i % 2) * 6)], OR, 3.2) for i, t in enumerate([k * math.pi / 6 for k in range(12)])) + circ(x - r * .3, y - 3, 1.8, BR) + circ(x + r * .3, y - 3, 1.8, BR) + wob([(x - r * .4, y + r * .25), (x, y + r * .55), (x + r * .4, y + r * .25)], BR, 2, j=.4)
def ccloud(x, y, s=1): return wob([(x + a_ * s, y + b * s) for a_, b in ((-30, 8), (-38, -4), (-24, -14), (-14, -24), (4, -22), (14, -14), (28, -16), (36, -2), (28, 9), (0, 10))], BL, 2.8, True)
def grass(x0, x1, y, h=20): return ''.join(wob([(x, y + rn.uniform(-2, 3)), (x + 3, y - h * .5), (x + rn.uniform(-3, 7), y - h * rn.uniform(.75, 1.15))], c, 3.4, j=.7, twice=False) for k, c in enumerate((GR, '#6CC25C')) for x in range(int(x0) + k * 4, int(x1), 8))
def tulip(a, x, y, c): return wob([(x, y), (x + 1, y - 14), (x, y - 30)], GR, 3) + wob([(x, y - 6), (x + 7, y - 12), (x + 11, y - 21)], GR, 3) + shape(a, [(x - 8, y - 46), (x - 3, y - 40), (x, y - 48), (x + 4, y - 40), (x + 9, y - 46), (x + 7, y - 32), (x, y - 27), (x - 7, y - 32)], c, w=2.4, gap=3.4)
def house(a, x, y): return shape(a, [(x - 34, y), (x - 34, y - 48), (x + 34, y - 48), (x + 34, y)], '#FFD98A', OR) + shape(a, [(x - 42, y - 48), (x, y - 82), (x + 42, y - 48)], RD) + shape(a, [(x - 9, y), (x - 9, y - 28), (x + 9, y - 28), (x + 9, y)], BR, gap=3.6) + ''.join(shape(a, [(q - 7, y - 38), (q + 7, y - 38), (q + 7, y - 24), (q - 7, y - 24)], '#8FD0F5', BL, 2.2) for q in (x - 22, x + 22))
def kid(a, x, y, k):   # a child the way a five-year-old draws one, feet at (x,y), about 118 high
    c = (PK, BL, GR, OR)[k % 4]; sk = ('#D79A6B', '#B87A4E', '#C98A5E', '#9C6440')[k % 4]; H = '#3A241A'; o = ''
    o += ''.join(wob([(x + s * 8, y - 30), (x + s * 8.5, y - 14), (x + s * 9, y - 2)], sk, 4) + wob([(x + s * 9, y - 1), (x + s * 13, y - .5), (x + s * 17, y - 2)], NV, 4.4) for s in (-1, 1))
    o += wob([(x - 9, y - 56), (x - 22, y - 60), (x - 32, y - 76)], sk, 4) + wob([(x + 9, y - 56), (x + 21, y - 52), (x + 30, y - 46)], sk, 4)
    o += shape(a, [(x - 9, y - 62), (x + 9, y - 62), (x + 20, y - 28), (x - 20, y - 28)] if k % 2 == 0 else [(x - 13, y - 62), (x + 13, y - 62), (x + 14, y - 28), (x - 14, y - 28)], c)
    o += at(x - 33, y - 80, path('M-15 -6H15V6H-15Z', '#fff') + shape(a, [(-15, -6), (15, -6), (15, 6), (-15, 6)], '#EAF3FC', BL, 2.2) + shape(a, [(-4, -6), (4, -6), (4, 6), (-4, 6)], RD, w=2, gap=2.6), r=-24)
    if k % 2 == 0: o += ''.join(wob([(x + s * 15, y - 82), (x + s * 23, y - 72), (x + s * 21, y - 58)], H, 5) + circ(x + s * 21, y - 62, 3.4, YL) for s in (-1, 1))
    o += path(poly(oval(x, y - 78, 17, 17, 20)), '#fff') + shape(a, oval(x, y - 78, 17, 17), sk, w=2.6, gap=3.2)
    o += circ(x - 6, y - 78, 1.9, H) + circ(x + 6, y - 78, 1.9, H) + wob([(x - 6, y - 71), (x, y - 67), (x + 6, y - 71)], RD, 2.2, j=.3) + circ(x - 10, y - 72, 2.6, PK, o=.6) + circ(x + 10, y - 72, 2.6, PK, o=.6)
    return o + wob([(x - 15, y - 88), (x, y - 95), (x + 15, y - 88)], H, 6) + path(f'M{x-26} {y-100}L{x} {y-111}L{x+26} {y-100}L{x} {y-89}Z', '#fff') + shape(a, [(x - 26, y - 100), (x, y - 111), (x + 26, y - 100), (x, y - 89)], NV, gap=3, ang=10) + wob([(x, y - 100), (x + 16, y - 97), (x + 20, y - 84)], YL, 2.4, j=.4) + circ(x + 20, y - 82, 3, YL)
LET = {'A': 'M-15 17L0 -18L15 17M-9.5 5H9.5', 'B': 'M-12 -17V17M-12 -17H1C14 -17 14 -1 0 -1H-12M0 -1C17 -1 17 17 1 17H-12', 'C': 'M15 -10C8 -22 -15 -20 -15 0S8 22 15 10'}
def block(a, L, c, c2, s=76):   # a wooden letter block, centre of its front face at (0,0)
    h = s / 2; w = a.lin('#F3CF9C', '#E2B276', a=60)
    o = path(f'M{-h} {-h}L{-h+15} {-h-14}H{h+15}L{h} {-h}Z', '#FBE3BD') + path(f'M{h} {-h}L{h+15} {-h-14}V{h-14}L{h} {h}Z', '#C08A50') + path(f'M{h+3.4} {-h+3}L{h+11.6} {-h-5}V{h-18}L{h+3.4} {h-9}Z', c2, o=.85)
    o += path(f'M{-h+9} {-h-4}L{-h+16} {-h-10.4}H{h+5}L{h-2} {-h-4}Z', c, o=.55)
    o += rect(-h, -h, s, s, w, 4) + ''.join(line(f'M{-h+4} {y}q18 {-3} 34 0t34 0', '#C99657', .8, o=.55) for y in (-h + 4.5, h - 4)) + rect(-h + 8, -h + 8, s - 16, s - 16, c, 7) + rect(-h + 8, -h + 8, s - 16, s - 16, a.lin(('#fff', 0, .28), ('#fff', .5, 0), ('#000', 1, .12)), 7) + rect(-h + 12, -h + 12, s - 24, s - 24, 'none', 5, stroke='#fff', sw=1.6, so=.65)
    return o + line(LET[L], c2, 9, t='translate(1.6 2.4)') + line(LET[L], '#fff', 9) + rect(-h, -h, s, 2, '#fff', 1, o=.5)
def realcap(a, w=104): return gradcap(a, w, ('#33509A', '#1C2C5C'), YL)
def crayon(a, c, d, l=92): return ell(3, 7, l * .5, 6, '#0E4A66', o=.22) + rect(-l * .5, -8, l * .78, 16, a.lin(c, '#fff', c, d, a=90), 2) + rect(-l * .4, -8, l * .58, 16, a.lin(c, d), 0) + ''.join(line(f'M{x*l} -8V8', '#22356B', 1.6, o=.7) for x in (-.37, .15)) + line(f'M{-l*.28} 0q4 -5 8 0t8 0t8 0', '#22356B', 1.6, o=.7) + path(f'M{l*.28} -7L{l*.44} -3.4Q{l*.48} 0 {l*.44} 3.4L{l*.28} 7Z', d)
def diploma(a): return ell(2, 13, 62, 7, '#0E4A66', o=.25) + rect(-56, -13, 112, 26, a.lin('#E3EDF8', '#fff', '#C2D3E6'), 6) + ell(56, 0, 5, 13, '#F4F8FD', stroke='#9FB4CE', sw=1) + ell(56, 0, 2.4, 7, 'none', stroke='#9FB4CE', sw=1) + rect(-7, -13, 14, 26, RD) + ''.join(path(f'M0 0C{s*8} -20 {s*30} -20 {s*26} -2C{s*22} 9 {s*8} 7 0 0Z', '#FF6A55', stroke='#B92A1C', sw=.8) for s in (-1, 1)) + circ(0, 0, 5, '#B92A1C')
def cstar(a, x, y, r, c): return shape(a, [(x + (r if i % 2 == 0 else r * .45) * math.cos(-math.pi / 2 + i * math.pi / 5), y + (r if i % 2 == 0 else r * .45) * math.sin(-math.pi / 2 + i * math.pi / 5)) for i in range(10)], c, w=2, gap=3)
TB = ('#CDF1DF', '#A6E3C8', '#86D2B2')
def scene(a):
    a.add(rect(0, 0, 400, 600, '#FFFFFF'), ccloud(58, 262, .95), ccloud(196, 236, .6), rainbow(200, 474, 172), sun(a, 340, 264, 20))
    a.add(house(a, 62, 556), tulip(a, 316, 556, RD), tulip(a, 342, 552, PU), tulip(a, 368, 557, OR), tulip(a, 118, 556, PK), grass(4, 400, 562), rect(0, 220, 400, 350, grain(a)))
    a.add(rect(0, 562, 400, 260, a.lin(*TB)), rect(0, 562, 400, 5, '#fff', o=.6), *(line(f'M{200+x*.8:.0f} 568L{200+x*1.7:.0f} 820', '#5FB593', 1.6, o=.6) + line(f'M{202+x*.8:.0f} 568L{202.5+x*1.7:.0f} 820', '#fff', 1, o=.5) for x in range(-270, 271, 60)), *(circ(200 + (x + s * 8) * q, y, 1.7, '#5FB593') for x in range(-270, 271, 60) for s in (-1, 1) for y, q in ((580, .84),)))
    a.add(at(52, 790, crayon(a, OR, '#D96200'), r=-18), at(344, 800, crayon(a, PU, '#6233A3'), r=14), at(214, 806, crayon(a, GR, '#1F7A35'), r=4))
    a.add(g('mat', ell(208, 618, 104, 12, '#0E4A66', o=.28)))
    for i, (L, x, c, d) in enumerate((('A', 158, RD, '#A82417'), ('B', 242, BL, '#1C57A0'), ('C', 200, GR, '#1F7A35'))):
        y = 578 if i < 2 else 502; a.add(g(f'blk b{i}', at(x, y, block(a, L, c, d)), circ(x, y, 46, '#fff', fo=0), tap=True))
    a.add(g('kcap', at(206, 442, realcap(a))), g('dip', at(200, 672, diploma(a), r=-4)))
    for i, (x, y, r, c) in enumerate(((104, 452, 15, OR), (300, 446, 17, PK), (128, 392, 11, BL), (282, 384, 12, RD), (26, 356, 10, PU), (372, 372, 11, GR))): a.add(g(f'st s{i}', cstar(a, x, y, r, c)))
def cover(a):
    a.add(rect(0, 0, 400, 480, '#FFFFFF'), sun(a, 344, 70, 25), ccloud(62, 74, 1.1), ccloud(200, 48, .8), rainbow(200, 298, 188))
    a.add(*(kid(a, x, y, k) for x, y, k in ((48, 414, 0), (112, 406, 1), (306, 406, 2), (366, 414, 3))), *(cstar(a, x, y, r, c) for x, y, r, c in ((150, 262, 11, OR), (258, 250, 13, PK), (98, 262, 8, BL), (306, 268, 8, RD))), grass(2, 400, 420, 18), rect(0, 40, 400, 390, grain(a)))
    a.add(ell(208, 442, 98, 9, '#22356B', o=.2), at(166, 408, block(a, 'A', RD, '#A82417'), s=.88), at(240, 408, block(a, 'B', BL, '#1C57A0'), s=.88), at(203, 341, block(a, 'C', GR, '#1F7A35'), s=.88), at(209, 288, realcap(a, 96)))
for n, f, h in (('scene', scene, 820), ('cover', cover, 480)): a = Art(400, h); f(a); a.save(OUT + n + '.svg')
a = Art(240, 44); a.add(*(wob([(x + i * 8, 24 + (4 if i % 2 else -4)) for i in range(9)], c, 3.4) for x, c in ((10, BL), (166, GR))), *(at(x, 24, block(a, L, c, d), s=.38) for x, L, c, d in ((92, 'A', RD, '#A82417'), (122, 'B', BL, '#1C57A0'), (152, 'C', GR, '#1F7A35')))); a.save(OUT + 'divider.svg')
