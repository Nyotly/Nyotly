"""Easter service (easter-service-001): the garden before sunrise; the round stone rolls away, light comes out, the lilies open."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/easter-service-001/assets/')
def blob(r, n, R, q=.12): return [(math.cos(i * 6.283 / n) * R * r.uniform(1 - q, 1 + q), math.sin(i * 6.283 / n) * R * r.uniform(1 - q, 1 + q)) for i in range(n)]
def lily_front(a, s=1):   # an open Easter lily looking at us, centre (0,0)
    f = a.lin(('#FFFFFF', 0), ('#FFFFFF', .55), ('#E4EFC9', 1)); f2 = a.lin(('#F6F4F2', 0), ('#FBFAF8', .5), ('#D5E5B4', 1))
    t = lambda w, c: path(f'M0 0C{-w*.5} -6 {-w} -17 {-w*.72} -27C{-w*.4} -34 0 -37 2 -42C3 -36 {w*.5} -34 {w*.76} -26C{w} -16 {w*.5} -6 0 0Z', c, stroke='#CDBFC0', sw=.5) + line('M0 -5Q-1 -20 1 -36', '#D9D2CB', .8)
    o = ring(3, 0, t(11, f2), -30) + ring(3, 0, t(13, f), -90) + circ(0, 0, 5, '#C9DD9A') + ''.join(at(0, 0, line('M0 0Q2 -8 0 -15', '#DCE8B8', 1.1) + at(0, -16, ell(0, 0, 3.6, 1.5, '#E8901F'), r=20), r=x) for x in (-62, -34, -6, 24, 50)) + line('M0 0Q-1 -10 3 -19', '#B7CE86', 1.8) + circ(3, -20, 2.1, '#9DBB66')
    return a.sym(o)
def lily_side(a):   # a trumpet from the side, stem at (0,0), mouth up
    f = a.lin(('#FFFFFF', 0), ('#FBF9F6', .5), ('#CFE0A8', 1)); d = lambda p, c=f: path(p, c, stroke='#CDBFC0', sw=.5)
    return a.sym(d('M-2 -26C-4 -34 -2 -42 4 -50C9 -42 9 -34 5 -26Z', '#ECE9E6') + d('M-6 -28C-14 -36 -14 -42 -10 -48C-3 -43 0 -36 0 -28Z', '#F1EEEB') + d('M6 -28C14 -35 17 -41 15 -47C6 -43 1 -36 1 -28Z', '#F1EEEB') + line('M-2 -30L-5 -45M1 -30L2 -47M3 -30L9 -43', '#DCE8B8', 1) + ''.join(at(x, y, ell(0, 0, 3.2, 1.4, '#E8901F'), r=q) for x, y, q in ((-5, -46, 15), (2, -48, -10), (9.5, -44, 30))) + d('M-3 0C-4 -14 -8 -24 -13 -30C-19 -35 -27 -36 -31 -31C-24 -31 -20 -27 -16 -23C-9 -20 -4 -22 0 -26C5 -22 11 -20 17 -23C21 -27 25 -30 32 -29C28 -35 20 -35 14 -30C8 -24 4 -14 3 0Z') + line('M0 -2V-23M-3 -6Q-6 -20 -16 -29M3 -6Q7 -20 17 -28', '#D9D2CB', .8))
def bud(a): return a.sym(path('M0 0C-5 -8 -6 -22 0 -34C6 -22 5 -8 0 0Z', a.lin('#EEF4DC', '#BFD592')) + line('M0 -2V-30', '#A9C47A', .7))
LF = ('#5FA45A', '#2F7445')
def lily_plant(a, h, heads, live=True, k0=0):   # heads: (dx, dy, turn, 'f'|'s'); stem grows up from (0,0)
    L = [a.sym(path('M0 0C-6 -14 -6 -34 3 -52C8 -34 7 -14 0 0Z', c) + line('M0 -2Q-1 -26 3 -48', '#CBE3A6', .7, o=.6)) for c in LF]; o = line(f'M0 0Q{h*.03} {-h*.5} 0 {-h}', '#3E8449', 4) + line(f'M-1 0Q{h*.03-1} {-h*.5} -1 {-h}', '#8CC173', 1)
    n = int(h / 11); o += ''.join(at(h * .012, -h * (.06 + .8 * i / n), L[i % 2], r=(-1) ** i * (72 - 34 * i / n), s=(1.0 - .45 * i / n) * h / 170) for i in range(n))
    for i, (x, y, r, t) in enumerate(heads):
        o += line(f'M0 {-h+8}Q{x*.3:.0f} {-h+y*.5:.0f} {x} {-h+y}', '#4F9450', 3); f = (lily_front if t == 'f' else lily_side)(a); s = 1.02 if t == 'f' else 1
        o += at(x, -h + y, (g('bud', bud(a)) if live else '') + (g(f'bl b{(i+k0)%5}', at(0, -6 if t == 'f' else 0, f, s=s)) if live else at(0, -6 if t == 'f' else 0, f, s=s)), r=r)
    return o
def tuft(a, c=('#6FB05E', '#3E8449', '#93C873')): return a.sym(''.join(line(f'M{x*.3} 0Q{x*.5} {-h*.6} {x} {-h}', c[i % 3], 1.8) for i, (x, h) in enumerate(((-10, 9), (-6, 15), (-2, 20), (2, 17), (6, 21), (10, 11)))))
def cross(h): return rect(-h * .05, -h, h * .1, h, '#6E4A48') + rect(-h * .3, -h * .74, h * .6, h * .1, '#6E4A48')
def roll(a, R=72):   # the rolling stone, centre (0,0)
    r = random.Random(12); p = blob(r, 34, R, .018); o = path('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in p) + 'Z', a.rad(('#F3E1CE', 0), ('#DDBFA5', .6), ('#B58B74', 1), cx=.36, cy=.3, r=.85), stroke='#8F6556', sw=1.6)
    o += circ(0, 0, R * .8, 'none', stroke='#B08872', sw=1.4, dash='16 5 7 6') + circ(0, 0, R * .8, 'none', stroke='#FFF4E6', sw=1, dash='16 5 7 6', o=.7, t='translate(1 1.4)') + circ(0, 0, R * .17, '#C49E86', stroke='#9A7260', sw=1.2)
    for i in range(46): q, t = R * r.uniform(.25, .94), r.uniform(0, 360); x, y = pt(q, t); o += line(f'M{x:.1f} {y:.1f}l{r.uniform(3,8):.1f} {r.uniform(-3,3):.1f}', r.choice(('#A67E69', '#FBEBD8', '#B9917B')), 1.3, o=.75)
    return o + line(f'M{-R*.5:.0f} {-R*.42:.0f}l12 9l3 13M{R*.34:.0f} {R*.4:.0f}l-9 10', '#9A7260', 1.6)
def rock(a, x0, x1, top, y, seed=2):   # a limestone face with ledges; path from left foot to right foot
    r = random.Random(seed); n = 11; pts = [(x0 - 14, y)]
    for i in range(n + 1): t = i / n; pts.append((x0 + (x1 - x0) * t, top + (1 - math.sin(math.pi * min(.86, t * .86 + .05))) * (y - top) * .9 + r.uniform(-9, 9)))
    pts.append((x1 + 14, y)); D = 'M' + 'L'.join(f'{x:.0f} {z:.0f}' for x, z in pts) + 'Z'; cp = a.clip(path(D, '#000')); o = path(D, a.lin('#EFD3BA', '#D3A98E', '#A47964'))
    f = ''; cs = ('#F8E3CD', '#C2957C', '#B28570', '#E8C7AC', '#9C7160')
    for i in range(120): x, z = r.uniform(x0 - 10, x1 + 10), r.uniform(top, y); w, h = r.uniform(18, 52), r.uniform(8, 24); f += path(f'M{x:.0f} {z:.0f}l{w:.0f} {-h*.3:.0f}l{w*.3:.0f} {h*.7:.0f}l{-w*.7:.0f} {h*.6:.0f}Z', cs[i % 5], o=round(r.uniform(.25, .6), 2))
    f += ''.join(line(f'M{x0+10} {z}q60 {q} 120 2t120 {q}t160 -4', '#8F6556', 1.6, o=.5) for z, q in ((top + (y - top) * .36, 10), (top + (y - top) * .62, -8)))
    return o + f'<g clip-path="{cp}">{f}</g>' + line('M' + 'L'.join(f'{x:.0f} {z:.0f}' for x, z in pts[1:-1]), '#FFF1DE', 2, o=.8), pts
def tomb(a, x, y, w=112, h=140, live=True):   # the cut doorway with a stone bench and the folded linen
    d = f'M{x-w/2} {y}V{y-h+w/2}A{w/2} {w/2} 0 0 1 {x+w/2} {y-h+w/2}V{y}Z'; e = f'M{x-w/2-13} {y}V{y-h+w/2}A{w/2+13} {w/2+13} 0 0 1 {x+w/2+13} {y-h+w/2}V{y}Z'
    lin = lambda k, dy, q: path(f'M{x-k} {y-34+dy}q{k} {-q} {2*k} 0v9q{-k} {q*.6} {-2*k} 0Z', a.lin('#FFFFFF', '#DCCFC4'), stroke='#C9B7AA', sw=.6)
    inside = path(d, a.lin('#5A3A34', '#3A2422')) + f'<g clip-path="{a.clip(path(d, "#000"))}">' + (g('inner', path(d, a.rad(('#FFFFFF', 0), ('#FFF6D8', .45), ('#FBCB8A', 1), cy=.62, r=.75))) if live else path(d, a.rad(('#FFFFFF', 0), ('#FFF6D8', .45), ('#FBCB8A', 1), cy=.62, r=.75))) + rect(x - w / 2, y - 24, w, 26, a.lin('#EBCDB2', '#B98E77')) + rect(x - w / 2, y - 26, w, 4, '#FBE8D3') + lin(26, 0, 4) + lin(24, -8, 4) + lin(17, -15, 3) + '</g>'
    return path(e, a.lin('#F6DFC8', '#C99F86')) + path(e, 'none', stroke='#94695A', sw=1.4) + ''.join(line(f'M{x+math.cos(t)*(w/2):.1f} {y-h+w/2-math.sin(t)*(w/2):.1f}L{x+math.cos(t)*(w/2+13):.1f} {y-h+w/2-math.sin(t)*(w/2+13):.1f}', '#94695A', 1.2) for t in (i * math.pi / 6 for i in range(7))) + inside
def land(a, y):
    return path(f'M0 {y-84}Q56 {y-128} 112 {y-80}T230 {y-70}T400 {y-96}V{y+40}H0Z', '#B9A7C9') + path(f'M0 {y-44}Q36 {y-82} 84 {y-52}T200 {y-34}T400 {y-50}V{y+40}H0Z', '#8FA9A0') + path(f'M0 {y-14}Q90 {y-40} 190 {y-12}T400 {y-20}V{y+50}H0Z', '#8DBB79')
def rays(a, x, y, L, n, c, o): f = a.sym(path(f'M0 0L{-L*.05} {-L}H{L*.05}Z', a.lin((c, 0, 0), (c, .55, o * .8), (c, 1, o)))); return ''.join(at(x, y, f, r=q * 180 / (n - 1) - 90) for q in range(n))
def shrub(a, x, y, s, seed):
    r = random.Random(seed); return at(x, y, ''.join(at(r.uniform(-22, 22), r.uniform(-12, 2), a.sym(leaf(17, 5, '#7DB865', '#3E8449')), r=r.uniform(-80, 80)) for _ in range(24)) + ''.join(circ(r.uniform(-20, 20), r.uniform(-20, -4), 2.2, '#FFF3F0') for _ in range(7)), s=s)
def scene():
    a = Art(400, 820); y = 590
    a.add(rect(0, 0, 400, 640, a.lin(('#A9D2EA', 0), ('#DCE9E8', .28), ('#FFE3C4', .55), ('#FFC08F', .82))), at(78, 470, rays(a, 0, 0, 520, 13, '#FFF6DC', .22) + glow(a, 190, '#FFF0C0', .95)), land(a, 520))
    a.add(at(32, 422, cross(34)), at(58, 418, cross(48)), at(86, 424, cross(34)))
    R, pts = rock(a, 96, 430, 262, y + 6); a.add(R, *(shrub(a, x, z + 4, s, k) for x, z, s, k in ((pts[4][0], pts[4][1], .95, 1), (pts[7][0], pts[7][1], 1.1, 2), (pts[10][0], pts[10][1], 1, 3)))); X = 244
    a.add(tomb(a, X, y)); a.add(path(f'M0 {y-16}Q60 {y-34} 128 {y-10}V{y+30}H0Z', '#A6CB86'))
    a.add(rect(0, y - 2, 400, 232, a.lin('#93C578', '#5C9E57', '#3F8049')), path(f'M{X-58} {y+4}H{X+58}Q{X+40} 690 330 820H70Q{X-90} 690 {X-58} {y+4}Z', a.lin('#F0D8BB', '#D9B695')), path(f'M20 {y-6}H{X+92}l8 13H10Z', a.lin('#E5C6AA', '#A87D68')), line(f'M22 {y-5}H{X+90}', '#FFF1DE', 1.4))
    a.add(g('path', path(f'M{X-56} {y+8}H{X+56}L360 820H40Z', a.lin(('#FFFBE6', 0, .95), ('#FFF1C6', .6, .4), ('#FFF1C6', 1, 0)))))
    a.add(g('pour', at(X, y - 66, rays(a, 0, 0, 330, 15, '#FFF9DE', .26) + glow(a, 190, '#FFF6D2', .62))))
    a.add(g('stone', at(X - 2, y - 72, ell(6, 70, 66, 8, '#5A3A34', o=.0) + roll(a, 76))))
    r = random.Random(6); T = tuft(a); a.add(*(at(x, z, T, s=.7 + (z - 600) / 220) for x, z in sorted(((r.choice((r.uniform(0, 96), r.uniform(300, 400))), r.uniform(618, 800)) for _ in range(44)), key=lambda q: q[1])))
    a.add(g('dusk', rect(0, 0, 400, 820, a.lin(('#1E2A5A', 0, .86), ('#3A3F78', .45, .62), ('#1C2A48', 1, .66)))))
    a.add(at(44, 800, lily_plant(a, 176, ((-22, 6, -48, 's'), (26, -4, 40, 'f'), (-4, -14, -8, 'f'))), s=.95), at(98, 816, lily_plant(a, 116, ((-18, 2, -40, 's'), (16, -8, 18, 'f')), k0=3), s=.95), at(352, 802, lily_plant(a, 190, ((24, 4, 50, 's'), (-26, -4, -38, 'f'), (4, -16, 10, 'f')), k0=1), s=.95), at(300, 818, lily_plant(a, 118, ((18, 2, 42, 's'), (-14, -8, -16, 'f')), k0=2), s=.95))
    a.add(g('dusk', rect(0, 540, 400, 280, a.lin(('#1C2A48', 0, 0), ('#1C2A48', .3, .34), ('#1C2A48', 1, .5))))); a.save(OUT + 'scene.svg')
def cover():
    a = Art(400, 480, 3); bg = '#FFFAF2'; y = 372; X = 232
    a.add(rect(0, 0, 400, 480, a.lin(('#BFE0F0', 0), ('#FFEBD2', .4), ('#FFCDA0', .72))), at(66, 262, rays(a, 0, 0, 460, 13, '#FFFFFF', .26) + glow(a, 180, '#FFF6D2', 1)), at(0, -196, land(a, 520)), at(26, 226, cross(30)), at(52, 222, cross(44)), at(79, 227, cross(30)))
    R, pts = rock(a, 92, 440, 60, y + 6, 2); a.add(R, *(shrub(a, x, z + 4, s, k) for x, z, s, k in ((pts[4][0], pts[4][1], 1, 1), (pts[7][0], pts[7][1], 1.2, 2), (pts[10][0], pts[10][1], 1, 3))), at(X, y - 66, glow(a, 170, '#FFF6D2', .8)), tomb(a, X, y, 124, 158, False), at(X, y - 60, rays(a, 0, 0, 250, 13, '#FFFFFF', .16)))
    a.add(rect(0, y - 2, 400, 120, a.lin('#93C578', '#7DB86B')), path(f'M{X-64} {y+4}H{X+64}L340 480H100Z', a.lin('#FFF6DF', '#F3DDC1')), path(f'M0 {y-6}H{X+96}l8 13H0Z', a.lin('#E5C6AA', '#A87D68')), at(84, y - 72, roll(a, 78)))
    T = tuft(a); r = random.Random(2); a.add(*(at(r.choice((r.uniform(0, 110), r.uniform(310, 400))), 392 + i * 2.2, T, s=1.05) for i in range(34)))
    H = ((-24, 6, -50, 's'), (27, -4, 42, 'f'), (-3, -16, -6, 'f')); a.add(at(40, 486, lily_plant(a, 168, H, False)), at(104, 492, lily_plant(a, 104, H[:2], False)), at(362, 486, lily_plant(a, 186, H, False)), at(302, 492, lily_plant(a, 108, ((22, 4, 46, 's'), (-16, -8, -20, 'f')), False)))
    a.add(rect(0, 380, 400, 100, a.lin((bg, 0, 0), (bg, .62, .55), (bg, 1, 1)))); a.save(OUT + 'cover.svg')
def divider():
    a = Art(240, 48); a.add(line('M8 30Q60 40 104 28M136 28Q180 40 232 30', '#6FAA5C', 1.5), *(at(x, z, leaf(18, 5, *LF), r=q) for x, z, q in ((56, 35, -60), (80, 34, -110), (184, 35, 60), (160, 34, 110))), at(100, 30, lily_side(a), r=-70, s=.62), at(140, 30, lily_side(a), r=70, s=.62), at(120, 27, lily_front(a), s=.56)); a.save(OUT + 'divider.svg')
scene(); cover(); divider()
