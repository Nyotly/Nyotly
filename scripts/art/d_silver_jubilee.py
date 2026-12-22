"""Silver jubilee (silver-jubilee-001): a brooch in Cuttack tarkasi (silver filigree). A tap opens the peacock's tail, twenty-five feathers for twenty-five years."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/silver-jubilee-001/assets/')
_at = at
def at(x, y, *art, **k): return _at(x, y, ''.join(art), **k)
BG, W1, W2, W3 = '#2B1A33', '#8790A6', '#D5DCE8', '#FFFFFF'
def wire(d, w=1.6, c=W2):   # twisted silver wire: a dark side, the wire, and the bright turns of the twist
    return path(d, stroke='#120818', sw=w * 1.25, so=.55, t=f'translate({w*.5:.1f} {w*.8:.1f})', cap='round') + path(d, stroke=W1, sw=w * 1.1, cap='round') + path(d, stroke=W3 if c == W2 else c, sw=w * .8, dash=f'{w*.7:.1f} {w*.75:.1f}')
def thin(d, w=.8, c='#C3CBDA'): return path(d, stroke=c, sw=w, cap='round')
def curl(x, y, r, s=1, a0=90, turns=1.6, n=13):   # path data of one filigree scroll, ending in its own centre
    q = []
    for i in range(n + 1): t = i / n; px, py = pt(r * (1 - t * .86), a0 + s * 360 * turns * t); q.append((x + px, y + py))
    return f'M{q[0][0]:.1f} {q[0][1]:.1f}' + ''.join(f'Q{q[i][0]:.1f} {q[i][1]:.1f} {(q[i][0]+q[i+1][0])/2:.1f} {(q[i][1]+q[i+1][1])/2:.1f}' for i in range(1, n))
def grain(x, y, r): return circ(x + r * .2, y + r * .35, r * 1.05, '#120818', o=.5) + circ(x, y, r, '#C9D1DF') + circ(x - r * .3, y - r * .3, r * .42, '#fff')
def drop_(w, l, y=0): return f'M0 {y}C{-w*.5:.1f} {y-l*.18:.1f} {-w:.1f} {y-l*.42:.1f} {-w:.1f} {y-l*.62:.1f}C{-w:.1f} {y-l*.86:.1f} {-w*.5:.1f} {y-l:.1f} 0 {y-l:.1f}C{w*.5:.1f} {y-l:.1f} {w:.1f} {y-l*.86:.1f} {w:.1f} {y-l*.62:.1f}C{w:.1f} {y-l*.42:.1f} {w*.5:.1f} {y-l*.18:.1f} 0 {y}Z'
def feather_(a, L=200, w=21, stone='#7C95BF'):   # one tail feather, growing up from (0,0)
    e = 74; y0 = -(L - e); o = wire(f'M-1.6 0L-1.2 {y0}M1.6 0L1.2 {y0}', 1.1)
    k = int((L - e) / 15); sc = ''
    for i in range(1, k): y = -i * 15 - 12; r = 3 + 3.2 * i / k; sc += curl(r + 2, y, r, 1, 180) + curl(-r - 2, y, r, -1, 0)
    o += thin(sc, .9, '#DDE4EE')
    o += at(0, y0 + 8, path(drop_(w, e), '#3B4E74', fo=.5), wire(drop_(w, e), 2), thin(drop_(w * .8, e * .8, -e * .07), .8), thin(''.join(curl(s * w * .5, -e * q, w * r, s, 90 + 90 * s) for q, r in ((.36, .2), (.56, .24), (.77, .2)) for s in (-1, 1)), .8, '#E9EEF6'),
            wire(drop_(w * .42, e * .4, -e * .38), 1.2), path(drop_(w * .3, e * .28, -e * .43), a.rad('#C9DAF4', stone, '#2E4372', cx=.4, cy=.4, r=.7)), grain(0, -e * .16, 1.6), grain(0, -e * .87, 1.7), grain(0, -e - 1.5, 2.6), ''.join(grain(s * w * .72, -e * .9, 1.8) for s in (-1, 1)))
    return a.sym(o)
def fan(a, n=25):   # (angle, length factor, front row?) of every feather
    o = []
    for row, m in ((0, 13), (1, 12)):
        for i in range(m): ang = -90 + 180 * i / 12 if row == 0 else -82.5 + 165 * i / 11; f = (1.3 - .42 * abs(math.sin(math.radians(ang))) ** 1.4) * (1 if row == 0 else .68); o.append((ang, f, row))
    return o
def bird(a):   # the peacock itself, breast to the front, head turned to the left; feet at (0,0)
    out = 'M-12 -175C-12 -188 2 -193 10 -185C18 -177 13 -163 10 -151C6 -132 24 -118 31 -92C40 -58 26 -18 1 -4C-24 -18 -40 -48 -36 -78C-32 -102 -15 -114 -9 -133C-5 -147 -6 -158 -9 -166C-11 -169 -12 -171 -12 -175Z'
    sc = ''.join(f'M{x-r} {y:.0f}a{r} {r} 0 0 0 {2*r} 0' for k in range(25) for y, r in [(-172 + 7 * k, 3.5 if k < 9 else 5)] for x in [(-44 + i * 2 * r + (k % 2) * r) for i in range(14)] if x < 44)
    wing = lambda s: at(s * 17, -10, path(drop_(13, 78), a.lin('#7F95C0', '#2A3B63')) + thin(''.join(f'M{-w} {-y}q{w} 7 {2*w} 0' for y, w in ((66, 9), (57, 11), (48, 11), (39, 9), (30, 7), (21, 4))), .9, '#DDE4EE') + wire(drop_(13, 78), 1.6) + grain(0, -70, 1.5), r=s * 9)
    cr = ''.join(thin(f'M3 -187Q{3+x*.3:.0f} {y+14} {3+x} {y}', 1.1, '#E9EEF6') + grain(3 + x, y - 2, 2.4) for x, y in ((-15, -207), (-7, -213), (2, -215), (11, -211), (18, -203)))
    legs = ''.join(wire(f'M{s*9} -12L{s*10} 8M{s*10} 8L{s*3} 13M{s*10} 8L{s*11} 14M{s*10} 8L{s*18} 12', 1.7) for s in (-1, 1))
    return legs + cr + path('M-10 -178L-26 -170L-10 -168Z', '#DDE4EE', stroke='#8790A6', sw=.8) + path(out, a.lin('#6C89BF', '#40588C', '#1F2C4C')) + g('x', thin(sc, .8, '#B9C6DE'), cp=a.clip(path(out))) + wing(-1) + wing(1) + wire(out, 2) + path('M-8 -176Q-2 -181 5 -176Q-1 -172 -8 -176Z', '#EEF2F8') + circ(-1.4, -176.4, 1.9, '#1A1024')
def n25(s=1, w=3): return at(0, 0, wire('M-28 -9C-28 -25 -5 -25 -5 -9C-5 4 -28 9 -29 21C-22 17 -13 24 -3 19M27 -21H9L7 -3C14 -9 29 -5 28 8C27 24 8 25 4 14', w), s=s)
def rosette(a, r=20, n=8, stone='#7C95BF'):   # a flat filigree flower
    pl = a.sym(path(drop_(r * .33, r * .8), '#3B4E74', fo=.55) + wire(drop_(r * .33, r * .8), 1.5) + thin(curl(0, -r * .46, r * .16, 1, 90), .8, '#fff'))
    return ring(n, r * .2, pl) + ''.join(grain(*pt(r * 1.08, i * 360 / n), 1.8) for i in range(n)) + circ(0, 0, r * .24, a.rad('#E3ECFA', stone, '#2E4372', cx=.38, cy=.35, r=.7)) + ''.join(grain(*pt(r * .3, i * 36), 1.1) for i in range(10))
def vine(a, l, s=1):   # a running scroll from (0,0) to the right, with leaves
    n = int(l / 30); d = f'M0 0' + ''.join(f'q15 {-11*(1 if i%2==0 else -1)} 30 0' for i in range(n)); c = ''.join(curl(i * 30 + 15, 4 if i % 2 == 0 else -4, 7.5, 1 if i % 2 else -1, -90 if i % 2 == 0 else 90) for i in range(n))
    return wire(d, 1.5) + thin(c, 1, '#DDE4EE') + ''.join(grain(i * 30 + 15, 4 if i % 2 == 0 else -4, 1.5) + grain(i * 30, 0, 2) for i in range(n)) + grain(n * 30, 0, 2)
def kumbha(a, w, y, h=26, c='#4A3358', c2='#6A4C78'):   # the temple-spire border of an Odia handloom sari, tone on tone
    n = round(w / 20); u = w / n; t = a.sym(path(f'M0 0L{u*.12:.1f} {-h*.3:.1f}H{u*.2:.1f}L{u*.3:.1f} {-h*.6:.1f}H{u*.38:.1f}L{u*.5:.1f} {-h}L{u*.62:.1f} {-h*.6:.1f}H{u*.7:.1f}L{u*.8:.1f} {-h*.3:.1f}H{u*.88:.1f}L{u:.1f} 0Z', c) + path(f'M{u*.5:.1f} {-h*.62:.1f}l3 5l-3 5l-3 -5Z', c2)); return ''.join(at(i * u, y, t) for i in range(n))
def silk(a, w, h, cx, cy): return rect(0, 0, w, h, a.lin('#24152B', '#341F3E', '#2A1932', '#1D1023')) + rect(0, 0, w, h, a.tile(6, 6, path('M0 6L6 0', stroke='#fff', sw=.5, so=.05) + path('M0 0L6 6', stroke='#000', sw=.5, so=.1))) + circ(cx, cy, min(w, h) * .9, a.rad(('#6C6A97', 0, .6), ('#4A3A63', .55, .35), ('#2B1A33', 1, 0)))
def peacock(a, moving=True, base=True):   # pivot of the tail at (0,0)
    F = fan(a); f0, f1 = feather_(a, 200, 21), feather_(a, 180, 19, '#A9B9D8'); o = ''
    if moving: o += g('ghost', *(at(0, 0, path(f'M0 0V-120', stroke='#8790A6', sw=.8), at(0, -118, path(drop_(21, 74), stroke='#8790A6', sw=1)), r=ang, s=round(f, 3)) for ang, f, r in F), o=.4)
    for ang, f, r in sorted(F, key=lambda q: (q[2], -abs(q[0]))): o += (g('fe', at(0, 0, f1 if r else f0, r=round(ang, 1), s=round(f, 3)), st=f'--a:{ang:.1f};--d:{abs(ang)/90 + r*.35:.2f}') if moving else at(0, 0, f1 if r else f0, r=round(ang, 1), s=round(f, 3)))
    return o

if __name__ == '__main__':
    a = Art(400, 820); a.add(silk(a, 400, 820, 200, 470))
    a.add(rect(0, 700, 400, 120, a.lin('#3A2547', '#241530')), kumbha(a, 400, 701, 30, '#3A2547', '#7C95BF'), line('M0 712H400M0 716H400', '#7C95BF', .8, o=.6), kumbha(a, 400, 822, 34, '#4A3358', '#7C95BF'))
    a.add(at(200, 528, g('halo', circ(0, -70, 250, a.rad(('#C9DAF4', 0, .5), ('#8FA6D2', .5, .22), ('#8FA6D2', 1, 0)))), peacock(a), g('bird', at(0, 72, bird(a)))))
    # the plinth: a filigree plaque that carries the number
    pl = 'M-104 0C-104 -20 -82 -22 -66 -30C-40 -44 40 -44 66 -30C82 -22 104 -20 104 0C104 20 82 22 66 30C40 44 -40 44 -66 30C-82 22 -104 20 -104 0Z'
    a.add(at(200, 650, ell(3, 40, 96, 10, '#120818', o=.5), path(pl, a.lin('#4B5F8A', '#2A3B63', '#1C2744')), wire(pl, 2.6), path(pl, stroke='#C3CBDA', sw=.9, t='scale(.91 .86)'), thin(''.join(curl(s * x, y, r, s * d, 90) for s in (-1, 1) for x, y, r, d in ((52, -13, 10, 1), (54, 12, 9, -1), (74, -7, 8, -1), (75, 9, 7, 1), (91, 0, 6, 1))), 1.1, '#DDE4EE'), g('num', n25(1.15, 3)), ''.join(grain(*q, 2.4) for q in ((-104, 0), (104, 0), (0, -41), (0, 41), (-66, -30), (66, -30), (-66, 30), (66, 30)))))
    for s in (1, -1):
        c = at(0, 792, vine(a, 120)) + at(30, 756, rosette(a, 22)) + at(76, 772, rosette(a, 14, 7))
        a.add(at(0 if s == 1 else 400, 0, c, sx=None if s == 1 else -1))
    a.add(g('shine', *(at(x, y, path(f'M0 {-r}Q{r*.08} {-r*.08} {r} 0Q{r*.08} {r*.08} 0 {r}Q{-r*.08} {r*.08} {-r} 0Q{-r*.08} {-r*.08} 0 {-r}Z', '#fff')) for x, y, r in ((200, 264, 16), (98, 340, 11), (308, 328, 13), (350, 488, 9), (46, 468, 9), (262, 628, 8)))))
    a.save(OUT + 'scene.svg')
    # frame covers: a border of scrolls, a fan of feathers in each corner, the small peacock at the foot
    def frame(w, h, file, s):
        a = Art(w, h); a.add(rect(0, 0, w, h, BG), rect(0, 0, w, h, a.rad(('#4A3A63', 0, .55), ('#2B1A33', 1, 0)))); m = 15 * s
        for i, q in ((m, 2.2), (m + 22 * s, 1.4)): a.add(wire(f'M{i} {i}H{w-i}V{h-i}H{i}Z', q * s))
        def run(L): u = a.sym(thin(curl(-8, 0, 7, 1, 0) + curl(8, 0, 7, -1, 180), 1, '#C3CBDA') + wire('M-15 0Q-8 -9 0 0T15 0', 1.1) + grain(0, 0, 1.6)); n = round(L / (31 * s)); return ''.join(at((i + .5) * L / n, 0, u, s=round(L / n / 31, 3)) for i in range(n))
        a.add(at(m, m + 11 * s, run(w - 2 * m)), at(m, h - m - 11 * s, run(w - 2 * m)), at(m + 11 * s, m, run(h - 2 * m), r=90), at(w - m - 11 * s, m, run(h - 2 * m), r=90))
        f = feather_(a, 150, 19); f2 = feather_(a, 120, 17, '#A9B9D8')
        cor = circ(0, 0, 60, BG) + ''.join(at(0, 0, f, r=90 + 90 * i / 4, s=.62) for i in range(5)) + ''.join(at(0, 0, f2, r=101 + 90 * i / 4, s=.52) for i in range(4)) + rosette(a, 19)
        for x, y, sx, sy in ((0, 0, 1, 1), (w, 0, -1, 1), (0, h, 1, -1), (w, h, -1, -1)): a.add(f'<g transform="translate({x+sx*m*1.2:.0f} {y+sy*m*1.2:.0f}) scale({sx*s} {sy*s})">{cor}</g>')
        k = .3 * s; a.add(at(w / 2, h - 50 * s, circ(0, -90, 270, a.rad((BG, .6, 1), (BG, 1, 0))), peacock(a, False), at(0, 72, bird(a)), s=k))
        a.add(at(w / 2, m + 11 * s, circ(0, 0, 24, BG), rosette(a, 20), s=s))
        t = a.svg().replace('<svg ', '<svg preserveAspectRatio="none" ', 1); a.svg = lambda: t; a.save(OUT + file)
    frame(400, 820, 'cover.svg', 1); frame(1440, 900, 'wide.svg', 1.5)
    a = Art(240, 44); a.add(at(4, 22, vine(a, 90)), at(236, 22, vine(a, 90), sx=-1), at(120, 22, rosette(a, 17))); a.save(OUT + 'divider.svg')
