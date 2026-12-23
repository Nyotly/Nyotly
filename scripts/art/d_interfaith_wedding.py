"""Interfaith wedding (interfaith-wedding-001): rust warp and teal weft, two family cloths, woven into one on a small loom.
Cover: two rivers from above, joining and running on side by side. No religious symbol of any kind."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/interfaith-wedding-001/assets/')
WARP = (('#C4562F', '#8F3518', '#F6C9A2'), ('#E9A06C', '#C26B3A', '#8F3518'), ('#F6DFC6', '#DDB48C', '#C4562F')); WEFT = (('#2E8B89', '#145B5C', '#CDEBE4'), ('#8CC7C0', '#4E9A96', '#0F4A4C'), ('#E4F2EC', '#AFD3CB', '#2E8B89'))
P = 36; SW = 33; X0 = 200 - P * 4.5; Y0 = 262; NW, NR = 9, 11
def motif(kind, c, warp):   # small repeat, one per crossing, drawn at the centre of a 36 px square
    if warp:   # rust family: a leaf sprig, a dotted diamond, a plain double line
        return (path('M0 -13Q6 -7 0 0Q-6 -7 0 -13Z', c) + path('M0 2Q9 1 11 9Q2 11 0 2Z', c) + path('M0 2Q-9 1 -11 9Q-2 11 0 2Z', c), path('M0 -11L8 0L0 11L-8 0Z', 'none', stroke=c, sw=1.6) + circ(0, 0, 2.4, c) + circ(0, -16, 1.4, c) + circ(0, 16, 1.4, c), line('M-10 -18V18M10 -18V18', c, 1.4) + circ(0, 0, 3.2, c))[kind]
    return (line('M-18 -4Q-9 -12 0 -4T18 -4', c, 1.7) + line('M-18 5Q-9 -3 0 5T18 5', c, 1.7), circ(0, 0, 5.5, 'none', stroke=c, sw=1.6) + ring(6, 9.5, circ(0, 0, 1.3, c)), line('M-18 -10H18M-18 10H18', c, 1.4) + path('M-9 0Q0 -7 9 0Q0 7 -9 0Z', c))[kind]
def strip(a, k, n, warp):   # a strip n crossings long, running from (0,0) to the right (weft) or down (warp), centred on the axis
    c = (WARP if warp else WEFT)[k]; L = n * P; m = a.sym(motif(k, c[2], warp))
    if warp: return rect(-SW / 2, 0, SW, L, a.lin(c[1], (c[0], .18), (c[0], .82), c[1], a=0)) + ''.join(at(0, (i + .5) * P, m) for i in range(n))
    return rect(0, -SW / 2, L, SW, a.lin(c[1], (c[0], .18), (c[0], .82), c[1])) + ''.join(at((i + .5) * P, 0, m) for i in range(n))
def beam(a, y, w=356):
    o = rect(200 - w / 2 + 3, y + 5, w, 20, '#04191A', 9, o=.45) + rect(200 - w / 2, y, w, 20, a.lin('#E0AC78', '#A86B3C', '#6E3F1E'), 10)
    return o + ''.join(line(f'M{200-w/2+16+i*3} {y+5+i*3}Q{200} {y+3+i*4} {200+w/2-20-i*4} {y+6+i*3}', '#6E3F1E', .7, o=.5) for i in range(4)) + ''.join(ell(200 + s * (w / 2 - 6), y + 10, 5, 9, '#8A552D') for s in (-1, 1))
def cross(i, r): return (i + r) % 2 == 0   # True: the warp passes over the weft
def weave(a, moving=True):
    top = Y0; o = ''; kw = [(0, 1, 2)[i % 3] if i < 5 else (0, 1, 2)[(8 - i) % 3] for i in range(NW)]; kr = [abs(r - 5) % 3 for r in range(NR)]
    for i in range(NW): o += at(X0 + (i + .5) * P, top - 18, strip(a, kw[i], NR + 1, True))
    sh = a.lin(('#0A2526', 0, .5), ('#0A2526', .22, 0), ('#0A2526', .78, 0), ('#0A2526', 1, .5), a=0); shv = a.lin(('#3A1408', 0, .5), ('#3A1408', .22, 0), ('#3A1408', .78, 0), ('#3A1408', 1, .5))
    for r in range(NR):
        y = top + (r + .5) * P; s = strip(a, kr[r], NW, False) + ''.join(rect(-P * .0 + i * P, -SW / 2, P, SW, sh) for i in range(NW) if not cross(i, r))
        fr = ''.join(line(f'M{x0} {q}q{d*7} 2 {d*14} {q*.15:.1f}', WEFT[kr[r]][0], 1.8) for x0, d in ((0, -1), (NW * P, 1)) for q in (-11, -4, 4, 11))
        cls = f'wf w{abs(r-5)} ' + ('wl' if r % 2 else 'wr'); o += at(X0, y, g(cls, fr + s) if moving else fr + s)
    for r in range(NR):
        for i in range(NW):
            if cross(i, r): o += at(X0 + (i + .5) * P, top + (r + .5) * P, a.sym(rect(-SW / 2, -P / 2, SW, P, a.lin(WARP[kw[i]][1], (WARP[kw[i]][0], .18), (WARP[kw[i]][0], .82), WARP[kw[i]][1], a=0)) + motif(kw[i], WARP[kw[i]][2], True)) + (g(f'wsh w{abs(r-5)}', rect(-SW / 2, -P / 2, SW, P, shv)) if moving else rect(-SW / 2, -P / 2, SW, P, shv)))
    return o
def flower2(a, r, c): return a.sym(ring(6, 0, petal(r, r * .42, a.lin(c[2], c[1], c[0], a=270), stroke=c[2], sw=.4)) + ring(6, 0, petal(r * .6, r * .26, c[0]), 30) + circ(0, 0, r * .16, '#F2B45C'))
def wreath(a, r):   # half jasmine and teal leaves, half rust blossom and olive leaves, one ring
    o = circ(0, 0, r, 'none', stroke='#7A5636', sw=3); L = (('#6DB2A8', '#1D6B68'), ('#A9B06A', '#66702F'))
    for i in range(28): x, y = pt(r, i * 360 / 28); o += at(x, y, a.sym(leaf(r * .34, r * .085, *L[x > 0])), r=i * 360 / 28 + (35 if i % 2 else 145))
    for i, sz in zip(range(14), (1, .7, .85) * 5): x, y = pt(r, i * 360 / 14 + 12); o += at(x, y, flower2(a, r * .23 * sz, ('#FFFFFF', '#E3F1EC', '#A7CEC6') if x < 0 else ('#F2A27A', '#D0603A', '#9A3A1B')))
    return o
def shuttle(a):
    return shadow(60, 6, .35, '#04191A').replace('cy="0"', 'cy="17"') + path('M-66 0Q-40 -17 0 -17T66 0Q40 17 0 17T-66 0Z', a.lin('#F0C48E', '#B87843', '#7A4522')) + path('M-34 0Q-30 -8 -20 -8H20Q30 -8 34 0Q30 8 20 8H-20Q-30 8 -34 0Z', '#5A3116') + rect(-24, -6, 48, 12, a.lin('#CDEBE4', '#2E8B89', '#145B5C'), 5) + ''.join(line(f'M{x} -6V6', '#CDEBE4', .8, o=.7) for x in range(-20, 21, 4)) + path('M-66 0L-78 0M66 0L78 0', stroke='#C9A15C', sw=3, cap='round')
def scene():
    a = Art(400, 820, 3); a.add(rect(0, 0, 400, 820, a.rad('#1E6E6E', '#0E4A4D', '#07292B', cy=.45, r=.75)))
    a.add(path('M250 0L400 0V360L60 820H0V700Z', a.lin(('#BFE5DA', 0, .12), ('#BFE5DA', 1, .02))))
    H = Y0 + NR * P + 18; a.add(rect(X0 - 8, Y0 - 8, NW * P + 24, NR * P + 40, '#04191A', 6, o=.35))
    a.add(weave(a), beam(a, Y0 - 34), beam(a, H - 4))
    a.add(at(200, Y0 + 5.5 * P, g('wvring', circ(0, 0, 66, '#FBF6EE') + circ(0, 0, 60, 'none', stroke='#C9A15C', sw=1, dash='3 4') + wreath(a, 58) + at(-1, 1, path('M-24 9C-24 -16 8 -16 8 3C8 20 -18 22 -24 9Z', 'none', stroke='#145B5C', sw=5) + path('M24 9C24 -16 -8 -16 -8 3C-8 20 18 22 24 9Z', 'none', stroke='#C4562F', sw=5) + line('M4 -8Q8 -4 8 3', '#145B5C', 5)))))
    a.add(at(70, Y0 + 5.5 * P, g('wvshut', shuttle(a))))
    a.add(''.join(at(X0 + (i + .5) * P, H + 14, ''.join(line(f'M{x} 0Q{x*1.2} 14 {x*.5} 30', WARP[i % 3][0], 1.7) for x in range(-12, 13, 4)) + circ(0, 9, 3.4, WARP[i % 3][2])) for i in range(NW)), beam(a, H - 4))
    a.save(OUT + 'scene.svg')
def cover():
    a = Art(400, 480, 8); r = a.rng; a.add(rect(0, 0, 400, 480, '#B9C08A'))
    F = ('#C9CB93', '#A9B679', '#D9CF9A', '#8FA468', '#E0BF8A', '#9DB07A', '#C7B87A')
    for y in range(-20, 480, 58):   # patchwork of fields
        x = -30 + (y * 7) % 40 - 40
        while x < 420: w = r.randint(48, 96); c = r.choice(F); a.add(at(x, y, path(f'M0 0L{w-3} {r.randint(-6,6)}L{w-3+r.randint(-6,6)} 55L{r.randint(-6,6)} 55Z', c) + ''.join(line(f'M{5+k*8} 6L{5+k*8} 50', '#6E7F45', .8, o=.28) for k in range(int((w - 8) / 8))), r=-9)); x += w
    tl = 'M-40 60C40 40 60 130 110 160C150 185 176 190 186 236C194 280 150 320 158 372C164 420 176 440 170 500'; tr = 'M440 20C380 40 360 110 300 132C250 152 226 180 218 236C212 282 250 320 240 372C232 420 224 440 232 500'
    a.add(line(tl, '#EADDB8', 76), line(tr, '#EADDB8', 76), path('M150 226Q200 210 250 226V500H130V380Z', '#EADDB8'))
    a.add(line(tl, a.lin('#1D6B68', '#2E8B89'), 62), line(tr, a.lin('#C4562F', '#D9784A'), 62))
    # after the meeting: side by side, then in ribbons
    for i, c in enumerate(('#2E8B89', '#D9784A', '#5FAFA8', '#E9A06C', '#1D6B68', '#C4562F', '#8CC7C0')):
        x, w, tx, ty = 162 + i * 13, 8, 193 + i * 2.2, 214 + abs(i - 3) * 16; e = (i % 2) * 10
        a.add(path(f'M{tx} {ty}C{172+i*8-w} 300 {x-24-w} 320 {x-8+e-w} 380S{x-4-w} 440 {x-6-w} 500H{x-6+w}C{x-4+w} 440 {x-6+e+w+4} 420 {x-8+e+w} 380S{172+i*8+w} 300 {tx} {ty}Z', c))
    for d, c in ((-14, '#BFE5DA'), (0, '#8CC7C0'), (13, '#BFE5DA')): a.add(at(d * .4, d, line(tl.split('C194')[0], c, 1.2, dash='34 16', o=.75)))
    for d, c in ((-14, '#FBE0C6'), (0, '#F3B98E'), (13, '#FBE0C6')): a.add(at(d * .4, d, line(tr.split('C212')[0], c, 1.2, dash='34 16', o=.8)))
    def crown(c, s): return shadow(12 * s, 9 * s, .25, '#2F3A1C').replace('cx="0" cy="0"', f'cx="{4*s}" cy="{5*s}"') + ''.join(circ(*pt(6 * s, k * 60), 6.5 * s, c[0]) for k in range(6)) + circ(-2 * s, -2 * s, 6 * s, c[1])
    ts = [a.sym(crown(c, 1)) for c in (('#4F7A46', '#7FA45E'), ('#3E6A4C', '#6B9A6C'), ('#C7793F', '#EDA765'))]
    def river(x, y):
        import re as _; 
        def near(p, q, rr): return (x - p) ** 2 + (y - q) ** 2 < rr ** 2
        T = ((-20, 58), (20, 58), (50, 90), (80, 135), (110, 160), (150, 185), (180, 215), (186, 250), (170, 300), (158, 350), (160, 400), (170, 450), (420, 26), (390, 40), (365, 70), (335, 110), (300, 132), (260, 152), (230, 185), (218, 240), (228, 300), (240, 350), (236, 400), (228, 450), (200, 250), (200, 300), (200, 350), (200, 400), (200, 450), (200, 480), (175, 480), (230, 480)); return any(near(p, q, 50) for p, q in T)
    n = 0
    while n < 74:
        x, y = r.uniform(0, 400), r.uniform(0, 480)
        if not river(x, y): a.add(at(x, y, ts[(0, 0, 1, 1, 2)[n % 5]], s=r.uniform(.7, 1.35))); n += 1
    def house(c): return rect(-10, -7, 22, 16, '#2F3A1C', 1, o=.25) + rect(-12, -9, 22, 8, c, 1) + rect(-12, -1, 22, 8, '#8F3518' if c != '#2E8B89' else '#145B5C', 1)
    for x, y, c, t in ((40, 170, '#2E8B89', 20), (70, 196, '#2E8B89', -8), (28, 208, '#2E8B89', 40), (352, 156, '#D9784A', -18), (322, 184, '#D9784A', 12), (366, 194, '#D9784A', 34)): a.add(at(x, y, house(c), r=t))
    def boat(c): return path('M0 -26Q9 -8 7 12Q4 22 0 24Q-4 22 -7 12Q-9 -8 0 -26Z', '#04191A', o=.25, t='translate(4 4)') + path('M0 -26Q9 -8 7 12Q4 22 0 24Q-4 22 -7 12Q-9 -8 0 -26Z', '#FBF6EE') + path('M0 -18Q5 -6 4 10Q0 15 -4 10Q-5 -6 0 -18Z', c) + line('M-5 2H5M-5 8H5', '#FBF6EE', 1.6) + line('M0 28V48M-5 30L-12 50M5 30L12 50', '#fff', 1.2, o=.6)
    a.add(at(186, 318, boat('#145B5C'), r=186), at(220, 318, boat('#8F3518'), r=174)); a.save(OUT + 'cover.svg')
def divider():
    a = Art(240, 40); pts = lambda ph: [(10 + x * 2.2, 20 + math.sin(x / 100 * math.pi * 6 + ph) * 9 * math.sin(x / 100 * math.pi) ** .5) for x in range(0, 101, 2)]
    d = lambda p: 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in p); A, B = pts(0), pts(math.pi); a.add(line(d(A), '#145B5C', 5), line(d(B), '#F4F6F1', 8), line(d(B), '#C4562F', 5))
    for k in range(6):
        if k % 2: i = round(k * 50 / 6); s = A[max(0, i - 3):i + 4]; a.add(line(d(s), '#F4F6F1', 8).replace('round', 'butt'), line(d(A[max(0, i - 4):i + 5]), '#145B5C', 5))
    a.save(OUT + 'divider.svg')
os.makedirs(OUT, exist_ok=True); scene(); cover(); divider()
