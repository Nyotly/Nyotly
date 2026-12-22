"""Game night · "Double Six": an invented board seen at an angle. Two dice roll to a pair of sixes and a pawn hops along the winding path."""
import os
from kit import *
D = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/game-night-001/assets/')
FE, FD, IV, RE, YE, GR, BL, INK = '#0F5B4A', '#083A30', '#FFF6E2', '#E8402F', '#FFC52E', '#23A26D', '#2F6FE0', '#14211E'
CS = (RE, YE, BL, GR)
def suit(k, s=10, c=None):
    c = c or (RE if k in 'hd' else INK)
    if k == 'h': return path(f'M0 {s}C{-s*1.3} {s*.1} {-s*1.1} {-s} {-s*.5} {-s}C{-s*.15} {-s} 0 {-s*.7} 0 {-s*.45}C0 {-s*.7} {s*.15} {-s} {s*.5} {-s}C{s*1.1} {-s} {s*1.3} {s*.1} 0 {s}Z', c)
    if k == 'd': return path(f'M0 {-s*1.15}L{s*.8} 0L0 {s*1.15}L{-s*.8} 0Z', c)
    if k == 's': return path(f'M0 {-s*1.1}C{s*1.2} {-s*.1} {s*1.1} {s*.7} {s*.55} {s*.7}C{s*.25} {s*.7} {s*.1} {s*.5} {s*.06} {s*.4}L{s*.3} {s*1.1}H{-s*.3}L{-s*.06} {s*.4}C{-s*.1} {s*.5} {-s*.25} {s*.7} {-s*.55} {s*.7}C{-s*1.1} {s*.7} {-s*1.2} {-s*.1} 0 {-s*1.1}Z', c)
    return circ(0, -s * .55, s * .46, c) + circ(-s * .5, s * .22, s * .46, c) + circ(s * .5, s * .22, s * .46, c) + path(f'M0 0L{s*.3} {s*1.1}H{-s*.3}Z', c)
def die(a, u=34, top=6, l=6, r=5, c=('#FFFDF6', '#F0E1C2', '#D2BC92'), pip=INK):   # isometric die, centre (0,0)
    h = u * .58; P = {1: [(.5, .5)], 2: [(.26, .26), (.74, .74)], 3: [(.25, .25), (.5, .5), (.75, .75)], 4: [(.27, .27), (.73, .27), (.27, .73), (.73, .73)], 5: [(.25, .25), (.75, .25), (.5, .5), (.25, .75), (.75, .75)], 6: [(.27, .22), (.27, .5), (.27, .78), (.73, .22), (.73, .5), (.73, .78)]}
    H = u * 1.12; o = ell(5, H * .5 + h * .6, u * 1.12, h * .86, '#04211B', o=.34)
    o += path(f'M{-u} {-H/2+0:.1f}L0 {-H/2+h:.1f}V{H/2+h:.1f}L{-u} {H/2:.1f}Z', c[1]) + path(f'M{u} {-H/2:.1f}L0 {-H/2+h:.1f}V{H/2+h:.1f}L{u} {H/2:.1f}Z', c[2]) + path(f'M0 {-H/2-h:.1f}L{u} {-H/2:.1f}L0 {-H/2+h:.1f}L{-u} {-H/2:.1f}Z', c[0])
    o = o.replace('/>', f' stroke-linejoin="round"/>') + line(f'M{-u} {-H/2:.1f}L0 {-H/2+h:.1f}L{u} {-H/2:.1f}M0 {-H/2+h:.1f}V{H/2+h:.1f}', '#fff', 2.4, o=.75)
    q = u * .15
    f1 = ''.join(f'<ellipse cx="{(x-y)*u:.1f}" cy="{-H/2-h+(x+y)*h:.1f}" rx="{q*1.1:.1f}" ry="{q*.66:.1f}" fill="{pip}"/>' for x, y in P[top])
    f2 = ''.join(at(-u + x * u, -H / 2 + x * h + y * H, f'<g transform="skewY(30)">' + ell(0, 0, q * .82, q, pip) + '</g>') for x, y in P[l]); f3 = ''.join(at(x * u, -H / 2 + h - x * h + y * H, f'<g transform="skewY(-30)">' + ell(0, 0, q * .82, q, pip) + '</g>') for x, y in P[r])
    return o + f1 + f2 + f3
def pawn(a, c=RE, d='#A3201A', l='#FF8A70', s=1):   # stands on (0,0), 70 high
    f = a.lin(d, c, l, c, d, a=0); return at(0, 0, ell(5, 2, 25, 8, '#04211B', o=.4) + path('M-22 0Q-22-10-14-13Q-7-20-7-38H7Q7-20 14-13Q22-10 22 0Q0 10-22 0Z', f) + ell(0, -38, 11, 4, d) + circ(0, -51, 15, a.rad(l, c, d, cx=.36, cy=.3, r=.75)) + circ(-5, -56, 3.6, '#fff', o=.7), s=s)
