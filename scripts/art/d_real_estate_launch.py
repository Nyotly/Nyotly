"""Real estate project launch (real-estate-launch-001): a township masterplan seen from the night sky; the guest lights each part."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/real-estate-launch-001/assets/')
G, G2, LAMP = '#E3BE6E', '#F8E6B4', '#FFD98A'
def canopy(a, r=8, k=0): c = (('#1F6B4C', '#0F4733'), ('#2B7A55', '#13503A'), ('#185A44', '#0B3B2D'))[k % 3]; return a.sym(circ(r * .3, r * .4, r, '#02140F', o=.45) + circ(0, 0, r, a.rad(c[0], c[1], cx=.35, cy=.3, r=.8)) + ''.join(circ(*pt(r * .55, i * 72 + k * 20), r * .36, c[0], o=.55) for i in range(5)))
def lampdot(a, r=7): return a.sym(circ(0, 0, r, a.rad((LAMP, 0, .85), (LAMP, .35, .3), (LAMP, 1, 0))) + circ(0, 0, 1.5, '#FFF6DC'))
def along(pts, step):   # points at even distances on a polyline
    out, need = [], 0
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        L = math.hypot(x2 - x1, y2 - y1); d = need
        while d < L: out.append((x1 + (x2 - x1) * d / L, y1 + (y2 - y1) * d / L)); d += step
        need = d - L
    return out
def oval(cx, cy, rx, ry, n=80, p=2.7): return [(cx + rx * math.copysign(abs(math.cos(t)) ** (2 / p), math.cos(t)), cy + ry * math.copysign(abs(math.sin(t)) ** (2 / p), math.sin(t))) for t in (i * 2 * math.pi / n for i in range(n + 1))]
D = lambda pts, z='': 'M' + 'L'.join('%.1f %.1f' % p for p in pts) + z
def pool_of_light(a, r, o=.5): return circ(0, 0, r, a.rad(('#FFD98A', 0, o), ('#E3BE6E', .5, o * .32), ('#E3BE6E', 1, 0)))
RING, SPINE = oval(200, 250, 182, 234), [(200, 520), (200, 292)]
CROSS = [[(158, 250), (18, 250)], [(242, 250), (382, 250)], [(200, 208), (200, 16)]]
def roads(a):
    o = ''.join(path(d, 'none', stroke='#0A2B23', sw=w + 3, cap='round') + path(d, 'none', stroke='#2A5548', sw=w, cap='round') for d, w in ((D(RING, 'Z'), 13), *((D(c), 11) for c in CROSS), (D(SPINE), 15)))
    return o + circ(200, 250, 47, '#2A5548', stroke='#0A2B23', sw=1.5) + ''.join(path(d, 'none', stroke='#A9C2AF', sw=.7, dash='5 6', o=.55) for d in (D(RING, 'Z'), *(D(c) for c in CROSS), D(SPINE)))
def heart(a): return circ(200, 250, 31, '#0E4433', stroke=G, sw=.8) + ring(16, 24, petal(8, 2.6, '#1F6B4C'), 0).join(('<g transform="translate(200 250)">', '</g>')) + circ(200, 250, 11, '#0C3A44', stroke=G, sw=.8)
def roadlights(a): return ''.join(at(x, y, lampdot(a)) for x, y in along(RING, 25) + [p for c in CROSS for p in along(c, 24)] + [(x + s, y) for x, y in along(SPINE, 24) for s in (-7, 7)]) + at(200, 250, pool_of_light(a, 62, .7) + ring(12, 38, lampdot(a, 6)) + circ(0, 0, 11, 'none', stroke=G2, sw=1.2) + circ(0, 0, 5, '#FFF6DC', o=.9))
def park(a):   # round garden with eight walks
    r = random.Random(3); o = ring(8, 14, line('M0 0V-44', '#7B927E', 3.4, o=.65)) + ''.join(circ(0, 0, q, 'none', stroke='#7B927E', sw=w, so=.65) for q, w in ((58, 3.6), (32, 2.6))) + ring(8, 45, at(0, 0, canopy(a, 9, 1)), 22.5) + ring(8, 23, at(0, 0, canopy(a, 5, 0)), 22.5) + circ(0, 0, 11, '#0C3A44', stroke='#7B927E', sw=1.4)
    pts = [(x, y) for x in range(-66, 67, 17) for y in range(-88, 92, 17) if math.hypot(x, y) > 69 and not (x < -45 and y < -50)]
    o += ''.join(at(x + r.uniform(-4, 4), y + r.uniform(-4, 4), canopy(a, r.choice((7, 8.5, 10)), r.randint(0, 2))) for x, y in pts)
    return o, pool_of_light(a, 98, .55) + circ(0, 0, 58, 'none', stroke=G2, sw=1.3) + circ(0, 0, 32, 'none', stroke=G2, sw=1.1) + ring(8, 14, line('M0 0V-44', G2, 1.2, o=.9)) + ring(16, 58, lampdot(a, 8)) + ring(8, 32, lampdot(a, 7)) + circ(0, 0, 11, 'none', stroke=G2, sw=1.4) + ring(8, 0, line('M0 -2Q2 -9 5 -8', '#fff', .8, o=.8)) + ''.join(at(x, y, lampdot(a, 6)) for x, y in ((-40, 78), (0, 84), (42, 76), (50, -72), (14, -80)))
def blob(s, seed=0): p = [(math.cos(t) * s * (60 + 9 * math.sin(2 * t + 1) + 6 * math.sin(3 * t + seed)), math.sin(t) * s * (78 + 7 * math.sin(3 * t + .6))) for t in (i * math.pi / 30 for i in range(60))]; return D(p, 'Z')
def lake(a):   # water with an island, a deck and reeds
    w = a.rad(('#1C6673', 0), ('#0F4653', .6), ('#0A313C', 1), cx=.4, cy=.35, r=.75); r = random.Random(9)
    o = path(blob(1.1), 'none', stroke='#7B927E', sw=3, so=.6) + path(blob(1), w, stroke='#0A2B23', sw=1) + ''.join(path(blob(s, .15), 'none', stroke='#8FC4C4', sw=.7, so=.28) for s in (.86, .7, .54)) + ell(10, 16, 21, 15, '#13503A') + ''.join(at(x, y, canopy(a, q, k)) for k, (x, y, q) in enumerate(((3, 12, 8), (17, 14, 9), (9, 23, 7)))) + rect(-68, -14, 34, 7, '#8A7A55', 1) + rect(-42, -21, 13, 21, '#A08D62', 1.5)
    o += ''.join(at(*p, canopy(a, r.choice((6, 7.5, 9)), i)) for i, p in enumerate(((-58, -86), (-40, -92), (62, -84), (48, -94), (72, -62), (-70, 66), (-60, 84), (66, 82), (50, 92), (-74, -62), (74, 66))))
    refl = ''.join(line(f'M{x} {y}h{l}', '#FFE9B8', 1.4, o=op) for x, y, l, op in ((-30, -52, 26, .7), (-22, -46, 14, .5), (8, -36, 30, .6), (16, -30, 16, .45), (-46, 26, 20, .6), (-40, 32, 12, .4), (-22, 50, 34, .7), (-14, 56, 18, .45), (22, 44, 22, .55)))
    return o, pool_of_light(a, 98, .34) + path(blob(1), '#58C3C9', o=.2) + path(blob(1.1), 'none', stroke=G2, sw=1.4) + ''.join(at(x, y, lampdot(a, 8)) for x, y in [(math.cos(t) * 1.1 * (60 + 9 * math.sin(2 * t + 1) + 6 * math.sin(3 * t)), math.sin(t) * 1.1 * (78 + 7 * math.sin(3 * t + .6))) for t in (i * math.pi / 9 for i in range(18))]) + refl + ''.join(at(x, y, lampdot(a, 6)) for x, y in ((-42, -21), (-29, -21), (-42, 0), (-29, 0))) + ell(10, 16, 23, 17, 'none', stroke=G2, sw=1)
def club(a):   # clubhouse roof, pool, two courts
    roof = path('M-58 -76H36V-36H-58Z', '#6F6A55') + path('M-58 -76L-44 -56H22L36 -76Z', '#8F8769') + path('M-58 -36L-44 -56H22L36 -36Z', '#5B5746') + path('M-58 -76L-44 -56L-58 -36Z', '#7D775F') + line('M-44 -56H22', '#B9AE86', 1.2)
    court = lambda x, y, c: rect(x, y, 32, 54, c, 1.5, stroke='#D9E3D2', sw=.9) + rect(x + 5, y + 5, 22, 44, 'none', 0, stroke='#D9E3D2', sw=.7) + line(f'M{x} {y+27}H{x+32}M{x+16} {y+15}V{y+39}', '#D9E3D2', .7)
    pool = 'M-52 -22H8C30 -22 34 2 14 8C2 12 6 26 -12 26H-52Q-60 26 -60 18V-14Q-60 -22 -52 -22Z'
    o = rect(-52, -70, 94, 40, '#02140F', 2, o=.4) + roof + path(pool, '#8A9A83', stroke='#8A9A83', sw=8, join='round') + path(pool, a.lin('#1E7480', '#0F4B5A')) + line('M-50 -10H6M-50 2H8M-50 14H-2', '#8FD0D0', .7, o=.5) + court(-58, 42, '#2A5D4B') + court(-20, 42, '#3B5A3F') + ''.join(rect(20 + i * 9, 22, 6, 10, '#B9AE86', 1) for i in range(3))
    o += ''.join(at(*p, canopy(a, 7 + i % 3, i)) for i, p in enumerate(((52, -70), (54, -50), (50, -28), (54, -6), (30, 48), (46, 58), (28, 72), (48, 80), (56, 40))))
    return o, pool_of_light(a, 98, .5) + path(pool, '#6BE0E0', o=.42) + path(pool, 'none', stroke=G2, sw=1.4) + rect(-58, -76, 94, 40, 'none', stroke=G2, sw=1.4) + line('M-44 -56H22', '#FFF1C4', 1.8) + ''.join(at(x, y, lampdot(a, 8)) for x, y in ((-58, -36), (-34, -36), (-10, -36), (14, -36), (36, -36), (-60, -14), (-60, 18), (-30, 28), (0, 24), (26, 0), (-58, 42), (-26, 42), (12, 42), (-58, 96), (-26, 96), (12, 96))) + rect(-58, 42, 32, 54, '#FFE9B0', 1.5, o=.2) + rect(-20, 42, 32, 54, '#FFE9B0', 1.5, o=.2)
def towers(a):   # four towers leaning away from the eye a little, with a shared garden
    o = l = ''; r = random.Random(5); f, sd, tp = a.lin('#2F6455', '#1B4338'), '#12362C', a.lin('#4C8573', '#36695A')
    o += ''.join(at(*p, canopy(a, 7 + i % 3, i)) for i, p in enumerate(((0, -6), (-8, 8), (8, 12), (0, 92), (-62, 88), (62, 92), (-66, -4), (66, 2), (-30, 94), (34, 96), (2, -84), (-2, 60))))
    for x, y, w, d, h in ((-36, -28, 40, 22, 52), (36, -24, 36, 24, 44), (-36, 70, 42, 22, 66), (36, 76, 38, 24, 54)):
        o += path(f'M{x-w/2+6} {y+4}H{x+w/2+22}V{y-d+6}H{x+w/2}Z', '#02140F', o=.42) + rect(x - w / 2, y - h, w, h, f) + path(f'M{x-w/2} {y-h}L{x-w/2+5} {y-h-d}H{x+w/2+5}L{x+w/2} {y-h}Z', tp) + path(f'M{x+w/2} {y}V{y-h}L{x+w/2+5} {y-h-d}V{y-d}Z', sd) + rect(x - 5, y - h - d * .72, 13, 7, '#12362C', 1)
        for j in range(int((h - 6) / 7.5)):
            for i in range(int((w - 6) / 7)): q = (x - w / 2 + 4 + i * 7, y - h + 5 + j * 7.5); o += rect(*q, 4.4, 4.2, '#0F3329'); l += rect(*q, 4.4, 4.2, r.choice(('#FFD98A', '#FFE9B8', '#F2B95A'))) if r.random() < .72 else ''
        l += path(f'M{x-w/2} {y-h}L{x-w/2+5} {y-h-d}H{x+w/2+5}L{x+w/2} {y-h}Z', 'none', stroke=G2, sw=1.3) + at(x, y + 3, ell(0, 0, w * .72, 8, a.rad((LAMP, 0, .7), (LAMP, 1, 0))))
    return o, pool_of_light(a, 98, .42) + l + ''.join(at(x, y, lampdot(a, 7)) for x, y in ((0, -26), (0, 26), (0, 44), (-66, 12), (66, 16)))
ZONES = ((park, 104, 128), (lake, 296, 130), (club, 108, 368), (towers, 296, 372))
def land(a, edge=True):
    r = random.Random(21); o = path(D(oval(200, 250, 214, 262), 'Z'), a.rad('#14503D', '#0B3A2D', '#08291F', r=.6)) + (path(D(oval(200, 250, 206, 256), 'Z'), 'none', stroke=G, sw=1, so=.5, dash='9 5') if edge else '')
    return o + ''.join(path(D(oval(200, 250, 150 - i * 34, 196 - i * 42), 'Z'), 'none', stroke='#2A6A54', sw=.6, so=.5) for i in range(4)) + roads(a) + heart(a)
def pin(a): return g('zpin', circ(0, 0, 17, '#06251D', o=.82, stroke=G, sw=1.4) + path('M0 -8L2 -2L8 0L2 2L0 8L-2 2L-8 0L-2 -2Z', G2), g('zring', circ(0, 0, 17, 'none', stroke=G, sw=1.2)))
def sky(a, W, H): return rect(0, 0, W, H, a.lin('#041A15', '#062720', '#04191A' if W > 400 else '#041A15')) + ''.join(path(D(oval(W * .5, H * .62, 260 + i * 46, 300 + i * 50), 'Z'), 'none', stroke='#1C5746', sw=.7, so=.42 - i * .045) for i in range(8))
def scene(a):
    a.add(sky(a, 400, 820), '<g transform="translate(14 214) scale(.93)">', land(a))
    a.add(g('roadlit', roadlights(a)))
    for i, (f, x, y) in enumerate(ZONES):
        d, l = f(a); a.add(g(f'zone z{i}', at(x, y, circ(0, 0, 78, '#fff', fo=0) + d), g('zlit', at(x, y, l)), at(x, y, pin(a)), tap=True))
    a.add('</g>', g('mist', *(ell(x, y, rx, ry, a.rad(('#A9CFC0', 0, .2), ('#A9CFC0', 1, 0))) for x, y, rx, ry in ((40, 250, 170, 46), (370, 470, 170, 50), (60, 690, 190, 50)))))
def lit(a): return land(a) + roadlights(a) + ''.join(at(x, y, ''.join(f(a))) for f, x, y in ZONES)
def cover(a, W, H, x, y, s, r=0, shade=''): a.add(sky(a, W, H), at(x, y, at(-200, -250, lit(a)), s=s, r=r), shade)
a = Art(); scene(a); a.save(OUT + 'scene.svg')
a = Art(); cover(a, 400, 820, 196, 786, 1.16, -14, rect(0, 380, 400, 190, a.lin(('#041A15', 0, 0), ('#041A15', .5, .7), ('#041A15', 1, 0)))); a.save(OUT + 'cover.svg')
a = Art(1440, 900); cover(a, 1440, 900, 400, 450, 1.72, -14, rect(620, 0, 260, 900, a.lin(('#041A15', 0, 0), ('#041A15', 1, 1), a=0)) + rect(879, 0, 561, 900, '#041A15')); a.save(OUT + 'wide.svg')
a = Art(240, 40); a.add(line('M12 20H92M148 20H228', '#C49A45', 1), circ(120, 20, 13, 'none', stroke='#C49A45', sw=1), circ(120, 20, 6, 'none', stroke='#C49A45', sw=1), at(120, 20, ring(4, 6, line('M0 0V-7', '#C49A45', 1))), *(circ(x, 20, 2.2, '#C49A45') for x in (92, 148))); a.save(OUT + 'divider.svg')
