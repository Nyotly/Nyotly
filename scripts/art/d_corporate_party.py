"""Corporate Party (corporate-party-001): pull the ID lanyard like a light cord; the office tube light goes up and a mirror ball comes down over the desk."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/corporate-party-001/assets/')
CO, CD, NI, OR, OD, PA = '#2453E6', '#1A3BB0', '#0B1450', '#FF7A1A', '#D4540A', '#DCE5FF'
def ball(a, r, rows=13):   # mirror ball: every facet is projected from the sphere
    rng = random.Random(11); o = circ(0, 0, r, '#14206B'); tilt = math.radians(-14)
    def P(la, lo): x, y, z = math.cos(la) * math.sin(lo), math.sin(la), math.cos(la) * math.cos(lo); y, z = y * math.cos(tilt) - z * math.sin(tilt), y * math.sin(tilt) + z * math.cos(tilt); return x * r, y * r, z
    for i in range(rows):
        la0, la1 = (-math.pi / 2 + math.pi * (i + e) / rows for e in (.07, .93)); n = max(4, round(rows * 2 * math.cos((la0 + la1) / 2)))
        for j in range(n):
            lo0, lo1 = (2 * math.pi * (j + e) / n for e in (.06, .94)); q = [P(la0, lo0), P(la0, lo1), P(la1, lo1), P(la1, lo0)]
            if min(p[2] for p in q) < .03: continue
            cx, cy = sum(p[0] for p in q) / 4 / r, sum(p[1] for p in q) / 4 / r; lit = max(0, -.62 * cx - .62 * cy + .35) + rng.uniform(-.28, .28)
            c = '#FFFFFF' if lit > .82 else '#D5E0FF' if lit > .58 else '#8FAAFF' if lit > .36 else '#4C70F0' if lit > .12 else '#2A46C4' if lit > -.12 else '#1B2F96'
            if rng.random() < .13: c = '#FFB070' if lit > .3 else OR
            o += path('M' + 'L'.join(f'{p[0]:.1f} {p[1]:.1f}' for p in q) + 'Z', c)
    return o + circ(0, 0, r, a.rad(('#FFFFFF', 0, .5), ('#FFFFFF', .35, 0), ('#050A33', .75, 0), ('#050A33', 1, .5), cx=.34, cy=.3, r=.75))
def glint(s, c='#fff'): return path(f'M0 {-s}Q{s*.1} {-s*.1} {s} 0Q{s*.1} {s*.1} 0 {s}Q{-s*.1} {s*.1} {-s} 0Q{-s*.1} {-s*.1} 0 {-s}Z', c)
def spots(a, pts, cs=('#FFFFFF', '#FF9A4D', '#86A4FF')): return ''.join(at(x, y, ell(0, 0, 9 * s, 5.6 * s, cs[k % 3], o=.62), r=ro) for k, (x, y, s, ro) in enumerate(pts))
def idcard(a):   # lanyard with a card, hangs from (0,0)
    st = lambda d, c: path(d, c)
    return st('M-15 0H-6L3 104H-4Z', OD) + st('M15 0H6L-3 104H4Z', a.lin('#FF9A4D', OR)) + ''.join(line(f'M{12.6-1.25*i:.1f} {14+i*10}l-5 0', '#fff', 1.6, o=.7) for i in range(8)) + rect(-5, 100, 10, 11, '#8893B8', 2) + rect(-2.6, 108, 5.2, 11, '#C9D1EC', 2) + rect(-33, 119, 66, 88, '#0b1450', 8, o=.18, t='translate(3 5)') + rect(-33, 119, 66, 88, '#FFFFFF', 8, stroke='#B9C6F2', sw=1.4) + path('M-33 141V127Q-33 119 -25 119H25Q33 119 33 127V141Z', CO) + rect(-9, 124, 18, 5, '#fff', 2.5) + circ(0, 160, 13.5, '#FFD9B8') + circ(0, 157, 5, OD) + path('M-10 169Q-8 163 0 163T10 169A13.5 13.5 0 0 1 -10 169Z', OD) + rect(-20, 180, 40, 5, '#5A73C9', 2.5) + rect(-13, 189, 26, 4, '#B9C6F2', 2)
def cup(a, h=30): return path(f'M{-h*.36} {-h}H{h*.36}L{h*.27} 0H{-h*.27}Z', a.lin('#FFA25C', OR, OD, a=0)) + rect(-h * .4, -h * 1.05, h * .8, h * .1, '#fff', 2) + path(f'M{-h*.33} {-h*.66}H{h*.33}L{h*.3} {-h*.4}H{-h*.3}Z', '#fff', o=.9)
def hat(a, h=40): return path(f'M{-h*.36} 0Q0 {h*.12} {h*.36} 0L0 {-h}Z', a.lin('#7C9BFF', CO, CD, a=0)) + ''.join(circ(x * h, y * h, h * .055, c) for x, y, c in ((-.2, -.13, '#fff'), (.02, -.1, OR), (.2, -.15, '#fff'), (-.1, -.32, OR), (.09, -.34, '#fff'), (-.02, -.55, '#fff'), (.03, -.72, OR))) + line(f'M{-h*.36} 0Q0 {h*.12} {h*.36} 0', OR, h * .07) + ring(9, 0, path(f'M{-h*.035} 0L0 {-h*.17}L{h*.035} 0Z', '#FFD9B8')).join((f'<g transform="translate(0 {R(-h*1.0)})">', '</g>'))
def plant(a, s=1): return ''.join(at(0, -28, leaf(l, w, '#3E6BF0', '#1A3BB0'), r=r) for r, l, w in ((-62, 40, 10), (58, 42, 10), (-34, 56, 12), (32, 54, 12), (-8, 66, 13), (12, 60, 11))) + path('M-19 -32H19L14 0H-14Z', a.lin('#FFFFFF', '#C3D0FA', a=0)) + rect(-21, -36, 42, 7, '#fff', 2)
def speaker(a, w, h): cx, cy, r = w / 2, h / 2, min(w, h) * .4; return rect(0, 0, w, h, '#0A1147', 5, stroke='#5E7FFF', sw=1.6) + circ(cx, cy, r, '#1A2A8C', stroke='#86A4FF', sw=1.6) + g('cp-cone', circ(cx, cy, r * .76, a.rad(OR, OD)) + circ(cx, cy, r * .3, '#FFE1C7'))
def shelf(a, x, seed):   # a low office cabinet: binders on top row, two drawers under it
    rng = random.Random(seed); o = rect(x, 424, 98, 284, a.lin('#FFFFFF', '#C9D6FB'), 4) + rect(x + 6, 432, 86, 74, '#9DB3F5', 3) + rect(x + 6, 432, 86, 8, '#7B95E6'); q = x + 9
    while q < x + 80: w = rng.choice((10, 12, 14)); c = rng.choice((CO, OR, '#fff', CD, '#6E8DF5')); h = rng.choice((58, 62)); o += rect(q, 506 - h, w, h, c, 1.5) + rect(q + 2.5, 506 - h + 9, w - 5, 15, '#fff' if c != '#fff' else OR, 1) + circ(q + w / 2, 496, 2, '#fff' if c != '#fff' else CO); q += w + 1.4
    for y in (514, 606): o += rect(x + 6, y, 86, 86, a.lin('#EEF3FF', '#D3DEFC'), 4, stroke='#A9BBF0', sw=1.2) + rect(x + 34, y + 14, 30, 7, '#8093CC', 3.5) + rect(x + 32, y + 30, 34, 14, '#fff', 2, stroke='#A9BBF0', sw=1)
    return o
def scene(a):
    a.add(rect(0, 0, 400, 820, a.lin('#EAF0FF', '#D2DEFF')), rect(0, 708, 400, 112, '#8FA7EE'))
    a.add(''.join(line(f'M{200+(x-200)*.9:.0f} 708L{200+(x-200)*1.9:.0f} 820', '#7A95E6', 1.4) for x in range(-160, 600, 60)) + ''.join(line(f'M0 {y}H400', '#7A95E6', 1.4) for y in (728, 756, 794)), rect(0, 700, 400, 9, '#fff'))
    a.add(at(66, 372, circ(0, 3, 27, '#9DB3F5', o=.6) + circ(0, 0, 26, '#fff', stroke=CO, sw=4) + ''.join(line('M0 -20V-16.5', CD, 2, t=f'rotate({k*30})') for k in range(12)) + line('M0 0V-14M0 0L8 9', CD, 2.6) + circ(0, 0, 2.6, OR)))
    a.add(shelf(a, 0, 3), shelf(a, 302, 8), at(356, 424, plant(a)), at(22, 424, rect(-14, -20, 40, 20, OR, 2) + rect(-10, -34, 34, 14, '#fff', 2, stroke='#A9BBF0', sw=1) + rect(-6, -16, 24, 5, '#fff', 1)))
    # desk with monitor, keyboard, cups
    a.add(rect(74, 540, 252, 160, a.lin('#4D74F2', CD)), rect(86, 556, 228, 132, a.lin('#2C57E4', '#1D41BE'), 3), path('M44 526H356L364 542H36Z', '#fff'), rect(36, 541, 328, 10, '#B9C8F7', 2))
    a.add(rect(178, 500, 44, 26, '#A9BBF0'), rect(152, 522, 96, 7, '#8093CC', 3), rect(104, 384, 192, 122, '#14206B', 9), rect(112, 392, 176, 100, '#F5F8FF', 3), rect(112, 392, 176, 13, CO, 3))
    a.add(''.join(rect(118 + 34 * c, 411 + 13 * r, 30, 9, '#FFD3B0' if (r, c) in ((1, 3), (3, 1), (4, 4)) else '#D7E1FE', 1) for r in range(6) for c in range(5)))
    a.add(at(84, 528, cup(a, 30)), at(318, 528, rect(-13, -30, 26, 30, CD, 3) + path('M13 -24q12 0 12 9t-12 9', 'none', stroke=CD, sw=4) + line('M-6 -30L-11 -56M0 -30V-60M6 -30L10 -54', OR, 3.4)))
    # the chair, turned to its desk, with a jacket and a loosened tie over it
    a.add(g('cp-chair', at(200, 0, rect(-5, 690, 10, 60, '#14206B') + path('M0 742L-54 770M0 742L54 770M0 742V778', 'none', stroke='#14206B', sw=7, cap='round') + ''.join(circ(x, y, 6.5, '#0B1450') for x, y in ((-54, 774), (54, 774), (0, 783))) + rect(-66, 672, 132, 26, a.lin('#3A4FB8', '#14206B'), 13) + rect(-8, 636, 16, 44, '#0B1450') + rect(-56, 556, 112, 100, a.lin('#33479F', '#17236E'), 20) + ''.join(line(f'M-44 {y}H44', '#4D63C4', 1.4, o=.6) for y in range(572, 646, 9)) + path('M12 548H30L33 566L26 640L19 652L11 640L9 566Z', a.lin('#FF9A4D', OR, OD, a=0)) + path('M9 566L33 566L31 584L10 572ZM9.6 592L30 606L29 622L10 606Z', '#fff', o=.85))))
    # tube light with the lanyard for a cord
    lampg = line('M64 0V176M336 0V176', '#8093CC', 2) + path('M52 176H348L356 190H44Z', CO) + rect(44, 189, 312, 11, '#FFFFFF', 4) + at(200, 200, path('M-150 0L-200 150H200L150 0Z', a.lin(('#FFFFFF', 0, .7), ('#FFFFFF', 1, 0))))
    a.add(g('cp-lamp', lampg, g('cp-cord', at(302, 196, idcard(a) + line('M44 128v44M37 164l7 9l7 -9', OD, 3)))))
    # night
    a.add(g('cp-night', rect(0, 0, 400, 820, a.lin(('#0A1147', 0, .97), ('#0E1A6B', .45, .93), ('#0A1250', 1, .66)))))
    B = (200, 148)
    def beam(x1, x2, y, c, o): return path(f'M{B[0]} {B[1]}L{x1} {y}L{x2} {y}Z', a.lin((c, 0, o), (c, .75, o * .35), (c, 1, 0)))
    a.add(g('cp-beams cp-b1', beam(-130, -40, 700, '#FF9A4D', .55), beam(96, 150, 720, '#FFFFFF', .26), beam(330, 430, 700, '#7C9BFF', .6)), g('cp-beams cp-b2', beam(10, 66, 720, '#7C9BFF', .5), beam(238, 290, 720, '#FF9A4D', .34), beam(470, 540, 640, '#FFFFFF', .3)))
    a.add(g('cp-floor', *(path(f'M{200+(x-200)*k0:.0f} {y0}L{200+(x+60-200)*k0:.0f} {y0}L{200+(x+60-200)*k1:.0f} {y1}L{200+(x-200)*k1:.0f} {y1}Z', (OR, '#5E7FFF', '#FFFFFF', '#2E4FD8')[(i * 3 + j * 2) % 4], o=.8, stroke='#0B1450', sw=2) for i, (y0, y1, k0, k1) in enumerate(((709, 728, .9, 1.07), (728, 756, 1.07, 1.33), (756, 794, 1.33, 1.67), (794, 824, 1.67, 1.94))) for j, x in enumerate(range(-160, 560, 60)))))
    a.add(g('cp-chair', path('M144 672Q144 656 160 656H240Q256 656 256 672V684Q256 698 242 698H158Q144 698 144 684Z', '#1A2A8C'), rect(144, 556, 112, 100, a.lin('#2B40AC', '#121D66'), 20), path('M212 548H230L233 566L226 640L219 652L211 640L209 566Z', OR), path('M209 566L233 566L231 584L210 572ZM209.6 592L230 606L229 622L210 606Z', '#fff', o=.9), path('M200 742L146 770M200 742L254 770M200 700V778', 'none', stroke='#070C3A', sw=7, cap='round')) )
    a.add(g('cp-screen', rect(112, 392, 176, 100, '#0A1147', 3), *(g(f'cp-eq cp-e{k%4}', rect(121 + k * 16.2, 486 - h, 11.5, h, a.lin(OR, '#FFB070') if k % 3 else '#FFFFFF', 2)) for k, h in enumerate((34, 58, 44, 78, 52, 84, 62, 40, 70, 30)))), at(200, 442, g('cp-screen', glow(a, 150, '#5E7FFF', .28))))
    for x in (6, 308): a.add(*(at(x, y, g('cp-spk', speaker(a, 86, 86))) for y in (514, 606)))
    for k, (x, y, r, s) in enumerate(((128, 387, -12, 27), (340, 424, 10, 44), (34, 391, 9, 30))): a.add(at(x, y, g(f'cp-hat', hat(a, s)), r=r))
    a.add(g('cp-dots', spots(a, [(38, 236, 1, 24), (22, 330, .8, -10), (112, 366, .8, 20), (372, 250, 1.1, -26), (356, 322, .8, 12), (268, 372, .7, -16), (50, 120, 1.1, 34), (100, 62, .9, 40), (350, 118, 1.1, -34), (302, 58, .9, -40), (20, 190, .7, 14), (384, 180, .7, -14), (300, 226, .6, -20), (102, 226, .6, 20)])))
    a.add(g('cp-ball', line('M200 -40V84', '#8FAAFF', 2.4), rect(191, 78, 18, 12, '#C9D1EC', 3), at(200, 148, glow(a, 130, '#8FAAFF', .5) + ball(a, 62))), at(162, 112, g('cp-gl', glint(22))), at(236, 178, g('cp-gl cp-g2', glint(15, '#FFD9B8'))))
def cover(a):   # the desk lamp keeps its arm, but its bulb is a mirror ball
    a.add(rect(0, 0, 400, 480, a.lin('#0A1147', '#1636B4')))
    for x1, x2, y, c, o in ((-60, 30, 500, '#FF9A4D', .5), (90, 150, 500, '#7C9BFF', .5), (250, 340, 520, '#FFFFFF', .22), (440, 560, 420, '#FF9A4D', .42), (420, 470, 60, '#7C9BFF', .4), (-60, -40, 20, '#7C9BFF', .4)): a.add(path(f'M196 190L{x1} {y}L{x2} {y+20}Z', a.rad((c, 0, o), (c, 1, .02), r=.9)))
    a.add(spots(a, [(46, 60, 1.2, 40), (104, 34, 1, 50), (30, 150, 1.1, 20), (62, 240, .9, -12), (330, 50, 1.2, -42), (372, 130, 1.1, -22), (354, 230, 1, 14), (286, 300, .8, 30), (120, 320, .8, -30), (24, 320, 1, -18), (256, 28, .8, -60), (384, 310, .8, 20)]))
    a.add(rect(0, 404, 400, 76, a.lin('#FFFFFF', '#B9C8F7')), rect(0, 404, 400, 5, '#fff'), at(196, 418, ell(0, 0, 150, 9, '#8FAAFF', o=.5)))
    arm = lambda d, w, c: path(d, 'none', stroke=c, sw=w, cap='round', join='round')
    a.add(ell(306, 428, 66, 11, NI, o=.25), path('M248 420Q250 402 306 402T364 420Q364 428 306 428T248 420Z', a.lin('#FF9A4D', OR, OD, a=0)), ell(306, 410, 46, 6, '#FFC08F', o=.7), arm('M306 406L356 254L238 92', 11, OD), arm('M304 406L354 254L236 92', 6, '#FF9A4D'), arm('M322 392L366 262M344 238L262 118', 2.4, '#D5E0FF'), circ(355, 254, 12, '#D5E0FF'), circ(355, 254, 5.5, CO), circ(306, 404, 11, '#D5E0FF'), path('M236 76L214 120Q196 98 176 112L190 84Q206 62 236 76Z', a.lin('#FFB070', OR)), circ(236, 92, 9, '#D5E0FF'))
    a.add(at(182, 206, glow(a, 200, '#8FAAFF', .4) + ball(a, 98, 16)), at(118, 142, glint(34)), at(242, 252, glint(20, '#FFD9B8')), at(210, 132, glint(16)))
    a.add(at(58, 446, cup(a, 56)), at(104, 456, cup(a, 50)), at(186, 452, hat(a, 86), r=-8), at(354, 252, idcard(a), s=.86, r=3))
    a.add(at(250, 452, ''.join(rect(-34 + i * 10 - r * 3, -10 + r * 8, 8, 6, (CO, '#fff', OR)[(i + r) % 3], 1.5, stroke='#9DB3F5', sw=.6) for r in range(3) for i in range(9))))
for f, H, d in ((scene, 820, 'scene'), (cover, 480, 'cover')): a = Art(400, H); f(a); a.save(OUT + d + '.svg')
a = Art(240, 40); a.add(''.join(rect(6 + 13 * k, 34 - h, 9, h, OR if k % 3 == 1 else CO, 2) for k, h in enumerate((8, 14, 22, 16, 28, 12, 20, 30, 18, 24, 10, 26, 14, 20, 8, 16, 10, 6)))); a.save(OUT + 'divider.svg')
