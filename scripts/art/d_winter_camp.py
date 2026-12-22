"""Winter camp (winter-camp-001): cranberry mittens round a snow globe; shaken, the mist clears on a Himachali camp with a bonfire."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/winter-camp-001/assets/')
C, CD, N = '#C4214B', '#8E1233', '#1D3F63'   # cranberry, its shade, winter navy
def deodar(a, h=150, c=('#2F6E6A', '#1C4B50'), snow='#FFFFFF'):   # Himalayan cedar: level, drooping tiers with snow on them; stands on (0,0)
    o = rect(-h * .025, -h * .3, h * .05, h * .3, '#5B4034')
    for i in range(7):
        t = i / 6; w = h * (.3 - .235 * t); y = -h * (.12 + .125 * i); q = h * .085
        o += path(f'M{-w:.1f} {y+q*.55:.1f}Q{-w*.5:.1f} {y-q*.1:.1f} {-w*.16:.1f} {y-q*1.5:.1f}H{w*.16:.1f}Q{w*.5:.1f} {y-q*.1:.1f} {w:.1f} {y+q*.55:.1f}Q{w*.72:.1f} {y+q*.25:.1f} {w*.55:.1f} {y+q*.7:.1f}Q{w*.36:.1f} {y+q*.3:.1f} {w*.18:.1f} {y+q*.75:.1f}Q0 {y+q*.35:.1f} {-w*.18:.1f} {y+q*.75:.1f}Q{-w*.36:.1f} {y+q*.3:.1f} {-w*.55:.1f} {y+q*.7:.1f}Q{-w*.72:.1f} {y+q*.25:.1f} {-w:.1f} {y+q*.55:.1f}Z', a.lin(c[0], c[1], a=20))
        o += path(f'M{-w*.94:.1f} {y+q*.44:.1f}Q{-w*.5:.1f} {y-q*.12:.1f} {-w*.18:.1f} {y-q*1.2:.1f}Q{-w*.1:.1f} {y-q*.55:.1f} {-w*.34:.1f} {y-q*.02:.1f}Q{-w*.6:.1f} {y+q*.14:.1f} {-w*.94:.1f} {y+q*.44:.1f}Z', snow, o=.95) + path(f'M{w*.2:.1f} {y-q*.7:.1f}Q{w*.5:.1f} {y-q*.05:.1f} {w*.88:.1f} {y+q*.4:.1f}Q{w*.44:.1f} {y+q*.22:.1f} {w*.2:.1f} {y-q*.7:.1f}Z', snow, o=.7)
    return o + path(f'M0 {-h}L{-h*.02} {-h*.93}H{h*.02}Z', c[0])
def peaks(a, W, y, h, c=('#C9E0F2', '#9DC3E0'), seed=1):
    r = random.Random(seed); xs = [-20 + i * (W + 40) / 5 for i in range(6)]; o = ''
    for i, x in enumerate(xs):
        ph = h * r.uniform(.66, 1); w = W * .19
        o += path(f'M{x-w:.0f} {y}L{x:.0f} {y-ph:.0f}L{x+w:.0f} {y}Z', c[0]) + path(f'M{x:.0f} {y-ph:.0f}L{x+w:.0f} {y}H{x+w*.12:.0f}L{x-w*.1:.0f} {y-ph*.5:.0f}L{x+w*.08:.0f} {y-ph*.7:.0f}Z', c[1]) + path(f'M{x:.0f} {y-ph:.0f}L{x-w*.34:.0f} {y-ph*.66:.0f}L{x-w*.16:.0f} {y-ph*.7:.0f}L{x-w*.04:.0f} {y-ph*.58:.0f}L{x+w*.1:.0f} {y-ph*.72:.0f}L{x+w*.3:.0f} {y-ph*.7:.0f}Z', '#fff')
    return o
def house(a, s=1):   # a hill house of stone and deodar beams (kath-kuni), slate roof with snow, wooden balcony
    st = '#C9D2DA'; o = rect(-52, -66, 104, 66, st) + ''.join(rect(-54, y, 108, 6, '#8A5532') for y in (-64, -48, -32, -16)) + ''.join(rect(-50 + ((j * 13 + i * 26) % 100), -58 + j * 16, 14, 9, '#A9B6C2', 1) for j in range(4) for i in range(4))
    o += rect(-12, -40, 24, 40, '#6E3B20') + rect(-9, -37, 18, 37, '#A8582E') + ''.join(rect(x - 9, -42, 18, 20, '#6E3B20') + rect(x - 6.5, -39.5, 13, 15, '#5E7F9C') for x in (-33, 33))
    o += rect(-66, -112, 132, 46, '#A8683C') + ''.join(line(f'M{x} -112V-66', '#7E4826', 1.4) for x in range(-60, 66, 12)) + ''.join(rect(x - 9, -106, 18, 20, '#6E3B20') + rect(x - 6.5, -103.5, 13, 15, '#5E7F9C') for x in (-40, 0, 40)) + rect(-70, -82, 140, 4, '#6E3B20') + ''.join(rect(x, -82, 3, 16, '#6E3B20') for x in range(-68, 70, 9)) + rect(-72, -67, 144, 5, '#6E3B20')
    o += path('M-82 -106L-38 -156H38L82 -106L70 -108H-70Z', '#6F8499') + path('M-86 -104L-40 -160H40L86 -104Q76 -96 68 -106Q56 -98 46 -108Q30 -100 14 -109Q0 -101 -16 -109Q-30 -100 -46 -108Q-58 -98 -68 -106Q-78 -96 -86 -104Z', '#fff') + path('M40 -160L86 -104Q76 -96 68 -106L30 -160Z', '#CFE1F0')
    return f'<g transform="scale({s})">' + o + g('wc-win', *(rect(x - 6.5, y, 13, 15, '#FFD46B') for x, y in ((-33, -39.5), (33, -39.5), (-40, -103.5), (0, -103.5), (40, -103.5)))) + '</g>'
def camper(c, cap, s=1, sc='#FFFFFF'):   # a child in coat and woollen cap, seen from behind; sits on (0,0)
    return f'<g transform="scale({s})">' + ell(0, 0, 20, 4, '#7FA3C4', o=.5) + path('M-17 0C-20 -24 -10 -32 0 -32C10 -32 20 -24 17 0Z', c) + circ(-12, -38, 3.4, '#C68A5C') + circ(12, -38, 3.4, '#C68A5C') + circ(0, -42, 12, '#3a241c') + path('M-12 -33Q0 -26 12 -33L13 -27Q0 -19 -13 -27Z', sc) + path('M3 -26L11 -28L14 -9L6 -8Z', sc) + line('M7 -13l6 -1', c, 2) + path('M-12.5 -42C-13 -62 13 -62 12.5 -42Q0 -37 -12.5 -42Z', cap) + line('M-12 -43Q0 -38 12 -43', '#fff', 3.6) + circ(0, -59, 5, '#fff') + '</g>'
def bonfire(a, s=1):
    logs = ''.join(at(0, 0, rect(-26, -5, 52, 9, '#7A4A2A', 4) + ell(26, -.5, 3, 4.5, '#E2B98A'), r=r) for r in (16, -16, 0)); st = ''.join(ell(x, 7 + (3 if abs(x) < 24 else 0), 7, 5, c) for x, c in ((-32, '#8FA0B0'), (-20, '#A9B6C2'), (-7, '#8FA0B0'), (7, '#A9B6C2'), (20, '#8FA0B0'), (32, '#A9B6C2')))
    return f'<g transform="scale({s})">' + logs + g('wc-fire', at(0, -10, glow(a, 78, '#FFB347', .8)), at(0, 0, flame(62)), at(-13, 0, flame(38)), at(13, 0, flame(42))) + st + '</g>'
def flakestar(r=10, c='#fff', w=1.6): return ring(6, 0, line(f'M0 0V{-r}M0 {-r*.55}l{-r*.28} {-r*.24}M0 {-r*.55}l{r*.28} {-r*.24}', c, w))
def knit(a, c, c2, s=8): return a.tile(s, s, rect(0, 0, s, s, c) + path(f'M0 {s*.1}L{s/2} {s*.6}L{s} {s*.1}V{s*.5}L{s/2} {s}L0 {s*.5}Z', c2, o=.55))
def pixels(rows, s, c, x0=0, y0=0): return ''.join(rect(x0 + i * s, y0 + j * s, s + .2, s + .2, c) for j, row in enumerate(rows) for i, v in enumerate(row) if v != '.')
STAR = ('....#....', '.#..#..#.', '..#.#.#..', '...###...', '####.####', '...###...', '..#.#.#..', '.#..#..#.', '....#....')
def mitten(a):   # back of a hand, fingers up, thumb to the right; wrist at (0,0)
    k = knit(a, C, '#A3183C'); body = 'M-34 0C-42 -40 -46 -92 -30 -116C-16 -134 20 -134 31 -112C36 -100 36 -86 35 -70C44 -82 58 -92 68 -84C78 -75 66 -52 54 -38C46 -26 38 -14 34 0Z'
    o = path(body, C) + path(body, k) + path(body, a.lin(('#fff', 0, .16), ('#fff', .4, 0), (CD, 1, .45), a=0)) + pixels(STAR, 5.4, '#fff', -28, -96) + ''.join(rect(-36 + i * 10, -34, 5, 5, '#fff') + rect(-31 + i * 10, -29, 5, 5, '#BFE0F5') for i in range(7))
    return o + rect(-40, -10, 80, 36, '#F3F8FD', 9) + ''.join(line(f'M{x} -8V24', '#C2D8EA', 2.6) for x in range(-32, 36, 9))
def garment(a, k, c, c2):   # woollens on a line, hanging from (0,0)
    f = knit(a, c, c2, 6)
    if k == 'cap': return path('M-26 34C-26 -2 26 -2 26 34Z', f) + rect(-30, 30, 60, 14, '#fff', 6) + ''.join(line(f'M{x} 32V42', '#C2D8EA', 2) for x in range(-24, 28, 7)) + circ(0, 4, 9, '#fff')
    if k == 'sock': return path('M-13 2H13V44Q14 54 30 56Q38 60 34 70Q28 74 4 72Q-12 70 -13 52Z', f) + rect(-15, 0, 30, 12, '#fff', 4) + path('M34 70Q28 74 20 73.4L22 56L30 56Q38 60 34 70Z', '#fff')
    if k == 'scarf': return rect(-14, 0, 14, 74, f) + rect(2, 0, 14, 58, f) + ''.join(rect(-14, y, 14, 5, '#fff') + rect(2, y - 14, 14, 5, '#fff') for y in (50, 62)) + ''.join(line(f'M{x} {y}v9', c, 2) for x, y in ((-12, 74), (-7, 74), (-2, 74), (4, 58), (9, 58), (14, 58)))
    return f'<g transform="translate(0 6) scale(.46 -.46)">{mitten(a)}</g>'
def camp(a, W, gy, k=1):   # the camp clearing: hills, deodars, house, fire and children; gy is the foot of the house
    o = peaks(a, W, gy + 6, 150 * k, seed=3) + path(f'M-20 {gy+30}V{gy-26*k}Q{W*.25} {gy-70*k} {W*.5} {gy-30*k}T{W+20} {gy-40*k}V{gy+30}Z', '#B5D3EA')
    d = a.sym(deodar(a, 100, ('#6FA3B5', '#4E8199'))); r = random.Random(6); o += ''.join(at(x * W, gy - 18 * k + r.uniform(-8, 6), d, s=r.uniform(.5, .78) * k) for x in (.03, .1, .18, .26, .62, .7, .78, .86, .95))
    return o + path(f'M-20 {gy+400}V{gy+2}Q{W*.3} {gy-14*k} {W*.6} {gy}T{W+20} {gy-4}V{gy+400}Z', a.lin(('#FFFFFF', 0), ('#E3F0FA', .3), ('#EFF6FC', 1)))
def scene():
    a = Art(400, 820); a.add(rect(0, 0, 400, 820, a.lin('#A9D4F0', '#DCEEFA', '#EFF6FC')), peaks(a, 400, 500, 210, ('#D7E9F7', '#B4D4EC'), 5), path('M-10 660V480Q90 420 210 470T410 450V660Z', '#CFE4F4'))
    far = a.sym(deodar(a, 150, ('#7FB0C6', '#5C93AE'))); r = random.Random(2); a.add(*(at(x, 520 + r.uniform(-12, 10), far, s=r.uniform(.8, 1.2)) for x in (8, 48, 88, 312, 352, 392)))
    a.add(at(18, 640, deodar(a, 330)), at(386, 640, deodar(a, 300)))
    a.add(rect(0, 628, 400, 200, a.lin('#9C6A44', '#6E4527')), *(line(f'M0 {y}H400', '#54331C', 2, o=.6) for y in (668, 716, 770)), path('M0 634V620Q30 606 70 616T160 616T260 614T340 618T400 612V634Q340 644 280 634T140 638T0 634Z', '#fff'), path('M0 634Q60 644 140 638T280 634T400 634V640Q340 650 280 640T140 644T0 640Z', '#C6DCEC'))
    # the globe
    cx, cy, R_ = 200, 420, 142; c = a.clip(circ(cx, cy, R_, '#000')); gy = 462
    inner = rect(50, 270, 300, 300, a.lin('#4E8FC4', '#BFE0F5', a=90)) + f'<g transform="translate(50 0)">{camp(a, 300, gy, .74)}</g>' + at(142, gy + 6, house(a, .72)) + at(262, gy + 12, deodar(a, 150)) + at(304, gy + 18, deodar(a, 112)) + at(82, gy + 20, deodar(a, 116)) + at(215, 516, ell(0, 6, 60, 12, '#CFE3F3') + bonfire(a, .86)) + at(160, 530, camper('#2C7DA0', C, 1.08)) + at(270, 532, camper('#E9A23B', '#1D7A6B', 1.08, C))
    inner += g('wc-mist', rect(50, 270, 300, 300, '#DCECF8', o=.86))
    r = random.Random(8)
    for k in range(3): inner += g(f'wc-snow wc-n{k}', ell(cx, cy, 138, 138, '#fff', fo=0), *(circ(cx + q * math.cos(t), cy + q * math.sin(t), r.choice((1.6, 2.2, 3, 3.8)), '#fff') for q, t in ((136 * r.random() ** .5, r.uniform(0, math.tau)) for _ in range(20))))
    globe = ell(200, 628, 118, 13, '#3b2415', o=.45) + circ(cx, cy, R_ + 3, '#EAF6FF') + f'<g clip-path="{c}">{inner}</g>' + circ(cx, cy, R_, a.rad(('#fff', .72, 0), ('#BFE0F5', .93, .35), ('#fff', 1, .85))) + path('M92 372C102 322 138 292 178 288C142 308 116 338 108 384C104 396 90 392 92 372Z', '#fff', o=.62) + circ(104, 410, 7, '#fff', o=.6) + path('M322 466C312 500 290 524 262 538C286 516 302 494 308 464Z', '#fff', o=.3)
    base = path('M112 540H288L306 612Q308 624 294 624H106Q92 624 94 612Z', a.lin(CD, '#D93A62', C, CD, a=0)) + rect(104, 533, 192, 14, a.lin('#6E3B20', '#C98A52', '#6E3B20', a=0), 7) + rect(90, 614, 220, 14, a.lin('#6E3B20', '#C98A52', '#6E3B20', a=0), 7)
    base += ''.join(at(124 + i * 25.4, 581, path('M0 -14L12 0L0 14L-12 0Z', 'none', stroke='#fff', sw=3) + path('M0 -6L5.4 0L0 6L-5.4 0Z', '#FFD46B')) for i in range(7)) + line('M108 562H292M104 600H296', '#BFE0F5', 2.4)
    sl = a.lin('#1D3F63', '#2F6494', '#1D3F63', a=0)
    mit = lambda s: at(200 - s * 138, 666, rect(-42, 14, 84, 220, sl, 18) + rect(-46, 12, 92, 18, '#FFD46B', 6) + mitten(a), r=s * 15, sx=s)
    a.add(g('wc-globe', globe, base, mit(1), mit(-1), svg_origin=True)); a.save(OUT + 'scene.svg')
def cover():
    a = Art(400, 480); a.add(rect(0, 0, 400, 480, a.lin('#8CC6EC', '#D5EAF8', '#EFF6FC')), at(300, 120, circ(0, 0, 26, '#FFF6D8') + glow(a, 90, '#FFF3C4', .7)), camp(a, 400, 318))
    a.add(at(20, 352, deodar(a, 250)), at(72, 338, deodar(a, 150)), at(168, 336, house(a, 1.18)), at(304, 336, deodar(a, 190)), at(366, 356, deodar(a, 270)))
    a.add(at(218, 404, ell(0, 8, 96, 18, '#CFE3F3') + bonfire(a, 1.05)), at(130, 420, camper('#2C7DA0', C, 1.35)), at(306, 422, camper('#E9A23B', '#1D7A6B', 1.35, C)), at(180, 440, camper('#6B4FA0', '#FFD46B', 1.35, '#1D7A6B')), at(256, 442, camper(C, '#1D3F63', 1.35)))
    q = lambda t: (400 * t, 34 + 4 * 24 * t * (1 - t)); a.add(line('M0 34Q200 82 400 34', '#7A4A2A', 2.4)); kinds = (('sock', '#1D7A6B', '#155A4F'), ('cap', C, '#A3183C'), ('scarf', '#E9A23B', '#C98222'), ('mit', C, CD), ('mit', C, CD), ('cap', '#2C7DA0', '#1F5F7C'), ('sock', C, '#A3183C'))
    for i, (k, c, c2) in enumerate(kinds): x, y = q((.09, .235, .37, .47, .59, .735, .88)[i]); a.add(at(x, y, garment(a, k, c, c2), s=.78), rect(x - 3, y - 7, 5, 13, '#E2B98A', 1))
    r = random.Random(5); a.add(*(circ(r.uniform(0, 400), r.uniform(10, 440), r.choice((1.6, 2.2, 3)), '#fff', o=.9) for _ in range(46)), rect(0, 430, 400, 50, a.lin(('#EFF6FC', 0, 0), ('#EFF6FC', 1, 1)))); a.save(OUT + 'cover.svg')
scene(); cover()
a = Art(252, 44); row = ('#...#...#...#', '.#.#.#.#.#.#.', '..#...#...#..'); a.add(pixels(row, 5.4, '#2C7DA0', 8, 14), pixels(row, 5.4, '#2C7DA0', 174, 14), pixels(STAR, 4.6, C, 105.5, 1.5)); a.save(OUT + 'divider.svg')
