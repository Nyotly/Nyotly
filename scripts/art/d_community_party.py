"""Community party (community-party-001): a Goan lane in true perspective; the rope raises bunting from house to house over one long table."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/community-party-001/assets/')
HY, CAM, F = 395, 2.6, 260
def P(X, Y, Z): s = F / Z; return 200 + X * s, HY - (Y - CAM) * s
def Q(pts, f, **k): return path('M' + 'L'.join('%.1f %.1f' % P(*p) for p in pts) + 'Z', f, **k)
FL = ('#E5383B', '#1D8A99', '#FFFFFF', '#F06CA0', '#2F9E58', '#2B3FA8', '#FF8A1F')
HOUSES = [('#2F62C4', '#234B9C', '#FFE08A'), ('#E8743B', '#C2521F', '#2B7A78'), ('#F2B632', '#D09212', '#B3312E'), ('#C93C4A', '#9D2636', '#FFE9C2'), ('#35A07F', '#237A5F', '#FFE08A'), ('#8C5CC4', '#6B3FA0', '#FFE08A')]
def wall(a, sd, z1, z2, h, c, i):   # one house on the side sd, from depth z1 to z2
    W = 4.0; X = sd * W; q = lambda u1, u2, y1, y2, f, dx=0, **k: Q([(X - sd * dx, y1, zz(u1)), (X - sd * dx, y1, zz(u2)), (X - sd * dx, y2, zz(u2)), (X - sd * dx, y2, zz(u1))], f, **k); zz = lambda u: z1 + (z2 - z1) * u
    face, dark, sh = c; o = q(0, 1, 0, h, face if sd < 0 else dark) + q(0, 1, 0, .5, '#7A3B2A', o=.55) + q(0, .035, 0, h, '#FFF8EA') + q(.965, 1, 0, h, '#FFF8EA') + q(0, 1, 3.15, 3.35, '#FFF8EA')
    def win(u, y, w=.2, hh=1.5): return q(u - w / 2 - .035, u + w / 2 + .035, y - .12, y + hh + .16, '#FFF8EA') + q(u - w / 2, u + w / 2, y, y + hh, '#3A2A3F') + g('cpWin', q(u - w / 2, u + w / 2, y, y + hh, '#FFD45E')) + q(u - w * .02, u + w * .02, y, y + hh, '#FFF8EA') + q(u - w * 1.02 - .03, u - w / 2 - .03, y, y + hh, sh, dx=.12) + q(u + w / 2 + .03, u + w * 1.02 + .03, y, y + hh, sh, dx=.12)
    o += win(.27, 3.9) + win(.73, 3.9) + (win(.3, 1.1, .2, 1.3) if i % 2 else win(.72, 1.1, .2, 1.3))
    d = .74 if i % 2 else .28; o += q(d - .14, d + .14, 0, 2.55, '#FFF8EA') + q(d - .1, d + .1, 0, 2.3, sh) + q(d - .004, d + .004, 0, 2.3, '#3A2A3F', o=.5) + q(d - .2, d + .2, 0, .16, '#D9C3A6', dx=.5)
    if i % 3 != 1:   # balcony
        o += Q([(X, 3.4, zz(.08)), (X - sd * .7, 3.4, zz(.08)), (X - sd * .7, 3.4, zz(.92)), (X, 3.4, zz(.92))], '#5a3a2a') + q(.08, .92, 3.4, 3.56, '#FFF8EA', dx=.7) + ''.join(q(.09 + .82 * j / 12 - .007, .09 + .82 * j / 12 + .007, 3.5, 4.35, '#FFF8EA', dx=.7) for j in range(13)) + q(.08, .92, 4.3, 4.42, '#FFF8EA', dx=.7)
        o += ''.join(at(*P(X - sd * .75, 4.45, zz(u)), circ(0, 0, 3.2, cc) + circ(3, 2, 2.4, '#3E8E41') + circ(-3, 1.6, 2.6, '#3E8E41') + circ(1, -2.6, 2.6, cc), s=11 / zz(u) if zz(u) > 4 else 2) for u, cc in ((.25, '#F06CA0'), (.5, '#FFFFFF'), (.75, '#E5383B')))
    return o + Q([(X, h, z1 - .1), (X - sd * .6, h - .18, z1 - .1), (X - sd * .6, h - .18, z2 + .1), (X, h, z2 + .1)], '#7E2C1A') + Q([(X - sd * .6, h - .18, z1 - .1), (X - sd * .6, h + .06, z1 - .1), (X - sd * .6, h + .06, z2 + .1), (X - sd * .6, h - .18, z2 + .1)], '#D9603A') + Q([(X - sd * .6, h + .06, z1 - .1), (X + sd * 1.6, h + 1.0, z1 - .1), (X + sd * 1.6, h + 1.0, z2 + .1), (X - sd * .6, h + .06, z2 + .1)], a.lin('#C24E2C', '#A83E22'))
def chair(X, Z, c, dk):
    sd = 1 if X > 0 else -1; o = ''.join(Q([(X + dx, 0, Z + dz), (X + dx + .05, 0, Z + dz), (X + dx + .05, .46, Z + dz), (X + dx, .46, Z + dz)], dk) for dx, dz in ((-.22, .2), (.17, .2), (-.22, -.2), (.17, -.2)))
    o += Q([(X - .24, .46, Z - .24), (X + .24, .46, Z - .24), (X + .24, .46, Z + .24), (X - .24, .46, Z + .24)], c) + Q([(X - .24, .4, Z - .24), (X + .24, .4, Z - .24), (X + .24, .47, Z - .24), (X - .24, .47, Z - .24)], dk)
    b = X + sd * .24; return o + Q([(b, .46, Z - .24), (b, .46, Z + .24), (b + sd * .06, 1.0, Z + .22), (b + sd * .06, 1.0, Z - .22)], c, stroke=dk, sw=1) + Q([(b + sd * .02, .62, Z - .1), (b + sd * .02, .62, Z + .1), (b + sd * .05, .88, Z + .1), (b + sd * .05, .88, Z - .1)], dk, o=.35)
def dish(a, k):   # drawn for a table seen at a low angle, 60 wide
    b = shadow(30, 6, .22)
    if k == 0: return b + ell(0, -4, 30, 9, '#E9E3F5') + ell(0, -5, 25, 6.6, '#C9BEDD') + ''.join(circ(x, y, 7, a.rad('#FFE0A0', '#D98A2C', cx=.35, cy=.3)) for x, y in ((-13, -9), (0, -10), (13, -9), (-6, -17), (7, -17), (0, -24)))      # laddoos
    if k == 1: return b + path('M-26 -18Q-24 0 0 0Q24 0 26 -18Z', a.lin('#1D8A99', '#0F5F6B')) + ell(0, -18, 26, 7.5, '#F2B94A') + ''.join(circ(x, y, 2.4, c) for x, y, c in ((-12, -18, '#2F9E58'), (-3, -21, '#E5383B'), (6, -16, '#2F9E58'), (14, -19, '#E5383B'), (-6, -15, '#FFF3C4'), (1, -18, '#FFF3C4')))     # vegetable pulao
    if k == 2: return b + rect(-12, -44, 24, 44, a.lin('#FFFFFF', '#F6F0D8', a=0), 4, o=.6) + rect(-11, -34, 22, 33, a.lin('#D7263D', '#8F1230', '#D7263D', a=0), 3) + path('M12 -36q13 2 12 14t-12 10', 'none', stroke='#F6F0D8', sw=3) + ell(0, -34, 11, 3, '#F0607A') + ell(-3, -35, 4, 1.8, '#fff', o=.8)       # kokum cooler
    return b + ell(0, -3, 28, 8, '#FFFFFF') + path('M-22 -5L-6 -26L4 -5Z', '#E5A03C', stroke='#B8741C', sw=1) + path('M-2 -5L11 -27L22 -5Z', '#F0B250', stroke='#B8741C', sw=1) + ell(-16, -5, 5, 2.4, '#2F9E58')      # samosas
def string(z, Y, sag, n, k):
    s = F / z; x1, y = P(-4, Y, z); x2 = 400 - x1; f = lambda t: (x1 + (x2 - x1) * t, y + sag * 4 * t * (1 - t)); w = .26 * s
    return line(f'M{x1:.1f} {y:.1f}Q200 {y+sag*2:.1f} {x2:.1f} {y:.1f}', '#4A2C3A', max(1, s * .025)) + ''.join(at(*f((i + .5) / n), path(f'M{-w:.1f} 0H{w:.1f}L0 {w*2.5:.1f}Z', FL[(i + k) % 7]) + path(f'M0 0H{w:.1f}L0 {w*2.5:.1f}Z', '#2A1230', o=.12), r=math.degrees(math.atan2(sag * 4 * (1 - 2 * (i + .5) / n), x2 - x1))) for i in range(n))
Zs = [2.2, 4.9, 7.7, 10.8, 14.6, 20, 28]
def street(a, props=True):
    a.add(rect(0, 0, 400, 820, a.lin('#FFC928', '#FFDB63', ('#FFF2C4', .5))), at(200, 330, glow(a, 130, '#FFFFFF', .9)))
    a.add(at(172, 372, palm(a, 92)), at(226, 374, palm(a, 74)), rect(168, 352, 64, 30, '#F3D3A0'), path('M162 354L200 332L238 354Z', '#C24E2C'), rect(192, 364, 16, 20, '#2B7A78'))
    a.add(Q([(-14, 0, 1.2), (14, 0, 1.2), (4, 0, 34), (-4, 0, 34)], a.lin('#F0C6A0', ('#EBB48C', .3), '#D88F6A')), *(Q([(x - .03, 0, 1.3), (x + .03, 0, 1.3), (x + .02, 0, 34), (x - .02, 0, 34)], '#B9694A', o=.35) for x in (-3.4, -2.6, -1.9, 1.9, 2.6, 3.4)), *(line('M%.1f %.1fL%.1f %.1f' % (*P(-4, 0, z), *P(4, 0, z)), '#B9694A', 1.1, o=.3) for z in (1.7, 2, 2.4, 2.9, 3.5, 4.3, 5.3, 6.6, 8.4, 11, 15)))
    for i in range(5, -1, -1):
        for sd in (-1, 1): k = (i + (3 if sd > 0 else 0)) % 6; a.add(wall(a, sd, Zs[i], Zs[i + 1], 6.3 + ((i * 7 + (sd > 0) * 3) % 5) * .22, HOUSES[k], i + (sd > 0)))
def table(a):
    z1, z2, w, h = 2.45, 17, 1.12, .8; o = Q([(-w - .1, 0, z1 - .1), (w + .2, 0, z1 - .1), (w + .2, 0, z2), (-w - .1, 0, z2)], '#6B2A1C', o=.25)
    o += Q([(-w, h, z1), (w, h, z1), (w, h, z2), (-w, h, z2)], '#FFFDF6'); n = 16; zz = [z1 * (z2 / z1) ** (i / n) for i in range(n + 1)]
    for x in range(-3, 4, 2): o += Q([(x * .32 - .16, h, z1), (x * .32 + .16, h, z1), (x * .32 + .16, h, z2), (x * .32 - .16, h, z2)], '#2B3FA8', o=.85)
    for sd in (-1, 1): o += Q([(sd * w, h, z1), (sd * w, h, z2), (sd * w, .42, z2), (sd * w, .42, z1)], '#D8D3EE')
    k = 7; o += ''.join(Q([(-w + 2 * w * i / k, h, z1), (-w + 2 * w * (i + 1) / k, h, z1), (-w + 2 * w * (i + 1) / k, .38, z1), (-w + 2 * w * (i + .5) / k, .3, z1), (-w + 2 * w * i / k, .38, z1)], '#2B3FA8' if i % 2 else '#FFFDF6') for i in range(k)) + Q([(-w, h, z1), (w, h, z1), (w, h - .05, z1), (-w, h - .05, z1)], '#FFC928')
    for sd in (-1, 1): o += ''.join(Q([(sd * x, 0, z1 + .1), (sd * (x - .07), 0, z1 + .1), (sd * (x - .07), .36, z1 + .1), (sd * x, .36, z1 + .1)], '#8A5A33') for x in (.98,))
    return o
def pot(a, c, fl): return shadow(26, 5, .25) + ''.join(at(0, -30, leaf(44 + i % 3 * 8, 9), r=-60 + i * 20) for i in range(7)) + ''.join(at(*pt(40 + i % 2 * 10, -140 + i * 25), marigold(a, 8, fl)) for i in range(5)) + path('M-22 -34H22L16 0H-16Z', a.lin(c, '#7E2C1A', a=0)) + rect(-25, -40, 50, 9, c, 3)
a = Art(400, 820); street(a)
STR = [(13.5, 5.7, 7, 11, 2), (10, 5.6, 9, 11, 5), (7.4, 5.5, 13, 11, 1), (5.5, 5.4, 18, 11, 4), (4.1, 5.35, 24, 12, 0)]
for i, (z, Y, sag, n, k) in enumerate(STR[:3]): a.add(g(f'cpBun u{i}', string(z, Y, sag, n, k)))
a.add(table(a)); cs = [('#E5383B', '#A81E2A'), ('#2F9E58', '#1F7540'), ('#FFC928', '#D09212'), ('#1D8A99', '#0F5F6B')]
for j, z in enumerate((13, 9.6, 7.2, 5.5, 4.2, 3.25)): a.add(*(chair(sd * 1.62, z, *cs[(j + (sd > 0) * 2) % 4]) for sd in (-1, 1)))
for j, (z, x, k) in enumerate(((13, 0, 1), (9.5, -.3, 0), (7.4, .3, 2), (5.9, -.45, 3), (5, .4, 1), (4.1, -.4, 2), (3.5, .45, 0), (2.95, -.42, 1), (2.7, .5, 3))): a.add(g(f'cpDish d{j}', at(*P(x, .8, z), dish(a, k), s=.62 * F / z / 60)))
for i, (z, Y, sag, n, k) in list(enumerate(STR))[3:]: a.add(g(f'cpBun u{i}', string(z, Y, sag, n, k)))
a.add(at(42, 742, pot(a, '#D9603A', ('#FF9CC2', '#E5487F', '#B32A5E')), s=1.25), at(366, 776, pot(a, '#1D8A99', ('#FFE27A', '#FFB52E', '#E08A12')), s=1.2))
rope = a.tile(9, 9, rect(0, 0, 9, 9, '#F6E7C8') + line('M-1 7L10 1M-1 13L10 7M-1 1L10 -5', '#B78A52', 2))
cp = a.clip(rect(300, 292, 100, 520, '#000'))
a.add(line('M400 262L346 270', '#3A2A3F', 7), f'<g clip-path="{cp}">' + g('cpRope', rect(334.5, 60, 8, 430, rope), at(338.5, 490, path('M-7 0Q-15 20 -11 44H11Q15 20 7 0Z', '#F6E7C8') + line('M-8 16V44M-3 14V46M3 14V46M8 16V44', '#B78A52', 1.4) + rect(-10, -14, 20, 18, '#E5383B', 6)), circ(338, 500, 44, '#fff', fo=0)) + '</g>', circ(346, 286, 17, '#3A2A3F'), circ(346, 286, 12, '#FFC928'), circ(346, 286, 4, '#3A2A3F'))
a.save(OUT + 'scene.svg')

def front(a, x, w, h, c, i, y0=372):   # a house seen straight on, for the cover
    face, dark, sh = c; W = '#FFF8EA'; o = rect(x, y0 - h, w, h, face) + rect(x, y0 - 16, w, 16, '#7A3B2A', o=.5) + rect(x, y0 - h, 5, h, W) + rect(x + w - 5, y0 - h, 5, h, W) + rect(x, y0 - 104, w, 6, W)
    def win(cx, y, ww=20, hh=38): return rect(cx - ww / 2 - 4, y - 4, ww + 8, hh + 8, W) + rect(cx - ww / 2, y, ww, hh, '#FFD45E') + rect(cx - 1, y, 2, hh, W) + rect(cx - ww / 2, y + 12, ww, 2, W) + ''.join(rect(cx + s * (ww / 2 + 9) - 5.5, y - 2, 11, hh + 4, sh, 1) + ''.join(rect(cx + s * (ww / 2 + 9) - 3.5, y + 3 + j * 7, 7, 1.6, '#000', o=.2) for j in range(5)) for s in (-1, 1))
    o += win(x + w * .28, y0 - 170) + win(x + w * .74, y0 - 170); dx = x + w * (.7 if i % 2 else .3)
    o += path(f'M{dx-19} {y0}V{y0-58}A19 19 0 0 1 {dx+19} {y0-58}V{y0}Z', W) + path(f'M{dx-14} {y0}V{y0-57}A14 14 0 0 1 {dx+14} {y0-57}V{y0}Z', sh) + line(f'M{dx} {y0}V{y0-70}', '#000', 1, o=.35) + circ(dx + 4, y0 - 34, 1.8, '#FFC928') + win(x + w * (.28 if i % 2 else .74), y0 - 74, 18, 30)
    if i % 2 == 0: o += rect(x + 6, y0 - 112, w - 12, 5, W) + ''.join(rect(x + 9 + j * (w - 20) / 11, y0 - 132, 2.4, 22, W) for j in range(12)) + rect(x + 5, y0 - 135, w - 10, 4, W) + ''.join(at(x + w * u, y0 - 138, circ(0, 0, 5, cc) + circ(6, 3, 4, '#3E8E41') + circ(-6, 3, 4, '#3E8E41')) for u, cc in ((.2, '#F06CA0'), (.5, '#FFFFFF'), (.8, '#E5383B')))
    return o + path(f'M{x-7} {y0-h+3}L{x+8} {y0-h-26}H{x+w-8}L{x+w+7} {y0-h+3}Z', a.lin('#D9603A', '#B3431F')) + ''.join(line(f'M{x+j*w/9} {y0-h+1}L{x+8+j*(w-16)/9} {y0-h-25}', '#8F3218', 1, o=.5) for j in range(10))
a = Art(400, 480); a.add(rect(0, 0, 400, 480, a.lin('#FFC928', '#FFE58F')), at(66, 200, palm(a, 170)), at(300, 170, palm(a, 130)))
for i, (x, w, h) in enumerate(((-34, 116, 206), (84, 108, 232), (194, 112, 200), (308, 118, 224))): a.add(front(a, x, w, h, HOUSES[(0, 2, 3, 4)[i]], i))
a.add(rect(0, 372, 400, 110, a.lin('#E8AE86', '#D88F6A')))
def bunt(x1, y1, x2, y2, sag, n, k, w=9): return line(f'M{x1} {y1}Q{(x1+x2)/2} {(y1+y2)/2+sag*2} {x2} {y2}', '#4A2C3A', 1.6) + ''.join(at(x1 + (x2 - x1) * t, y1 + (y2 - y1) * t + sag * 4 * t * (1 - t), path(f'M{-w} 0H{w}L0 {w*2.4}Z', FL[(i + k) % 7])) for i in range(n) for t in ((i + .5) / n,))
a.add(bunt(-10, 60, 410, 96, 34, 15, 0, 11), bunt(-10, 178, 192, 158, 14, 9, 3, 8), bunt(192, 158, 410, 188, 14, 9, 1, 8))
a.add(*(at(24 + i * 50, 398, rect(-15, -44, 30, 26, c, 5) + rect(-15, -44, 30, 26, 'none', 5, stroke='#000', so=.18) + rect(-13, -18, 4, 30, d) + rect(9, -18, 4, 30, d)) for i, (c, d) in enumerate((cs * 2))))
a.add(rect(0, 394, 400, 90, '#FFFDF6'), *(rect(i * 40, 394, 20, 90, '#2B3FA8') for i in range(10)), rect(0, 390, 400, 9, '#FFC928'), *(at(40 + i * 80, 394, dish(a, k), s=1.15) for i, k in enumerate((1, 3, 0, 2, 1))))
a.save(OUT + 'cover.svg')
a = Art(240, 40); a.add(bunt(6, 6, 234, 6, 7, 11, 0, 8)); a.save(OUT + 'divider.svg')
