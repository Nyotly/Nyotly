"""Trade show (trade-show-001): an empty isometric hall with five marked plots; each touch makes a booth pop up."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/trade-show-001/assets/')
B, BD, BL, Y, YD, W, OR, INK = '#1546D2', '#0B2A8C', '#5C86F5', '#FFC91F', '#E09A00', '#FFFFFF', '#FF6B3D', '#0A1C52'
C, SN = .866, .5
def iso(x, y, z=0): return (x - y) * C, (x + y) * SN - z
def P(pts, f, **k): return path('M' + 'L'.join('%.1f %.1f' % iso(*p) for p in pts) + 'Z', f, **k)
def box(x, y, z, w, d, h, top, left, right):   # w along x (to the right-front), d along y (to the left-front)
    return P([(x, y + d, z), (x + w, y + d, z), (x + w, y + d, z + h), (x, y + d, z + h)], left) + P([(x + w, y, z), (x + w, y + d, z), (x + w, y + d, z + h), (x + w, y, z + h)], right) + P([(x, y, z + h), (x + w, y, z + h), (x + w, y + d, z + h), (x, y + d, z + h)], top)
def person(x, y, c, skin='#B97A50', hair='#1B1512', s=1):
    px, py = iso(x, y); return at(px, py, ell(0, 0, 7, 3, INK, o=.3) + path('M-3.6 0V-10H3.6V0Z', INK) + path('M-6 -8V-19Q-6 -24 0 -24Q6 -24 6 -19V-8Z', c) + circ(0, -29, 5, skin) + path('M-5.2 -29Q-5.6 -35 0 -35Q5.6 -35 5.2 -29Q2 -32 -5.2 -29Z', hair), s=s)
def walls(wall, edge, h=62, w=76):   # floor and two back walls of a booth, back corner at (0,0)
    return P([(0, 0), (w + 4, 0), (w + 4, w + 4), (0, w + 4)], '#071D66', o=.3) + box(0, 0, 0, w, w, 4, '#F3F6FF', '#C3D0F2', '#A9BBE8') + box(0, -4, 4, w, 4, h, W, wall[0], edge) + box(-4, -4, 4, 4, w + 4, h, W, edge, wall[1]) + P([(0, 0, 4), (w, 0, 4), (w, 0, 4 + h), (0, 0, 4 + h)], wall[0]) + P([(0, 0, 4), (0, w, 4), (0, w, 4 + h), (0, 0, 4 + h)], wall[1])
def fascia(c1, c2, h=62, w=76, t=12): return box(w - 3, 0, 4, 3, 3, h, W, '#DCE4FA', '#B6C5EE') + box(0, w - 3, 4, 3, 3, h, W, '#DCE4FA', '#B6C5EE') + box(w - 3, w - 3, 4, 3, 3, h, W, '#DCE4FA', '#B6C5EE') + P([(0, w, h + 4 - t), (w, w, h + 4 - t), (w, w, h + 4), (0, w, h + 4)], c1) + P([(w, 0, h + 4 - t), (w, w, h + 4 - t), (w, w, h + 4), (w, 0, h + 4)], c2)
def on_right(x0, z0, w, h, f, y=0): return P([(x0, y, z0), (x0 + w, y, z0), (x0 + w, y, z0 + h), (x0, y, z0 + h)], f)   # panel on the wall that faces left-front
def on_left(y0, z0, w, h, f, x=0): return P([(x, y0, z0), (x, y0 + w, z0), (x, y0 + w, z0 + h), (x, y0, z0 + h)], f)
def spot(x, y, z, art, s=1): return at(*iso(x, y, z), art, s=s)
def leaves(n=5): return ''.join(at(0, 0, leaf(20, 5, '#3FB57A', '#1C8558'), r=-60 + i * 120 / (n - 1)) for i in range(n))
def booths(a, bare=-1):
    screen = on_right(12, 26, 44, 28, INK) + on_right(15, 29, 38, 22, '#2C62F0') + ''.join(on_right(19 + i * 8, 31, 5, h, Y if i == 3 else W) for i, h in enumerate((6, 10, 13, 17)))
    b0 = walls((Y, YD), '#B97B00') + screen + on_left(16, 18, 18, 38, W) + on_left(20, 34, 10, 10, OR) + on_left(42, 18, 18, 38, W) + on_left(46, 34, 10, 10, B) + box(34, 40, 4, 34, 12, 20, W, '#DCE4FA', '#B6C5EE') + P([(34, 52, 8), (68, 52, 8), (68, 52, 20), (34, 52, 20)], OR)                       # technology
    pots = ''.join(spot(x, y, z, leaves() + path('M-6 0H6L4 9H-4Z', OR)) for x, y, z in ((14, 8, 32), (36, 8, 32), (58, 8, 32), (8, 34, 32), (8, 58, 32)))
    b1 = walls((W, '#D5DFF8'), '#A9BBE8') + box(4, 0, 20, 68, 12, 3, Y, YD, '#B97B00') + box(0, 14, 20, 12, 58, 3, Y, YD, '#B97B00') + pots + box(30, 34, 4, 30, 24, 14, '#3FB57A', '#1C8558', '#146644') + spot(45, 46, 26, leaves(7) + path('M-9 0H9L6 12H-6Z', W), 1.2)                                        # plants
    rolls = ''.join(box(8 + i * 16, 2, 6, 9, 9, 46, c, c, d) for i, (c, d) in enumerate(((OR, '#C94517'), (Y, YD), ('#3FB57A', '#1C8558'), ('#F5A3C0', '#D46E93'))))
    b2 = walls((BL, '#3D68E0'), '#2C55CC') + rolls + on_left(14, 14, 48, 40, W) + ''.join(on_left(14 + i * 12, 14, 6, 40, OR if i % 2 else Y) for i in range(4)) + box(30, 36, 4, 36, 18, 18, W, '#DCE4FA', '#B6C5EE') + box(36, 38, 22, 24, 14, 3, OR, '#C94517', '#A8370F') + box(38, 40, 25, 20, 10, 3, Y, YD, '#B97B00')   # cloth
    arm = lambda: line('M0 0V-18L20 -36L36 -22', INK, 8) + line('M0 0V-18L20 -36L36 -22', Y, 5) + circ(0, -18, 5, W, stroke=INK, sw=2) + circ(20, -36, 5, W, stroke=INK, sw=2) + line('M36 -22l-5 9M36 -22l6 8', INK, 3)
    b3 = walls((W, '#D5DFF8'), '#A9BBE8') + on_right(10, 26, 56, 28, B) + spot(38, 0, 40, circ(0, 0, 9, 'none', stroke=Y, sw=4, dash='4 3') + circ(0, 0, 4, W)) + on_left(14, 24, 46, 30, OR) + box(22, 32, 4, 26, 26, 10, INK, '#0A1C52', '#071338') + spot(33, 45, 14, arm(), .95) + box(52, 50, 4, 16, 16, 12, Y, YD, '#B97B00')   # machines
    cups = ''.join(spot(x, y, 24, path('M-4 -8H4L3 0H-3Z', W) + ell(0, -8, 4, 1.6, '#6B3A1E')) for x, y in ((40, 48), (52, 48), (64, 48)))
    b4 = walls((OR, '#D94F22'), '#A8370F') + on_right(10, 24, 54, 30, W) + ''.join(on_right(14 + i * 12, 28, 8, 22, (Y, '#3FB57A', BL, '#F5A3C0')[i]) for i in range(4)) + box(2, 16, 28, 9, 46, 3, W, '#DCE4FA', '#B6C5EE') + ''.join(box(3, 20 + i * 11, 31, 6, 6, 11, *((Y, YD, '#B97B00') if i % 2 else ('#3FB57A', '#1C8558', '#146644'))) for i in range(4)) + box(30, 40, 4, 40, 14, 20, W, '#DCE4FA', '#B6C5EE') + cups   # food
    f = ((OR, '#C94517'), (B, BD), (Y, YD), (B, BD), (W, '#DCE4FA'))
    return [x + (fascia(*c) if i != bare else '') for i, (x, c) in enumerate(zip((b0, b1, b2, b3, b4), f))]
def floor_tile(a, c1, c2): return a.tile(69.28, 40, rect(0, 0, 69.3, 40, c1) + line('M0 20L34.64 0L69.28 20L34.64 40Z', c2, 1))
POS = [(104, 290), (296, 290), (200, 408), (104, 534), (296, 534)]; K = 1.1
def crowd(a, k): return ''.join(at(x, y, person(0, 0, c, s, h), s=k) for x, y, c, s, h in ((200, 336, W, '#8D5A3B', '#1B1512'), (224, 350, OR, '#C98F66', '#3A2418'), (84, 446, Y, '#B97A50', '#1B1512'), (326, 446, W, '#6E4329', '#1B1512'), (304, 458, '#F5A3C0', '#B97A50', '#1B1512'), (206, 566, Y, '#C98F66', '#1B1512'), (188, 580, OR, '#8D5A3B', '#1B1512'), (196, 668, W, '#B97A50', '#1B1512'), (224, 680, '#3FB57A', '#8D5A3B', '#3A2418')))
def scene():
    a = Art(400, 820); a.add(rect(0, 0, 400, 820, floor_tile(a, '#1546D2', '#2B5BE4')), rect(0, 0, 400, 270, a.lin((BD, 0, 1), (BD, .55, .92), (BD, 1, 0))), rect(0, 640, 400, 180, a.lin((BD, 0, 0), (BD, 1, .9))))
    a.add(g('aisle', path('M200 226L374 326V570L200 684L26 570V326Z', 'none', stroke=Y, sw=0), line('M200 262L18 367M200 262L382 367M18 420L200 525L382 420M18 575L200 680L382 575', '#7FA3FF', 1.6, dash='2 7')))
    bs = booths(a)
    for i, ((x, y), b) in enumerate(zip(POS, bs)):
        mark = P([(0, 0), (76, 0), (76, 76), (0, 76)], '#0B2A8C', stroke=Y, sw=2, dash='7 5', join='round', o=.95) + spot(38, 38, 0, line('M-9 0H9M0 -5.2V5.2', Y, 3))
        a.add(g(f'bt b{i}', at(x, y, g('mark', mark), s=K), g('bk', at(x, y, rect(-70, -74, 140, 154, W, fo=0) + b, s=K)), tap=True))
    a.add(g('crowd', crowd(a, 1.05)))
    a.add(g('flags', *(line(f'M{x} {y}V{y-46}', W, 2.4) + path(f'M{x} {y-46}h20l-6 7l6 7h-20Z', c) + ell(x, y, 6, 2.6, INK, o=.4) for x, y, c in ((34, 668, OR), (352, 668, Y), (112, 712, Y), (270, 712, OR)))))
    a.save(OUT + 'scene.svg')
def cover():   # one booth close up, on yellow, with its neighbours at the edges
    a = Art(400, 480); a.add(rect(0, 0, 400, 480, floor_tile(a, '#FFC91F', '#FFDB62')))
    bs = booths(a, 4); sh = P([(0, 0), (92, 0), (92, 92), (0, 92)], '#A86E00', o=.28)
    for i, x, y, s in ((3, 40, -26, 1.7), (2, 360, -26, 1.7), (4, 200, 150, 2.1), (1, 14, 300, 1.7), (0, 386, 300, 1.7)): a.add(at(x, y, sh + bs[i], s=s))
    a.add(*(at(x, y, person(0, 0, c, k, h), s=1.9) for x, y, c, k, h in ((148, 374, B, '#8D5A3B', '#1B1512'), (178, 390, W, '#C98F66', '#3A2418'), (292, 300, '#3FB57A', '#B97A50', '#1B1512'), (232, 448, OR, '#6E4329', '#1B1512'), (100, 214, W, '#B97A50', '#1B1512'))))
    a.save(OUT + 'cover.svg')
def divider():
    a = Art(240, 40)
    for i, (t, l, r) in enumerate(((Y, YD, '#B97B00'), (BL, B, BD), (OR, '#D94F22', '#A8370F'), (Y, YD, '#B97B00'), (BL, B, BD))): a.add(at(60 + i * 30, 17 - (i % 2) * 4, box(-9, -9, 0, 18, 18, 10 + (i % 2) * 5, t, l, r)))
    a.save(OUT + 'divider.svg')
scene(); cover(); divider()