def card(a, k, n, w=74, face=True, mid_=True):
    h = w * 1.42; o = rect(-w / 2 + 3, -h / 2 + 5, w, h, '#04211B', 7, o=.3) + rect(-w / 2, -h / 2, w, h, IV, 7)
    if not face: return o + rect(-w / 2 + 5, -h / 2 + 5, w - 10, h - 10, a.tile(14, 14, rect(0, 0, 14, 14, RE) + path('M7 0L14 7L7 14L0 7Z', YE) + circ(7, 7, 2, RE)), 4)
    c = RE if k in 'hd' else INK; t = lambda: f'<text x="{-w/2+13}" y="{-h/2+21}" font-family="Georgia,serif" font-weight="700" font-size="19" text-anchor="middle" fill="{c}">{n}</text>' + at(-w / 2 + 13, -h / 2 + 31, suit(k, 5.5))
    return o + t() + f'<g transform="rotate(180)">{t()}</g>' + (suit(k, w * .24) if mid_ else '')
# the winding path, in board coordinates (0..1), then tilted
def persp(u, v): w = 180 + 32 * v; return 200 + (u - .5) * 2 * w * .9, 330 + v * 330 - 20 * v * (1 - v)
CELL = [(0, 4), (1, 4), (2, 4), (3, 4), (3, 3), (2, 3), (1, 3), (0, 3), (0, 2), (1, 2), (2, 2), (3, 2), (3, 1), (2, 1), (1, 1), (0, 1), (0, 0), (1, 0), (2, 0), (3, 0)]
def quad(a, i, j, c, m=.012, ex=0):
    p = [persp(i / 4 + m, j / 5 + m), persp((i + 1) / 4 - m, j / 5 + m), persp((i + 1) / 4 - m, (j + 1) / 5 - m), persp(i / 4 + m, (j + 1) / 5 - m)]; return 'M' + 'L'.join('%.1f %.1f' % (x, y + ex) for x, y in p) + 'Z'
def mid(i, j): return persp((i + .5) / 4, (j + .5) / 5)
def board(a):
    q = lambda m, dy=0: 'M' + 'L'.join('%.1f %.1f' % (persp(u, v)[0], persp(u, v)[1] + dy) for u, v in ((-m, -m), (1 + m, -m), (1 + m, 1 + m), (-m, 1 + m))) + 'Z'
    o = path(q(.06, 24), '#04211B', o=.45) + path(q(.05, 12), '#7A3B12') + path(q(.05), a.lin('#D98A3D', '#B8651F')) + path(q(.022), IV); ic = 'hdsc'; tr = ''
    for n, (i, j) in enumerate(CELL):
        c = CS[n % 4]; x, y = mid(i, j); o += path(quad(a, i, j, c, .01), {RE: '#A3201A', YE: '#C98A0E', BL: '#1C489E', GR: '#14704A'}[c]) + path(quad(a, i, j, c, .01, -3.5), c)
        s = .8 + .08 * j; k = IV if c != YE else INK
        if n not in (0, 12): o += f'<g transform="translate({x:.1f} {y-3:.1f}) scale({s:.2f} {s*.72:.2f})">' + (suit(ic[n % 4], 15, k) if n % 3 else circ(0, 0, 17, 'none', stroke=k, sw=4) + circ(0, 0, 7, k)) + '</g>'
    x, y = mid(3, 1); o += line('M' + 'L'.join('%.1f %.1f' % (mid(*c)[0], mid(*c)[1] - 3) for c in CELL), IV, 3, dash='.1 8', o=.75) +  f'<g transform="translate({x:.1f} {y-3:.1f}) scale(1 .6)">' + circ(0, 0, 29, IV) + star5(26, RE) + '</g>'; x, y = mid(0, 4); return o + f'<g transform="translate({x:.1f} {y-3:.1f}) scale(1 .7)">' + circ(0, 0, 26, IV) + path('M-9-13L15 0L-9 13Z', RE) + '</g>'
