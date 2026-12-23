"""Blood donation camp (blood-donation-camp-001): a gulmohar whose crown is shaped like a drop. It flowers from the bottom up while
the guest holds, a heart of cream petals opens in it, and the windows of the town light. No needles, no drips, no cross emblem."""
import os, sys, math; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/blood-donation-camp-001/assets/')
RED, DEEP, HOT, CREAM = '#D9242F', '#A8121F', '#F4583F', '#FFF3DC'

def gul(a, r=16, pale=False):   # gulmohar flower: four spoon petals on narrow claws and one upright cream petal with red flecks
    f = a.rad((HOT, 0), (RED, .55), (DEEP, 1), cy=1, r=1) if not pale else a.rad(('#FFE2A8', 0), (CREAM, .5), ('#FFFFFF', 1), cy=1, r=1)
    e = DEEP if not pale else '#E3B777'
    p = f'M0 0C{-r*.1} {-r*.25} {-r*.5} {-r*.5} {-r*.46} {-r*.78}Q{-r*.36} {-r*1.02} {-r*.16} {-r*.95}Q0 {-r*1.08} {r*.16} {-r*.95}Q{r*.36} {-r*1.02} {r*.46} {-r*.78}C{r*.5} {-r*.5} {r*.1} {-r*.25} 0 0Z'
    o = ''.join(at(0, 0, path(p, f, stroke=e, sw=.5, so=.55), r=d) for d in (72, 144, 216, 288))
    o += path(p, a.lin(CREAM, '#FFD58A'), stroke=e, sw=.5, so=.6) + ''.join(circ(x * r, y * r, r * .045, RED) for x, y in ((-.14, -.6), (.12, -.7), (.02, -.45), (.2, -.52)))
    o += ''.join(line(f'M0 0Q{x*r*.6} {r*.1} {x*r} {y*r}', '#FFD9B0' if not pale else '#D86A50', r * .045) + circ(x * r, y * r, r * .065, '#7A1018' if not pale else '#C8402F') for x, y in ((-.42, .3), (-.2, .48), (.08, .5), (.34, .38)))
    return a.sym(o)
def fern(a, l=46, c=('#4E9A6A', '#2C6E50')):   # its feathery leaf, growing up from (0,0)
    o = line(f'M0 0Q{l*.05} {-l*.5} 0 {-l}', c[1], 1.2)
    for i in range(9):
        y = -l * (.16 + .09 * i); w = l * .26 * math.sin(math.pi * (.22 + .075 * i))
        o += ''.join(path(f'M0 {y}Q{s*w*.5} {y-w*.62} {s*w} {y-w*.42}Q{s*w*.55} {y+w*.06} 0 {y}Z', c[(i + (s > 0)) % 2]) for s in (-1, 1))
    return a.sym(o)
def drop(t, R=156, H=152, cx=200, cy=388): return cx + R * math.sin(t) * abs(math.sin(t / 2)) ** 1.5, cy - H * math.cos(t)
def drop_d(k=1.0, n=60, **q):
    ps = [drop(2 * math.pi * i / n, **q) for i in range(n)]; cx, cy = q.get('cx', 200), q.get('cy', 388)
    return 'M' + 'L'.join(f'{cx+(x-cx)*k:.1f} {cy+(y-cy)*k:.1f}' for x, y in ps) + 'Z'
def half(y):   # half width of the crown at height y
    c = max(-1, min(1, (388 - y) / 152)); return drop(math.acos(c))[0] - 200
def heart(s, f, **k): return path(f'M0 {s*.9}C{-s*1.5} {-s*.1} {-s*.85} {-s*1.05} 0 {-s*.42}C{s*.85} {-s*1.05} {s*1.5} {-s*.1} 0 {s*.9}Z', f, **k)

