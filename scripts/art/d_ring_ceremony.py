"""Ring ceremony (ring-ceremony-001): black velvet box, a brilliant-cut solitaire computed facet by facet, and the Sea Link at night."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/ring-ceremony-001/assets/')
CH = ('#FFF4DC', '#E6CDA6', '#B08A55', '#6A4E2A')
def mesh():   # a round brilliant: table, 8 stars, 8 kites, 16 upper halves, girdle, 16 lower halves, 8 mains
    P = lambda r, d, z: (r * math.cos(math.radians(d)), r * math.sin(math.radians(d)), z); F = []; o = 11
    T = [P(.56, 45 * i + o, .33) for i in range(8)]; K = [P(.80, 45 * i + 22.5 + o, .185) for i in range(8)]; G = [P(1, 22.5 * i + o, .035) for i in range(16)]; B = [P(1, 22.5 * i + o, -.03) for i in range(16)]; L = [P(.27, 45 * i + 22.5 + o, -.66) for i in range(8)]; C = (0, 0, -.87)
    F.append(T[:])
    for i in range(8):
        j = (i + 1) % 8; F += [[T[i], K[i], T[j]], [T[i], K[i-1], G[2*i], K[i]], [K[i], G[2*i], G[2*i+1]], [K[i], G[2*i+1], G[(2*i+2) % 16]], [C, L[i], B[2*i], L[i-1]], [L[i], B[2*i+1], B[2*i]], [L[i], B[(2*i+2) % 16], B[2*i+1]]]
    return F + [[G[i], B[i], B[(i+1) % 16], G[(i+1) % 16]] for i in range(16)]
def mix(a, b, t): return '#' + ''.join('%02X' % round(int(a[i:i+2], 16) * (1 - t) + int(b[i:i+2], 16) * t) for i in (1, 3, 5))
def brilliant(w, tilt=24, groups=0):   # projected, back faces first as faint inner reflections; optional light groups f0…fn
    s = w / 2; t = math.radians(tilt); pr = lambda p: (p[0] * s, (-p[2] * math.cos(t) + p[1] * math.sin(t)) * s, p[1] * math.cos(t) + p[2] * math.sin(t)); out, back, fl = [], [], [[] for _ in range(max(1, groups))]
    ramp = ['#1A2430', '#33475A', '#6F8DA3', '#B4CBD8', '#E6F0F4', '#FFFFFF']
    for k, f in enumerate(mesh()):
        q = [pr(p) for p in f]; ar = sum(q[i][0] * q[(i+1) % len(q)][1] - q[(i+1) % len(q)][0] * q[i][1] for i in range(len(q))) / 2
        cx, cy, cz = (sum(p[i] for p in f) / len(f) for i in range(3)); d = 'M' + 'L'.join(f'{p[0]:.1f} {p[1]:.1f}' for p in q) + 'Z'
        u = [f[1][i] - f[0][i] for i in range(3)]; v = [f[2][i] - f[0][i] for i in range(3)]; n = [u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0]]; m = math.sqrt(sum(x*x for x in n)); n = [x / m for x in n]
        if n[0]*cx + n[1]*cy + n[2]*(cz + .1) < 0: n = [-x for x in n]
        front = n[1] * math.cos(t) + n[2] * math.sin(t) > 0
        val = .5 + .5 * math.sin(8.3 * n[0] + 5.1 * n[1] - 3.7 * n[2] + (k % 7) * .9); val = max(.13, min(.999, val * .82 + (.24 if n[0] < 0 else -.02) + (.1 if n[2] > .2 else 0)))
        i = val * 5; c = mix(ramp[int(i)], ramp[min(5, int(i) + 1)], i - int(i))
        if k % 9 == 4: c = mix(c, '#F2CFA0', .45)
        if k == 0: c = '#DCE9EF'
        (out if front else back).append((d, c))
        if front and groups: fl[(k * 5 + 2) % groups].append(d)
    o = ''.join(path(d, c, stroke='#fff', sw=.35, so=.7, join='round') for d, c in out)
    o += path(''.join(d for d, _ in back if 1), 'none', stroke='#0F1A24', sw=.6, so=.22)
    tb = [pr(p) for p in mesh()[0]]; cx = sum(p[0] for p in tb) / 8; cy = sum(p[1] for p in tb) / 8   # reflections under the table
    for i in range(8): a_, b_ = tb[i], tb[(i+1) % 8]; o += path(f'M{cx:.1f} {cy:.1f}L{cx+(a_[0]-cx)*.86:.1f} {cy+(a_[1]-cy)*.86:.1f}L{cx+(b_[0]-cx)*.86:.1f} {cy+(b_[1]-cy)*.86:.1f}Z', ('#FFFFFF', '#5C7A90', '#CFE0E8', '#24384A', '#F7E3C4', '#8FAFC0', '#FFFFFF', '#3C566A')[i], o=.72)
    return o + ''.join(g(f'fc f{i}', path(''.join(x), ('#FFFFFF', '#FFF1D6', '#DDF3FF')[i % 3])) for i, x in enumerate(fl) if x)
def band(a, r=60): m = a.lin(CH[0], CH[2], CH[3], CH[1], CH[2], a=35); return circ(0, 0, r, 'none', stroke=m, sw=r * .135) + circ(0, 0, r * 1.05, 'none', stroke='#FFFDF4', sw=1.1, so=.85) + circ(0, 0, r * .945, 'none', stroke='#4A3518', sw=1.2, so=.8) + path(f'M{-r*.98} {r*.2}A{r} {r} 0 0 0 {-r*.3} {r*.954}', 'none', stroke='#fff', sw=2.4, so=.65, cap='round')
def setting(a, w, back=False):   # claws that hold the stone, origin at its girdle centre
    m = a.lin(CH[0], CH[2], CH[3]); s = w / 2
    return path(f'M{-s*.2} {s*.98}L{-s*.62} {s*.3}M{s*.2} {s*.98}L{s*.62} {s*.3}', 'none', stroke=m, sw=s * .1, cap='round') + path(f'M{-s*.3} {s*1.02}Q0 {s*.9} {s*.3} {s*1.02}', 'none', stroke=CH[1], sw=s * .09, cap='round') if back else ''.join(path(f'M{x*s} {y*s}l{-x*s*.09} {s*.2}', 'none', stroke=m, sw=s * .085, cap='round') + circ(x * s * .985, y * s, s * .055, '#FFF8E6') for x, y in ((-.86, .1), (.86, .1), (-.42, .33), (.42, .33)))
def solitaire(a, r=60, w=118, groups=5): y = -r - w * .47; return g('band', band(a, r)) + at(0, y, setting(a, w, True) + brilliant(w, 24, groups) + setting(a, w))
def night(a, W, y, H, seed=3, sc=1.0, n=1):   # Mumbai across the bay: towers, the Bandra–Worli Sea Link, its lights on the water; horizon at y
    r = random.Random(seed); o = rect(0, y - 330 * sc, W, 332 * sc, a.lin(('#111113', 0, 0), ('#2A2320', .7), ('#5A4431', 1)))
    x = -10
    far, win = '', ''
    while x < W + 10:
        w, h = r.uniform(12, 30) * sc, r.choice((r.uniform(30, 80), r.uniform(50, 150))) * sc; far += f'M{x:.1f} {y}V{y-h:.1f}H{x+w:.1f}V{y}Z'
        for _ in range(int(h * w / 95 / sc)): win += f'M{r.uniform(x+2, x+w-3):.1f} {r.uniform(y-h+4, y-4):.1f}h1.6'
        x += w + r.uniform(-3, 7)
    o += path(far, '#1C1A1B') + g('win', path(win, 'none', stroke='#FFD9A0', sw=2 * sc, o=.75))
    dk = y - 17 * sc; c = '#0C0C0E'; cab = ''; lit = ''
    for px in ([W * .27, W * .73] if W < 600 else [W * .16, W * .34]):
        top = y - 128 * sc
        for s in (-1, 1):
            for i in range(1, 13): cab += f'M{px} {top+6*sc+i*2.6*sc:.1f}L{px+s*i*7.6*sc:.1f} {dk}'
        o += path(f'M{px-15*sc} {y}L{px-2*sc} {top}H{px+2*sc}L{px+15*sc} {y}H{px+10*sc}L{px} {top+46*sc}L{px-10*sc} {y}Z', '#B79468') + rect(px - 13 * sc, dk - 1, 26 * sc, 3 * sc, '#B79468')
        lit += f'M{px} {top-3}h.1'
    o += path(cab, 'none', stroke='#E6CDA6', sw=.55 * sc, so=.55) + rect(0, dk, W, 5 * sc, c) + path(f'M0 {dk-1.5}H{W}', 'none', stroke='#FFE3B0', sw=2.2 * sc, dash=f'.1 {9*sc:.1f}', cap='round') + path(lit, 'none', stroke='#FF6A4D', sw=4, cap='round')
    o += ''.join(rect(i, dk + 4, 3 * sc, 14 * sc, c) for i in range(20, W, int(48 * sc)))
    o += rect(0, y, W, H - y, a.lin('#241D19', '#111113')); refl = ''.join(f'M{r.uniform(0, W):.0f} {y + 3 + (r.random() ** 1.7) * min(H-y-4, 90*sc):.1f}h{r.uniform(4, 22)*sc:.0f}' for _ in range(int(W / 5)))
    return o + g('win', path(refl, 'none', stroke='#FFD9A0', sw=1, so=.42, cap='round'))
def sparkrays(a, R0=300, n=22, seed=5):   # thin fans of light thrown by the stone
    r = random.Random(seed); cs = ('#FFF1D6', '#DDF3FF', '#FFE0B0', '#FFFFFF', '#F3D9FF'); o = ''
    for i in range(n): d = i * 360 / n + r.uniform(-6, 6); L = R0 * r.uniform(.5, 1); c = cs[i % 5]; w = r.uniform(1.2, 6); o += at(0, 0, path(f'M0 -52L{-w:.1f} {-L:.0f}H{w:.1f}Z', a.lin((c, 0, 0), (c, .5, .75 if i % 3 else .5), (c, 1, 0), a=90)), r=d)
    return o
def star4(r, c='#fff'): return path(f'M0 {-r}Q{r*.07} {-r*.07} {r} 0Q{r*.07} {r*.07} 0 {r}Q{-r*.07} {r*.07} {-r} 0Q{-r*.07} {-r*.07} 0 {-r}Z', c)
def box(a):   # velvet box seen from the front, slightly above; hinge at y=-84, floor at y=0
    vel = a.lin('#3A383C', '#1D1C1F', '#101012'); sat = a.lin('#F3E4CC', '#D2B68C', '#8D6E45')
    lidin = path('M-88 -84L-80 -170Q-79 -178 -71 -178H71Q79 -178 80 -170L88 -84Z', vel, stroke='#5B565C', sw=1) + path('M-79 -88L-72 -164Q-71 -170 -65 -170H65Q71 -170 72 -164L79 -88Z', sat) + ''.join(path(f'M{x} -88L{x*.9:.0f} -168', 'none', stroke='#8D6E45', sw=.8, o=.45) for x in range(-66, 67, 12)) + path('M-79 -88L-72 -164Q-71 -170 -65 -170H65Q71 -170 72 -164L79 -88Z', a.lin(('#1A120A', 0, .55), ('#1A120A', .5, .05), ('#1A120A', 1, .4)))
    cush = path('M-88 -84H88L94 -66H-94Z', sat) + path('M-88 -84H88L89 -80H-89Z', '#3A2A16', o=.5) + path('M-60 -73Q0 -80 60 -73Q0 -66 -60 -73Z', '#3A2A16', o=.75)
    front = path('M-95 -66H95L92 -5Q92 0 86 0H-86Q-92 0 -92 -5Z', vel) + path('M-95 -66H95', 'none', stroke='#8A8288', sw=1.3) + path('M-95 -66H95L94.6 -60H-94.6Z', a.lin(CH[0], CH[2])) + rect(-13, -62, 26, 13, a.lin(CH[0], CH[1], CH[2]), 3) + circ(0, -55, 2, CH[3]) + rect(-95, -58, 190, 58, a.rad(('#fff', 0, .14), ('#fff', 1, 0), cx=.28, cy=.1, r=.6))
    lid = path('M-88 -92Q-87 -98 -80 -98H80Q87 -98 88 -92L96 -62H-96Z', a.lin('#4A474D', '#2A282C')) + path('M-96 -62H96V-44Q96 -40 92 -40H-92Q-96 -40 -96 -44Z', vel) + path('M-96 -62H96', 'none', stroke='#8A8288', sw=1.2) + path('M-96 -41H96', 'none', stroke=CH[1], sw=2)
    return lidin, cush, front, lid
def marble(a, y, H, W=400, seed=8):
    r = random.Random(seed); o = rect(0, y, W, H - y, a.lin('#1F1E21', '#0D0D0F')) + rect(0, y, W, 1.6, '#C9A875', o=.75); d = ''
    for _ in range(int(W / 50)):
        x, yy = r.uniform(-40, W), r.uniform(y + 8, H); d += f'M{x:.0f} {yy:.0f}q{r.uniform(20,60):.0f} {r.uniform(-16,16):.0f} {r.uniform(60,110):.0f} {r.uniform(-8,14):.0f}t{r.uniform(40,90):.0f} {r.uniform(-14,14):.0f}'
    return o + path(d, 'none', stroke='#C9A875', sw=.8, so=.3) + path(d, 'none', stroke='#fff', sw=.4, so=.16, t='translate(3 3)')
def scene():
    a = Art(400, 820); lidin, cush, front, lid = box(a); by = 698
    a.add(rect(0, 0, 400, 820, '#111113'), night(a, 400, 586, 660), rect(0, 300, 400, 340, a.lin(('#111113', 0, 0), ('#111113', 1, .3))))
    r = random.Random(12); a.add(g('bok', *(circ(r.uniform(0, 400), 250 + 230 * r.random() ** .6, q, r.choice(('#E6CDA6', '#F2B87A', '#BFD6E0', '#E6CDA6')), o=round(r.uniform(.05, .17), 2), stroke='#FFF4DC', sw=.6, so=.5) for q in [r.uniform(5, 22) for _ in range(34)])))
    a.add(marble(a, 640, 820), g('beam', path('M170 -10H230L330 700H70Z', a.lin(('#FFF4DC', 0, .2), ('#FFF4DC', .6, .09), ('#FFF4DC', 1, 0)))))
    a.add(at(200, by, ell(0, 4, 130, 14, '#000', o=.7)), at(200, by, g('refl', at(0, 0, front, sx=1), o=.16, t='scale(1 -1)')), rect(0, by + 30, 400, 60, a.lin(('#111113', 0, 0), ('#0F0F11', 1, 1))))
    a.add(g('lidin', at(200, by, lidin)), at(200, by, cush), g('rays', at(200, 362, sparkrays(a, 330))), g('halo', at(200, 362, glow(a, 150, '#FFF1D6', .55))))
    a.add(g('ring', at(200, 452, solitaire(a, 60, 122))), at(200, by, front), g('lid', at(200, by, lid)))
    a.add(*(g(f'tw t{i}', at(x, y, star4(r))) for i, (x, y, r) in enumerate(((158, 338, 20), (236, 356, 14), (204, 322, 26))))); a.save(OUT + 'scene.svg')
def cover():
    a = Art(400, 820, 2); a.add(rect(0, 0, 400, 820, '#111113'), at(200, 214, glow(a, 230, '#8A6A40', .5) + sparkrays(a, 300, 30, 9)), at(200, 208, brilliant(258, 27)), at(122, 150, star4(30)), at(286, 196, star4(20)))
    a.add(rect(0, 330, 400, 500, a.lin(('#111113', 0, 0), ('#111113', .12, 1)))); a.save(OUT + 'cover.svg')
    a = Art(1440, 900, 2); a.add(rect(0, 0, 1440, 900, '#111113'), night(a, 1440, 760, 900, 5, 1.7), rect(0, 180, 1440, 720, a.lin(('#111113', 0, 0), ('#111113', .42, .35), ('#111113', .62, .92), a=0)))
    a.add(at(400, 356, glow(a, 420, '#A07C4C', .5) + sparkrays(a, 560, 34, 9)), at(400, 590, band(a, 170)), at(400, 330, setting(a, 340, True) + brilliant(340, 25) + setting(a, 340)), at(300, 262, star4(46)), at(512, 336, star4(28)), rect(0, 740, 760, 160, a.lin(('#111113', 0, 0), ('#111113', 1, 1)))); a.save(OUT + 'wide.svg')
def divider():
    a = Art(200, 40); a.add(line('M0 20H76M124 20H200', '#E6CDA6', 1), at(100, 17, brilliant(32, 22))); a.save(OUT + 'divider.svg')
scene(); cover(); divider()
