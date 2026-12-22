"""Karwa Chauth (karwa-chauth-001): on a rooftop, two hands with mehndi and a red-and-white chooda lift the chhanni until the risen moon sits in its mesh."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/karwa-chauth-001/assets/')
RED, GOLD, SILVER = '#B3122F', '#E9BE62', '#E4E6F2'
def moon(a, r=66):   # Krishna Chaturthi: waning gibbous, the thin dark part at the upper right as it rises
    c = a.rad(('#FFFFFF', 0), ('#FFF6DA', .6), ('#F3DDA6', 1), cx=.4, cy=.6, r=.75)
    o = circ(0, 0, r, c) + ''.join(ell(x * r, y * r, q * r, q * r * .8, '#E2C88F', o=.38) for x, y, q in ((-.3, .1, .2), (.05, .42, .15), (-.1, -.3, .13), (.3, .1, .17), (-.5, .42, .09), (-.5, -.2, .08), (.12, -.02, .07)))
    return o + at(0, 0, path(f'M0 {-r}A{r} {r} 0 0 1 0 {r}A{r*.84} {r} 0 0 0 0 {-r}Z', '#3A2A52', o=.62), r=-52)
def sieve(a, r=96):   # chhanni: steel rim dressed with gota lace and red ribbon, fine mesh inside; centre (0,0)
    m = a.tile(6, 6, line('M0 3H6M3 0V6', '#EDEFFA', .9, o=.62)); rim = a.lin('#FDFDFF', '#9FA4BD', '#F4F5FC', '#7D829E', a=40)
    o = circ(0, 0, r, m) + circ(0, 0, r, a.rad(('#fff', .7, 0), ('#1a1230', 1, .35))) + circ(0, 0, r + 5, 'none', stroke=RED, sw=17) + circ(0, 0, r - 4, 'none', stroke=rim, sw=4) + circ(0, 0, r + 14, 'none', stroke=rim, sw=3.4)
    o += circ(0, 0, r + 5, 'none', stroke='#7E0A20', sw=17, dash=f'{(r+5)*math.pi/18:.2f} {(r+5)*math.pi/18:.2f}', so=.55)
    o += ring(36, r + 5, a.sym(circ(0, 0, 3.4, '#FBE7AE') + circ(0, 0, 1.6, RED))) + ring(36, r + 15, a.sym(path('M-7.4 0Q0-13 7.4 0Z', GOLD) + circ(0, -5, 1.6, '#FFF6D8')))
    return o
def arm(a):   # left arm in the picture: from the lower left corner up to the rim; thumb over the rim is drawn by thumb()
    skin = a.lin('#8E5636', '#C98A5E', '#D9A077', '#A86A45', a=0); meh = '#6B2413'
    o = path('M-29 6C-33-22-27-42-14-56C-4-66 18-64 25-50C33-34 32-12 27 8L30 60L36 250H-36L-32 60Z', skin)
    o += line('M-6-34q10-10 16 2q0 12-12 11q-8-3-4-10M-20 6Q0 16 22 6M-18-2Q0 8 20-2', meh, 1.7) + ''.join(at(x, y, a.sym(petal(8, 2.6, meh)), r=d) for x, y, d in ((-14, -14, -30), (-6, -10, 0), (4, -10, 10), (13, -14, 34))) + ''.join(circ(x, 14, 1.5, meh) for x in range(-20, 22, 6))
    cs = [GOLD] + [RED] * 5 + ['#FFF6EC'] * 2 + [RED] * 4 + ['#FFF6EC'] + [RED] * 2 + [GOLD]
    for i, c in enumerate(cs): y = 28 + i * 7.2; w = 33 + i * .22; o += rect(-w, y, w * 2, 7.4, a.lin((c, 0), ('#ffffff', .3) if c != '#FFF6EC' else (c, .3), (c, .42), ('#3a0410' if c == RED else '#8a5a2a', 1), a=0) if False else c, 3.4) + rect(-w, y, w * 2, 7.4, a.lin(('#fff', .05, 0), ('#fff', .28, .5), ('#fff', .42, 0), ('#2a0210', .75, .1), ('#2a0210', 1, .5), a=0), 3.4)
    o += path('M-36 142Q0 152 36 142L70 520H-70Z', a.lin('#7E0A20', '#C31B3C', '#8E0F28', a=0)) + path('M-36 142Q0 152 36 142L38 156Q0 167-38 156Z', GOLD) + ''.join(circ(x, 151 + (1 - abs(x) / 34) * 5, 1.8, '#8E0F28') for x in range(-30, 34, 7))
    for y in (182, 206, 230, 254, 278, 302, 326): o += ''.join(at(x, y + (x % 2), a.sym(ring(4, 0, petal(4.6, 1.8, GOLD))), s=.9) for x in range(-32, 36, 16))
    return o
def thumb(a): return path('M-10 24C-14 6-12-12-4-22C2-28 10-24 11-15C12-2 14 12 13 26Z', a.lin('#C98A5E', '#DBA47C', '#B0724B', a=0)) + path('M-4-19C0-26 8-24 9-15C5-11 0-12-4-19Z', '#A3122E') + line('M-7 10Q1 15 11 9M-8 16Q1 21 12 15', '#6B2413', 1.5)
def karwa(a, w=80, m=('#8A4A14', '#F0B45A', '#B8691F'), mark=True):   # the pot with a spout that gives the day its name; stands on (0,0)
    f = a.lin(m[0], m[1], m[2], m[0], a=0)
    o = shadow(w * .5) + path(f'M{w*.38} {-w*.42}C{w*.56} {-w*.44} {w*.62} {-w*.62} {w*.8} {-w*.68}L{w*.84} {-w*.58}C{w*.7} {-w*.5} {w*.66} {-w*.26} {w*.36} {-w*.22}Z', f) + ell(w * .82, -w * .63, w * .03, w * .055, '#4a2408')
    o += path(f'M{-w*.24} 0H{w*.24}L{w*.2} {-w*.06}C{w*.6} {-w*.16} {w*.54} {-w*.58} {w*.2} {-w*.64}V{-w*.76}H{-w*.2}V{-w*.64}C{-w*.54} {-w*.58} {-w*.6} {-w*.16} {-w*.2} {-w*.06}Z', f) + ell(0, -w * .77, w * .26, w * .05, m[1]) + path(f'M{-w*.2} {-w*.79}Q0 {-w*1.02} {w*.2} {-w*.79}Z', f) + circ(0, -w * .93, w * .045, m[1])
    return o + line(f'M{-w*.22} {-w*.67}Q0 {-w*.62} {w*.22} {-w*.67}', RED, w * .05) + (at(0, -w * .33, swastik(w * .09, RED)) if mark else at(0, -w * .33, ring(6, w * .03, petal(w * .09, w * .03, RED)))) + ''.join(circ(x * w, -w * (.17 - abs(x) * .12), w * .02, '#FFF1D0') for x in (-.32, -.22, -.11, 0, .11, .22, .32))
def thali(a, w=190, cls='kc-fl'):
    o = ell(0, 6, w * .53, w * .16, '#12061a', o=.5) + ell(0, 0, w * .5, w * .15, a.lin('#FFFFFF', '#9CA1BB', '#EDEEF7', a=20)) + ell(0, -2, w * .45, w * .125, a.lin('#8E93AF', '#D9DCEA')) + ell(0, 0, w * .43, w * .115, a.lin('#C6CADB', '#EEF0F8'))
    bowl = lambda c, d: at(0, 0, path(f'M{-w*.075} {-w*.05}Q{-w*.06} {w*.03} 0 {w*.03}Q{w*.06} {w*.03} {w*.075} {-w*.05}Z', a.lin('#8E93AF', '#F4F5FC', '#8E93AF', a=0)) + ell(0, -w * .05, w * .075, w * .022, d) + path(f'M{-w*.065} {-w*.05}Q0 {-w*.11} {w*.065} {-w*.05}Q0 {-w*.03} {-w*.065} {-w*.05}Z', c))
    o += at(-w * .3, 0, bowl('#C3122F', '#7E0A20')) + at(-w * .14, w * .05, bowl('#FFFDF4', '#D9D2BE'))
    o += ''.join(at(x * w, y * w, circ(0, 0, w * .043, '#E8A23C') + circ(-w * .01, -w * .012, w * .03, '#F8C66A') + circ(w * .006, -w * .004, w * .008, '#7A9A3A')) for x, y in ((.2, .05), (.29, .045), (.245, -.005)))
    return o + at(w * .33, -w * .02, a.sym(rose(a, w * .05, ('#E8485E', '#C21F3A', '#7E0F26')))) + at(w * .02, w * .02, diya(a, w * .24, cls=cls))
def sky(a, w=400, h=820): return rect(0, 0, w, h, a.lin('#0B0C26', '#1A1540', '#3E1542', '#7A1A3E'))
def scene(a):
    a.add(rect(0, 0, 400, 640, a.lin('#090A22', '#17133B', '#3A1444', '#8A2145')), stars(a, 90, 400, 420, '#F2F3FF'))
    a.add(g('kc-glow', at(200, 372, glow(a, 250, '#F7E5B4', .55))), g('kc-moon', at(200, 372, moon(a, 72))))
    cl = lambda w, c: a.sym(path(f'M{-w*.5} 0Q{-w*.42} {-w*.1} {-w*.28} {-w*.08}Q{-w*.18} {-w*.2} {-w*.02} {-w*.12}Q{w*.12} {-w*.2} {w*.22} {-w*.07}Q{w*.4} {-w*.1} {w*.5} 0Q{w*.2} {w*.05} {-w*.1} {w*.03}Q{-w*.34} {w*.05} {-w*.5} 0Z', c))
    a.add(g('kc-c1', at(150, 380, cl(250, '#3B2358')), at(120, 415, cl(190, '#54274F'))), g('kc-c2', at(262, 350, cl(230, '#2D1E50')), at(286, 398, cl(210, '#4A2552'))))
    a.add(skyline(a, 400, 640, '#2A1234', '#FFC66E', hmax=120), rect(0, 560, 400, 90, a.lin(('#8A2145', 0, 0), ('#5A1230', 1, .6))))
    a.add(bulbs(a, -10, 508, 410, 476, 26, 13, ('#FFE9B8', '#F2A34A')))
    # parapet with a pierced screen, and the terrace ledge
    a.add(rect(0, 604, 400, 14, a.lin('#D9705A', '#9E3A38')), rect(0, 618, 400, 6, '#5E1626'), rect(0, 624, 400, 70, a.lin('#8E2B38', '#5E1526')))
    for i in range(8): x = 25 + i * 50; a.add(at(x, 688, path(cusped(36, 54, 5), '#260A1E')), at(x, 688, line('M0-52V0M-17-26H17M-15-44L15-8M15-44L-15-8', '#A5404A', 2)))
    a.add(rect(0, 692, 400, 128, a.lin('#6E1A2C', '#3A0A1B')), rect(0, 690, 400, 7, '#D9705A'))
    a.add(at(200, 742, thali(a, 200)), at(54, 726, karwa(a, 78)), at(338, 726, at(0, 0, karwa(a, 62, ('#6B6F8C', '#F4F5FC', '#9CA1BB'), False), sx=-1)))
    r = 96; ex, ey = 74, 74
    a.add(g('kc-shine', at(200, 372, ring(24, 124, path('M-1.6 0L0-26L1.6 0Z', '#FFF3CF')) + ring(24, 124, path('M-1 0L0-13L1 0Z', '#FFF3CF'), 7.5))))
    a.add(g('kc-chh', at(200 - ex - 1, 372 + ey + 26, arm(a), r=30), at(200 + ex + 1, 372 + ey + 26, arm(a), r=-30), at(200, 372, sieve(a, r)), at(200 - ex + 4, 372 + ey - 2, thumb(a), r=30), at(200 + ex - 4, 372 + ey - 2, at(0, 0, thumb(a), r=30), sx=-1)))
def cover(a):
    a.add(rect(0, 0, 400, 480, a.lin('#0B0C26', '#1D1540', '#4A1239', '#4A0C1F')), stars(a, 80, 400, 260, '#F2F3FF'), at(262, 138, glow(a, 210, '#F7E5B4', .6)), at(262, 138, moon(a, 74)))
    a.add(at(74, 290, a.sym(path('M-90 0Q-60-24-30-14Q0-40 30-16Q60-26 92 0Q0 12-90 0Z', '#4C2154'))), at(360, 232, a.sym(path('M-90 0Q-60-24-30-14Q0-40 30-16Q60-26 92 0Q0 12-90 0Z', '#6A2856', o=.8))))
    a.add(skyline(a, 400, 392, '#2A1030', '#FFC66E', hmax=84), bulbs(a, -10, 40, 410, 14, 24, 12, ('#FFE9B8', '#F2A34A')))
    a.add(rect(0, 372, 400, 9, '#D9705A'), rect(0, 381, 400, 99, a.lin('#7A1D30', '#4A0C1F')))
    a.add(at(104, 306, ell(0, 84, 80, 9, '#12061a', o=.5) + sieve(a, 72), r=-8), at(196, 428, thali(a, 170, 'x')), at(322, 412, karwa(a, 84)), at(48, 432, a.sym(rose(a, 13, ('#E8485E', '#C21F3A', '#7E0F26')))), at(72, 440, a.sym(rose(a, 9, ('#E8485E', '#C21F3A', '#7E0F26')))))
a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg')
a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
a = Art(240, 48); a.add(line('M10 24H86M154 24H230', '#C9CCDF', 1.2), *(at(x, 24, star8(3.4, SILVER)) for x in (30, 58, 182, 210)), at(120, 24, sieve(a, 96), s=.19)); a.save(OUT + 'divider.svg')
a = Art(120, 120); a.add(at(60, 60, sieve(a, 96), s=.5)); a.save(OUT + 'seal.svg')