def house(a, x, base, w, h, wall, roof, lit, flat=False, cols=2, rows=2, i=0):
    o = rect(x, base - h, w, h, a.lin(wall, '#F3D8CC', a=20)) + rect(x + w * .8, base - h, w * .2, h, '#8C3F3A', o=.1)
    if flat: o += rect(x - 2, base - h - 4, w + 4, 6, roof, 1) + rect(x + w * .58, base - h - 15, w * .24, 11, '#4C8F86', 2) + rect(x + w * .1, base - h - 10, w * .26, 6, roof)
    else: o += path(f'M{x-5} {base-h}L{x+w*.2} {base-h-w*.3}H{x+w*.8}L{x+w+5} {base-h}Z', roof) + line(f'M{x-3} {base-h}H{x+w+3}', '#8F3A33', 1.4, o=.5)
    ww, wh = w / cols * .46, h / rows * .46
    for r in range(rows):
        for c in range(cols):
            X, Y = x + w * (c + .5) / cols - ww / 2, base - h + h * (r + .5) / rows - wh * .5
            o += rect(X - 1.5, Y - 1.5, ww + 3, wh + 3, '#fff', 1) + rect(X, Y, ww, wh, '#8FA9B5', .5)
            lit[(i + r + c) % 3].append(rect(X, Y, ww, wh, '#FFC24D', .5) + at(X + ww / 2, Y + wh / 2, glow(a, ww * 1.5, '#FFD27A', .75)) + line(f'M{X+ww/2} {Y}V{Y+wh}M{X} {Y+wh*.45}H{X+ww}', '#fff', .8))
            o += line(f'M{X+ww/2} {Y}V{Y+wh}M{X} {Y+wh*.45}H{X+ww}', '#fff', .8)
    return o
def tent(a, w=150, h=120):   # the camp: an open white canopy with a scalloped red edge, standing on (0,0) at its middle
    o = shadow(w * .56, 7, .2, '#5a2a20')
    o += rect(-w * .46, -h * .62, w * .92, h * .6, a.lin('#F7E3D8', '#FFF6EF'))                               # back cloth
    o += ''.join(line(f'M{-w*.46+w*.92*i/7} {-h*.6}V{-h*.03}', '#E3BFB0', .8, o=.7) for i in range(1, 7))
    o += at(0, -h * .4, circ(0, 0, 11.5, '#fff') + heart(7.5, RED))                                          # sign: a plain heart
    # table with cloth, register, jug, glasses, flowers
    o += path(f'M{-w*.3} {-h*.2}H{w*.12}L{w*.14} 0H{-w*.32}Z', a.lin('#2F8C78', '#1F6B5B')) + rect(-w * .32, -h * .225, w * .46, 4, '#EAF5F0', 1.5)
    o += at(-w * .2, -h * .225, path('M-9 0L-7-3H7L9 0Z', '#fff', stroke='#B98B7C', sw=.6) + line('M0-3V0', '#B98B7C', .6))
    o += at(w * .06, -h * .225, path('M-4 0L-5-11H4L3 0Z', '#BFE0E6', stroke='#6FA3AE', sw=.7) + line('M4-9q5 1 0 6', '#6FA3AE', 1)) + ''.join(rect(-w * .05 + i * 5, -h * .225 - 6, 3.6, 6, c, .6) for i, c in enumerate(('#FFB03B', '#FFB03B')))
    # two chairs
    for x in (.22, .36): o += at(w * x, 0, line('M-6 0V-13M6 0V-13M-6-13V-27M6-13V-27', '#8C3A33', 1.6) + rect(-7.5, -15, 15, 3.6, '#E9604E', 1.2) + rect(-7, -28, 14, 8, '#E9604E', 2))
    for x in (-.48, .48): o += rect(w * x - 2, -h * .66, 4, h * .66, a.lin('#fff', '#CDB1A6', a=0), 1)
    o += path(f'M{-w*.56} {-h*.62}Q{-w*.3} {-h*.74} {-w*.16} {-h*1.02}H{w*.16}Q{w*.3} {-h*.74} {w*.56} {-h*.62}Z', a.lin('#FFFFFF', '#F8DDD2', a=30))
    o += path(f'M{-w*.16} {-h*1.02}Q{-w*.2} {-h*.78} {-w*.24} {-h*.62}H{-w*.02}V{-h*1.02}Z', RED, o=.9) + path(f'M{w*.16} {-h*1.02}Q{w*.3} {-h*.74} {w*.56} {-h*.62}H{w*.24}Q{w*.18} {-h*.8} {w*.08} {-h*1.02}Z', RED, o=.9)
    n = 12; s = w * 1.12 / n
    return o + ''.join(path(f'M{-w*.56+s*i} {-h*.63}h{s}v5a{s/2} {s/2} 0 0 1 {-s} 0Z', RED if i % 2 else '#fff', stroke='#D9A79A', sw=.4) for i in range(n))