def felt(a, w, h): return rect(0, 0, w, h, a.rad('#1B8268', FE, FD, cy=.45, r=.8)) + rect(0, 0, w, h, a.tile(9, 9, circ(2, 2, .7, '#fff', o=.09) + circ(6.5, 6.5, .7, '#02211A', o=.2)))
def bowl(a): return ell(6, 10, 52, 40, '#04211B', o=.35) + circ(0, 0, 48, a.rad(YE, '#E89A12', '#B86A0A', cx=.4, cy=.35, r=.7)) + circ(0, 0, 38, '#8A4A0A') + ''.join(at(*pt(r_, i * 47), ell(0, 0, 8, 5, ('#E9B872', '#F6D59A', '#C9853D')[i % 3]) + line('M-5 0H5', '#A3621F', 1), r=i * 71) for i, r_ in enumerate([4] + [15] * 7 + [27] * 14))
def chai(a): return ell(5, 8, 31, 26, '#04211B', o=.35) + circ(0, 0, 28, a.rad('#fff', '#E3D7C0', cx=.4, cy=.35, r=.7)) + circ(0, 0, 21, a.rad('#D9935A', '#B06A34')) + path('M-12-8Q-2-16 10-9', stroke='#F6CFA0', sw=3, cap='round') + path('M26-8q18-2 16 9q-2 9-17 7', stroke='#EDE2CC', sw=7, cap='round')
if __name__ == '__main__':
    a = Art(); a.add(felt(a, 400, 820)); 
    a.add(*(g('gnSuit', at(x, y, suit(k, 13, '#1F8E72')), st=f'--d:{i}') for i, (x, y, k) in enumerate(((40, 90, 'h'), (364, 120, 's'), (56, 214, 'c'), (346, 226, 'd'), (120, 268, 's'), (282, 262, 'h')))))
    a.add(at(52, 292, bowl(a), s=.76), at(356, 294, chai(a), s=.86), at(196, 276, card(a, 'h', 'A', 58, False), r=84), board(a), g('gnFan', *(g(f'gnC c{i}', at(326 + i * 13, 756 + abs(i - 1) * 4, card(a, k, n, 72, True, i == 2), r=-14 + i * 15)) for i, (k, n) in enumerate((('s', 'K'), ('h', 'Q'), ('d', 'A')))), ))
    a.add(at(44, 752, card(a, 'c', '7', 70, False), r=-18), at(70, 760, card(a, 'c', '7', 70, False), r=8))
    x0, y0 = mid(0, 4); pos = [mid(*c) for c in CELL]
    a.add(*(at(*mid(i, j), pawn(a, c, d, l, .66)) for i, j, c, d, l in ((2, 0, BL, '#1C489E', '#7FA8FF'), (1, 3, YE, '#C98A0E', '#FFE79A'))))
    kf = ''.join(f'{(n*2)*100/24:.2f}%{{transform:translate({pos[n][0]-x0:.1f}px,{pos[n][1]-y0:.1f}px)}}{(n*2+1)*100/24:.2f}%{{transform:translate({(pos[n][0]+pos[n+1][0])/2-x0:.1f}px,{(pos[n][1]+pos[n+1][1])/2-y0-34:.1f}px)}}' for n in range(12)) + f'100%{{transform:translate({pos[12][0]-x0:.1f}px,{pos[12][1]-y0:.1f}px)}}'
    print('KF', kf); print('END', f'translate({pos[12][0]-x0:.1f}px,{pos[12][1]-y0:.1f}px)')
    a.add(g('gnPawn', at(x0, y0, pawn(a)), svg_origin=True))
    PW = g('gnStar', at(pos[12][0], pos[12][1], ''.join(at(*pt(46, i * 36), star5(9, YE) if i % 2 else circ(0, 0, 5, IV)) for i in range(10)))) + a.body.pop()
    a.add(g('gnD d1', at(146, 500, circ(0, 0, 60, '#fff', fo=0) + g('gnA', die(a, 41, 3, 2, 1)) + g('gnB', die(a, 41, 5, 4, 6)) + g('gnZ', die(a, 41, 6, 5, 3)))), g('gnD d2', at(252, 530, circ(0, 0, 60, '#fff', fo=0) + g('gnA', die(a, 41, 2, 4, 1, ('#FF6B55', RE, '#A3201A'), IV)) + g('gnB', die(a, 41, 4, 1, 5, ('#FF6B55', RE, '#A3201A'), IV)) + g('gnZ', die(a, 41, 6, 3, 5, ('#FF6B55', RE, '#A3201A'), IV)))), PW)
    a.save(D + 'scene.svg')
    # ── cover: close on the winning throw
    a = Art(400, 480); a.add(felt(a, 400, 480), at(330, 60, bowl(a), s=1.15), at(56, 66, chai(a), s=1.1), *(at(190 + i * 44 - 66, 120 + abs(i - 1.5) * 12, card(a, k, n, 112, True, i == 3), r=-24 + i * 16) for i, (k, n) in enumerate((('c', 'J'), ('d', 'Q'), ('s', 'K'), ('h', 'A')))))
    cs = [RE, YE, BL, GR, RE, YE]; a.add(rect(-10, 292, 420, 118, '#04211B', o=.35), rect(-10, 276, 420, 122, '#B8651F'), rect(-10, 282, 420, 108, IV), *(rect(-32 + i * 84, 286, 80, 100, c) + at(8 + i * 84, 336, suit('hdsc'[i % 4], 24, IV if c != YE else INK)) for i, c in enumerate(cs)))
    a.add(at(62, 352, pawn(a, BL, '#1C489E', '#7FA8FF', 1.5)), at(352, 356, pawn(a, RE, '#A3201A', '#FF8A70', 1.7)), at(158, 316, die(a, 58, 6, 5, 3)), at(258, 360, die(a, 58, 6, 3, 5, ('#FF6B55', RE, '#A3201A'), IV)), at(40, 446, card(a, 's', 'K', 80, False), r=-20), at(330, 460, card(a, 's', 'K', 80, False), r=74)); a.save(D + 'cover.svg')
    a = Art(240, 40); a.add(line('M4 20H236', FE, 3, dash='1 9'), *(at(x, 20, circ(0, 0, 15, c) + suit(k, 8, IV if c != YE else INK)) for x, c, k in ((48, RE, 'h'), (96, YE, 's'), (144, BL, 'd'), (192, GR, 'c')))); a.save(D + 'divider.svg')
