"""Wedding cocktail (wedding-cocktail-001): a brass deco fountain pours over a tower of coupes on a rooftop bar; the glasses fill level by level and the city lights up."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/wedding-cocktail-001/assets/')
B = ('#7A5418', '#F3D58C', '#B98A3A'); LN = '#D9B267'
def brass(a, ang=0): return a.lin(B[0], B[1], '#FFF1C4', B[2], B[0], a=ang)
def coupe(a):   # empty crystal coupe, foot on (0,0), rim at y -58, 62 wide
    o = ell(0, -1.5, 15, 3, a.lin('#F4FFF8', '#8FC4B0'), o=.75) + path('M-1.6 -3Q-1 -20 -2.6 -30H2.6Q1 -20 1.6 -3Z', a.lin('#E9FFF6', '#7DB8A3', '#F4FFFB', a=0), o=.9) + circ(0, -31, 3, '#D9F5EA', o=.9)
    o += path('M-31 -58C-31 -42 -14 -32 0 -32C14 -32 31 -42 31 -58Z', a.lin(('#EFFFF9', 0, .34), ('#BFE6D8', .5, .12), ('#EFFFF9', 1, .4), a=0), stroke='#D7F3E8', sw=.9)
    o += ''.join(line(f'M{x} -56Q{x*.86:.1f} -42 {x*.36:.1f} -34', '#FFFFFF', .7, o=.45) for x in (-22, -12, 12, 22)) + ell(0, -58, 31, 3.6, 'none', stroke='#F4FFFB', sw=1.1) + line('M-27 -54Q-26 -44 -17 -38', '#fff', 1.8, o=.8)
    return a.sym(o)
def drink(a):
    return a.sym(path('M-28.4 -54C-27 -42 -13 -33.6 0 -33.6C13 -33.6 27 -42 28.4 -54Z', a.lin('#FFD58A', '#F09A4A', '#C9503A')) + ell(0, -54, 28.4, 3, '#FFE9B8') + ''.join(circ(x, y, r, '#FFF6DC', o=.85) for x, y, r in ((-12, -45, 1), (-5, -39, .8), (4, -47, 1.1), (11, -42, .8), (17, -48, .9))) + line('M-23 -50Q-20 -42 -12 -38', '#fff', 1.4, o=.6))
def level(i): n = i + 1; return [(200 + (k - i / 2) * 65, 604 - (3 - i) * 58) for k in range(n)]
def rays(a, r1, r2, n, a0, a1, c=LN, w=1): return ''.join(line('M%.1f %.1fL%.1f %.1f' % (*pt(r1, a0 + (a1 - a0) * i / n), *pt(r2 * (1 if i % 2 == 0 else .82), a0 + (a1 - a0) * i / n)), c, w) for i in range(n + 1))
def deco(a, w, h, steps=3, spire=1):   # a stepped Art Deco tower: (dark body, lit windows), stands on (0,0)
    f = a.lin('#0C5A48', '#0A4538', '#073328', a=0); o = lit = ''; y = 0
    for s in range(steps):
        sw, sh = w * (1 - .27 * s), h * (.56, .28, .16, .1)[s]; o += rect(-sw / 2, y - sh, sw, sh + 1, f) + line(f'M{-sw/2:.1f} {y-sh:.1f}H{sw/2:.1f}', LN, 1, o=.75)
        n = max(2, int(sw / 10)); gap = sw / n
        for k in range(1, n): o += line(f'M{-sw/2+k*gap:.1f} {y-sh:.1f}V{y:.1f}', '#1B7A62', .7, o=.7)
        for k in range(n):
            for j in range(int((sh - 6) / 11)):
                if a.rng.random() > .34: lit += rect(-sw / 2 + k * gap + gap * .28, y - sh + 6 + j * 11, gap * .44, 6, '#FFDD94', o=round(a.rng.uniform(.55, 1), 2))
        y -= sh
    if spire: o += path(f'M{-w*.09} {y}L0 {y-h*.2}L{w*.09} {y}Z', brass(a)) + at(0, y, rays(a, 3, w * .24, 6, 180, 360, LN, 1))
    return o, lit
def fanmotif(r, n=7, c=LN, w=1.2): return ''.join(line(f'M{-q:.1f} 0A{q:.1f} {q:.1f} 0 0 1 {q:.1f} 0', c, w) for q in (r, r * .78, r * .34)) + ''.join(line('M%.1f %.1fL%.1f %.1f' % (*pt(r * .34, 180 + 180 * i / n), *pt(r * .78, 180 + 180 * i / n)), c, w) for i in range(n + 1))
def velvet(a, x, y, w, h, s=34):   # deep-buttoned velvet
    t = a.tile(s, s, rect(0, 0, s, s, '#0B5B47') + path(f'M{s/2} 0Q{s*.8} {s*.2} {s} {s/2}Q{s*.8} {s*.8} {s/2} {s}Q{s*.2} {s*.8} 0 {s/2}Q{s*.2} {s*.2} {s/2} 0Z', a.rad(('#1C9374', 0), ('#0E6B54', .55), ('#07392D', 1), cx=.42, cy=.34, r=.7)) + ''.join(circ(x_, y_, 2, B[1]) for x_, y_ in ((s / 2, 0), (s / 2, s), (0, s / 2), (s, s / 2))))
    return rect(x, y, w, h, t)
def sky(a, w, h, y): return rect(0, 0, w, h, a.lin(('#03231C', 0), ('#063D31', .38), ('#0E6B54', .74), ('#1E8466', 1)))
def city(a, w, y, specs):
    o = L = ''
    for x, bw, bh, st, sp in specs: b, l = deco(a, bw, bh, st, sp); o += at(x, y, b); L += at(x, y, l)
    return o, L
def tower(a, cls=True):
    o = ''
    for i in range(4):
        P = level(i); fill = ''.join(at(x, y, drink(a)) for x, y in P)
        o += (''.join(at(x, y, g(f'dr l{i}', drink(a))) for x, y in P) if cls else fill) + ''.join(at(x, y, coupe(a)) for x, y in P)
    return o
def arch(a):   # the brass fountain: two reeded pillars, a stepped arch, one spout
    m = brass(a); o = ''
    for x in (34, 366): o += rect(x - 15, 588, 30, 16, m, 2) + rect(x - 11, 578, 22, 11, m) + rect(x - 8, 366, 16, 213, m) + ''.join(line(f'M{x+k} 372V574', B[0], .8, o=.7) for k in (-4, 0, 4)) + rect(x - 12, 356, 24, 10, m, 2)
    for r, w in ((166, 9), (152, 3), (143, 1.4)): o += path(f'M{200-r} 358V350C{200-r} {350-r*.46:.1f} {200-r*.6:.1f} {262+(166-r)*.7:.1f} 200 {262+(166-r)*.7:.1f}C{200+r*.6:.1f} {262+(166-r)*.7:.1f} {200+r} {350-r*.46:.1f} {200+r} 350V358', 'none', stroke=a.lin(B[2], '#FFF1C4', B[2], a=0) if w > 2 else LN, sw=w)
    o += at(200, 262, rays(a, 14, 46, 12, 198, 342, '#F3D58C', 2)) + path('M168 262A32 32 0 0 1 232 262Z', m) + at(200, 262, fanmotif(24, 6, B[0], 1.2)) + rect(162, 261, 76, 8, m, 2) + path('M186 269H214L208 288H192Z', m) + rect(194, 288, 12, 20, m, 2) + rect(190, 306, 20, 5, m, 2)
    return o
def drops(a, i):   # overflow from level i into level i+1
    return ''.join(path(f'M{x+s*30} {y-58}Q{x+s*34} {y-54} {x+s*33} {y-8}L{x+s*31} {y-8}Q{x+s*31} {y-50} {x+s*28} {y-57}Z', a.lin('#FFE3A0', '#F09A4A'), o=.9) for x, y in level(i) for s in (-1, 1))

# the opening
a = Art(400, 820, 11)
a.add(sky(a, 400, 620, 0), at(200, 452, g('sun', rays(a, 60, 266, 40, 180, 360, LN, .9))), g('moonl', at(200, 420, glow(a, 230, '#FFDf9a', .5))))
SP = [(20, 62, 210, 3, 1), (92, 52, 160, 3, 0), (150, 44, 120, 2, 1), (252, 48, 138, 3, 1), (312, 56, 178, 3, 0), (378, 66, 236, 3, 1)]
o, L = city(a, 400, 596, SP); a.add(o)
L_ = L.split('</g>'); a.add(*(g(f'win n{i}', ''.join(x + '</g>' for x in L_[i:-1:3])) for i in range(3)))
a.add(rect(0, 520, 400, 90, a.lin(('#052E25', 0, 0), ('#052E25', .8))))
for x in (0, 400): s = 1 if x == 0 else -1; a.add(*(line(f'M{x+s*k} 0V{596}', LN, w, o=.7) for k, w in ((14, 1.6), (19, .7))))
a.add(g('stream', path('M197 310H203L202 376H198Z', a.lin('#FFE9B8', '#F09A4A'))), *(g(f'dp d{i}', drops(a, i)) for i in range(3)), tower(a), arch(a), g('spark', at(200, 372, glow(a, 60, '#FFF1C4', .9))))
a.add(rect(0, 604, 400, 5, '#FFF1C4'), rect(0, 607, 400, 17, a.lin('#F7F2E6', '#CFC5AE')), ''.join(line(f'M{x} 609q{12} 5 {30} 13', '#A79B82', .7, o=.6) for x in range(6, 400, 58)), rect(0, 624, 400, 7, brass(a, 90)))
a.add(velvet(a, 0, 631, 400, 189), rect(0, 631, 400, 40, a.lin(('#02150F', 0, .75), ('#02150F', 1, 0))), rect(0, 700, 400, 120, a.lin(('#02150F', 0, 0), ('#02150F', 1, .8))))
for x in (34, 122, 278, 366): a.add(rect(x - 9, 631, 18, 189, brass(a)), *(line(f'M{x+k} 631V820', B[0], .9, o=.7) for k in (-4.5, 0, 4.5)))
a.add(rect(131, 631, 138, 189, '#06382C'), at(200, 716, fanmotif(62, 10) + line('M-69 0H69', LN, 1.6)), line('M137 640H263V712M263 640', LN, 1.2), line('M137 640V712', LN, 1.2)); a.save(OUT + 'scene.svg')

def frame(a, W, H, m=14):   # stepped brass border with cut corners; the picture shows only inside it
    q, s, x2, y2 = m, 26, W - m, H - m
    o = path(f'M0 0H{W}V{H}H0ZM{q+s*2} {q}H{x2-s*2}V{q+s}H{x2-s}V{q+s*2}H{x2}V{y2-s*2}H{x2-s}V{y2-s}H{x2-s*2}V{y2}H{q+s*2}V{y2-s}H{q+s}V{y2-s*2}H{q}V{q+s*2}H{q+s}V{q+s}H{q+s*2}Z', '#042A21', rule='evenodd')
    for k, (d, w) in enumerate(((0, 2.4), (6, .9), (11, .9))):
        q, s = m + d, 26; x1, y1, x2, y2 = q, q, W - q, H - q
        o += line(f'M{x1+s*2} {y1}H{x2-s*2}V{y1+s}H{x2-s}V{y1+s*2}H{x2}V{y2-s*2}H{x2-s}V{y2-s}H{x2-s*2}V{y2}H{x1+s*2}V{y2-s}H{x1+s}V{y2-s*2}H{x1}V{y1+s*2}H{x1+s}V{y1+s}H{x1+s*2}Z', LN if k else '#F3D58C', w)
    return o
def stretch(p): t = open(p).read(); open(p, 'w').write(t.replace('<svg ', '<svg preserveAspectRatio="none" ', 1))
a = Art(400, 820, 5); BG = '#063D31'
a.add(rect(0, 0, 400, 820, BG), at(200, 70, rays(a, 40, 210, 26, 0, 180, LN, .8)), rect(0, 60, 400, 230, a.lin((BG, 0, 0), (BG, .75, 1))))
o, L = city(a, 400, 800, [(34, 54, 200, 3, 1), (88, 46, 128, 3, 0), (318, 48, 140, 3, 0), (368, 56, 214, 3, 1)]); a.add(at(0, -4, o + L))
a.add(rect(26, 690, 348, 104, a.lin((BG, 0, 0), ('#042A21', 1, .9))), at(200, 74, path('M-34 0A34 34 0 0 1 34 0Z', brass(a)) + fanmotif(26, 6, B[0], 1.2) + rays(a, 38, 62, 12, 188, 352, '#F3D58C', 2)), rect(140, 73, 120, 4, brass(a)))
a.add(at(200, 790, glow(a, 130, '#FFD98A', .4)), *(at(x, 790 - y, drink(a) + coupe(a), s=.9) for x, y in ((140, 0), (200, 0), (260, 0), (170, 54), (230, 54), )), rect(26, 788, 348, 5, brass(a, 90)), frame(a, 400, 820, 12)); a.save(OUT + 'cover.svg'); stretch(OUT + 'cover.svg')
a = Art(1440, 900, 5)
a.add(rect(0, 0, 1440, 900, BG), at(720, 60, rays(a, 60, 760, 54, 0, 180, LN, 1)), rect(0, 0, 1440, 900, a.rad((BG, 0), (BG, .45, .96), (BG, 1, .0), r=.62)))
o, L = city(a, 1440, 860, [(90, 110, 470, 3, 1), (196, 90, 320, 3, 0), (290, 84, 230, 3, 1), (380, 74, 160, 3, 0), (1060, 74, 160, 3, 0), (1150, 84, 240, 3, 1), (1246, 90, 330, 3, 0), (1350, 110, 490, 3, 1)]); a.add(o + L)
a.add(rect(24, 690, 1392, 180, a.lin((BG, 0, 0), ('#042A21', 1))))
for x in (258, 1182): a.add(at(x, 846, glow(a, 230, '#FFD98A', .35)), at(x - 200 * 1.4, 846 - 604 * 1.4, tower(a, False), s=1.4))
a.add(rect(26, 844, 1388, 7, brass(a, 90)), at(720, 78, path('M-52 0A52 52 0 0 1 52 0Z', brass(a)) + fanmotif(40, 8, B[0], 1.6) + rays(a, 58, 92, 16, 186, 354, '#F3D58C', 2.4)), rect(600, 77, 240, 5, brass(a)), frame(a, 1440, 900, 18)); a.save(OUT + 'wide.svg'); stretch(OUT + 'wide.svg')
a = Art(240, 40); a.add(at(120, 34, fanmotif(26, 8, LN, 1.3)), line('M8 34H88M152 34H232', LN, 1.4), line('M30 29H84M156 29H210', LN, .8), line('M52 24H82M158 24H188', LN, .8)); a.save(OUT + 'divider.svg')
