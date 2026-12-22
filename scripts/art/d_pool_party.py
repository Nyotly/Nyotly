"""Pool party (pool-party-001): the pool from straight above; a splash sends rings across the water and the floats drift in."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/pool-party-001/assets/')
def net(a, w=130, c='#fff', o=.5, sw=3):   # light net on the pool floor, tiles without seams
    r = random.Random(4); n = 4; u = w / n; P = {(i, j): (r.uniform(-.3, .3) * u, r.uniform(-.3, .3) * u) for i in range(n) for j in range(n)}
    p = lambda i, j: (i * u + (j % 2) * u / 2 + P[i % n, j % n][0], j * u + P[i % n, j % n][1]); d = ''
    for i in range(-1, n + 1):
        for j in range(-1, n + 1):
            x, y = p(i, j)
            for k, l in ((i + 1, j), (i + (j % 2), j + 1)):
                X, Y = p(k, l); q = .16 * (1 if (i % n * 3 + j % n * 5 + (l != j)) % 3 else -1.3); mx, my = (x + X) / 2 + (Y - y) * q, (y + Y) / 2 - (X - x) * q; d += f'M{x:.1f} {y:.1f}Q{mx:.1f} {my:.1f} {X:.1f} {Y:.1f}'
    return a.tile(w, w, path(d, stroke=c, sw=sw, so=o, cap='round'))
def water(a, x, y, w, h, top='#5FE0E0', bot='#12A9C4'):
    return rect(x, y, w, h, a.lin(top, '#2CC5D3', bot)) + g('plNet', rect(x - 60, y - 60, w + 120, h + 120, net(a))) + g('plNet2', rect(x - 60, y - 60, w + 120, h + 120, net(a, 176, '#0B8FB0', .26, 9)))
def wet(art, dx=12, dy=18, o=.28): return f'<g transform="translate({dx} {dy})" opacity="{o}" style="--c:#075E7C">{art}</g>'
def donut(a, r, c=('#FFB3C7', '#FF6F91', '#D9416B'), sh=True):   # iced ring float with sprinkles
    ring_ = lambda R1, R2, f: path(f'M{-R1} 0A{R1} {R1} 0 1 1 {R1} 0A{R1} {R1} 0 1 1 {-R1} 0ZM{-R2} 0A{R2} {R2} 0 1 0 {R2} 0A{R2} {R2} 0 1 0 {-R2} 0Z', f, rule='evenodd'); rr = random.Random(int(r))
    o = at(12, 18, ring_(r, r * .4, '#075E7C'), s=1) if sh else ''; o = o.replace('fill="#075E7C"', 'fill="#075E7C" opacity=".3"') + ring_(r, r * .38, a.rad('#FFE0AE', '#F2B56B', '#C77E3B', cx=.4, cy=.35, r=.65))
    pts = [pt(r * (.9 if i % 2 else .8), i * 18) for i in range(20)]; ic = 'M%.1f %.1f' % ((pts[-1][0] + pts[0][0]) / 2, (pts[-1][1] + pts[0][1]) / 2) + ''.join('Q%.1f %.1f %.1f %.1f' % (*pts[i], (pts[i][0] + pts[(i + 1) % 20][0]) / 2, (pts[i][1] + pts[(i + 1) % 20][1]) / 2) for i in range(20)) + f'ZM{-r*.47} 0A{r*.47} {r*.47} 0 1 0 {r*.47} 0A{r*.47} {r*.47} 0 1 0 {-r*.47} 0Z'
    o += path(ic, a.rad(c[0], c[1], c[2], cx=.36, cy=.3, r=.8), rule='evenodd')
    for i in range(26): x, y = pt(r * rr.uniform(.55, .76), i * 360 / 26 + rr.uniform(-5, 5)); o += at(x, y, rect(-r * .045, -r * .016, r * .09, r * .032, ('#FFF7E0', '#FFD23F', '#2CC5D3', '#FF5A3C')[i % 4], r * .016), r=rr.randint(0, 180))
    return o + path(f'M{-r*.7} {-r*.34}A{r*.78} {r*.78} 0 0 1 {-r*.2} {-r*.75}', stroke='#fff', sw=r * .06, so=.75, cap='round')
def tube(a, r, c1='#FF6B4A', c2='#FFF7E8'):   # striped swim ring
    seg = ''.join(at(0, 0, path('M%.1f %.1fA%.1f %.1f 0 0 1 %.1f %.1fL%.1f %.1fA%.1f %.1f 0 0 0 %.1f %.1fZ' % (*pt(r, -22.5), r, r, *pt(r, 22.5), *pt(r * .5, 22.5), r * .5, r * .5, *pt(r * .5, -22.5)), c1 if i % 2 else c2), r=i * 45) for i in range(8))
    return circ(12, 18, r * .75, 'none', stroke='#075E7C', sw=r * .5, so=.3) + seg + circ(0, 0, r * .75, 'none', stroke=a.lin(('#fff', 0, .45), ('#fff', .4, 0), ('#8A1F2E', 1, .35), a=55), sw=r * .5) + path(f'M{-r*.72} {-r*.38}A{r*.82} {r*.82} 0 0 1 {-r*.26} {-r*.78}', stroke='#fff', sw=r * .06, so=.85, cap='round')
def flamingo(a, s=1):   # inflatable flamingo from above: ring body, tail, long neck lying across, head and beak
    p = ('#FFC0CC', '#FF7F9C', '#E04A74'); f = a.rad(*p, cx=.38, cy=.3, r=.8)
    body = 'M0-62C44-62 74-38 74 2C74 44 44 70 0 70C-44 70-74 44-74 2C-74-38-44-62 0-62Z'
    sh = path(body, '#075E7C', o=.3, t='translate(12 18)') + path('M0-50C2-92 52-90 50-124C49-146 22-150 12-134', stroke='#075E7C', sw=24, so=.3, t='translate(12 18)', cap='round')
    tail = ''.join(at(x, 56, petal(-32, 15, f, stroke=p[2], sw=1), r=d) for x, d in ((-17, 30), (17, -30), (0, 0)))
    hole = ell(0, 8, 34, 32, '#1FB7CB') + ell(0, 8, 34, 32, net(a)) + ell(0, 8, 35, 33, 'none', stroke=p[2], sw=4, so=.65)
    wings = ''.join(f'<g transform="scale({m} 1)">' + ''.join(at(58, 4 + i * 15, petal(46 - i * 6, 13, a.lin(p[0], p[1]), stroke=p[2], sw=1), r=158 + i * 7) for i in (2, 1, 0)) + '</g>' for m in (-1, 1))
    neck = lambda c, w, o=1: path('M0-46C2-90 52-88 50-122C49-146 22-150 12-134', stroke=c, sw=w, cap='round', so=o)
    head = path('M20-150C2-156-14-144-13-128C-12-114 6-110 17-118C28-126 32-145 20-150Z', f) + path('M-11-134C-26-132-33-120-31-104C-24-108-14-112-7-116Z', '#FFF3E6') + path('M-29.5-116C-32-112-32-108-31-104C-26-107-21-109-17-111Z', '#3A2030') + circ(2, -134, 4.2, '#fff') + circ(1, -134, 2.4, '#3A2030')
    return at(0, 0, sh + tail + path(body, f) + hole + wings + neck(p[2], 27) + neck(p[1], 23) + neck(p[0], 6, .8) + head + path('M-52-24Q-36-50-6-54', stroke='#fff', sw=5, so=.7, cap='round'), s=s)
def lilo(a, w=92, h=190):   # striped air bed
    o = rect(-w / 2 + 12, -h / 2 + 18, w, h, '#075E7C', 16, o=.3); n = 6; u = w / n
    for i in range(n): o += rect(-w / 2 + i * u, -h / 2, u + .5, h, a.lin(*(('#FFD23F', '#FFF0A8', '#F2A91C') if i % 2 else ('#F3E9D8', '#FFFFFF', '#D8CDB8')), a=0), 7)
    return o + rect(-w / 2, -h / 2, w, 38, a.lin('#FFE27A', '#F2A91C'), 14) + rect(-w / 2 + 8, -h / 2 + 7, w - 16, 5, '#fff', 3, o=.6)
def ball(a, r): return circ(9, 14, r, '#075E7C', o=.3) + ''.join(at(0, 0, path('M0 0L%.1f %.1fA%s %s 0 0 1 %.1f %.1fZ' % (*pt(r, 0), r, r, *pt(r, 60)), c), r=i * 60) for i, c in enumerate(('#FF6B4A', '#FFF7E8', '#FFD23F', '#FFF7E8', '#12A9C4', '#FFF7E8'))) + circ(0, 0, r, a.rad(('#fff', 0, .5), ('#fff', .45, 0), ('#0B4A66', 1, .35), cx=.35, cy=.3, r=.8)) + circ(0, 0, r * .14, '#FFF7E8')
def melon(a, w=70):   # a wedge of watermelon float
    d = lambda k: f'M{-w*k} {-w*.3*k}Q0 {w*1.15*k} {w*k} {-w*.3*k}Z'; return path(d(1), '#075E7C', o=.3, t='translate(12 18)') + path(d(1), '#1E9E6A') + path(d(.9), '#E9FFD8') + path(d(.8), a.lin('#FF7A6B', '#F0405A')) + ''.join(ell(x * w, y * w, w * .035, w * .06, '#3A2030') for x, y in ((-.42, -.08), (-.16, .04), (.14, -.1), (.4, -.06), (.04, .24), (-.24, .22), (.26, .16))) + line(f'M{-w*.7} {-w*.17}H{-w*.3}', '#fff', 4, o=.6)
def sandal(m, c='#FF6B4A'): return f'<g transform="scale({m} 1)">' + path('M-9 24C-14 10-13-20-3-27C8-32 15-16 12 0C10 10 12 20 8 26C4 32-6 32-9 24Z', '#0B7F8C', t='translate(4 5)', o=.3) + path('M-9 24C-14 10-13-20-3-27C8-32 15-16 12 0C10 10 12 20 8 26C4 32-6 32-9 24Z', '#FFF7E8', stroke=c, sw=2.4) + line('M-12-4Q-2-16 0-18Q4-14 11-2', c, 4) + '</g>'
def ladder(x, y): return at(x, y, ''.join(rect(s * 17 - 3 + 5, -26 + 8, 6, 62, '#075E7C', 3, o=.25) + rect(s * 17 - 3, -26, 6, 62, '#F2FBFC', 3) + rect(s * 17 - 1, -26, 2, 62, '#9CC4CC', 1) for s in (-1, 1)) + ''.join(rect(-17, 8 + i * 13, 34, 5, '#DDF1F3', 2) for i in range(2)))
def deck(a, s=40): return a.tile(s, s, rect(0, 0, s, s, '#FFE4CF') + rect(1.5, 1.5, s - 3, s - 3, '#FFD9BE', 3) + rect(1.5, 1.5, s - 3, s * .4, '#FFE9D8', 3))
def ringS(r, sw, o): return circ(0, 0, r, 'none', stroke='#fff', sw=sw, so=o)
def drops(n=16, r=60): return ''.join(at(*pt(r * (1 + .28 * (i % 3)), i * 360 / n), path('M-9 0Q0-4 7 0Q0 4-9 0Z', '#fff'), r=i * 360 / n + 180) for i in range(n))
a = Art(); a.add(rect(0, 0, 400, 820, deck(a)))
pool = rect(26, 32, 348, 742, '#000', 58); a.add(rect(18, 24, 364, 758, '#fff', 66), rect(18, 24, 364, 758, 'none', 66, stroke='#E9B696', sw=1.5), rect(28, 34, 344, 738, '#0E8FB0', 56), f'<g clip-path="{a.clip(rect(30, 40, 340, 732, "#000", 54))}">' + water(a, 28, 34, 344, 740) + ''.join(rect(x - 5, 40, 10, 740, '#0B7FA8', o=.0) for x in (200,)))
a.add(g('plWake', *(at(200, 470, g(f'plR r{i}', ringS(150, 5 - i, .8 - .12 * i))) for i in range(4)), svg_origin=False))
a.add(g('plF f0', at(118, 566, flamingo(a, .98))), g('plF f1', at(296, 420, donut(a, 62))), g('plF f2', at(300, 654, tube(a, 52))), g('plF f3', at(78, 352, melon(a, 54), r=-14)), g('plF f4', at(210, 690, ball(a, 27))))
a.add(g('plTarget', at(200, 470, circ(0, 0, 92, a.rad(('#fff', 0, .4), ('#fff', 1, 0))) + g('plIdle', ringS(34, 3, .95)) + g('plIdle i2', ringS(34, 3, .9)) + circ(0, 0, 9, '#fff', o=.9))), g('plDrops', at(200, 470, drops())), '</g>')
a.add(ladder(200, 780), g('plTowel', at(376, 250, rect(-22, -52, 60, 104, '#C78E70', 4, o=.3, t='translate(-5 7)') + ''.join(rect(-22 + i * 12, -52, 12, 104, '#FF6B4A' if i % 2 == 0 else '#FFF7E8') for i in range(5)))), at(23, 640, sandal(1) , r=14)); a.save(OUT + 'scene.svg')
a = Art(400, 480); a.add(water(a, 0, 0, 400, 480, '#7BE8E4', '#2CC5D3'))      # everybody is in: a closer look
a.add(*(at(150, 250, ringS(r, w, o)) for r, w, o in ((132, 6, .7), (168, 5, .5), (206, 4, .35))), at(150, 262, flamingo(a, 1.32)), at(330, 132, donut(a, 86)), at(342, 366, tube(a, 72)), at(30, 76, lilo(a, 96, 190), r=-32), at(236, 428, ball(a, 34)), at(28, 420, melon(a, 66), r=16)); a.save(OUT + 'cover.svg')
a = Art(240, 40); W = 'M4 {0}q14.500-11 29 0t29 0t29 0'.replace('.500', '.5'); a.add(line(W.format(17), '#12A9C4', 3.4), line(W.format(28), '#5FD9DC', 3.4), at(145, 0, line(W.format(17), '#12A9C4', 3.4) + line(W.format(28), '#5FD9DC', 3.4)), at(120, 20, donut(a, 17, sh=False))); a.save(OUT + 'divider.svg')