def cycle(a, c='#1F6B5B'):   # wheels rest on (0,0)
    w = lambda x: circ(x, -15, 14, 'none', stroke='#3B2B2B', sw=2) + ''.join(line(f'M{x} -15L{x+13*math.cos(i*.785):.1f} {-15+13*math.sin(i*.785):.1f}', '#8b7b78', .5) for i in range(8)) + circ(x, -15, 2, '#3B2B2B')
    return shadow(38, 4, .2) + w(-22) + w(22) + line('M-22-15L-10-36H14L22-15M-10-36L0-15L14-36M0-15H-22M-10-36L-12-43M14-36L12-46', c, 2.6) + line('M-18-44H-6', '#5A2A20', 4) + line('M12-46q8-2 9 4', '#3B2B2B', 2.2) + path('M15-41h15l-2 12h-11Z', '#D9A45E', stroke='#9A6A30', sw=.8) + at(20, -41, circ(0, -3, 4, HOT) + circ(6, -3, 3.6, '#FFB03B'))
def bench(a): return shadow(46, 4, .18) + ''.join(rect(x, -20, 5, 20, '#7B4632', 1) for x in (-34, 29)) + ''.join(rect(-42, y, 84, 5, a.lin('#D58A5A', '#A65F38'), 2) for y in (-24, -38, -47)) + ''.join(rect(x, -50, 4, 28, '#7B4632', 1) for x in (-31, 27))
def bush(a, w=60, c='#3C8462'): return ''.join(ell(x * w, -y * w, r * w, r * w * .8, c, o=o) for x, y, r, o in ((-.3, .1, .22, 1), (.02, .2, .3, 1), (.32, .1, .22, 1), (-.02, .3, .16, .6)))

def town(a, base, lit):
    A = [(-6, 62, 74, '#FFF1E8', '#D9715E', 0, 2, 2), (52, 46, 100, '#FFE3D6', '#C98173', 1, 2, 3), (96, 56, 62, '#FFF8F1', '#CF6455', 0, 2, 1),
         (236, 48, 66, '#FFF3EA', '#C98173', 1, 2, 2), (280, 60, 104, '#FFE3D6', '#C98173', 1, 2, 3), (338, 70, 76, '#FFF8F1', '#D9715E', 0, 2, 2)]
    return ''.join(house(a, x, base, w, h, c, r, lit, bool(fl), co, ro, i) for i, (x, w, h, c, r, fl, co, ro) in enumerate(A))

