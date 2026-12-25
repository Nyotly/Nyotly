"""First haircut (first-haircut-001): teddy sits in the red barber's chair first; one snip and the curl drifts into its keepsake envelope."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/first-haircut-001/assets/')
RED, DR, CR, MI, DG = '#D8392B', '#9C1F1A', '#FFF5E3', '#BFE5D3', '#1B5347'
def chrome(a, ang=0): return a.lin('#7F9298', '#FFFFFF', '#B4C3C6', '#6C8086', a=ang)
def bow(s=1, c=RED, d=DR):
    return at(0, 0, ''.join(path(f'M0 0C{x*8} -12 {x*24} -14 {x*23} -1C{x*24} 11 {x*9} 9 0 0Z', c) + path(f'M{x*3} 0Q{x*12} -5 {x*18} -2Q{x*12} 4 {x*3} 0Z', d, o=.6) + path(f'M0 1Q{x*7} 12 {x*15} 22L{x*8} 21L{x*4} 25Q{x*3} 12 0 1Z', c) for x in (-1, 1)) + rect(-5, -5, 10, 10, d, 3.5), s=s)
def lock(s=1):   # one baby curl, full at the bow and tapering round to a fine point, with two short wisps beside it
    w = lambda d, c, x: line(d, c, x)
    wisp = path('M-5 2C-30 -14 -44 -36 -40 -62C-32 -44 -16 -26 4 -8Z', '#8A5730') + w('M-2 -2C-22 -16 -34 -34 -37 -52', '#C48E56', 1.2) + w('M0 -5C-16 -16 -28 -30 -34 -44', '#5F3A1E', .9)
    main = path('M-9 2C-40 -26 -40 -78 -4 -98C24 -113 52 -94 46 -70C41 -50 14 -50 13 -69C13 -78 22 -83 28 -78C20 -80 17 -73 19 -68C23 -60 36 -64 37 -74C38 -88 18 -94 4 -82C-12 -68 -8 -40 10 -20C16 -12 12 -4 9 2Z', '#8A5730', stroke='#5F3A1E', sw=1.6)
    main += ''.join(w(d, c, x) for d, c, x in (('M-6 -3C-33 -30 -31 -74 -1 -92C20 -103 43 -92 41 -73', '#D9AC78', 1.7), ('M-3 -4C-28 -32 -26 -70 1 -88C20 -98 39 -90 39 -74', '#6B4222', 1.2), ('M1 -4C-22 -32 -20 -66 3 -85', '#C48E56', 1.6), ('M5 -5C-15 -30 -15 -60 1 -79', '#6B4222', 1.1), ('M42 -68C36 -54 18 -56 16 -68', '#C48E56', 1.3)))
    return at(0, 0, at(4, 0, wisp, sx=-1) + at(-2, 0, wisp, s=.8, r=-8) + main, s=s)
def scissors(a, op=15):
    m = chrome(a, 90)
    half = lambda k: path(f'M10 {-5*k}Q-30 {-10*k} -74 {1*k}L8 {4*k}Z', m, stroke='#5F7379', sw=.8) + line(f'M4 0Q20 {4*k} 31 {9*k}', '#8FA2A7', 7) + ell(48, 15*k, 17, 13, 'none', stroke=RED, sw=7) + path(f'M35 {9*k}A17 13 0 0 1 60 {7*k}', stroke='#F58A7C', sw=2)
    return g('fh-b2', half(-1), svg_origin=True) + g('fh-b1', half(1), svg_origin=True) + circ(0, 0, 4.6, '#F4D27A', stroke='#8B6A1E', sw=1)
def pole(a, h=190):
    clip = a.clip(rect(-15, -h, 30, h, '#000', 4)); st = ''.join(path(f'M-15 {y}L15 {y-22}V{y-10}L-15 {y+12}Z', c) for i in range(int(h/18)+8) for y, c in ((20 - h - 72 + i*36, RED), (38 - h - 72 + i*36, '#2C8C78')))
    c = chrome(a); cap = lambda y, k: rect(-21, y - 5, 42, 10, c, 4) + path(f'M-17 {y-5*k}Q-15 {y-20*k} 0 {y-22*k}Q15 {y-20*k} 17 {y-5*k}Z', c) + circ(0, y - 25*k, 5.5, c)
    return rect(-34, -h*.62, 20, 9, c, 3) + rect(-34, -h*.3, 20, 9, c, 3) + f'<g clip-path="{clip}">' + rect(-15, -h, 30, h, '#fff') + g('fh-stripe', st) + rect(-15, -h, 30, h, a.lin(('#17403A', 0, .35), ('#fff', .35, .45), ('#fff', .5, 0), ('#17403A', 1, .4), a=0)) + '</g>' + cap(-h, 1) + cap(0, -1)
def teddy(a):   # head centre (0,0), cape down to y 190
    f = a.rad('#E3B071', '#B9793D', cx=.38, cy=.3, r=.85); o = ''
    for x in (-1, 1): o += circ(x*38, -36, 18, f) + circ(x*38, -36, 10, '#F3D2A2')
    o += path('M-30 34Q-70 54 -82 180Q0 206 82 180Q70 54 30 34Z', CR)
    clip = a.clip(path('M-30 34Q-70 54 -82 180Q0 206 82 180Q70 54 30 34Z', '#000'))
    o += f'<g clip-path="{clip}">' + ''.join(path(f'M{x*7-3.4} 30L{x*21-9} 210H{x*21+5}L{x*7+2} 30Z', '#8FD0B8') for x in range(-5, 6)) + path('M-90 30H-40Q-66 90 -70 210H-100Z', '#1B5347', o=.14) + path('M20 60Q60 120 50 210H100V40Z', '#1B5347', o=.12) + line('M-26 70Q-34 120 -30 190M30 66Q38 130 30 190', '#1B5347', 1.4, o=.25) + '</g>'
    o += line('M-82 180Q0 206 82 180', RED, 5) + path('M-34 33Q0 54 34 33L38 43Q0 66 -38 43Z', RED) + circ(0, 53, 4, '#F4D27A')
    o += ell(0, 0, 50, 45, f) + ell(0, 15, 23, 18, '#F7DDB4') + path('M-8 6Q0 1 8 6Q7 14 0 16Q-7 14 -8 6Z', '#4B2A17') + ell(-2.5, 7, 2.6, 1.4, '#fff', o=.6) + line('M0 16V21M-9 21Q-5 27 0 21Q5 27 9 21', '#4B2A17', 2)
    for x in (-1, 1): o += circ(x*19, -5, 4.8, '#2B1A12') + circ(x*19 + 1.6, -7, 1.6, '#fff') + ell(x*31, 9, 8, 5, '#E9745F', o=.4) + line(f'M{x*13} -16Q{x*19} -20 {x*25} -16', '#8A5527', 2)
    return o + line('M-10 -42Q-7 -52 0 -53M10 -42Q8 -50 2 -54M0 -42V-52', '#5C351D', 5)
def chair(a):   # behind teddy; (0,0) is teddy's head
    r = a.lin('#F0584A', RED, DR, a=0); c = chrome(a); o = rect(-10, -58, 20, 40, c) + rect(-46, -72, 92, 44, r, 18) + path('M-74 20Q-78 -22 -40 -26H40Q78 -22 74 20L82 200H-82Z', r) + path('M-74 20Q-78 -22 -40 -26H40Q78 -22 74 20L82 200', stroke=CR, sw=3)
    o += ''.join(circ(x, y, 3, DR) for x, y in ((-58, 10), (58, 10), (-62, 60), (62, 60)))
    for x in (-1, 1): o += rect(x*106 - 9, 116, 18, 90, c) + rect(x*104 - 24, 98, 48, 20, r, 10) + rect(x*104 - 26, 114, 52, 6, c, 3)
    return o
def mirror(a, bulbs_=True):   # centre (0,0)
    o = path('M-112 116V-18A112 104 0 0 1 112 -18V116Z', DG) + path('M-104 116V-16A104 97 0 0 1 104 -16V116Z', a.lin('#F2B84B', '#FFE7A6', '#C98B22', a=20)) + path('M-90 116V-14A90 84 0 0 1 90 -14V116Z', a.lin('#EAF7F3', '#B9DCD3', '#DDF1EA', a=60))
    o += path('M-60 116L20 -92L48 -84L-24 116ZM0 116L66 -72L74 -64L14 116Z', '#fff', o=.45)
    pts = [(-97, 90 - i*30) for i in range(4)] + [(-math.cos(math.radians(t))*97, -15 - math.sin(math.radians(t))*90) for t in range(14, 180, 19)] + [(97, i*30) for i in range(4)]
    return o + ''.join(circ(x, y, 5.6, '#FFF9E2', stroke='#B87B1C', sw=1) for x, y in pts) + g('fh-lit', *(at(x, y, a.sym(glow(a, 22, '#FFF0A8', .95))) for x, y in pts))
def comb(a, l=120, c='#2C8C78', d='#17534A'): return rect(0, 0, l, 13, c, 6) + ''.join(rect(6 + i*l*.052, 10, 3, 24, c, 1.4) for i in range(18)) + rect(4, 3, l - 8, 2, '#8FD0B8', 1)
def env_back(a, w=176, h=94): return path(f'M{-w/2} 0H{w/2}V{h}H{-w/2}Z', '#E9C998') + g('fh-open', path(f'M{-w/2} 0Q{-w*.1} -58 0 -62Q{w*.1} -58 {w/2} 0Z', '#F3DCB4') + path(f'M{-w/2+15} -1Q{-w*.08} -49 0 -52Q{w*.08} -49 {w/2-15} -1Z', a.tile(16, 16, rect(0, 0, 16, 16, CR) + path('M0 16L16 0H8L0 8ZM16 16V8L8 16Z', '#E8796D'))))
def env_front(a, w=176, h=94): return path(f'M{-w/2} 0L0 {h*.56}L{w/2} 0V{h}H{-w/2}Z', a.lin('#FFF6E2', '#F0D9AF')) + path(f'M{-w/2} {h}L0 {h*.42}L{w/2} {h}Z', a.lin('#FFFBEF', '#F6E4C2'), stroke='#D9B981', sw=1) + line(f'M{-w/2} 0L0 {h*.56}L{w/2} 0', '#D9B981', 1)
def heart(r, c): return path(f'M0 {r}C{-r*1.7} {-r*.1} {-r*.9} {-r*1.25} 0 {-r*.45}C{r*.9} {-r*1.25} {r*1.7} {-r*.1} 0 {r}Z', c)
def env_flap(a, w=176): return g('fh-flap', path(f'M{-w/2} 0H{w/2}Q{w*.1} 58 0 64Q{-w*.1} 58 {-w/2} 0Z', a.lin('#F3DCB4', '#FFF6E2'), stroke='#D9B981', sw=1)) + g('fh-seal', circ(0, 56, 19, RED) + circ(0, 56, 15, 'none', stroke='#F7A79C', sw=1.4) + at(0, 57, heart(8, CR)))
def bottle(a, c, h=54, w=26): return rect(-w*.16, -h - 12, w*.32, 14, DG, 2) + rect(-w/2, -h, w, h, a.lin(c, '#fff', c, a=0), 7) + rect(-w/2, -h*.62, w, h*.34, CR) + at(0, -h*.45, heart(4, c))
def lolly(a, r=24): return rect(-2.5, 0, 5, r*3.2, '#fff', 2) + circ(0, 0, r, CR) + ring(6, 0, path(f'M0 0Q{r*.55} {-r*.35} {r*.2} {-r*.98}A{r} {r} 0 0 1 {r*.68} {-r*.74}Q{r*.8} {-r*.1} 0 0Z', RED)) + circ(0, 0, r, 'none', stroke=DR, sw=1.5, so=.4) + ell(-r*.4, -r*.45, r*.16, r*.28, '#fff', o=.6, t=f'rotate(35 {-r*.4} {-r*.45})')
def scene(a):
    a.add(rect(0, 0, 400, 820, a.lin('#CDEDDF', '#A9DAC6')), rect(0, 0, 400, 420, a.tile(28, 28, rect(0, 0, 14, 28, '#fff', o=.16))))
    a.add(rect(0, 420, 400, 190, a.tile(40, 26, rect(0, 0, 40, 26, '#FDF7EA') + rect(1.5, 1.5, 37, 23, '#FFFCF4', 2) + rect(0, 0, 40, 1.4, '#CFE3D8') + rect(0, 0, 1.4, 26, '#CFE3D8'))), rect(0, 410, 400, 13, RED), rect(0, 424, 400, 5, DG, o=.2))
    a.add(''.join(path(f'M{i*40} 0H{i*40+40}V34A20 16 0 0 1 {i*40} 34Z', RED if i % 2 else CR) for i in range(10)), rect(0, 0, 400, 7, DG), rect(0, 44, 400, 10, DG, o=.06))
    a.add(at(200, 336, mirror(a)), g('fh-balls', at(72, 262, balloon(a, 25, ('#FFD778', '#E9A21F'), 150)), at(36, 292, balloon(a, 22, ('#FF8F80', RED), 130)), at(346, 246, balloon(a, 25, ('#5FC0A6', '#1F7A67'), 150)), at(372, 288, balloon(a, 20, ('#FFF', '#F0CFA4'), 120))))
    a.add(at(42, 552, pole(a)), rect(322, 470, 78, 8, DG, 2), rect(322, 478, 78, 4, '#000', o=.12), at(342, 470, bottle(a, '#F0A93B')), at(374, 470, bottle(a, '#2C8C78', 42, 28)))
    a.add(at(200, 414, chair(a)), at(200, 414, teddy(a)))
    a.add(rect(0, 592, 400, 230, a.lin('#FFFDF6', '#F1E2C8')), rect(0, 592, 400, 4, '#fff'), rect(0, 716, 400, 14, '#C9A877', o=.35), rect(0, 722, 400, 100, RED), *(rect(x, 722, 20, 100, CR) for x in range(0, 400, 40)), rect(0, 722, 400, 8, DR, o=.35))
    a.add(at(200, 706, shadow(112, 10, .2)), at(26, 640, comb(a, 78), r=-14), at(330, 700, shadow(34, 6, .18)), at(330, 700, rect(-24, -58, 48, 58, a.lin('#CFEFE6', '#fff', '#9FCFC0', a=0), 7) + rect(-27, -66, 54, 11, chrome(a), 4) + rect(-24, -36, 48, 10, RED)), at(320, 640, lolly(a, 13), r=-14), at(344, 636, lolly(a, 13), r=13))
    a.add(at(200, 610, env_back(a)), g('fh-curl', at(200, 366, lock(1.05) + bow(.95))), at(200, 610, env_front(a) + env_flap(a)), g('fh-sc', at(302, 364, scissors(a), r=-3)))
def cover(a):
    a.add(rect(0, 0, 400, 480, MI), rect(0, 0, 400, 480, a.tile(60, 60, ''.join(at(x, y, path('M0 0L7 -3L9 4L2 6Z', c), r=t) for x, y, c, t in ((8, 12, '#fff', 0), (40, 8, '#E98A7E', 40), (24, 34, '#6DB9A2', 90), (52, 44, '#fff', 130), (10, 52, '#F2C466', 200))))))
    cl = a.clip(path('M-60 -40L96 -110L190 170H-60Z', '#000'))
    a.add(at(30, 330, path('M-60 -40L96 -110L190 170H-60Z', CR) + f'<g clip-path="{cl}">' + ''.join(path(f'M{-150+i*46} -40L{-129+i*46} -120L{-10+i*46} 170h-24Z', '#8FD0B8') for i in range(7)) + '</g>' + line('M-60 -40L96 -110L190 170', RED, 7)))
    a.add(at(322, 78, lolly(a, 32), r=28), at(212, 258, shadow(150, 118, .16)), at(208, 176, env_back(a, 240, 150) + at(-8, 62, lock(1.75), r=8) + env_front(a, 240, 150) , s=1.06, r=-6))
    a.add(at(214, 262, bow(1.7), r=-6), at(74, 92, circ(4, 8, 52, '#1B5347', o=.18) + rect(-9, 44, 18, 86, RED, 9) + circ(0, 0, 52, RED) + circ(0, 0, 43, a.lin('#F2FBF8', '#A9D5C8', a=50)) + path('M-26 30L16 -40L30 -30L-8 40Z', '#fff', o=.6), r=24))
    a.add(at(316, 330, scissors(a), s=1.3, r=64), at(40, 392, comb(a, 150), r=-24))
for n, f, h in (('scene', scene, 820), ('cover', cover, 480)): a = Art(400, h); f(a); a.save(OUT + n + '.svg')
a = Art(240, 40); a.add(line('M6 20H84M156 20H234', '#1B5347', 1.6, dash='7 6'), at(112, 20, scissors(a), s=.36), at(146, 26, lock(.42))); a.save(OUT + 'divider.svg')
