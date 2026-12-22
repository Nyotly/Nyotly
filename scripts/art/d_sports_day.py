"""Sports day (sports-day-001): the school track from straight above. Hold, and four children run their lanes with batons to the ribbon."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/sports-day-001/assets/')
HOUSE = (('#F2B705', '#C98A00'), ('#2B7DE1', '#1A55A6'), ('#2FA84F', '#1C7A36'), ('#8A4FD0', '#5F2F9C'))   # house colours, tee and shade
SK = ('#B87A4E', '#8F5836', '#C98A5E', '#A86B43')
def tartan(a): r = a.rng; return a.tile(46, 46, ''.join(circ(r.uniform(1, 45), r.uniform(1, 45), r.choice((.6, .8, 1.1)), c, o=round(r.uniform(.25, .6), 2)) for c in ('#FF9A80', '#8E2417') for _ in range(26)))
def turf(a, c=('#63B94E', '#58AD45')): r = a.rng; return a.tile(60, 60, ''.join(line(f'M{r.uniform(2,58):.0f} {r.uniform(4,58):.0f}l{r.uniform(-1.5,1.5):.1f} -4', k, 1, o=.4) for k in ('#5CB866', '#1D662B') * 16))
def runner(a, k, cls=True):   # a child seen from straight above, running up the page, about 56 wide
    c, d = HOUSE[k]; s = SK[k]; w = (lambda n, x: g(n, x)) if cls else (lambda n, x: x)
    shoe = lambda x: rect(x - 5, -13, 10, 26, '#fff', 5) + rect(x - 5, 5, 10, 8, d, 4) + line(f'M{x-3} -3h6M{x-3} 1h6', d, 1.2)
    leg = lambda x, up: rect(x - 6, -4 if up else -14, 12, 22, '#1B2A4A', 6)
    arm = lambda sd, up: line(f'M{sd*18} 0Q{sd*31} {-4 if up else 4} {sd*25} {-24 if up else 22}', s, 8.5) + line(f'M{sd*16} -1Q{sd*24} -2 {sd*26.5} {-6 if up else 7}', c, 11)
    baton = at(25, -27, rect(-3.6, -17, 7.2, 34, a.lin('#fff', c, d, a=0), 3.6, stroke='#fff', sw=.8) + rect(-3.6, -9, 7.2, 4, '#fff') + rect(-3.6, 5, 7.2, 4, '#fff') + circ(-1, 4, 4.4, s))
    o = ell(9, 12, 27, 21, '#3A0A06', o=.3)
    o += w('lgA', at(0, -20, shoe(-9)) + at(0, 0, leg(-9, False))) + w('lgB', at(0, 24, shoe(9)) + at(0, 2, leg(9, True)))
    o += w('arA', arm(1, True) + baton) + w('arB', arm(-1, False))
    o += ell(0, 1, 23, 12.5, a.lin(c, d)) + line('M-13 -8Q0 -2 13 -8', '#fff', 2) + rect(-6, 5, 12, 7, '#fff', 2)
    H = '#24161A'
    if k == 0: o += line('M-9 6Q-19 12 -15 23M9 6Q19 12 15 23', H, 6) + circ(-14, 12, 3.4, '#E4405F') + circ(14, 12, 3.4, '#E4405F')
    if k == 2: o += line('M0 8Q7 18 -1 30', H, 8) + circ(0, 12, 4, '#fff')
    o += circ(0, -2, 13.5, H) + path('M-9 -12Q0 -20 9 -12Q0 -9-9 -12Z', s) + (line('M0 -12V9', '#5a4038', 1.2) if k == 0 else line('M-8 2q3-9 11-9M-5 6q4-9 11-8', '#4a3438', 1.6) if k != 3 else '')
    if k == 3: o += circ(0, -1, 14, '#E8501E') + line('M-12 -3Q0 -13 12 -4M-13 3Q0 -7 13 2M-9 8Q0 0 10 7', '#B93A10', 1.6) + circ(0, -10, 3, '#FF8A5C')   # patka
    return o
def cone(): return ell(4, 5, 13, 12, '#143A14', o=.3) + rect(-11, -11, 22, 22, '#E8641C', 4) + circ(0, 0, 9, '#FF8A3C') + circ(0, 0, 6, '#fff') + circ(0, 0, 3.6, '#FF8A3C') + circ(0, 0, 1.6, '#8E3A0A')
def whistle(a): return line('M-6 -10C-30 -34 -34 14 -14 36S16 44 8 62', '#E4405F', 3) + ell(5, 6, 20, 14, '#143A14', o=.25) + path('M-14 -9H26V2H12A14 14 0 1 1 -14 2Z', a.lin('#FFD84F', '#E89A0C'), stroke='#fff', sw=1) + circ(-1, 4, 7, '#7A4A08') + circ(0, 3, 4, '#FFF1B8') + rect(12, -9, 5, 8, '#B97A0C')
def stopwatch(a): return ell(5, 6, 25, 24, '#143A14', o=.28) + rect(-4, -32, 8, 9, '#8C97A8', 2) + circ(0, 0, 24, a.lin('#EFF4FA', '#A9B5C6', a=45)) + circ(0, 0, 19, '#fff') + ring(12, 16, rect(-.8, -2, 1.6, 4, '#1B2A4A')) + path('M0 0L0 -16A16 16 0 0 1 13.8 8Z', '#FF6A4D', o=.85) + line('M0 0L13 8', '#1B2A4A', 2) + circ(0, 0, 2.4, '#1B2A4A')
def bottle(a): return ell(4, 4, 11, 26, '#143A14', o=.28) + rect(-9, -20, 18, 44, a.lin('#5CC3EE', '#BDEBFF', '#2B8FCC', a=0), 6) + rect(-9, -4, 18, 12, '#fff', o=.85) + rect(-6, -29, 12, 11, '#E4405F', 3) + circ(0, -27, 3, '#fff')
def spoon_lemon(a): return ell(5, 5, 9, 32, '#143A14', o=.22) + rect(-2.6, -6, 5.2, 48, a.lin('#EFF4FA', '#9AA8BB', a=0), 2.6) + ell(0, -16, 12, 16, a.lin('#F7FAFD', '#A9B5C6', a=30)) + ell(0, -16, 9, 11, '#FFE14F') + path('M-3 -27Q0 -31 3 -27Z', '#E8B80C') + ell(-3, -20, 2.4, 4, '#FFF7C0')
def ribbon(a, w, h=17): return rect(0, 5, w, h, '#3A0A06', o=.25) + rect(0, 0, w, h, a.lin('#fff', '#DDE8F6')) + ''.join(path(f'M{x} 0h9l-9 {h}h-9Z', '#1D5FC2') for x in range(8, int(w), 26))
def umbrella(cs, r=26):   # a garden umbrella from above
    return ell(7, 9, r, r, '#0B3314', o=.35) + ''.join(path('M0 0L%.1f %.1fQ%.1f %.1f %.1f %.1fZ' % (*pt(r, i * 45), *pt(r * .93, i * 45 + 22.5), *pt(r, i * 45 + 45)), cs[i % 2]) for i in range(8)) + circ(0, 0, 2.4, '#fff')
def scene(a):
    X0, LW = 44, 78; W = LW * 4; tr = a.lin('#E2563F', '#CF4230', '#D94B36')
    a.add(rect(0, 0, 400, 820, '#2B8039'), *(rect(0, y, 400, 45, '#318A40') for y in range(0, 820, 90)), rect(0, 0, 400, 820, turf(a)))
    a.add(rect(0, 222, 400, 4, '#fff', o=.75))   # infield markings under the name
    a.add(rect(X0 - 5, 226, W + 10, 600, '#2C6E2A', o=.35, t='translate(4 5)'), rect(X0 - 5, 226, W + 10, 600, '#fff'), rect(X0, 230, W, 600, tr), rect(X0, 230, W, 600, tartan(a)))
    for i in range(4): a.add(g(f'streak k{i}', rect(X0 + i * LW + 9, 330, LW - 18, 290, a.lin((HOUSE[i][0], 0, .95), (HOUSE[i][0], 1, .5)))))
    a.add(*(rect(X0 + i * LW - 1.5, 230, 3, 600, '#fff') for i in range(1, 4)))
    # start line, lane numbers, finish squares
    a.add(rect(X0, 672, W, 6, '#fff'))
    seg = {1: 'M-3 -11L3 -15V13M-6 13H11', 2: 'M-10 -8Q-8 -16 1 -16Q11 -15 10 -6Q8 2 -10 13H11', 3: 'M-9 -13Q-2 -18 5 -15Q12 -9 5 -3Q1 -1 -2 -1Q12 0 9 8Q3 17 -10 11', 4: 'M4 13V-16L-11 5H11'}
    a.add(*(at(X0 + (i + .5) * LW, 704, line(seg[i + 1], '#fff', 6), s=1.05) for i in range(4)))
    a.add(*(rect(X0 + i * 12, 320 + j * 9, 12, 9, '#fff' if (i + j) % 2 else '#1B2A4A') for i in range(26) for j in range(2)))
    a.add(*(at(x, y, umbrella((c, '#fff'), r), r=q) for x, y, r, c, q in ((14, 204, 27, '#E4405F', 10), (388, 196, 30, '#2B7DE1', 25), (52, 14, 30, '#F2B705', 5), (352, 10, 32, '#E4405F', 18), (120, -4, 22, '#2B7DE1', 0), (278, -6, 24, '#F2B705', 12))))
    # things left in the grass
    a.add(*(at(x, y, cone(), s=.92) for x, y in ((24, 330), (376, 330), (24, 676), (376, 676))), at(24, 424, bottle(a), r=-14, s=.8), at(376, 440, stopwatch(a), r=12, s=.74), at(23, 552, spoon_lemon(a), r=10, s=.8), at(375, 560, bottle(a), r=16, s=.8))
    a.add(rect(26, 304, 9, 20, '#F7FAFD', 3), rect(365, 304, 9, 20, '#F7FAFD', 3))
    for i in range(4): a.add(g(f'run r{i}', at(X0 + (i + .5) * LW, 628, runner(a, i), s=1.12)))
    a.add(g('rib rl', at(32, 306, ribbon(a, 168))), g('rib rr', at(200, 306, ribbon(a, 168))))
def lane_ring(a, x, y, w, h, r, lw=9.5, n=4):   # the running track as a border
    o = rect(x, y, w, h, 'none', r, stroke='#fff', sw=lw * n + 5) + rect(x, y, w, h, 'none', r, stroke='#DA4C37', sw=lw * n)
    return o + ''.join(rect(x - d, y - d, w + 2 * d, h + 2 * d, 'none', r + d, stroke='#fff', sw=1.3) for d in [(i - n / 2) * lw for i in range(1, n)])
def cover(a, W=400, H=820):
    a.add(rect(0, 0, W, H, '#2B8039'), *(rect(0, y, W, 41, '#318A40') for y in range(0, H, 82)), rect(0, 0, W, H, turf(a)))
    m = 23 if W == 400 else 62; lw = 9.5 if W == 400 else 23; r = 84 if W == 400 else 300
    a.add(rect(m, m, W - 2 * m, H - 2 * m, '#EAF6FE', r), lane_ring(a, m, m, W - 2 * m, H - 2 * m, r, lw))
    s = .36 if W == 400 else .8; f = lambda k, x, y, rr: a.add(at(x, y, runner(a, k, False), s=s, r=rr))
    if W == 400:
        # races run anticlockwise: up the right side, down the left
        f(0, 7.5, 330, 180); f(1, 17.5, 395, 180); f(2, 27.5, 300, 180); f(3, 37.5, 440, 180); f(1, 363, 520, 0); f(2, 373, 600, 0); f(3, 382.5, 470, 0); f(0, 392, 560, 0)
        a.add(rect(4, 640, 38, 9, '#fff'), *(rect(4 + i * 4.75, 640 + j * 4.5, 4.75, 4.5, '#1B2A4A') for i in range(8) for j in range(2) if (i + j) % 2))
        a.add(at(200, 106, medal(a, 21, ('#FFE27A', '#E89A0C'), ('#1D5FC2', '#fff'))), at(118, 742, whistle(a), s=.62, r=-14), at(200, 744, stopwatch(a), s=.8), at(282, 742, spoon_lemon(a), s=.72, r=62))
    else:
        for k, x, y, rr in ((0, 27, 520, 180), (1, 50, 380, 180), (2, 73, 600, 180), (3, 96, 450, 180), (0, 1413, 420, 0), (1, 1390, 560, 0), (2, 1367, 330, 0), (3, 1344, 500, 0)): f(k, x, y, rr)
        a.add(at(300, 330, medal(a, 58, ('#FFE27A', '#E89A0C'), ('#1D5FC2', '#fff')), r=-10), at(290, 640, whistle(a), s=1.7, r=-14), at(1140, 300, stopwatch(a), s=2.3, r=10), at(1150, 620, spoon_lemon(a), s=2.1, r=38), at(1040, 730, cone(), s=1.6), at(400, 760, cone(), s=1.6))
for n, f, w, h in (('scene', scene, 400, 820), ('cover', cover, 400, 820), ('wide', lambda a: cover(a, 1440, 900), 1440, 900)): a = Art(w, h); f(a); a.save(OUT + n + '.svg')
for n in ('cover', 'wide'): p = OUT + n + '.svg'; t = open(p).read().replace('<svg ', '<svg preserveAspectRatio="none" ', 1); open(p, 'w').write(t)
a = Art(240, 30); a.add(rect(0, 4, 240, 22, '#DA4C37', 3), *(rect(0, y, 240, 1.6, '#fff') for y in (11, 18)), *(at(x, 15, rect(-14, -4, 28, 8, HOUSE[i][0], 4, stroke='#fff', sw=1) + rect(-7, -4, 3, 8, '#fff') + rect(4, -4, 3, 8, '#fff')) for i, x in enumerate((48, 96, 144, 192)))); a.save(OUT + 'divider.svg')