def scene():
    a = Art(seed=14); r = a.rng; lit = [[], [], []]
    a.add(rect(0, 0, 400, 820, a.lin(('#FFFFFF', 0), ('#FFF6EF', .26), ('#FFDCCB', .58), ('#FFC9AE', .78), ('#FFC9AE', 1))))
    a.add(at(200, 400, circ(0, 0, 230, a.rad(('#FFFFFF', 0, .95), ('#FFF3DF', .55, .6), ('#FFF3DF', 1, 0)))))
    a.add(at(64, 268, cloud(86, '#fff', .8)), at(346, 326, cloud(70, '#fff', .75)))
    a.add(path('M0 566Q50 520 96 540Q130 500 178 528Q230 496 276 530Q330 498 400 548V660H0Z', '#EDB9A9', o=.75), path('M0 590Q70 556 140 578Q220 548 300 576Q350 560 400 580V660H0Z', '#C9B79E', o=.7))
    a.add(town(a, 640, lit), *(g(f'win w{i}', *l) for i, l in enumerate(lit)))
    a.add(*(at(x, 644, bush(a, w, c)) for x, w, c in ((12, 60, '#5B9C78'), (92, 44, '#4A8C69'), (250, 46, '#4A8C69'), (392, 60, '#5B9C78'))))
    # ground
    a.add(path('M0 636Q200 618 400 636V820H0Z', a.lin('#A9CDA0', '#6FA77C')), path('M176 634Q190 690 96 820H330Q268 700 232 634Z', a.lin('#FBE6D2', '#F2CDB0')), path('M0 742Q80 716 128 760L92 820H0Z', '#4F8F6A', o=.55), path('M400 736Q330 716 296 768L330 820H400Z', '#4F8F6A', o=.55))
    a.add(at(322, 694, tent(a, 140, 122)), at(64, 706, bench(a), s=.95), at(122, 730, cycle(a), s=.78))
    # trunk
    a.add(at(204, 672, shadow(78, 10, .22, '#3a4a2a')))
    bark = a.lin('#6E3F2E', '#B07A58', '#7B4632', a=0)
    a.add(path('M176 676Q192 650 190 596Q188 540 160 486L172 480Q196 516 200 540Q204 506 232 474L243 482Q216 530 214 592Q214 648 236 676Q206 666 176 676Z', bark), line('M200 560Q198 616 196 660M207 560Q206 620 212 662', '#5A3022', 1.2, o=.5))
    # crown: leaves
    L = fern(a); crown = [path(drop_d(.93), a.lin('#5EAA7C', '#2F7656'))]
    for i in range(46):
        t = 2 * math.pi * (i + .5) / 46; x, y = drop(t); cx, cy = 200 + (x - 200) * .84, 392 + (y - 392) * .84
        crown.append(at(cx, cy, L, s=.62, r=math.degrees(math.atan2(x - 200, -(y - 392) * (1.0)))))
    for _ in range(60):
        y = r.uniform(290, 510); x = 200 + r.uniform(-1, 1) * half(y) * .76; crown.append(at(x, y, L, s=round(r.uniform(.5, .75), 2), r=r.uniform(-120, 120)))
    # flowers: an even rim, then filled inside; seven layers from the bottom up
    F = gul(a, 15); P = gul(a, 15, True); pts = []
    for i in range(44):
        t = 2 * math.pi * (i + .5) / 44; x, y = drop(t); pts.append((200 + (x - 200) * .94, 388 + (y - 388) * .96, .86))
    for _ in range(5000):
        y = r.uniform(262, 528); x = 200 + r.uniform(-1, 1) * half(y) * .86
        if all((x - u) ** 2 + (y - v) ** 2 > 330 for u, v, _s in pts): pts.append((x, y, round(r.uniform(.95, 1.15), 2)))
    crown += [circ(x + r.uniform(-4, 4), y, 2.2, '#F0705A') for x, y, s in pts[::4]]
    lay = [[] for _ in range(7)]
    for x, y, s in pts: lay[min(6, max(0, int((540 - y) / 305 * 7)))].append(at(x, y, F, s=s, r=r.uniform(-50, 50)))
    hs, hy, H = 60, 424, []   # the heart: cream flowers packed inside a crisp edge
    for _ in range(6000):
        x, y = r.uniform(-74, 74), r.uniform(-50, 58)
        if all((x - u) ** 2 + (y - v) ** 2 > 150 for u, v in H): H.append((x, y))
    hcp = a.clip(heart(hs, '#fff'))
    hrt = at(200, hy, at(2, 5, heart(hs + 5, '#6E0A14', o=.45)) + heart(hs + 4, '#8E0F1C') + heart(hs, '#FFE3B4') + g('hin', ''.join(at(x, y, P, s=.8, r=r.uniform(-60, 60)) for x, y in H), cp=hcp) + heart(hs, 'none', stroke='#FFF8EC', sw=3))
    a.add(g('crown', *crown, *(g(f'bl b{i}', *l) for i, l in enumerate(lay)), g('hglow', at(200, 420, glow(a, 120, '#FFC24D', .5))), g('hrt', hrt)))
    # fallen flowers on the ground, shown at the end
    a.add(g('fallen', *(at(x, y, F, s=s, r=q) for x, y, s, q in ((150, 688, .6, 20), (186, 702, .7, 80), (232, 690, .55, -30), (262, 716, .7, 120), (170, 736, .75, -60), (214, 748, .85, 40), (248, 778, .9, 10), (140, 786, 1, 95), (36, 756, .8, 15), (352, 760, .85, -40)))))
    a.save(OUT + 'scene.svg')

def spray(a, F, P, B, seeds, L):   # one hanging bunch: ferns behind, flowers, buds
    o = ''.join(at(0, 0, L, s=1.5, r=d) for d in (118, 150, 182, 214, 246))
    o += ''.join(at(x, y, line('M0 0Q2-8 0-16', '#5E8F5A', 1.4) + ell(0, 3, 4.6, 6.5, B), r=q) for x, y, q in ((-30, 58, 30), (6, 70, 0), (34, 54, -30)))
    return o + ''.join(at(x, y, P if p else F, s=s, r=q) for x, y, s, q, p in seeds)
