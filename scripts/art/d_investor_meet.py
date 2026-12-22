"""Investor Meet (investor-meet-001): a chart that rises as a constellation above an observatory."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
D = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/investor-meet-001/'); OUT = D + 'assets/'
NIGHT, BLUE, SEA, MINT, PALE = '#070F24', '#0E1D3F', '#17325C', '#7CF0C8', '#E4FFF5'
P = [(48, 548), (96, 502), (142, 522), (190, 444), (238, 466), (290, 374), (344, 312)]   # the chart: ups and downs, no scale and no figures
def star(a, r=5, c=MINT): return glow(a, r * 4.4, c, .75) + path(f'M0 {-r*2.2}Q{r*.26} {-r*.26} {r*2.2} 0Q{r*.26} {r*.26} 0 {r*2.2}Q{-r*.26} {r*.26} {-r*2.2} 0Q{-r*.26} {-r*.26} 0 {-r*2.2}Z', PALE) + circ(0, 0, r * .62, '#fff')
def sky(a, w, h, n, c1=NIGHT, c2=SEA):
    r = a.rng; o = rect(0, 0, w, h, a.lin(c1, BLUE, c2)) 
    for _ in range(n): o += circ(r.uniform(0, w), r.uniform(0, h * .8), r.choice((.6, .7, .9, 1.3)), '#CFE6FF', o=round(r.uniform(.25, .85), 2))
    return o
def arcs(cx, cy, rs, c='#5F86BD', o=.32, spokes=True):   # the star-map grid: circles of height and lines of hour
    s = ''.join(circ(cx, cy, r, 'none', stroke=c, sw=.8, o=o, dash='1 5' if i % 2 else None) for i, r in enumerate(rs))
    if spokes:
        for k in range(0, 180, 15): x, y = pt(rs[-1], k + 180); x0, y0 = pt(rs[0], k + 180); s += line(f'M{cx+x0:.1f} {cy+y0:.1f}L{cx+x:.1f} {cy+y:.1f}', c, .7, o=o)
    return s
def dome(a, r=62, open_=True):   # observatory standing on (0,0): drum, dome with a lit slit, telescope
    st = a.lin('#C9D9EE', '#7D95B8', '#3E5378', a=0); dm = a.lin('#EAF3FF', '#8FA8CC', '#40557B', a=20)
    o = rect(-r * .94, -r * .62, r * 1.88, r * .62, st) + ''.join(rect(-r * .8 + i * r * .32, -r * .46, r * .15, r * .27, '#122548' if i != 2 else '#FFE1A6', 2) for i in range(6)) + rect(-r * 1.02, -r * .7, r * 2.04, r * .11, a.lin('#F3F8FF', '#6E86AB', a=0), 1)
    d = f'M{-r} {-r*.7}A{r} {r} 0 0 1 {r} {-r*.7}Z'; cl = a.clip(path(d, '#000')); o += path(d, dm)
    slit = f'M{r*.08} {-r*.7}Q{r*.12} {-r*1.4} {r*.2} {-r*1.74}L{r*.66} {-r*1.52}Q{r*.5} {-r*1.2} {r*.46} {-r*.7}Z'
    o += f'<g clip-path="{cl}">' + ''.join(line(f'M{x*r:.1f} {-r*.7}Q{x*r*.96:.1f} {-r*1.35} {x*r*.2:.1f} {-r*1.72}', '#5D759C', .9, o=.6) for x in (-.72, -.42, -.12, .78)) + path(slit, '#0C1A38') + '</g>'
    tube = rect(-r * .1, -r * .95, r * .2, r * .95, a.lin('#F4FAFF', '#9DB3D3', '#51678D', a=0), 2) + rect(-r * .13, -r * 1.0, r * .26, r * .13, '#DCE8F8', 2) + rect(-r * .115, -r * .42, r * .23, r * .05, MINT)
    return o + f'<g transform="translate({r*.24} {-r*.88}) rotate(27)">{tube}</g>' + path(f'M{r*.02} {-r*.7}H{r*.54}V{-r*.86}Q{r*.28} {-r*.94} {r*.02} {-r*.86}Z', '#33476C')
def ridge(w, y, amp, c, seed):
    import random; r = random.Random(seed); n = 9; o = f'M0 {y}'; px, py = 0, y
    for i in range(1, n + 1): x = w * i / n; ny = y + r.uniform(-amp, amp); o += f'Q{px + (x-px)*.5:.1f} {min(py, ny) - r.uniform(0, amp*.5):.1f} {x:.1f} {ny:.1f}'; px, py = x, ny
    return path(o + f'L{w} 2000H0Z', c)
def pines(a, xs, y, h, c): return ''.join(at(x, y, path(f'M0 {-h*k}L{h*k*.2} {-h*k*.62}H{h*k*.1}L{h*k*.28} {-h*k*.3}H{h*k*.12}L{h*k*.34} 0H{-h*k*.34}L{-h*k*.12} {-h*k*.3}H{-h*k*.28}L{-h*k*.1} {-h*k*.62}H{-h*k*.2}Z', c)) for x, k in xs)
def scene(a):
    a.add(sky(a, 400, 820, 90), g('im-turn', arcs(200, 640, (120, 200, 280, 360, 440, 520), o=.26), svg_origin=True))
    # the chart paper: baseline, short ticks, drop lines
    a.add(line('M34 578H366', '#6F95C9', 1, o=.7), *(line(f'M{x} 574V582', '#6F95C9', 1, o=.8) for x, _ in P))
    for i, (x, y) in enumerate(P): a.add(g('im-drop', line(f'M{x} {y+9}V578', MINT, 1, dash='2 4', o=.55), st=f'--i:{i}'))
    for i, ((x, y), (u, v)) in enumerate(zip(P, P[1:])): a.add(g('im-seg', line(f'M{x} {y}L{u} {v}', MINT, 2.4), st=f'--i:{i};transform-origin:{x}px {y}px', svg_origin=True))
    for i, (x, y) in enumerate(P): a.add(at(x, y, circ(0, 0, 3, 'none', stroke='#7FA2D2', sw=1, o=.8) + g('im-star', star(a, 5 if i % 2 else 6), st=f'--i:{i}')))
    # faint neighbours join in at the end, so that the chart becomes a constellation
    N = [(142, 522, 172, 556), (190, 444, 150, 402), (150, 402, 110, 418), (238, 466, 268, 518), (290, 374, 246, 334), (246, 334, 206, 348), (344, 312, 366, 360)]
    a.add(g('im-kin', *(line(f'M{x} {y}L{u} {v}', '#9FC4F2', 1, o=.75) + at(u, v, star(a, 2.6, '#9FC4F2')) for x, y, u, v in N)))
    a.add(f'<text x="35" y="595" font-family="Verdana,Arial,sans-serif" font-size="9.5" fill="#B9CDEB">Illustrative</text>')
    a.add(ridge(400, 632, 13, '#12264A', 4), ridge(400, 668, 12, '#0C1B39', 8))
    a.add(at(312, 684, ell(0, 0, 90, 10, '#050B1B', o=.6) + dome(a, 47)), pines(a, ((30, 1), (54, .72), (78, .9), (380, .8)), 694, 44, '#081329'), ridge(400, 694, 6, '#081329', 2), rect(0, 690, 400, 130, '#081329'), pines(a, ((14, 1.5), (52, 1.1), (352, 1.2), (388, 1.6)), 830, 62, '#050C1C'))
    a.add(g('im-lead', at(P[0][0], P[0][1], circ(0, 0, 25, MINT, fo=.12) + star(a, 6) + circ(0, 0, 24, 'none', stroke=MINT, sw=1.6) + line('M-5 -32L0 -38L5 -32M-5 -40L0 -46L5 -40', MINT, 2)), g('im-halo', at(P[0][0], P[0][1], circ(0, 0, 30, 'none', stroke=MINT, sw=1)))))
def tripod(a, s=1):   # a brass-free modern refractor on a tripod, for the cover; the eyepiece end is near (0,0)
    st = a.lin('#F4FAFF', '#9DB3D3', '#3E5378')
    legs = ''.join(line(f'M0 0L{x} 214', c, w) for x, c, w in ((-70, '#2B4169', 8), (74, '#22365B', 8), (6, '#3E5984', 9))) + line('M-35 108H37', '#22365B', 4)
    tube = rect(-120, -17, 250, 34, st, 5) + rect(118, -23, 46, 46, st, 4) + rect(160, -25, 8, 50, '#EAF3FF', 2) + rect(-150, -9, 34, 18, '#6E86AB', 3) + rect(-168, -13, 20, 26, '#22365B', 4) + rect(-10, -21, 34, 42, '#22365B', 4) + rect(60, -17, 9, 34, MINT) + rect(-84, -17, 4, 34, '#5D759C') + rect(-60, -36, 92, 11, '#51678D', 3) + rect(-44, -26, 6, 10, '#22365B') + rect(14, -26, 6, 10, '#22365B')
    return f'<g transform="scale({s})">{legs}{rect(-14, -10, 28, 34, "#6E86AB", 6)}<g transform="rotate(-42)">{tube}</g></g>'
def cover(a, W, H, wide=False):
    a.add(sky(a, W, H, 260 if wide else 80, NIGHT, '#1B3C6B')); k = 1.35 if wide else .56; bx, by = (250, 640) if wide else (104, 688)
    a.add(arcs(bx, by, tuple(r * k for r in (240, 340, 440, 540, 640, 740)) if wide else (130, 200, 270, 340, 410), o=.3))
    # the same constellation, far off to the right on a laptop, along the lower half on a phone
    ox, oy, sx, sy = (330, 120, 1.2, 1.15) if wide else (196, 484, .6, .46); Q = [(ox + (x - 48) * sx, oy + (y - 330) * sy) for x, y in P]
    a.add(line('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in Q), MINT, 2.4 if wide else 1.8, o=.9), *(at(x, y, star(a, (8 if i % 2 else 6.5) if wide else (4.6 if i % 2 else 3.8))) for i, (x, y) in enumerate(Q)))
    a.add(ridge(W, H - (120 if wide else 78), 22 if wide else 12, '#12264A', 4), ridge(W, H - (72 if wide else 44), 16 if wide else 8, '#0A1631', 8))
    a.add(at(bx, by, tripod(a, k)))
    a.add(ridge(W, H - (22 if wide else 20), 5, '#081329', 3))
    if wide: a.add(rect(620, 0, 820, H, a.lin((NIGHT, 0, 0), (NIGHT, .3, .55), (NIGHT, 1, .35), a=0)))
a = Art(seed=11); scene(a); a.save(OUT + 'scene.svg')
a = Art(400, 820, seed=5); cover(a, 400, 820); a.save(OUT + 'cover.svg')
a = Art(1440, 900, seed=5); cover(a, 1440, 900, True); a.save(OUT + 'wide.svg')
a = Art(240, 44); Q = [(20, 34), (60, 22), (96, 28), (140, 14), (176, 20), (220, 8)]; a.add(line('M' + 'L'.join(f'{x} {y}' for x, y in Q), MINT, 1.4, o=.8), *(at(x, y, star(a, 2.8)) for x, y in Q)); a.save(OUT + 'divider.svg')
# the finger's star runs along the line: its position is a sum of the finished parts of each step
n = len(P) - 1; part = lambda i: f'clamp(0,var(--p)*{n} - {i},1)'
X = ' + '.join(f'{part(i)}*{P[i+1][0]-P[i][0]}px' for i in range(n)); Y = ' + '.join(f'{part(i)}*{P[i+1][1]-P[i][1]}px' for i in range(n))
css = open(D + 'theme.css').read(); head = css.split('/* lead */')[0]; open(D + 'theme.css', 'w').write(head + f'/* lead */\n.sc .im-lead{{transform:translate(calc({X}),calc({Y}))}}\n')
