"""Channel partner meet (channel-partner-meet-001): two puzzle halves, each with its own gear train; joined, the gears mesh and turn."""
import os, sys, math; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/channel-partner-meet-001/assets/')
IN, IND, PE, CO, CR = '#2C2A7C', '#1B1955', '#FFD9C4', '#EE8259', '#FFF6EF'
M = 7
def gear(a, n, c, phase=0, hub=IND, holes=5):   # module 7; one tooth points along `phase`
    r = n * M / 2; ro, ri, st = r + M * .92, r - M * 1.1, 360 / n; P = []
    for i in range(n):
        for d, q in ((-.29, ri), (-.13, ro), (.13, ro), (.29, ri)): P.append('%.2f %.2f' % pt(q, phase + (i + d) * st))
    d = 'M' + 'L'.join(P) + 'Z'; k = max(9, r * .26); rim = r * .74; o = path(d, a.lin(c[0], c[1], a=55)) + path(d, 'none', stroke='#fff', sw=.8, so=.45)
    o += circ(0, 0, rim, c[1]) + circ(0, 0, rim, 'none', stroke=IND, sw=1, so=.18)
    if holes: o += ''.join(at(0, 0, rect(k * .7, -r * .085, rim - k * .55, r * .17, c[0], 2), r=phase + 360 / holes * i) for i in range(holes))
    return o + circ(0, 0, k, c[0]) + circ(0, 0, k * .55, hub) + circ(-k * .14, -k * .16, k * .2, '#fff', o=.55)
# (centre, teeth, side, colour) and what each one meshes with
def train():
    G = {1: (92, 380, 20, 0), }
    def add(k, j, n, ang): x, y, m = G[j][:3]; d = (m + n) * M / 2; G[k] = (x + d * math.cos(math.radians(ang)), y + d * math.sin(math.radians(ang)), n, j, ang)
    add(2, 1, 12, 55); add(3, 2, 16, -20); add(4, 3, 20, -42); add(5, 3, 12, 60); add(6, 1, 12, 115); add(7, 5, 20, 20); add(8, 6, 16, 75)
    ph, rot = {1: 0}, {1: 144}
    for k in (2, 3, 4, 5, 6, 7, 8):
        x, y, n, j, ang = G[k]; m = G[j][2]; ph[k] = ang + 180 - 360 / n * (.5 - (ang - ph[j]) / (360 / m)); rot[k] = -rot[j] * m / n
    return {k: (*G[k][:3], ph[k], rot[k]) for k in G}
TR = train(); LEFT = (1, 2, 6, 8)
COL = {1: (CR, '#F1D3C2'), 2: (CO, '#C9572F'), 6: ('#8E8AE6', '#5E59C4'), 8: (PE, '#E7A98A'), 3: ('#4642AE', IN), 4: (CR, '#F6DCCD'), 5: (IN, IND), 7: ('#8E8AE6', '#5E59C4')}
def half(a, left):
    # left: tab out at 340, socket at 544; the right half is its exact complement
    s = 'V318C196 306 214 302 226 304C262 308 262 372 226 376C214 378 196 374 200 362V518C204 506 186 502 174 504C138 508 138 572 174 576C186 578 204 574 200 562V640'
    d = ('M-120 262H200' + s + 'H-120Z') if left else ('M520 262H200' + s + 'H520Z')
    f = a.lin('#39369A', IND, a=60) if left else a.lin('#F6A17C', '#E57A50', a=60)
    o = at(5, 12, path(d, '#5b2a1a', o=.16)) + at(2, 5, path(d, '#5b2a1a', o=.2)) + path(d, f)
    dots = a.tile(18, 18, circ(9, 9, 1.1, '#fff', o=.16)); o += path(d, dots) + path(d, 'none', stroke='#fff', sw=1.6, so=.4)
    o += line('M-10 276H%d' % 186 if left else 'M214 276H410', '#fff', 1, so=.35) + line('M-10 626H186' if left else 'M214 626H410', '#fff', 1, so=.35)
    for k in ((6, 8, 1, 2) if left else (4, 7, 5, 3)):
        x, y, n, ph, rot = TR[k]; r = n * M / 2
        o += at(x + 4, y + 8, circ(0, 0, r + 4, '#120f3d', o=.28)) + at(x, y, g('cpGear', circ(0, 0, r + 9, '#fff', fo=0), gear(a, n, COL[k], ph, IND if k not in (3, 5) else CO), st=f'--a:{rot:.1f}deg'))
    return o
def bit(a, c, s=1): return at(0, 0, path('M-14-14H-4C-6-22 6-22 4-14H14V-4C22-6 22 6 14 4V14H-14V4C-6 6-6-6-14-4Z', '#5b2a1a', o=.2, t='translate(2 4)') + path('M-14-14H-4C-6-22 6-22 4-14H14V-4C22-6 22 6 14 4V14H-14V4C-6 6-6-6-14-4Z', c), s=s)
def cup(a, c): return ell(3, 5, 27, 24, '#5b2a1a', o=.2) + circ(0, 0, 25, '#fff') + circ(0, 0, 25, 'none', stroke='#E7C9B9', sw=1) + rect(15, -5, 17, 10, c, 5) + circ(0, 0, 17, c) + circ(0, 0, 14, a.rad('#8A5232', '#4E2A17')) + path('M-8-3Q0-11 8-4', 'none', stroke='#C99A74', sw=2, cap='round')
def scene():
    a = Art(400, 820); a.add(rect(0, 0, 400, 820, a.lin('#FFE9DC', PE, '#FBC6AA')))
    a.add(circ(200, 440, 300, '#fff', o=.22), circ(200, 440, 236, '#fff', o=.25), g('cpGlow', at(200, 440, glow(a, 260, '#FFFFFF', .95))))
    a.add(g('cpR', half(a, 0)), g('cpL', half(a, 1)))
    a.add(g('cpSpark', at(TR[2][0] + 41, TR[2][1] - 15, glow(a, 74, '#FFFFFF', .95) + ring(10, 26, rect(-1.6, -15, 3.2, 15, '#FFF6EF', 1.6)))))
    a.add(at(60, 700, cup(a, IN)), at(344, 702, cup(a, CO)), at(136, 706, bit(a, IN), r=18), at(178, 690, bit(a, '#fff', .9), r=-24), at(262, 706, bit(a, CO), r=40), at(224, 712, bit(a, '#8E8AE6', .8), r=8), at(296, 682, bit(a, '#fff', .7), r=66), at(104, 672, bit(a, CO, .7), r=-12))
    a.add(*(at(x, y, bit(a, c, s), r=q) for x, y, c, s, q in ((36, 772, CO, .8, 20), (366, 778, IN, .8, -30))))
    a.save(OUT + 'scene.svg')
def cover():
    a = Art(400, 480); a.add(rect(0, 0, 400, 480, IN)); a.add(at(-128, -395, half(a, 0) + half(a, 1), s=1.42)); a.save(OUT + 'cover.svg')
scene(); cover()
a = Art(240, 40); a.add(line('M6 20H78M162 20H234', IN, 2), at(103, 22, gear(a, 8, (IN, IND), 0, CO, 0), s=.5), at(120, 22, gear(a, 8, (CO, '#C9572F'), 22.5, CR, 0), s=.5), at(137, 22, gear(a, 8, (IN, IND), 0, CO, 0), s=.5)); a.save(OUT + 'divider.svg')
