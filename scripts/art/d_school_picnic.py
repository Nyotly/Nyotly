"""School picnic (school-picnic-001): a yellow school bus drives out of town, past mustard fields and date palms; a checked cloth unfolds and lunch appears."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/school-picnic-001/assets/')
def steel(a, ang=0): return a.lin('#8E9BA8', '#F4F8FB', '#B9C5D0', '#7C8996', a=ang)
def wheel(a, r=17): return circ(0, 0, r, '#23262E') + circ(0, 0, r * .62, a.lin('#E8EDF2', '#A3AEBA')) + ring(5, r * .38, circ(0, 0, r * .1, '#4A535E')) + circ(0, 0, r * .16, '#4A535E')
def bus(a, label=True):   # faces right, wheels on (0,0), 200 wide, 112 high, without wheels
    y = a.lin('#FFD84A', '#FDBB16', '#F0A000'); o = ell(4, 2, 104, 7, '#2B3A1E', o=.35)
    o += path('M-100 -16V-92Q-100 -108 -84 -108H60Q74 -108 77 -96L84 -60Q100 -57 102 -44V-16Z', y) + path('M-100 -92Q-100 -108 -84 -108H60Q74 -108 77 -96L78 -92Z', '#FFE68A', o=.8) + rect(-100, -22, 203, 9, '#5B4A22', 3)
    o += path('M54 -95H66Q70 -95 71.5 -90L78 -58H54Z', a.lin('#D5F2FF', '#7CC4E8')) + ''.join(rect(-90 + i * 27, -95, 23, 34, a.lin('#D5F2FF', '#7CC4E8'), 4) + path(f'M{-86+i*27} -95h7l-9 34h-1v-22Z', '#fff', o=.55) for i in range(5)) + rect(-100, -78.5, 142, 2.4, '#C98500', o=.7)
    o += rect(-100, -54, 148, 5, '#2A2C33') + rect(-100, -30, 150, 3.4, '#2A2C33') + rect(52, -54, 27, 36, '#F7B010', 2, stroke='#C98500', sw=1.4) + rect(56, -41, 4, 9, '#5B4A22', 1.5)
    o += circ(97, -35, 5.5, '#FFF9DC', stroke='#C98500', sw=1.6) + rect(-101, -44, 6, 10, '#E33B2E', 2) + path('M82 -62l9 -9v-8', 'none', stroke='#2A2C33', sw=2.4) + rect(87, -90, 8, 12, '#2A2C33', 2)
    # luggage on the roof: mats, a basket, a football
    o += line('M-82 -108V-113H44V-108', '#5B4A22', 3) + at(-58, -122, rect(-20, -8, 40, 17, '#E33B2E', 8) + circ(-14, 0.5, 5.5, '#FFD6CC') + circ(-14, .5, 2.4, '#E33B2E')) + at(-22, -113, path('M-16 0L-19 -17H19L16 0Z', '#C98945') + line('M-18 -11H18M-17 -5H17', '#8E5A23', 1.6) + line('M-12 -17Q0 -36 12 -17', '#8E5A23', 3)) + at(14, -122, circ(0, 0, 9, '#fff') + path('M-4 -3L0 -6L4 -3L2.5 2H-2.5Z', '#23262E') + line('M0 -6V-9M4 -3L8 -4M-4 -3L-8 -4M2.5 2L5 7M-2.5 2L-5 7', '#23262E', 1.3))
    return o + (f'<text x="-26" y="-34.5" font-family="Titan One,Rubik,Arial,sans-serif" font-size="15.5" letter-spacing="1.2" text-anchor="middle" fill="#2A2C33">SCHOOL BUS</text>' if label else '')
def canopy(a, blobs, c):   # three tones: shade, middle, sunlit
    r = a.rng; o = ''.join(circ(x + 3, y + 7, q, c[0]) for x, y, q in blobs) + ''.join(circ(x, y, q * .93, c[1]) for x, y, q in blobs) + ''.join(circ(x - q * .24, y - q * .26, q * .58, c[2]) for x, y, q in blobs)
    return o + ''.join(ell(x + r.uniform(-.7, .7) * q, y + r.uniform(-.7, .7) * q, 4.2, 2.2, r.choice((c[0], c[3], c[3])), o=.7) for x, y, q in blobs for _ in range(int(q / 3)))
G1 = ('#2B7A3C', '#46A04A', '#74C35A', '#A4DD6E'); G2 = ('#1F6A48', '#2F9160', '#58B577', '#8FD794'); G3 = ('#5B8E22', '#86B82F', '#B4D94C', '#DDF07C')
def big_tree(a, s=1, c=G1): return at(0, 0, ell(0, 2, 60, 8, '#2B5A22', o=.3) + path('M-16 0Q-6 -30 -10 -74L-38 -112L-32 -116L-4 -88L2 -128H10L10 -90L36 -118L42 -112L14 -72Q10 -30 22 0Z', a.lin('#A9713F', '#6E4322', a=0)) + canopy(a, ((-46, -122, 33), (44, -124, 34), (-62, -152, 27), (62, -156, 28), (-26, -160, 38), (28, -166, 40), (0, -196, 34), (0, -128, 32)), c), s=s)
def date_palm(a, h=150):   # khejur with the clay pot that collects winter sap
    o = path(f'M-8 0Q-3 {-h*.5} -6 {-h}H5Q9 {-h*.5} 9 0Z', a.lin('#B08253', '#7A5230', a=0)) + ''.join(line(f'M-7 {-h*i/11}l7 4l8 -4', '#5E3D20', 1.6, o=.6) for i in range(1, 11))
    for d, l, c in ((-100, 50, '#2F7A3E'), (100, 50, '#2F7A3E'), (-74, 56, '#3E9449'), (74, 56, '#3E9449'), (-46, 56, '#5BB04F'), (46, 56, '#5BB04F'), (-18, 52, '#79C357'), (18, 52, '#79C357'), (-122, 40, '#2F7A3E'), (122, 40, '#2F7A3E')):
        o += at(0, -h, line(f'M0 0Q3 {-l*.6} {l*.1} {-l}', c, 2.6) + line(''.join(f'M{l*.012*i} {-l*.115*i}l-9 -7M{l*.012*i} {-l*.115*i}l9 -6' for i in range(2, 9)), c, 2.2), r=d)
    return o + line(f'M-6 {-h*.84}L-15 {-h*.8}', '#5E3D20', 2) + at(-16, -h * .66, path('M-5 -18H5L4 -14C13 -10 11 2 0 2C-11 2 -13 -10 -4 -14Z', '#C9602E') + ell(0, -18, 5, 1.6, '#7A2E12') + line('M-8 -9Q-6 -13 -3 -13', '#F2A070', 1.6))
def house(c, r_, w=56, h=46): return rect(-w/2, -h, w, h, c) + path(f'M{-w/2-6} {-h}L{-w/2+6} {-h-18}H{w/2-6}L{w/2+6} {-h}Z', r_) + rect(-6, -24, 13, 24, '#7A4A2A', 2) + ''.join(rect(x, -h + 9, 11, 12, '#BFE6F6', 1.5) for x in (-w/2 + 7, w/2 - 18))
def town(a):   # stands on (0,0), about 260 wide
    s = rect(-50, -70, 100, 70, '#FFF0D2') + rect(-56, -78, 112, 10, '#E8604A', 2) + path('M-20 -76V-96L0 -112L20 -96V-76Z', '#FFF0D2') + path('M-26 -94L0 -116L26 -94', 'none', stroke='#E8604A', sw=6, join='round') + circ(0, -90, 7.5, '#fff', stroke='#E8604A', sw=2) + path('M-10 0V-22Q0 -34 10 -22V0Z', '#3C8DBC') + ''.join(rect(x, y, 13, 14, '#A9DDF3', 2) for x in (-42, -24, 12, 30) for y in (-58, -34))
    return at(-96, 0, house('#F7C7B0', '#B9543F')) + at(-20, 0, s) + at(70, 0, house('#CFE7C2', '#4F8A6A', 50, 40)) + at(118, 0, house('#FFE09A', '#C97B2A', 44, 54))
def mustard(a, x0, x1, y, h):
    r = a.rng; o = rect(x0, y, x1 - x0, h, '#F5C518'); 
    for i in range(int((x1 - x0) / 5)): o += ell(x0 + r.uniform(0, x1 - x0), y + r.uniform(-2, h), r.uniform(3, 7), 2.2, r.choice(('#FFDE4D', '#FFDE4D', '#D9A60C', '#8DB52E')))
    return o
def quad(P, u, v):   # perspective grid on a trapezoid tl, tr, br, bl
    (ax, ay), (bx, by), (cx, cy), (dx, dy) = P; wt, wb = bx - ax, cx - dx; t = v / (v + (1 - v) * wb / wt); L = (ax + (dx - ax) * t, ay + (dy - ay) * t); Q = (bx + (cx - bx) * t, by + (cy - by) * t); return L[0] + (Q[0] - L[0]) * u, L[1] + (Q[1] - L[1]) * u
def cloth(P, n=12, m=6, half=None):
    a0, a1 = (0, n) if half is None else ((0, n // 2) if half == 0 else (n // 2, n)); f = lambda u0, v0, u1, v1: 'M' + 'L'.join('%.1f %.1f' % quad(P, u, v) for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))) + 'Z'
    o = path(f(a0 / n, 0, a1 / n, 1), '#FFFFFF')
    o += path(''.join(f(i / n, 0, (i + 1) / n, 1) for i in range(a0, a1) if i % 2 == 0), '#E33B2E', o=.55) + path(''.join(f(a0 / n, j / m, a1 / n, (j + 1) / m) for j in range(m) if j % 2 == 0), '#E33B2E', o=.55)
    return o
def basket(a, w=78):   # stands on (0,0)
    s = w / 78; hatch = ''.join(line(f'M{-34+i*.6} {-6-i*8}H{34-i*.6}', '#9B6428', 1.6, o=.7) for i in range(1, 4)) + ''.join(line(f'M{x} -36L{x*.92} -2', '#9B6428', 1.4, o=.55) for x in range(-30, 31, 10))
    return at(0, 0, ell(0, 1, 42, 5, '#2B5A22', o=.35) + line('M-30 -38C-26 -84 26 -84 30 -38', '#9B6428', 7) + line('M-30 -38C-26 -84 26 -84 30 -38', '#D9A15A', 3.4) + path('M-39 -38H39L33 0H-33Z', a.lin('#E3AE68', '#BB7C38')) + hatch + rect(-42, -42, 84, 9, '#D9A15A', 4) + rect(-42, -42, 84, 3, '#F3CE94', 2), s=s)
def tiffin(a, s=1):   # steel tiffin carrier, stands on (0,0)
    m = steel(a); o = ell(0, 1, 24, 4, '#2B3A1E', o=.35) + path('M-24 -8V-72Q-24 -82 0 -82Q24 -82 24 -72V-8', 'none', stroke='#8E9BA8', sw=3.4) + rect(-9, -88, 18, 8, '#6B7683', 4)
    return at(0, 0, o + ''.join(rect(-20, -20 - i * 19, 40, 18, m, 4) + rect(-21, -20 - i * 19, 42, 3.4, '#F4F8FB', 1.6) for i in range(3)) + path('M-20 -58Q-20 -70 0 -71Q20 -70 20 -58Z', m) + circ(0, -73, 3, '#6B7683'), s=s)
def orange(r=11): return circ(0, 0, r, '#F28C1E') + circ(-r*.3, -r*.34, r*.5, '#FFB654', o=.8) + circ(0, -r * .8, r * .14, '#7A4A12') + at(0, -r * .84, leaf(r * 1.0, r * .32, '#5BB04F', '#2F7A3E'), r=62)
def bottle(a, c='#2E9BD6'): return ell(0, 1, 13, 3, '#2B3A1E', o=.3) + rect(-11, -52, 22, 52, c, 6) + rect(-7, -47, 4.5, 40, '#fff', 2, o=.45) + rect(-11, -34, 22, 13, '#fff', o=.8) + rect(-7, -62, 14, 11, '#2A2C33', 2)
def luchis(a, s=1):   # a steel plate of puffed luchi, seen from the side
    f = a.rad('#FFF1C4', '#E9B95A', cx=.4, cy=.3, r=.8); return at(0, 0, ell(0, 3, 40, 9, '#2B3A1E', o=.3) + ell(0, 0, 40, 9, steel(a)) + ell(0, -1.5, 34, 6.5, '#DCE4EB') + ''.join(ell(x, y, 14, 9, f, stroke='#C98F33', sw=.8) for x, y in ((-17, -7), (15, -7), (-2, -9), (-9, -17), (9, -17), (0, -25))), s=s)
def bowl(a, s=1): return at(0, 0, ell(0, 2, 25, 5, '#2B3A1E', o=.3) + path('M-25 -17Q-22 1 0 1Q22 1 25 -17Z', steel(a)) + ell(0, -17, 25, 7, '#C4491B') + ''.join(ell(x, y, 6.5, 5, '#F2B24A') + ell(x - 1.5, y - 1.5, 2.5, 1.6, '#FFE09A') for x, y in ((-12, -18), (2, -20), (13, -17), (-3, -15))) + ''.join(ell(x, y, 2.4, 1.2, '#3E9449') for x, y in ((-6, -21), (8, -14), (-17, -15), (18, -20))), s=s)
def flowerlet(c, r=4): return line('M0 0V12', '#2F7A3E', 1.6) + ring(5, 0, petal(r * 1.5, r * .6, c)) + circ(0, 0, r * .42, '#FFD21F' if c != '#FFD21F' else '#E07A1F')
def bushes(a, c=G2): return canopy(a, ((-26, 0, 18), (0, -10, 24), (28, -2, 19)), c)
CP = ((112, 626), (288, 626), (372, 716), (28, 716))
def scene(a):
    K = 300; r = a.rng
    a.add(rect(0, 0, 400, 520, a.lin('#6CCBF3', '#B9E9FB', '#FDF6CF')), g('sunp', at(326, 236, sun(a, 28, ('#FFF6BE', '#FFC928'), 12))), g('cloudA', at(84, 262, cloud(96, '#fff', .95))), g('cloudB', at(250, 330, cloud(64, '#fff', .8))))
    a.add(g('far', at(-90, 0, hills(580, 442, 56, '#A5DDB0', 5, 90, 1) + hills(580, 456, 38, '#7CC98A', 7, 80, 0))))
    # middle: town on the left (seen first), fields and trees on the right (seen on arrival)
    m = path(f'M{-K-10} 478Q-150 470 0 474T410 468V552H{-K-10}Z', '#8CCB4E') + at(-K + 150, 484, town(a), s=1.08) + at(-K + 24, 492, big_tree(a, .56, G2)) + at(-26, 494, big_tree(a, .5, G1))
    m += mustard(a, 20, 410, 486, 22) + ''.join(at(x, 508, bushes(a, c), s=s) for x, c, s in ((34, G3, .5), (214, G2, .5))) + at(150, 512, date_palm(a, 138)) + at(62, 508, date_palm(a, 104)) + at(318, 528, big_tree(a, 1.18, G1)) + at(232, 520, big_tree(a, .66, G3)) + at(392, 530, big_tree(a, .8, G2))
    m += path(f'M{-K-10} 520Q-150 512 0 518T410 516V560H{-K-10}Z', '#6DB942') + line(f'M{-K-10} 536H410', '#F6EBD0', 3) + ''.join(rect(x, 526, 5, 20, '#F6EBD0', 1) for x in range(-K, 410, 34))
    a.add(g('mid', m), rect(0, 546, 400, 46, a.lin('#6F7683', '#5B616D')), rect(0, 546, 400, 3, '#E9E2C8'), rect(0, 589, 400, 4, '#E9E2C8'), g('dash', *(rect(x, 567, 24, 3.6, '#fff', 1.5) for x in range(-400, 400, 50))))
    a.add(g('bus', at(112, 578, bus(a)), g('puff', *(circ(x, y, q, '#fff', o=o) for x, y, q, o in ((4, 566, 6, .7), (-8, 560, 8, .5)))), at(59, 576, g('wh', wheel(a))), at(163, 576, g('wh', wheel(a)))))
    a.add(path('M-4 592H404V824H-4Z', a.lin('#7CC644', '#4FA23A')), *(line(f'M{x:.0f} {y:.0f}l{r.uniform(-3,3):.0f} {-r.uniform(5,11):.0f}', r.choice(('#A9E06A', '#3B8A31', '#93D455')), 2, o=.8) for x, y in ((r.uniform(0, 400), r.uniform(604, 816)) for _ in range(120))))
    a.add(g('csh', path('M28 720L112 628H288L376 722Z', '#1F4A16', o=.25)), g('cl', cloth(CP, half=0)), g('cr', cloth(CP, half=1)))
    a.add(*(at(x, y, flowerlet(c, q)) for x, y, c, q in ((22, 622, '#FF7FA8', 4), (52, 640, '#fff', 4), (374, 634, '#FFD21F', 4), (346, 616, '#fff', 3.6), (18, 752, '#FFD21F', 5), (56, 778, '#FF7FA8', 5), (380, 760, '#fff', 5), (340, 786, '#FFD21F', 5), (96, 800, '#fff', 5), (300, 804, '#FF7FA8', 5))))
    for i, (x, y, art) in enumerate(((266, 662, tiffin(a, .82)), (134, 668, bottle(a)), (104, 692, luchis(a, .9)), (284, 698, bowl(a, 1.05)), (182, 700, orange(12)), (206, 703, orange(12)), (194, 684, orange(12)), (334, 690, at(0, 0, ell(0, 0, 20, 7, '#1B7FC0') + ell(0, -2.5, 20, 7, '#38B6F1') + ell(0, -2.5, 11, 3.6, '#8FDBFB'))))): a.add(g('it', at(x, y, art), st=f'--i:{i}'))
    a.add(g('bk', at(200, 664, basket(a, 84)), g('fold', at(200, 632, path('M-26 0Q-24 -12 -6 -12H22Q30 -10 28 0Z', '#fff') + path('M-20 -10H-12V0H-22ZM-2 -12H8V0H-2ZM18 -12H25V0H18Z', '#E33B2E', o=.7) + rect(-26, -4, 54, 4, '#E33B2E', o=.5)))))
    a.add(g('near', at(-330, 800, bushes(a, G2), s=2.1), at(-120, 812, bushes(a, G1), s=2.2), at(-10, 822, bushes(a, G2), s=1.5), at(408, 818, bushes(a, G1), s=1.6)))
def cover(a):   # lunch from above, on the cloth
    r = a.rng; W, H = 400, 480; a.add(rect(0, 0, W, H, a.lin('#7CC644', '#5BAF3C')), *(line(f'M{x:.0f} {y:.0f}l{r.uniform(-6,6):.0f} {-r.uniform(6,13):.0f}', r.choice(('#A9E06A', '#3B8A31', '#93D455')), 2.2, o=.8) for x, y in ((r.uniform(0, 400), r.uniform(0, 130)) for _ in range(90))))
    s = 26; t = a.tile(2 * s, 2 * s, rect(0, 0, 2*s, 2*s, '#fff') + rect(0, 0, s, 2*s, '#E33B2E', o=.5) + rect(0, 0, 2*s, s, '#E33B2E', o=.5)); a.add(at(200, 420, rect(-330, -344, 660, 700, '#1F4A16', 4, o=.25, t='translate(0 -7)') + rect(-330, -340, 660, 700, t, 3) + rect(-330, -340, 660, 6, '#fff', o=.8), r=-7))
    dish = lambda R_, fill, food: ell(4, 8, R_ + 2, R_, '#5A120C', o=.28) + circ(0, 0, R_, steel(a, 40)) + circ(0, 0, R_ * .9, '#EEF3F7') + circ(0, 0, R_ * .84, fill) + food
    lu = a.rad('#FFF4CF', '#E5AF4C', cx=.4, cy=.34, r=.75); a.add(at(126, 214, dish(66, '#DCE4EB', ''.join(circ(x, y, 25, lu, stroke='#C98F33', sw=1) + path(f'M{x-14} {y-8}q8 -9 18 -7', 'none', stroke='#fff', sw=2.4, so=.7) for x, y in ((-24, -20), (24, -18), (-22, 24), (24, 24), (0, 2))))))
    pot = [(-18, -14), (12, -20), (24, 6), (-2, 6), (-24, 14), (6, 26)]; a.add(at(274, 196, dish(48, '#C4491B', ''.join(ell(x, y, 11, 9, '#F2B24A') + ell(x - 3, y - 3, 4.5, 3, '#FFE09A') for x, y in pot) + ''.join(at(r.uniform(-28, 28), r.uniform(-28, 28), leaf(6, 2.4, '#4FA848', '#2F7A3E'), r=r.uniform(0, 360)) for _ in range(9)))))
    sand = lambda: ell(2, 3, 13, 11, '#5A120C', o=.2) + ell(0, 0, 13, 11, a.rad('#F3D3A0', '#D39A55', cx=.4, cy=.35, r=.8)) + path('M-6 0Q0 -7 6 0Q0 7 -6 0ZM-6 0H6', 'none', stroke='#A8702F', sw=1.3)
    a.add(at(250, 312, dish(44, '#DCE4EB', ''.join(at(x, y, sand(), r=q) for x, y, q in ((-17, -12, 0), (15, -14, 30), (-14, 16, 60), (17, 14, -20))))))
    a.add(at(352, 268, rect(-14, -58, 28, 116, '#5A120C', 9, o=.25, t='translate(5 7)') + rect(-14, -44, 28, 102, '#2E9BD6', 8) + rect(-9, -38, 6, 90, '#fff', 3, o=.45) + rect(-14, -8, 28, 24, '#fff', o=.85) + rect(-10, -62, 20, 20, '#2A2C33', 4), r=14))
    a.add(*(at(x, y, circ(4, 6, 20, '#5A120C', o=.22) + orange(21), r=q) for x, y, q in ((78, 322, -20), (122, 338, 30), (92, 362, 90))))
    a.add(at(182, 116, ell(3, 6, 36, 36, '#5A120C', o=.22) + circ(0, 0, 36, '#1B7FC0') + circ(0, 0, 32, '#38B6F1') + circ(0, 0, 19, 'none', stroke='#8FDBFB', sw=5)))
    sh = lambda c, m=None: ell(3, 5, 13, 28, '#1F4A16', o=.3) + path('M-11 10C-14 -10 -10 -30 1 -30C13 -30 13 -8 11 10C10 32 -9 32 -11 10Z', c) + path('M-7 8C-9 -8 -6 -23 1 -23C8 -23 8 -8 7 8C6 24 -6 24 -7 8Z', '#FFF6E0', o=.5) + path('M-12 -14Q0 -22 13 -14V-4Q0 -12 -12.5 -4Z', '#fff', stroke=c, sw=2)
    a.add(at(52, 46, sh('#E8508A'), r=-14), at(84, 40, sh('#E8508A'), r=-4), at(310, 30, sh('#1E8FD0'), r=8), at(344, 34, sh('#1E8FD0'), r=20), *(at(x, y, flowerlet(c, 6)) for x, y, c in ((132, 30, '#fff'), (232, 24, '#FFD21F'), (12, 96, '#FFD21F'), (384, 66, '#fff'))))
    a.add(*(at(x, y, leaf(26, 7, '#86B82F', '#5B8E22'), r=q) for x, y, q in ((196, 268, 70), (30, 250, -40), (330, 128, 120), (186, 392, 20), (330, 380, -60))), rect(0, 380, 400, 100, a.lin(('#F4FBE6', 0, 0), ('#F4FBE6', 1, 1))))
for n, f, h in (('scene', scene, 820), ('cover', cover, 480)): a = Art(400, h); f(a); a.save(OUT + n + '.svg')
a = Art(240, 50); a.add(line('M4 45H236', '#5B616D', 3), line('M14 45H60M180 45H226', '#fff', 0), at(118, 43, bus(a, False), s=.32), at(101, 42, wheel(a), s=.32), at(134.5, 42, wheel(a), s=.32), at(34, 45, bushes(a, G1), s=.42), at(206, 45, big_tree(a, .2, G1)), at(182, 45, big_tree(a, .15, G3))); a.save(OUT + 'divider.svg')
