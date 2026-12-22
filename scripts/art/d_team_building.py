"""Team building (team-building-001): seven tangram pieces float on the sea; touched one by one they make a boat, and the crew climbs in.
The boat uses the true seven tangram pieces (areas 4,4,2,2,2,1,1), S = leg of the small triangle."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/team-building-001/assets/')
NAVY, S = '#0E2F52', 58
P = [   # points in S units (boat's own frame, hull top at y=0), colours, floating place, turn
 ('para', [(0, 0), (1, 0), (2, 1), (1, 1)], ('#FF8B3D', '#F26A1B'), (200, 640), 180), ('sm1', [(1, 0), (2, 0), (2, 1)], ('#FFD24A', '#F7B51E'), (58, 330), -120), ('sq', [(2, 0), (3, 0), (3, 1), (2, 1)], ('#F7595F', '#DB3A48'), (62, 424), 38),
 ('sm2', [(3, 0), (4, 1), (3, 1)], ('#FFFFFF', '#DCEBF0'), (342, 428), 150), ('med', [(3, 0), (5, 0), (4, 1)], ('#2BB6A3', '#158E80'), (306, 336), -18),
 ('big1', [(2.42, -2.78), (2.42, -.78), (.42, -.78)], ('#FFFFFF', '#FFE3CE'), (80, 646), 90), ('big2', [(2.58, -2.78), (2.58, -.78), (4.58, -.78)], ('#FF9F4F', '#F47425'), (320, 646), -90)]
def poly(p, f, **k): return path('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in p) + 'Z', f, **k)
def rower(a, x, y, shirt, skin, hair, s=1): return at(x, y, path('M-15 26Q-16 2 0 1Q16 2 15 26Z', shirt) + rect(-4, -5, 8, 9, skin) + circ(0, -13, 10.5, skin) + hair, s=s)
SK = ('#8D5A3B', '#B97A50', '#6E4329', '#C98F66')
def crew(a, ox, oy, s):
    H = (path('M-11 -12Q-12 -26 0 -25Q12 -26 11 -12Q4 -19 -11 -12Z', '#1B1512'), path('M-11 -10Q-13 -26 0 -25Q13 -26 11 -8Q8 -18 -4 -19Q-9 -16 -11 -10Z', '#241A16') + circ(0, -27, 5, '#241A16'), path('M-12 -14H16V-17Q10 -17 10 -18Q8 -26 0 -25Q-11 -25 -11 -14Z', '#F7595F'), path('M-11 -12Q-12 -26 0 -25Q12 -26 12 6Q8 6 9 -10Q2 -17 -11 -12Z', '#1B1512'))
    return ''.join(rower(a, ox + x * s, oy - 10 * s / 58, sh, SK[i], H[i], s / 58) for i, (x, sh) in enumerate(((1.0, '#158E80'), (1.95, '#FFD24A'), (3.05, '#0E2F52'), (4.0, '#F26A1B'))))
def oars(ox, oy, s): return ''.join(at(ox + x * s, oy - 4, line(f'M0 0L{-s*.62:.1f} {s*1.35:.1f}', '#8A4E22', 4.5) + at(-s * .66, s * 1.44, ell(0, 0, 7, 16, '#FFD24A', stroke='#C98A12', sw=1.2), r=25), s=1) for x in (1.05, 2.0, 3.1, 4.05))
def wave(y, amp, n, c, w=400, h=820, off=0, **k): st = w / n; return path(f'M{-st*2+off:.1f} {y}' + ''.join(f'q{st/4:.1f} {-amp} {st/2:.1f} 0t{st/2:.1f} 0' for _ in range(n + 4)) + f'V{h}H{-st*2+off:.1f}Z', c, **k)
def island(a, w): return poly([(-w * .5, 0), (-w * .18, -w * .34), (w * .06, 0)], '#2F9C8E') + poly([(-w * .18, -w * .34), (w * .06, 0), (-w * .12, 0)], '#1F7F75') + poly([(-w * .1, 0), (w * .16, -w * .22), (w * .42, 0)], '#45B5A2') + poly([(w * .16, -w * .22), (w * .42, 0), (w * .2, 0)], '#2F9C8E') + poly([(-w * .6, 0), (w * .5, 0), (w * .4, w * .05), (-w * .5, w * .05)], '#FFDFA3')
def gull(s=1): return line(f'M{-11*s} {-4*s}Q{-5*s} {-9*s} 0 0Q{5*s} {-9*s} {11*s} {-4*s}', NAVY, 2 * s)
def buoy(a): return path('M-13 0L-6 -26H6L13 0Z', '#F7595F') + path('M-10.6 -9L-8.2 -18H8.2L10.6 -9Z', '#fff') + line('M0 -26V-38', NAVY, 2.4) + circ(0, -40, 4, '#FFD24A') + ell(0, 0, 18, 4, '#fff', o=.6)
def dots(a, x, y): return ell(x, y, 40, 4, '#fff', o=.35)
def scene():
    a = Art(400, 820); ox, oy = 200 - 2.5 * S, 516
    a.add(rect(0, 0, 400, 330, a.lin('#A9E3F0', '#DDF5F4', '#FFF0D2')), at(316, 262, circ(0, 0, 36, '#FFB24A') + circ(0, 0, 54, '#FFB24A', o=.22)), at(92, 300, island(a, 150)), at(150, 226, gull()), at(182, 240, gull(.7)))
    a.add(rect(0, 299, 400, 521, a.lin('#4FC3D6', '#1F9CC0', '#0F6E9B')), *(line(f'M{x} {y}h{l}', '#fff', 2.4, o=.45) for x, y, l in ((24, 372, 26), (150, 330, 34), (236, 376, 22), (354, 384, 24), (120, 470, 16), (18, 552, 30), (352, 540, 26), (190, 596, 28))), at(372, 320, buoy(a), s=.6))
    pts = lambda p: [(ox + x * S, oy + y * S) for x, y in p]
    a.add(g('guide', *(poly(pts(p), '#ffffff', fo=.13, stroke='#fff', sw=1.6, dash='5 5', join='round') for _, p, *_ in P)))
    def piece(i):
        n, p, c, (tx, ty), r = P[i]; q = pts(p); cx, cy = (min(x for x, _ in q) + max(x for x, _ in q)) / 2, (min(y for _, y in q) + max(y for _, y in q)) / 2; mx, my = sum(x for x, _ in q) / len(q), sum(y for _, y in q) / len(q)
        return g(f'pc p{i}', poly(q, a.lin(*c, a=60), stroke='#fff', sw=1.4, join='round', so=.7), tap=True, st=f'--x:{tx-cx:.1f}px;--y:{ty-cy:.1f}px;--t:{r}deg')
    mast = rect(197.6, oy - 3.1 * S, 4.8, 3.1 * S, '#8A4E22', 2) + path(f'M202 {oy-3.1*S}L236 {oy-3.1*S+10:.0f}L202 {oy-3.1*S+20:.0f}Z', '#F7595F')
    a.add(g('boat', g('mast', mast), piece(5), piece(6), g('crew', crew(a, ox, oy, S)), *(piece(i) for i in range(5)), g('oars', oars(ox, oy, S)), svg_origin=True))
    a.add(g('foam', wave(576, 7, 7, a.lin(('#7FD6E3', 0, .75), ('#2AA5C6', .12, .8), ('#0F6E9B', .5, 1), ('#0A4F78', 1, 1)), off=8), wave(612, 8, 6, '#0F6E9B', off=30, o=.55), wave(660, 9, 5, '#0A4F78', o=.6)))
    a.add(wave(744, 8, 6, '#0A4F78', off=14), wave(780, 9, 5, NAVY)); a.save(OUT + 'scene.svg')
def boat(a, s):   # finished boat, hull top left at (0,0)
    q = lambda p: [(x * s, y * s) for x, y in p]
    big = ''.join(poly(q(P[i][1]), a.lin(*P[i][2], a=60), stroke='#fff', sw=1.4, so=.7, join='round') for i in (5, 6)); hull = ''.join(poly(q(P[i][1]), a.lin(*P[i][2], a=60), stroke='#fff', sw=1.4, so=.7, join='round') for i in range(5))
    return rect(2.5 * s - 2.4, -3.1 * s, 4.8, 3.1 * s, '#8A4E22', 2) + path(f'M{2.5*s+2} {-3.1*s}l34 10l-34 10Z', '#F7595F') + big + crew(a, 0, 0, s) + hull + oars(0, 0, s)
def cover(wide):
    W, H = (1440, 900) if wide else (400, 820); a = Art(W, H); hz = 690 if wide else 566
    a.add(rect(0, 0, W, hz, a.lin('#FFC765', '#FFDB93', '#FFEFCB')))
    a.add(at(*((1130, 560) if wide else (300, 540)), circ(0, 0, 60, '#FF9F4F') + circ(0, 0, 86, '#FF9F4F', o=.25)), at(*((250, hz) if wide else (70, hz)), island(a, 340 if wide else 170)))
    a.add(rect(0, hz - 1, W, H - hz, a.lin('#43B9CF', '#1788B0', '#0F6E9B')))
    s = 88 if wide else 46; a.add(at(*((850, 764) if wide else (85, 690)), boat(a, s), r=-3), *(at(x, y, gull(z)) for x, y, z in (((980, 210, 1.6), (1060, 250, 1.1), (770, 140, 1.4)) if wide else ((40, 480, 1), (70, 494, .7)))))
    y = 812 if wide else 732
    a.add(wave(y, 9, 12 if wide else 6, '#1788B0', W, H, o=.86), wave(y + 30, 9, 11 if wide else 5, '#0F6E9B', W, H, 20), wave(y + 62, 8, 12 if wide else 6, '#E8F6F8', W, H, 8)); a.add(rect(0, H - 14, W, 14, '#E8F6F8'))
    a.save(OUT + ('wide.svg' if wide else 'cover.svg'))
def divider():
    a = Art(240, 44); a.add(at(88, 30, ''.join(poly([(x * 13, y * 13) for x, y in p], c[1]) for i, (_, p, c, *_) in enumerate(P) if i not in (3, 5)) + poly([(x * 13, y * 13) for x, y in P[3][1]], '#0F6E9B') + poly([(x * 13, y * 13) for x, y in P[5][1]], '#F7B51E')), line('M10 41q8 -6 16 0t16 0t16 0t16 0t16 0t16 0t16 0t16 0t16 0t16 0t16 0t16 0t16 0', '#1788B0', 2.4)); a.save(OUT + 'divider.svg')
scene(); cover(0); cover(1); divider()
