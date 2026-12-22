"""Concert (music-concert-001): a giant electric guitar on the edge of an arena stage; each strummed string becomes a beam of light."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/music-concert-001/assets/')
UV, RED, INK = '#7A3CFF', '#FF2B3D', '#09060F'
BODY = 'M-44 96C-46 62 -62 40 -78 8C-88 -14 -120 -8 -128 20C-138 60 -112 92 -118 130C-124 170 -160 190 -160 245C-160 310 -90 330 0 330C90 330 160 310 160 250C160 195 120 175 116 135C112 100 134 76 126 44C118 20 92 18 82 40C70 66 46 70 44 96Z'
GUARD = 'M-44 98C-50 70 -66 52 -84 30C-104 14 -114 40 -108 66C-104 92 -92 110 -96 140C-98 170 -112 190 -84 214C-50 236 60 232 84 206C104 184 92 160 92 134C92 104 72 84 44 98Z'
def body(a):   # double-cutaway body: lacquer red, black guard, one hot edge of violet light
    o = path(BODY, a.rad(('#FF5A4E', 0), ('#E0182F', .42), ('#7A0A2B', .8), ('#2A0418', 1), cx=.42, cy=.42, r=.66))
    o += path(BODY, stroke=a.lin('#C9A6FF', '#7A3CFF', '#3A0F6E', a=20), sw=3)
    o += path('M-120 26C-128 62 -104 90 -110 132C-116 172 -150 192 -150 244', stroke='#FFD3D0', sw=3.4, o=.75, cap='round')
    return o + path(GUARD, a.lin('#241B33', '#0D0914')) + path(GUARD, stroke='#5B4A7D', sw=1.2)
def pickup(a, w=104, h=26): return rect(-w/2, -h/2, w, h, a.lin('#4A4358', '#14101C'), 8) + rect(-w/2, -h/2, w, h, 'none', 8, stroke='#8E82A8', sw=1) + ''.join(circ(-w*.4 + i*w*.16, 0, 4.2, a.rad('#FFFFFF', '#8D86A0', cx=.35, cy=.3)) for i in range(6))
def knob(a, r): return circ(2, 4, r, '#000', o=.5) + circ(0, 0, r, a.lin('#5A5070', '#0F0B17')) + ring(18, r*.93, line(f'M0 0V{r*.16}', '#9A8EB6', 1)) + circ(0, 0, r*.6, a.lin('#D8D2E6', '#6B6280')) + line(f'M0 {-r*.2}V{-r*.56}', RED, 2.4)
def crowd(a, y, n, r, c, rim, seed, hands=.45, w=400, phones=0):   # a row of people seen from the stage or from behind
    q = random.Random(seed); o = ''
    for i in range(n + 1):
        x = w * i / n + q.uniform(-r*.4, r*.4); d = q.uniform(-r*.5, r*.5); s = ''
        if q.random() < hands:
            for k in ((-1, 1) if q.random() < .6 else (q.choice((-1, 1)),)):
                e = q.uniform(2.6, 3.6)*r; ex = x + k*r*q.uniform(1.0, 1.7)
                s += line(f'M{x+k*r*1.2:.1f} {y+d+r*1.7:.1f}Q{x+k*r*2:.1f} {y+d-r*.4:.1f} {ex:.1f} {y+d-e:.1f}', c, r*.52) + circ(ex, y+d-e, r*.36, c)
        s += circ(x, y+d, r, c) + path(f'M{x-r*1.9:.1f} {y+d+r*4:.1f}Q{x-r*1.9:.1f} {y+d+r*1.2:.1f} {x:.1f} {y+d+r*1.1:.1f}Q{x+r*1.9:.1f} {y+d+r*1.2:.1f} {x+r*1.9:.1f} {y+d+r*4:.1f}Z', c)
        s += path(f'M{x-r*.8:.1f} {y+d-r*.5:.1f}A{r} {r} 0 0 1 {x+r*.8:.1f} {y+d-r*.5:.1f}', stroke=rim, sw=max(.8, r*.13), o=.8)
        if q.random() < phones: s += rect(x+r*.8, y+d-r*2.6, r*.55, r*.95, '#F3EEFF', 1) + circ(x+r*1.07, y+d-r*2.1, r*1.7, a.rad(('#E8DDFF', 0, .55), ('#E8DDFF', 1, 0)))
        o += s
    return o
def beam(a, x0, y0, x1, y1, w0, w1, c):   # one string of light: haze, colour, white-hot core
    f = a._d(lambda i: f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="0" y1="{y0}" x2="0" y2="{y1}"><stop offset="0" stop-color="{c}" stop-opacity=".95"/><stop offset=".55" stop-color="{c}" stop-opacity=".5"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></linearGradient>')
    h = a._d(lambda i: f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="0" y1="{y0}" x2="0" y2="{y1}"><stop offset="0" stop-color="#fff"/><stop offset=".85" stop-color="{c}" stop-opacity="0"/></linearGradient>')
    q = lambda a0, a1, fill, **k: path(f'M{x0-a0:.1f} {y0}L{x1-a1:.1f} {y1}H{x1+a1:.1f}L{x0+a0:.1f} {y0}Z', fill, **k)
    return q(w0*2.4, w1*2.6, f, o=.3) + q(w0, w1, f) + q(w0*.35, w1*.12, h)
def truss(a, y, w=400, c='#2B2140'): return line(f'M0 {y}H{w}M0 {y+15}H{w}', c, 2.4) + line('M0 %d' % (y+15) + ''.join(f'L{x+10} {y}L{x+20} {y+15}' for x in range(0, w, 20)), c, 1.5)
# ── scene ──
a = Art(400, 820); X = lambda i, y: 200 + (i - 2.5) * (15 + (y - 200) / 400 * 4.6)
a.add(rect(0, 0, 400, 820, a.lin((INK, 0), ('#120A26', .3), ('#2A1160', .56), ('#120824', 1))))
a.add(at(200, 470, glow(a, 270, '#6A2BFF', .55)))
tiers = ''.join(path(f'M-20 {y}Q200 {y+38} 420 {y}V{y+30}Q200 {y+68} -20 {y+30}Z', c) for y, c in ((330, '#1B1038'), (362, '#22134A'), (394, '#170C33')))
q = random.Random(4); tiers += ''.join(circ(x := q.uniform(4, 396), 334 + 34*q.randrange(3) + 38*(1-((x-200)/220)**2)*.5 + q.uniform(2, 16), q.choice((.8, 1, 1.5)), q.choice(('#EDE4FF', '#B99BFF', '#FF9AA4')), o=round(q.uniform(.5, 1), 2)) for _ in range(120))
a.add(g('mc-tiers', truss(a, 292), *(at(x, 310, path('M-9 -4H9L6 9H-6Z', '#3A2C5A') + ell(0, 9, 7, 2.4, '#E9DEFF') + spotlight(a, 150, 26, '#9A6BFF', .5)) for x in (40, 104, 296, 360)), tiers))
a.add(g('mc-crowd', crowd(a, 462, 22, 6.5, '#150A2C', '#8E5CFF', 3, .3, phones=.22), crowd(a, 492, 15, 9.5, '#0F0722', '#B08CFF', 8, .55, phones=.12), crowd(a, 536, 10, 14, '#0A0518', '#FF6573', 12, .5), rect(0, 560, 400, 260, a.lin(('#0A0518', 0), ('#0A0518', 1)))))
for i in range(6): a.add(g('mc-beam', beam(a, X(i, 610), 612, 200 + (i-2.5)*122, 96, 2.6, 15, RED if i % 2 else UV), st=f'--i:{i}'))
neck = a._d(lambda i: f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1A0F1E" stop-opacity="0"/><stop offset=".22" stop-color="#241322"/><stop offset="1" stop-color="#3A1A22"/></linearGradient>')
fr = ''.join(line(f'M{200-46-(y-200)*.0315:.1f} {y}H{200+46+(y-200)*.0315:.1f}', '#C9BEDB', 2.2, o=round(min(1, (y-190)/170), 2)) for y in (236, 288, 337, 383, 427, 468, 507, 544))
a.add(g('mc-neck', path('M154 190L142 604H258L246 190Z', neck), path('M154 190L142 604', stroke=a.lin(('#B08CFF', 0, 0), '#B08CFF'), sw=2), fr, *(circ(200, y, 6, '#F1E8FF', o=.9) for y in (360, 447)), *(circ(x, 525, 6, '#F1E8FF', o=.9) for x in (180, 220)),
    *(line(f'M{X(i,190):.1f} 190L{X(i,610):.1f} 610', a.lin(('#EDE7F7', 0, 0), ('#EDE7F7', .3), '#FFFFFF', a=90) if 0 else '#E4DCF2', 2.6 - i*.28, o=.85) for i in range(6))))
a.add(at(200, 470, body(a), s=1.3))
a.add(at(200, 622, pickup(a, 132, 28)), at(200, 668, pickup(a, 132, 28)), rect(130, 700, 140, 22, a.lin('#EDE8F6', '#8A8199', '#D9D2E6'), 5), *(rect(X(i, 610)-6, 703, 12, 16, a.lin('#fff', '#8A8199'), 2) for i in range(6)))
a.add(*(line(f'M{X(i,604):.1f} 604L{X(i,640):.1f} 710', '#F6F2FF', 2.6 - i*.28) for i in range(6)), at(322, 690, knob(a, 17)), at(344, 736, knob(a, 17)))
a.add(*(g('mc-hot', line(f'M{X(i,604):.1f} 604L{X(i,640):.1f} 710', '#fff', 3), circ(X(i, 610), 612, 13, a.rad(('#fff', 0), (RED if i % 2 else UV, .4, .8), (UV, 1, 0))), st=f'--i:{i}') for i in range(6)))
pick = path('M0 34C-10 24 -27 2 -27 -12C-27 -26 -14 -29 0 -29C14 -29 27 -26 27 -12C27 2 10 24 0 34Z', a.lin('#FFF6E8', '#F4C9FF', '#B08CFF', a=60)) + path('M-20 -14C-19 -22 -8 -24 2 -24', stroke='#fff', sw=3, cap='round') + path('M-6 -16L5 -16L-1 -5L7 -5L-6 13L-2 1L-9 1Z', RED)
a.add(g('mc-pick', at(82, 560, g('mc-nudge', ell(4, 8, 27, 30, '#000', o=.35), circ(0, 0, 40, '#fff', fo=0), pick), r=0)))
a.save(OUT + 'scene.svg')
# ── cover: the same guitar seen from the crowd, standing in its own light ──
a = Art(400, 480, 5)
a.add(rect(0, 0, 400, 480, a.lin(('#0B0716', 0), ('#2B1064', .55), ('#1A0B38', .78), (INK, 1))), truss(a, 14), truss(a, 34, c='#1E1533'))
a.add(*(at(x, 50, path('M-9 -4H9L6 9H-6Z', '#4A3A70') + ell(0, 9, 7, 2.4, '#fff') + spotlight(a, 270, 46, '#8E5CFF', .34), r=r) for x, r in ((36, -16), (98, -8), (302, 8), (364, 16))))
for i in range(6): a.add(beam(a, 200 + (i-2.5)*9, 318, 200 + (i-2.5)*128, 6, 2.2, 13, RED if i % 2 else UV))
a.add(at(200, 230, glow(a, 170, '#FF2B3D', .5)))
for k, x0 in ((1, 0), (-1, 400)): a.add(*(at(x0 + k*(6 + 30*(i % 2)), 198 + i//2*30, rect(0 if k > 0 else -28, 0, 28, 28, a.lin('#251A3D', '#0D0817'), 3) + circ(k*14, 14, 9, a.rad('#4B3A70', '#0A0613')) + circ(k*14, 14, 3.4, '#7A3CFF')) for i in range(8)))
a.add(path('M-10 352L60 322H340L410 352V400H-10Z', a.lin('#4B2A92', '#160A30')), line('M60 322H340', '#D9C6FF', 2), ell(200, 338, 92, 11, '#FF6573', o=.55))
hs = path('M-9 -196C-14 -214 -22 -224 -14 -246C-4 -256 12 -250 13 -232C14 -216 8 -208 9 -196Z', a.lin('#FF5A4E', '#8E0E2C')) + ''.join(circ(-19 + i*.9, -204 - i*8, 2.6, '#EDE8F6') for i in range(6))
gt = rect(-9, -200, 18, 204, a.lin('#2A1420', '#52222C', '#1D0D18', a=0)) + ''.join(line(f'M-9 {-190+j*17-j*j*.35:.1f}H9', '#C9BEDB', 1) for j in range(12)) + hs + at(0, -42, body(a), s=.52) + at(0, 24, pickup(a, 40, 9)) + at(0, 44, pickup(a, 40, 9)) + rect(-21, 60, 42, 8, '#E4DCF2', 2) + ''.join(line(f'M{-6+i*2.4} -198L{-9+i*3.6} 64', '#fff', .7) for i in range(6)) + at(42, 74, knob(a, 6)) + at(52, 92, knob(a, 6))
a.add(at(200, 226, gt, s=.92, r=-7))
a.add(crowd(a, 392, 17, 8.5, '#170B30', '#B08CFF', 21, .7, phones=.16), crowd(a, 424, 11, 13, '#0F0720', '#FF6573', 9, .75), rect(0, 372, 400, 108, a.lin((INK, 0, 0), (INK, .82))))
a.save(OUT + 'cover.svg')
a = Art(300, 40); a.add(*(line(f'M10 {8+i*4.8:.1f}Q150 {8+i*4.8+(11 if i%2 else -11):.1f} 290 {8+i*4.8:.1f}', RED if i % 2 else '#9A6BFF', 1.9 - i*.16) for i in range(6)), at(150, 20, path('M0 15C-5 10 -12 1 -12 -5C-12 -12 -6 -13 0 -13C6 -13 12 -12 12 -5C12 1 5 10 0 15Z', '#F6F2FF')))
a.save(OUT + 'divider.svg')
