"""Rang Panchami (rang-panchami-001): first-person view down a sunny Nashik wada courtyard. You hold a brass pichkari; push the plunger and
five jets of five colours arc over the rahad (stone colour tank). Own motifs here: wada court in perspective, brass pichkari, jets, splats, ghangal."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/rang-panchami-001/assets/')
FIVE = [('#E5106F', '#FF7DB2', '#A00A4E'), ('#F4601A', '#FFA66B', '#B53D06'), ('#7A3EC8', '#B48BF0', '#4F2292'), ('#159C5B', '#6FDBA2', '#0B6B3C'), ('#1E6FD9', '#7FB6FF', '#114A99')]
TEAK, TEAKD, TEAKL = '#6B2F14', '#451B0B', '#A5582A'
def P(X, Y, Z): return 200 + X * 2 / Z, 470 + Y * 2 / Z   # the court in perspective: back wall at Z=2
def poly(pts, f, **k): return path('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + 'Z', f, **k)
def splat(c, r, seed):
    q = random.Random(seed); n = 9; o = 'M'; pts = []
    for i in range(n * 2): d = r * (q.choice((.98, 1.08, 1.2, 1.46)) if i % 2 else q.uniform(.74, .86)); pts.append(pt(d, i * 180 / n))
    m = [((pts[i][0] + pts[i - 1][0]) / 2, (pts[i][1] + pts[i - 1][1]) / 2) for i in range(len(pts))]; o += f'{m[0][0]:.1f} {m[0][1]:.1f}' + ''.join(f'Q{pts[i][0]:.1f} {pts[i][1]:.1f} {m[(i+1)%len(m)][0]:.1f} {m[(i+1)%len(m)][1]:.1f}' for i in range(len(pts)))
    return path(o + 'Z', c[0]) + ''.join(circ(*pt(r * q.uniform(1.35, 2), q.uniform(0, 360)), q.uniform(.05, .15) * r, c[0]) for _ in range(12)) + ell(-r * .22, -r * .28, r * .26, r * .12, c[1], o=.8)
def arch(pts_f, x1, x2, y0, yt, f, n=5, **k):   # cusped arch as points through a mapping function
    d = [(x1, y0), (x1, yt + 14)]; w = x2 - x1
    for i in range(n):
        for j in range(1, 7):
            t = (i + j / 6) / n; base = math.sin(math.pi * t) * 22; d.append((x1 + w * t, yt + 14 - base * .62 - math.sin(math.pi * j / 6) * 3.4))
    d += [(x2, yt + 14), (x2, y0)]; return poly([pts_f(*p) for p in d], f, **k)
def side_wall(a, m, z1, z2, dark):   # one face of the court; m(u, y) maps wall coordinates (0..W, y) to the picture. Three bays, two floors
    W, n = z2 - z1, 3; bw = W / n; o = poly([m(z1, -170), m(z2, -170), m(z2, 70), m(z1, 70)], a.lin('#FFE9A8', '#F7C65A') if not dark else a.lin('#F2C163', '#DE9A3C'))
    R_ = lambda u1, u2, y1, y2, f, **k: poly([m(u1, y1), m(u2, y1), m(u2, y2), m(u1, y2)], f, **k)
    for i in range(n):
        u = z1 + i * bw; e = bw * .1; o += arch(m, u + e, u + bw - e, 58, -34, a.lin('#5A230F', '#8A3E1A') if i != 1 else a.lin('#3A1509', '#6B2F14')) + arch(m, u + e, u + bw - e, -72, -146, a.lin('#6E3014', '#9A4C20'))
        o += R_(u + bw * .34, u + bw * .66, -128, -72, '#FFD24A' if i == 1 else '#1F8A7A') + R_(u + bw * .49, u + bw * .51, -128, -72, TEAKD)
        o += R_(u + e, u + bw - e, -98, -95, TEAKL) + ''.join(R_(u + e + (bw - 2 * e) * j / 9 - bw * .008, u + e + (bw - 2 * e) * j / 9 + bw * .012, -96, -72, TEAKL) for j in range(10))
    for i in range(n + 1): u = z1 + i * bw; e = bw * .055; o += R_(u - e, u + e, -166, 58, TEAK) + R_(u - e * .4, u + e * .1, -166, 58, TEAKL, o=.6) + R_(u - e * 2, u + e * 2, 52, 66, '#4A4350') + R_(u - e * 2.2, u + e * 2.2, -44, -36, TEAKD) + R_(u - e * 2.2, u + e * 2.2, -154, -147, TEAKD)
    o += R_(z1, z2, -72, -52, TEAK) + R_(z1, z2, -70, -67, TEAKL) + ''.join(poly([m(z1 + W * j / 24, -54), m(z1 + W * (j + 1) / 24, -54), m(z1 + W * (j + .5) / 24, -46)], TEAK) for j in range(24)) + R_(z1, z2, 60, 70, '#6B6472')
    return o
def court(a):
    o = side_wall(a, lambda u, y: P(u, y, 2), -116, 116, False)
    for s in (-1, 1): o += side_wall(a, lambda u, y, s=s: P(s * 116, y, u), 1.05, 2, True)
    rt = a.tile(9, 7, rect(0, 0, 9, 7, '#B4431F') + path('M0 0Q4.5 9 9 0', '#D8602F') + line('M0 0Q4.5 9 9 0', '#8A2E12', .8))
    o += poly([P(-116, -196, 2), P(116, -196, 2), P(104, -168, 1.86), P(-104, -168, 1.86)], rt) + poly([P(-104, -168, 1.86), P(104, -168, 1.86), P(104, -164, 1.86), P(-104, -164, 1.86)], TEAKD)
    for s in (-1, 1): o += poly([P(s * 116, -200, 2), P(s * 116, -200, .95), P(s * 101, -168, .95), P(s * 101, -168, 1.86)], rt) + poly([P(s * 101, -168, 1.86), P(s * 101, -168, .95), P(s * 101, -163, .95), P(s * 101, -163, 1.86)], TEAKD)
    # floor and the rahad
    o += poly([P(-116, 70, 2), P(116, 70, 2), P(116, 70, .38), P(-116, 70, .38)], a.lin('#B8AFA6', '#8F8790', '#6E6678')) + ''.join(line('M%.1f %.1fL%.1f %.1f' % (*P(x, 70, 2), *P(x, 70, .38)), '#5E5668', 1, o=.6) for x in range(-116, 117, 29)) + ''.join(line('M%.1f %.1fL%.1f %.1f' % (*P(-116, 70, z), *P(116, 70, z)), '#5E5668', 1 / z + .3, o=.6) for z in (1.8, 1.62, 1.46, 1.32, 1.2, 1.08, .97, .87, .78, .7, .62, .55))
    q = lambda x, y, z1, z2, f, **k: poly([P(-x, y, z1), P(x, y, z1), P(x, y, z2), P(-x, y, z2)], f, **k)
    o += q(78, 70, 1.72, 1.02, '#4A4350') + q(72, 70, 1.67, 1.05, '#D8CFC2') + q(63, 70, 1.6, 1.11, '#5E3A12') + q(63, 74, 1.575, 1.11, a.lin('#FFB01E', '#F07F00')) + ''.join(line('M%.1f %.1fq14 -4 28 0t28 0' % P(x, 74, z), '#FFE08A', 1.4, o=.8) for x, z in ((-50, 1.5), (4, 1.42), (-36, 1.3), (14, 1.24), (-14, 1.55)))
    return o
def bez(p, t): u = 1 - t; return tuple(u**3 * p[0][i] + 3 * u*u*t * p[1][i] + 3 * u*t*t * p[2][i] + t**3 * p[3][i] for i in (0, 1))
def jets(a, x0, y0, ends, w=9):   # streams of water: thin at the nozzle, fuller and ragged as they fly, breaking into drops
    r = random.Random(12); o = ''
    for c, p in zip(FIVE, ends):
        pp = [(x0, y0)] + p; N = 30; L = []; M = []; mist = ''
        for i in range(N + 1):
            t = i / N * .86; x, y = bez(pp, t); x2, y2 = bez(pp, t + .01); d = math.hypot(x2 - x, y2 - y) or 1; nx, ny = -(y2 - y) / d, (x2 - x) / d; h = w * (.2 + .75 * t ** .8) * (1 if i < 4 else r.uniform(.72, 1.18)) * (1 if i < N - 3 else (N + 1 - i) / 4)
            L.append((x + nx * h, y + ny * h)); M.append((x - nx * h, y - ny * h))
        sm = lambda pts: ''.join(f'Q{pts[k][0]:.1f} {pts[k][1]:.1f} {(pts[k][0]+pts[k+1][0])/2:.1f} {(pts[k][1]+pts[k+1][1])/2:.1f}' for k in range(1, len(pts) - 1)) + f'L{pts[-1][0]:.1f} {pts[-1][1]:.1f}'
        body = path(f'M{L[0][0]:.1f} {L[0][1]:.1f}' + sm(L) + f'L{M[-1][0]:.1f} {M[-1][1]:.1f}' + sm(M[::-1]) + 'Z', c[0])
        for off, t0, t1 in ((-.32, .1, .4), (-.36, .46, .62), (-.3, .68, .8)): pts = [bez(pp, t0 + (t1 - t0) * k / 8) for k in range(9)]; body += line('M' + 'L'.join(f'{x+w*off:.1f} {y+w*off*.6:.1f}' for x, y in pts), c[1], w * .2)
        for i in range(56): t = r.uniform(.22, 1.0); x, y = bez(pp, t); s = 4 + 24 * t * t; body += circ(x + r.uniform(-s, s), y + r.uniform(-s, s), round(r.uniform(.8, 4.2) * (.5 + t * .7), 1), r.choice((c[0], c[0], c[0], c[1])))
        o += body
    return o
def brass(a): return a.lin('#7A4C0E', ('#C98B22', .16), ('#FFEFB0', .34), ('#E8B23C', .5), ('#A8701A', .8), '#6E430A', a=0)
def pichkari(a, out=True):   # points up; nozzle head at (0,-190), barrel foot at (0,0); handle at (0,78) when drawn out
    b = brass(a); rod = g('plunger', rect(-6, -6, 12, 78, b) + ''.join(rect(-8, y, 16, 4, '#8A5A12', 1) for y in (6, 40)) + path('M-46 72Q-52 84 -44 92Q0 80 44 92Q52 84 46 72Q0 62 -46 72Z', b) + circ(-46, 82, 9, b) + circ(46, 82, 9, b) + line('M-36 76Q0 68 36 76', '#FFF6D0', 1.6, o=.7))
    if not out: rod = at(0, -46, rod)
    o = path('M-31 0L-24 -140Q0 -148 24 -140L31 0Q0 12 -31 0Z', b)
    o += path('M-13 -14L-10 -126Q0 -130 10 -126L13 -14Q0 -8 -13 -14Z', '#3A2208') + g('fill', path('M-12 -15L-9.4 -125Q0 -129 9.4 -125L12 -15Q0 -10 -12 -15Z', a.lin(*[c[0] for c in FIVE]))) + path('M-7 -20L-5 -120L-1.6 -120L-2 -20Z', '#fff', o=.4)
    for y, w in ((-2, 34), (-48, 30.5), (-94, 28.5), (-136, 27)): o += path(f'M{-w} {y}Q0 {y+12} {w} {y}V{y-8}Q0 {y+4} {-w} {y-8}Z', b, stroke='#7A4C0E', sw=.8) + ''.join(circ(x * w, y - 4 + (1 - x * x) * 5.6, 1.5, '#A3154F') for x in (-.8, -.55, .55, .8))
    o += path('M-24 -142Q-20 -158 -9 -164L-8 -176H8L9 -164Q20 -158 24 -142Q0 -150 -24 -142Z', b) + path('M-17 -190Q-15 -178 -7 -174H7Q15 -178 17 -190Z', b) + ell(0, -190, 17, 5, '#FFEFB0', stroke='#7A4C0E', sw=1) + ''.join(ell(x, -190, 2, 1.3, '#4A2A08') for x in (-10, -5, 0, 5, 10))
    return rod + o
def ghangal(a, w=120):   # wide brass water vessel with ring handles, stands on (0,0)
    b = brass(a); return ell(0, 2, w * .5, w * .08, '#5A2A08', o=.35) + path(f'M{-w*.5} {-w*.44}C{-w*.62} {-w*.14} {-w*.36} 0 {-w*.24} 0H{w*.24}C{w*.36} 0 {w*.62} {-w*.14} {w*.5} {-w*.44}Z', b) + ell(0, -w * .44, w * .52, w * .11, b) + ell(0, -w * .44, w * .46, w * .085, '#C2185B') + ell(-w * .08, -w * .45, w * .26, w * .03, '#FF7DB2') + line(f'M{-w*.53} {-w*.24}Q0 {-w*.06} {w*.53} {-w*.24}', '#7A4C0E', 2) + ''.join(circ(s * w * .55, -w * .26, w * .075, 'none', stroke='#A8701A', sw=5) for s in (-1, 1))
def scene():
    a = Art(400, 820); a.add(rect(0, 0, 400, 820, a.lin('#FFD02E', ('#FFE27A', .36), '#FFF1BF')), at(200, -10, ring(26, 0, path('M-13 0L-40 -420H40L13 0Z', '#FFF3B8', o=.2))), court(a))
    a.add(at(0, 300, garland(a, 84, 0, 316, 0, 12, 16, lambda i: marigold(a, 5.5 if i % 2 else 7))))
    SP = [(28, 392, 25, 0, 3), (104, 446, 15, 1, 4), (56, 566, 24, 0, 5), (150, 640, 16, 1, 6), (200, 372, 20, 2, 7), (292, 452, 15, 3, 8), (352, 562, 26, 4, 9), (374, 388, 24, 4, 10), (254, 632, 17, 3, 11), (92, 676, 26, 0, 12), (316, 686, 27, 4, 13)]
    a.add(*(g(f'spl s{i%5}', at(x, y, f'<g transform="scale(1 {.45 if y>560 else 1})">{splat(FIVE[c], r, sd)}</g>')) for i, (x, y, r, c, sd) in enumerate(SP)))
    a.add(g('jets', at(0, 0, jets(a, 200, 470, [[(158, 292), (70, 226), (24, 400)], [(180, 268), (122, 230), (100, 430)], [(200, 400), (196, 290), (201, 262)], [(220, 268), (278, 230), (298, 440)], [(242, 292), (330, 226), (378, 396)]])), svg_origin=True), g('crown', at(201, 262, splat(FIVE[2], 17, 21))))
    a.add(at(200, 648, f'<g transform="scale(.94)">{pichkari(a)}</g>')); a.save(OUT + 'scene.svg')
def cover():
    a = Art(400, 480); BG = '#FFDC52'; a.add(rect(0, 0, 400, 480, a.lin('#FFC91E', (BG, .7), BG)), at(200, 210, ring(26, 0, path('M-9 0L-34 -420H34L9 0Z', '#FFF3B8', o=.28))))
    a.add(jets(a, 118, 296, [[(60, 60), (-10, 40), (-30, 190)], [(120, 20), (60, -10), (28, 60)], [(140, 30), (190, -10), (232, 70)], [(170, 60), (290, 0), (330, 160)], [(170, 110), (330, 70), (420, 250)]], 10))
    a.add(*(at(x, y, splat(FIVE[c], r, s)) for x, y, r, c, s in ((332, 172, 25, 3, 31), (232, 82, 19, 2, 32), (30, 74, 17, 1, 33), (386, 262, 24, 4, 34), (18, 206, 21, 0, 35))))
    rt = a.tile(12, 10, rect(0, 0, 12, 10, '#B4431F') + path('M0 0Q6 12 12 0', '#D8602F') + line('M0 0Q6 12 12 0', '#8A2E12', 1))
    a.add(at(118, 434, f'<g transform="scale(.74)">{pichkari(a, False)}</g>'), at(262, 442, ghangal(a, 190)))
    a.add(at(330, 372, f'<g transform="scale(.52)">{pichkari(a)}</g>', r=24), at(262, 442, path('M-95 -84Q0 -58 95 -84C112 -40 70 0 46 0H-46C-70 0 -112 -40 -95 -84Z', brass(a)) + line('M-99 -46Q0 -10 99 -46', '#7A4C0E', 2.4) + ''.join(at(x, -30 - x * x * .0024, circ(0, 0, 3.4, '#A3154F')) for x in range(-72, 73, 18)) + line('M-92 -78Q0 -52 92 -78', '#FFF6D0', 2, o=.8)))
    a.add(at(0, 452, *[''.join(at(x, y, f'<g transform="scale(1 .4)">{splat(FIVE[c], r, s)}</g>') for x, y, r, c, s in ((40, 6, 20, 0, 41), (204, 16, 13, 1, 42), (372, 6, 22, 4, 43)))])); a.save(OUT + 'cover.svg')
scene(); cover()
a = Art(250, 46); a.add(*(at(29 + i * 48, 24, splat(c, 10.5 if i != 2 else 13, 50 + i)) for i, c in enumerate(FIVE))); a.save(OUT + 'divider.svg')
