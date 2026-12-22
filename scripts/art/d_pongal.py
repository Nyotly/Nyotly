"""Pongal (pongal-001): a painted clay pot on a brick stove between sugarcanes; the milk rises and boils over as the sun comes up."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/pongal-001/assets/')
KW = '#FFF8E6'
def kolam(a, R=170, c=KW, w=2.4):   # rice-flour kolam: one woven line round a grid of dots
    o = ring(16, R * .8, ell(0, 0, R * .2, R * .17, 'none', stroke=c, sw=w)) + ring(16, R * .8, circ(0, 0, w * 1.25, c)) + ring(16, R * 1.0, circ(0, 0, w * 1.1, c), 11.25)
    o += ring(8, R * .43, path(f'M0 {R*.2}C{-R*.22} {R*.02} {-R*.12} {-R*.14} 0 {-R*.22}C{R*.12} {-R*.14} {R*.22} {R*.02} 0 {R*.2}Z', 'none', stroke=c, sw=w)) + ring(8, R * .43, circ(0, 0, w * 1.4, c)) + ring(8, R * .54, circ(0, 0, w * 1.2, c), 22.5)
    return o + ring(8, R * .17, ell(0, 0, R * .1, R * .16, 'none', stroke=c, sw=w)) + ring(8, R * .2, circ(0, 0, w * 1.1, c)) + circ(0, 0, w * 1.6, c)
def cane(a, h=330, w=13):   # sengarumbu, the dark red-violet sugarcane of Pongal, standing on (0,0)
    f = a.lin('#3E1024', '#A8476B', '#7A2546', '#3A0E20', a=0); o = rect(-w / 2, -h, w, h, f, 4); n = max(4, round(h / 42))
    for i in range(1, n): y = -h * i / n; o += rect(-w * .58, y - 3, w * 1.16, 6, a.lin('#5E7A2A', '#E3E59A', '#6E8A30', a=0), 2) + line(f'M{-w*.26} {y-7}V{y-26}', '#F2B8CC', 1.3, o=.55)
    def bl(l, b, c): return path(f'M-3 4C{b*.1} {-l*.6} {b*.5} {-l} {b} {-l*.86}C{b*1.35} {-l*.74} {b*1.5} {-l*.42} {b*1.55} {-l*.12}C{b*1.3} {-l*.5} {b*1.05} {-l*.68} {b*.82} {-l*.7}C{b*.5} {-l*.74} {b*.25} {-l*.4} 4 4Z', c) + line(f'M0 0C{b*.18} {-l*.56} {b*.5} {-l*.86} {b*.95} {-l*.78}', '#DDEB9A', .9, o=.7)
    return o + at(0, -h, ''.join(bl(*q) for q in ((74, -50, '#2F6B2B'), (74, 50, '#2F6B2B'), (100, -34, '#4E8E3A'), (100, 34, '#4E8E3A'), (118, -13, '#76AE4C'), (120, 14, '#8FC25A'))))
def manjal(a, s=1):   # turmeric plant with its fresh root, tied to the pot's neck
    lf = lambda l, w_, c: path(f'M0 0C{-w_} {-l*.3} {-w_*.8} {-l*.8} 0 {-l}C{w_*.8} {-l*.8} {w_} {-l*.3} 0 0Z', c) + line(f'M0 0V{-l*.92}', '#D7EBA0', 1, o=.8) + ''.join(line(f'M0 {-l*k}L{x*w_*.6} {-l*(k+.12)}', '#D7EBA0', .6, o=.5) for k in (.3, .45, .6) for x in (-1, 1))
    rt = ''.join(at(x, y, ell(0, 0, 5.5, 10, a.lin('#F6B53A', '#C9761A', a=0), stroke='#9A5310', sw=.7) + line('M-5 -3H5M-5 3H5', '#9A5310', .7), r=d) for x, y, d in ((-7, 8, 24), (5, 10, -14), (0, 17, 6), (13, 5, -44)))
    return at(0, 0, at(0, 0, lf(64, 12, '#3E8E41'), r=-34) + at(0, 0, lf(60, 11, '#2F7034'), r=30) + at(0, 0, lf(74, 13, '#5FAE4A'), r=-4) + rt, s=s)
def pot_back(a, w): return ell(0, -w * .83, w * .335, w * .068, '#3A0F06')
def foam(a, w, seed=3):   # rising milk; its foot is the pot's rim (y = 0)
    r = random.Random(seed); o = path(f'M{-w*.31} 8C{-w*.36} {-w*.12} {-w*.2} {-w*.25} 0 {-w*.25}C{w*.2} {-w*.25} {w*.36} {-w*.12} {w*.31} 8Z', a.lin('#FFFFFF', '#FFF3DC', '#EBCFA8'))
    pts = [(math.cos(t) * w * .3, -abs(math.sin(t)) * w * .22, r.uniform(.05, .085)) for t in [math.pi * i / 13 for i in range(14)]] + [(r.uniform(-.24, .24) * w, -r.uniform(.02, .19) * w, r.uniform(.035, .075)) for _ in range(22)]
    b = a.rad(('#FFFFFF', 0), ('#FFFDF6', .6), ('#F1DDBF', 1), cx=.38, cy=.3, r=.75)
    return o + ''.join(circ(x, y, q * w, b, stroke='#E6CDA6', sw=.5) for x, y, q in pts)
def pot_front(a, w=180):   # paanai, stands on (0,0); w is its width
    m = a.rad(('#E88B4E', 0), ('#C4572A', .45), ('#7E2C12', 1), cx=.36, cy=.28, r=.85)
    body = f'M{-w*.33} {-w*.83}C{-w*.33} {-w*.76} {-w*.3} {-w*.74} {-w*.3} {-w*.7}C{-w*.5} {-w*.62} {-w*.54} {-w*.36} {-w*.45} {-w*.18}C{-w*.36} {-w*.02} {-w*.18} 0 0 0C{w*.18} 0 {w*.36} {-w*.02} {w*.45} {-w*.18}C{w*.54} {-w*.36} {w*.5} {-w*.62} {w*.3} {-w*.7}C{w*.3} {-w*.74} {w*.33} {-w*.76} {w*.33} {-w*.83}A{w*.33} {w*.066} 0 0 1 {-w*.33} {-w*.83}Z'
    cp = a.clip(path(body, '#000'))
    dec = line(f'M{-w*.6} {-w*.56}Q0 {-w*.44} {w*.6} {-w*.56}M{-w*.6} {-w*.24}Q0 {-w*.11} {w*.6} {-w*.24}', KW, 2.6) + ''.join(circ(x * w, -w * .515 + (1 - (x / .5) ** 2) * w * .06, 2.4, KW) for x in [i / 14 for i in range(-7, 8)])
    for i in range(-3, 4):   # painted kolam band, narrower towards the edges
        x = math.sin(i * .44) * w * .5; k = math.cos(i * .44); y = -w * .36 + (k - 1) * w * .06; dec += at(x, y, f'<g transform="scale({k:.2f} 1)">' + (ring(4, 0, petal(w * .1, w * .036, KW), 45) + circ(0, 0, w * .02, '#F2B01E') if i % 2 == 0 else line(f'M0 {-w*.09}L{w*.055} 0L0 {w*.09}L{-w*.055} 0Z', KW, 2.2) + circ(0, 0, w * .02, '#F2B01E')) + '</g>')
    o = path(body, m) + g('', dec, cp=cp) + ell(-w * .27, -w * .5, w * .05, w * .12, '#fff', o=.22, t=f'rotate(24 {R(-w*.27)} {R(-w*.5)})') + path(f'M{-w*.345} {-w*.845}A{w*.345} {w*.072} 0 0 0 {w*.345} {-w*.845}L{w*.335} {-w*.79}A{w*.335} {w*.072} 0 0 1 {-w*.335} {-w*.79}Z', a.lin('#F09A5A', '#A8431F'))
    o += line(f'M{-w*.3} {-w*.715}Q0 {-w*.645} {w*.3} {-w*.715}', '#F2C24A', 5) + line(f'M{-w*.3} {-w*.715}Q0 {-w*.645} {w*.3} {-w*.715}', '#B9761A', 5, dash='1.5 5')
    return o + at(0, -w * .6, circ(0, 0, w * .045, '#F2B01E') + circ(0, 0, w * .022, '#C21F1A'))
def spill(w):   # milk over the front rim: one sheet that ends in runs of different lengths; (0,0) is the middle of the mouth
    rim = lambda x: math.sqrt(max(0, 1 - (x / .345) ** 2)) * w * .07 - w * .015
    runs = ((-.285, .3, .036), (-.18, .16, .034), (-.065, .5, .042), (.06, .22, .034), (.17, .4, .04), (.285, .2, .034)); d = f'M{-w*.335} {rim(-.335)-w*.05}'; sh = ''
    for x, l, q in runs:
        y0 = rim(x) + w * .035; y1 = rim(x) + l * w; X, Q = x * w, q * w
        d += f'Q{X-Q*1.25} {y0} {X-Q} {y0+l*w*.25}C{X-Q*.8} {y1-l*w*.35} {X-Q*1.3} {y1-Q*1.6} {X-Q*1.15} {y1-Q*.6}C{X-Q} {y1+Q*.7} {X+Q} {y1+Q*.7} {X+Q*1.15} {y1-Q*.6}C{X+Q*1.3} {y1-Q*1.6} {X+Q*.8} {y1-l*w*.35} {X+Q} {y0+l*w*.25}Q{X+Q*1.25} {y0} {X+Q*1.55} {rim(x+q*1.5)+w*.022}'
        sh += line(f'M{X+Q*.55} {y0+l*w*.2}Q{X+Q*.4} {y1-l*w*.3} {X+Q*.75} {y1-Q*.7}', '#E6CDA6', 1.6) + ell(X - Q * .45, y1 - Q * .9, Q * .18, Q * .5, '#fff')
    return d + f'L{w*.335} {rim(.335)-w*.05}Q0 {w*.04} {-w*.335} {rim(-.335)-w*.05}Z', sh
def drips(w): d, sh = spill(w); return g('pg-drip', path(d, '#6B1F0A', o=.28, t='translate(2.500 3)'.replace('.500', '.5')), path(d, '#FFFBF0'), sh)
def stove(a, w=230, h=62):   # three-sided brick stove with its fire; the pot's foot rests at y = -h
    r = random.Random(6)
    def bricks(x, bw, rows): return ''.join(rect(x + (bw * .5 if (j % 2) else 0) * .0 + k * bw / 2, -h + j * h / rows, bw / 2 - 1.4, h / rows - 1.6, r.choice(('#B8472A', '#A33A20', '#C9563A')), 2) + rect(x + k * bw / 2, -h + j * h / rows, bw / 2 - 1.4, 3, '#E2805E', 1, o=.7) for j in range(rows) for k in range(2))
    o = ell(0, 2, w * .62, 13, '#2A0A04', o=.5) + rect(-w * .5, -h, w, h, '#3A0F06', 3) + at(0, -6, glow(a, w * .3, '#FF9A2E', .9))
    logs = ''.join(at(x, -5, rect(-44, -6, 88, 12, a.lin('#8A5A34', '#5A3418'), 5) + ell(s * 44, 0, 4.5, 6, '#E0B482', stroke='#5A3418', sw=1), r=d) for x, d, s in ((-26, 9, -1), (28, -8, 1)))
    fl = g('pg-fire', *(at(x, -7, flame(q)) for x, q in ((-44, 40), (44, 42), (-22, 52), (23, 50), (0, 58))))
    return o + logs + fl + bricks(-w * .5, w * .27, 4) + bricks(w * .23, w * .27, 4) + ''.join(at(s * w * .365, -h * .5, line('M-8 0H8M-8 -6H8M-8 6H8', KW, 2.2) + circ(0, 0, 3, '#C21F1A')) for s in (-1, 1))
def jaggery(a, s=1): return at(0, 0, ell(0, 4, 48, 8, '#2A0A04', o=.4) + ell(0, 0, 46, 9, a.lin('#FCE28A', '#B8791F')) + ell(0, -2, 40, 6.5, '#C98B22') + path('M-38 -3C-30 -20 -14 -24 -6 -22C4 -20 10 -10 12 -3Z', '#FFFBF0') + ''.join(circ(x, y, 1.2, '#E6D3AE') for x, y in ((-26, -8), (-18, -14), (-10, -9), (-3, -13), (3, -7), (-30, -5), (-14, -5))) + ''.join(at(x, y, path('M-9 0C-9 -8 -6 -13 0 -13C6 -13 9 -8 9 0Z', a.lin('#D9812E', '#8A4312'))) for x, y in ((18, -2), (32, -2), (25, -12))), s=s)
def leafplate(a, s=1): return at(0, 0, ell(0, 5, 54, 8, '#2A0A04', o=.4) + path('M-56 0Q-24 -17 4 -14Q36 -16 56 -3Q30 11 0 9Q-32 12 -56 0Z', a.lin('#5FB85A', '#2F7034')) + line('M-54 0Q0 -4 54 -3', '#C9EDA6', 1.3) + at(-20, -4, coconut(a, 15)) + ''.join(at(16, -30, path('M-3.5 0C-8 12 -7 24 0 34Q3 36 5 33C6 22 6 11 3 0Z', a.lin('#FFE07A', '#D99A1E'), stroke='#A8701A', sw=.8), r=d) for d in (-34, -12, 10, 32)) + rect(12, -36, 8, 8, '#6E8A30', 2), s=s)
def house(a):   # tiled village house with a pillared verandah, standing on (0,0)
    t = a.tile(10, 8, rect(0, 0, 10, 8, '#B8472A') + path('M0 0Q5 9 10 0', 'none', stroke='#7E2C12', sw=1.4))
    return rect(-66, -46, 132, 46, '#FFF1D0') + rect(-66, -10, 132, 10, '#C9563A') + ''.join(rect(-66 + i * 16.5, -10, 8, 10, KW) for i in range(8)) + rect(-12, -38, 24, 30, '#5E3A1C') + line('M-12 -38H12', '#F2B01E', 3) + ''.join(rect(x, -46, 5, 38, '#8A4A22') for x in (-58, -30, 26, 54)) + path('M-82 -44L-54 -82H54L82 -44Z', t) + line('M-54 -82H54', '#7E2C12', 4) + line('M-82 -44H82', '#7E2C12', 3)
def gopuram(c='#D98A2A'): return ''.join(path(f'M{-26+i*4.4} {-i*13}H{26-i*4.4}L{24-i*4.4} {-13-i*13}H{-24+i*4.4}Z', c) for i in range(5)) + path('M-5 -65Q0 -76 5 -65Z', c) + line('M-4 -72V-78M0 -74V-81M4 -72V-78', c, 1.4)
def back(a, W, y, H):
    r = random.Random(9); o = at(W * .2, y, gopuram('#E9A63A')) + ''.join(at(x, y + 4, palm(a, h, ('#A7B04A', '#7E9A3A'), )) for x, h in ((W * .3, 54), (W * .72, 62), (W * .8, 46)))
    o += rect(0, y, W, 90, a.lin('#A9C64A', '#5E9A3A')) + ''.join(path(f'M0 {y+k*k*3+5}Q{W*.5} {y+k*k*3-1} {W} {y+k*k*3+6}V{y+k*k*3+9+k*2}Q{W*.5} {y+k*k*3+4+k*2} 0 {y+k*k*3+8+k*2}Z', '#D6E27A', o=.6) for k in range(5))
    return o + ''.join(line(f'M{r.uniform(0,W):.0f} {y+16+q*50:.0f}q2 {-6-q*7:.0f} 5 {-8-q*8:.0f}', '#3E7A2B' if i % 2 else '#E3C23A', 1.6) for i in range(70) for q in (r.random(),))
def rays(R_, n, c, o): return ring(n, 0, path(f'M0 0L{-R_*.05} {-R_}H{R_*.05}Z', c), 0) if 0 else g('', ring(n, 0, path(f'M0 0L{-R_*.055} {-R_}H{R_*.055}Z', c)), o=o)
def scene(a):
    W, H = 400, 820
    a.add(rect(0, 0, W, H, a.lin(('#F2A516', 0), ('#FFC02E', .22), ('#FFDD78', .44), ('#FFF0B8', .56))))
    a.add(g('pg-rays', at(200, 352, rays(560, 24, '#FFE79A', .55))), g('pg-sun', at(200, 352, glow(a, 190, '#FFF6C8', .95) + circ(0, 0, 74, a.lin('#FFFBE0', '#FFD23A', '#FF9A1E')))))
    a.add(back(a, W, 470, H), at(318, 520, house(a), s=.78))
    a.add(rect(0, 518, W, 310, a.lin('#C25A34', '#9A3412', '#6B1F0A')), line('M0 519H400', '#E89A6A', 2, o=.6), ''.join(ell(a.rng.uniform(0, 400), a.rng.uniform(530, 815), a.rng.uniform(4, 14), 1.4, '#E08A5E', o=.3) for _ in range(40)))
    a.add(at(200, 684, f'<g transform="scale(1.06 .52)">{kolam(a, 176)}</g>'))
    for s in (-1, 1): a.add(at(200 + s * 172, 616, cane(a, 316), r=s * -3), at(200 + s * 142, 632, cane(a, 282), r=s * -5))
    a.add(at(200, 640, stove(a, 214, 62)))
    a.add(at(200, 588, pot_back(a, 190) + g('pg-foam', at(0, -190 * .83, foam(a, 190))) + pot_front(a, 190) + at(0, -190 * .805, drips(190)) + at(-62, -136, manjal(a, .9), r=-28) + at(66, -134, manjal(a, .84), r=30)))
    a.add(g('pg-steam', *(line(f'M{x} {y}q-12 -16 0 -32t0 -32', '#fff', 7, o=.5) for x, y in ((160, 388), (204, 372), (246, 390)))))
    a.add(at(74, 668, jaggery(a, 1)), at(326, 670, leafplate(a, 1)))
def cover(a):
    W, H = 400, 480
    a.add(rect(0, 0, W, H, a.lin(('#FFB91F', 0), ('#FFDB6E', .55), ('#FFF0B8', .75))), at(200, 172, rays(520, 24, '#FFEFB0', .7) + glow(a, 210, '#FFFBE0', .95) + circ(0, 0, 112, a.lin('#FFFBE0', '#FFD23A', '#FF9A1E'))))
    a.add(back(a, W, 330, H), rect(0, 372, W, 120, a.lin('#C25A34', '#A8401F')), at(200, 446, f'<g transform="scale(1.16 .4)">{kolam(a, 172)}</g>'))
    for s in (-1, 1): a.add(at(200 + s * 150, 414, cane(a, 300, 15), r=s * -7), at(200 + s * 186, 420, cane(a, 262, 14), r=s * -2))
    a.add(at(200, 452, stove(a, 214, 54)), at(200, 404, pot_back(a, 204) + at(0, -204 * .83, foam(a, 204)) + pot_front(a, 204) + at(0, -204 * .805, drips(204)) + at(-67, -146, manjal(a), r=-28) + at(70, -144, manjal(a, .94), r=30)))
    a.add(at(66, 454, jaggery(a, .95)), at(334, 456, leafplate(a, .95)))
a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg'); a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
B = '#9A3412'
a = Art(260, 54); a.add(line('M8 40H92M168 40H252', B, 2), ''.join(circ(x, 32, 2, B) + circ(400 / 2 + 60 - x, 32, 2, B) for x in range(16, 92, 12)), at(130, 52, f'{pot_back(a, 44)}{at(0, -36.5, foam(a, 44))}{pot_front(a, 44)}'), *(at(130 + s * 28, 50, path('M0 0C-6 -14 -4 -26 2 -34C8 -24 7 -12 0 0Z', '#4E8E3A'), r=s * 26) for s in (-1, 1))); a.save(OUT + 'divider.svg')
a = Art(400, 400); a.add(at(200, 200, kolam(a, 190, '#FFFFFF', 2.6))); a.save(OUT + 'kolam.svg')