def cover():
    a = Art(400, 480, seed=5); r = a.rng; lit = [[], [], []]
    a.add(rect(0, 0, 400, 480, a.lin(('#FFE4D5', 0), ('#FFF1E6', .5), ('#FFFFFF', .93), ('#FFFFFF', 1))))
    a.add(circ(214, 236, 210, a.rad(('#FFFFFF', 0, 1), ('#FFF3DF', .5, .7), ('#FFF3DF', 1, 0))), at(328, 172, cloud(80, '#fff', .9)), at(60, 232, cloud(70, '#fff', .8)))
    a.add(path('M0 356Q60 316 120 338Q190 304 260 336Q330 306 400 346V430H0Z', '#F3C9BA', o=.8))
    a.add(town(a, 412, lit), *(''.join(l) for l in lit), *(at(x, 415, bush(a, w, c)) for x, w, c in ((10, 60, '#5B9C78'), (152, 50, '#4A8C69'), (232, 54, '#5B9C78'), (392, 60, '#4A8C69'))))
    a.add(path('M0 408Q200 394 400 408V480H0Z', a.lin(('#B9D8AE', 0), ('#DCEBD3', .45), ('#FFFFFF', .92), ('#FFFFFF', 1))))
    a.add(at(82, 432, tent(a, 118, 100)), at(330, 436, bench(a), s=.8))
    # the bough
    bark = a.lin('#8A553E', '#5A3022')
    a.add(path('M400 26Q310 30 246 50Q150 76 40 62L-4 70V56L40 52Q140 60 232 36Q310 8 400 0Z', bark), path('M246 46Q206 74 196 112L190 110Q196 70 232 38Z', bark))
    F, P, L = gul(a, 24), gul(a, 24, True), fern(a, 50); B = a.lin('#7DB37A', '#E0503F')
    def bunch(k): return [(x + r.uniform(-3, 3), y + r.uniform(-3, 3), round(r.uniform(.85, 1.1), 2), r.uniform(-60, 60), 0) for x, y in ((-34, 8), (0, -4), (34, 8), (-22, 34), (18, 34), (-2, 18), (0, 54))[:k]]
    for i in range(12): a.add(at(20 + i * 34, 60 - i * 3.4, L, s=1.15, r=(160 if i % 2 else 205) + r.uniform(-14, 14)))
    a.add(*(at(x, y, spray(a, F, P, B, bunch(k), L), s=s) for x, y, k, s in ((18, 74, 7, 1), (100, 70, 7, .82), (300, 42, 7, .86), (380, 36, 7, 1.12))))
    a.add(*(at(20 + i * 42, 40 - i * 3 + r.uniform(-14, 6), F, s=round(r.uniform(.7, 1), 2), r=r.uniform(-60, 60)) for i in range(10)))
    # a drop-shaped card on a thread, with the heart of cream petals
    d = drop_d(1, R=78, H=78, cx=0, cy=88); n = 26
    rim = ''.join(at(x * .9, 88 + (y - 88) * .92, gul(a, 12), s=.8, r=r.uniform(-60, 60)) for x, y in (drop(2 * math.pi * (i + .5) / n, R=78, H=78, cx=0, cy=88) for i in range(n)))
    a.add(at(196, 104, line('M0-4Q3 8 0 22', '#B98B5E', 1.6) + at(5, 10, path(d, '#8C3F3A', o=.16)) + path(d, a.lin('#EE4A42', '#B81826', a=60)) + rim + at(0, 108, heart(27, '#FFF8EC') + heart(18, 'none', stroke='#E9604E', sw=1.4, dash='3 3'))))
    a.add(*(at(x, y, F, s=s, r=q) for x, y, s, q in ((176, 446, .42, 30), (232, 440, .36, 80), (272, 452, .45, -30))))
    a.save(OUT + 'cover.svg')
def divider():
    a = Art(240, 40, seed=3); L = fern(a, 40); F = gul(a, 15)
    a.add(*(line(f'M{120+s*34} 22Q{120+s*70} {14} {120+s*108} 22', '#2C6E50', 1.3) for s in (-1, 1)), *(at(120 + s * 14, 23, L, s=.8, r=s * 84) for s in (-1, 1)), at(98, 22, F, s=.72, r=-30), at(142, 22, F, s=.72, r=30), at(120, 21, F, s=1.1), *(at(120 + s * 112, 22, heart(4, RED)) for s in (-1, 1))); a.save(OUT + 'divider.svg')
os.makedirs(OUT, exist_ok=True); scene(); cover(); divider()
