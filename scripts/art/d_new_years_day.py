"""New Year's Day (new-years-day-001): the last page is torn off the wall calendar and the sun comes up on the first one."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/new-years-day-001/assets/')
FF = "'Red Hat Display','Avenir Next','Segoe UI',Arial,sans-serif"; CO = '#F2553F'
def text(x, y, t, size, f, w=800, sp=0): return f'<text x="{x}" y="{y}" font-family="{FF}" font-size="{size}" font-weight="{w}" letter-spacing="{sp}" text-anchor="middle" fill="{f}">{t}</text>'
def pine(a, h=80, c=('#4F9C92', '#2C6F6C')): return a.sym(rect(-h * .025, -h * .14, h * .05, h * .14, '#8A6248') + ''.join(path(f'M0 {-h*t}L{h*w} {-h*b}Q{h*w*.5} {-h*(b-.035)} 0 {-h*b}Q{-h*w*.5} {-h*(b-.035)} {-h*w} {-h*b}Z', c[0]) + path(f'M0 {-h*t}L{h*w} {-h*b}Q{h*w*.5} {-h*(b-.035)} 0 {-h*b}Z', c[1], o=.55) for t, b, w in ((.62, .1, .25), (.8, .32, .2), (1, .56, .14))))
def bird(s=1, c='#1F3A57'): return at(0, 0, line('M-11 -3Q-5 -9 0 0Q5 -9 11 -3', c, 2.2), s=s)
def rays(a, r1, r2, n=22): return ring(n, 0, path(f'M{-r1*.045} {-r1}L{-r2*.05} {-r2}H{r2*.05}L{r1*.045} {-r1}Z', a.lin(('#FFFFFF', 0, 0), ('#FFF3D6', 1, .85))))
def mug(a, s=1): c = a.lin('#FF8674', '#E8452F', a=0); return at(0, 0, g('steam', *(line(f'M{x} -56q6 -8 0 -16t2 -14', '#C9DCE4', 2.6, o=.9) for x in (-7, 6))) + path('M20 -36Q40 -38 38 -22Q35 -8 18 -10', stroke='#E8452F', sw=6) + path('M-22 -48H22V-10Q22 0 12 0H-12Q-22 0 -22 -10Z', c) + ell(0, -48, 22, 5, '#FFC3B6') + ell(0, -47.4, 18, 3.6, '#6B3B24') + line('M-15 -40V-12', '#fff', 3, o=.55), s=s)
def orange(a, r=13): return circ(0, -r, r, a.rad('#FFC65C', '#F08A1E', cx=.35, cy=.3, r=.8)) + at(1, -r * 1.94, leaf(-13, 4.5), r=70) + circ(0, -r * 1.95, 1.7, '#5B7A2A')
def sprout(a): return path('M-19 -26H19L15 0H-15Z', a.lin('#FFFFFF', '#CFE4EC', a=0), stroke='#B9D3DD', sw=1) + rect(-21, -31, 42, 7, '#EAF5F8', 2, stroke='#B9D3DD', sw=1) + line('M0 -30Q-1 -48 1 -58', '#3F8F73', 2.6) + at(0, -46, leaf(24, 8, '#6CBF93', '#2F8264'), r=-56) + at(1, -54, leaf(26, 9, '#6CBF93', '#2F8264'), r=46)
def hat(a): return at(0, 0, path('M-19 0L0 -46L19 0Q0 8 -19 0Z', a.lin('#33457A', '#1F2A52', a=0)) + ''.join(circ(x, y, 2.4, '#FFD27A') for x, y in ((-7, -8), (5, -14), (-1, -26), (9, -3))) + circ(0, -47, 5, '#FFD27A'), r=74)
def land(a, x0, x1, hz, bot, k=1, sunx=None):   # frosty hills, pines and an untouched path running up to the horizon
    w = x1 - x0; cx = (x0 + x1) / 2 if sunx is None else sunx; X = lambda t: x0 + w * t; o = ''
    o += path(f'M{x0} {hz+4}Q{X(.14)} {hz-34*k} {X(.32)} {hz-8*k}T{X(.62)} {hz-10*k}T{x1} {hz-26*k}V{bot}H{x0}Z', '#BFE3EA') + path(f'M{x0} {hz+18*k}Q{X(.2)} {hz-6*k} {X(.45)} {hz+12*k}T{x1} {hz+4*k}V{bot}H{x0}Z', '#93CDD3')
    return o + path(f'M{x0} {hz+34*k}Q{X(.3)} {hz+14*k} {X(.55)} {hz+26*k}T{x1} {hz+22*k}V{bot}H{x0}Z', a.lin('#D9F1EA', '#F4FCFA'))
def trail(a, cx, y0, y1, k=1): return path(f'M{cx-3*k} {y0}C{cx+44*k} {y0+(y1-y0)*.2:.0f} {cx-62*k} {y0+(y1-y0)*.42:.0f} {cx-58*k} {y1}H{cx+70*k}C{cx+40*k} {y0+(y1-y0)*.5:.0f} {cx+72*k} {y0+(y1-y0)*.22:.0f} {cx+4*k} {y0}Z', a.lin('#FFD9C6', '#FFF6EF')) + line(f'M{cx+4*k} {y0}C{cx+72*k} {y0+(y1-y0)*.22:.0f} {cx+40*k} {y0+(y1-y0)*.5:.0f} {cx+70*k} {y1}', '#F6B9A2', 1.6, o=.8)
def scene():
    a = Art(400, 820, 12); x0, x1, y0, y1 = 74, 326, 226, 612; q = a.rng
    a.add(rect(0, 0, 400, 820, a.lin('#EAF3F8', '#F7FBFD')), g('morn', rect(0, 0, 400, 820, a.lin('#FFF4EC', '#FFE3D6')), path('M-10 560L250 -10H410V170L60 820H-10Z', '#FFFFFF', o=.65), path('M-10 250L120 -10H190L-10 420Z', '#FFFFFF', o=.5)))
    a.add(path(f'M{x0+10} {y0}H{x1+18}V{y1+16}H{x0+14}Z', '#5B7C93', o=.22))
    for i in (3, 2, 1): a.add(rect(x0 + i * 1.5, y0 + i * 3, x1 - x0, y1 - y0, '#FFFFFF', 3, stroke='#D3E1E8', sw=1))
    cl = a.clip(rect(x0, y0, x1 - x0, y1 - y0, '#fff', 3)); hz = 474
    a.add(f'<g clip-path="{cl}">', rect(x0, y0, x1 - x0, y1 - y0, a.lin(('#FFFDFB', 0), ('#FFE9DC', .4), ('#FFC7B0', .68))), g('ray', at(200, hz, rays(a, 60, 240))), g('sol', at(200, hz - 8, glow(a, 120, '#FFB38A', .9) + circ(0, 0, 50, a.lin('#FF8A6B', CO)))), text(200, 268, 'JANUARY', 19, '#C23A27', 800, 6), text(200, 398, '1', 150, '#1F3A57', 800), land(a, x0, x1, hz, y1, .8), trail(a, 200, hz + 22, y1 + 2, .9))
    for x, y, h in ((92, 520, 66), (116, 534, 84), (298, 512, 62), (312, 532, 92), (270, 512, 40), (140, 514, 38)): a.add(at(x, y, pine(a, h)))
    a.add('</g>', rect(x0, y0, x1 - x0, y1 - y0, 'none', 3, stroke='#D3E1E8', sw=1))
    a.add(g('flock', *(at(x, y, bird(s)) for x, y, s in ((128, 432, .8), (150, 416, 1), (262, 424, .9)))))
    # the last page of the old year: night, a few stars, 31
    jag = ''.join(f'L{x} {y0+20+(5 if i%2 else -1)+q.uniform(-2,2):.1f}' for i, x in enumerate(range(x0 + 6, x1, 7)))
    pg = f'M{x0} {y0+20}{jag}L{x1} {y0+20}V{y1-34}L{x1-34} {y1}H{x0+3}Q{x0} {y1} {x0} {y1-3}Z'
    a.add(g('old', path(pg, '#5B7C93', o=.25, t='translate(4 7)'), path(pg, a.lin('#33457A', '#1F2A52', '#17203F')), *(circ(q.uniform(x0 + 14, x1 - 14), q.uniform(y0 + 40, y1 - 60), q.choice((1, 1.4, 2)), '#FFE9BE', o=round(q.uniform(.4, .95), 2)) for _ in range(38)),
        text(203, 294, 'DECEMBER', 19, '#FFD9A0', 800, 6), text(200, 452, '31', 168, '#FFFFFF', 800, -6),
        *(at(x, y, ring(12, 0, line(f'M0 {-r*.35:.0f}V{-r}', c, 2.2)) + ring(12, r + 5, circ(0, 0, 1.6, c), 15), r=8) for x, y, r, c in ((126, 540, 24, '#FF8674'), (258, 528, 30, '#FFD27A'))),
        path(f'M{x1} {y1-34}L{x1-34} {y1}Q{x1-30} {y1-26} {x1-38} {y1-38}Q{x1-18} {y1-30} {x1} {y1-34}Z', a.lin('#FFFFFF', '#B9C6DA'))))
    a.add(g('stub', path(f'M{x0} {y0-4}H{x1}V{y0+20}' + ''.join(f'L{x} {y0+20+(5 if i%2 else -1):.1f}' for i, x in enumerate(range(x1 - 6, x0, -7))) + f'L{x0} {y0+20}Z', '#1F2A52')))
    a.add(rect(x0 - 5, y0 - 15, x1 - x0 + 10, 24, a.lin('#FF7F6C', '#DB3F2B'), 4), rect(x0 - 3, y0 - 13, x1 - x0 + 6, 4, '#fff', 2, o=.35), *(circ(x, y0 - 3, 3.4, '#8E2416') + circ(x, y0 - 4, 2.4, '#F4F7F9') for x in (x0 + 18, x1 - 18)), line(f'M{x0+18} {y0-14}L200 {y0-31}L{x1-18} {y0-14}', '#B9694F', 1.8, o=.8), circ(200, y0 - 32, 4, '#8FA6B5'))
    # shelf, the morning after
    a.add(path('M0 716H400V730Q200 744 0 730Z', '#5B7C93', o=.16), rect(-5, 698, 410, 17, a.lin('#FFFFFF', '#D5E4EB')), rect(-5, 698, 410, 2, '#fff'))
    a.add(at(330, 699, ell(0, 0, 30, 4, '#5B7C93', o=.25)), at(326, 698, mug(a)), at(64, 698, sprout(a)), at(146, 696, hat(a)), at(248, 699, orange(a)), at(274, 699, orange(a, 11)))
    a.add(line('M176 696q10 -16 18 -2t16 0t14 -1', CO, 3.4), line('M182 712q6 18 -2 30t6 26', CO, 3), *(at(x, y, rect(-3, -1.5, 6, 3, c), r=r) for x, y, c, r in ((108, 696, '#FFC24A', 20), (214, 696, '#5FB6BD', -30), (30, 696, CO, 40), (290, 697, '#5FB6BD', 0))))
    a.save(OUT + 'scene.svg')
def cover(W, H, name):
    a = Art(W, H, 5); wide = W > 800; hz = 640 if wide else 628; sx = 380 if wide else 200; k = 1.9 if wide else 1.35
    a.add(rect(0, 0, W, H, a.lin(('#FFFFFF', 0), ('#FFF6F1', .4), ('#FFE1D3' if wide else '#FFD6C4', .74), ('#FFFFFF', 1))))
    a.add(at(sx, hz, f'<g opacity=".55">{rays(a, 80, 420 if wide else 210, 26)}</g>' + glow(a, 260 if wide else 130, '#FFB79A', .8) + circ(0, -6, 82 if wide else 52, a.lin('#FF9478', CO))))
    if wide: a.add(''.join(path(f'M{x} {y}q{w*.3} -9 {w*.5} -3t{w*.5} 3q{-w*.5} 6 {-w} 0Z', '#FFC9B4', o=.7) for x, y, w in ((70, 470, 190), (470, 420, 210), (560, 540, 170), (140, 300, 150))))
    a.add(land(a, 0, W, hz + 8, H, k), trail(a, sx, hz + 44 * (1.4 if wide else 1), H + 4, 1.7 if wide else 1.25))
    P = ((40, 726, 170), (104, 758, 200), (196, 716, 110), (560, 720, 130), (640, 752, 190), (730, 726, 120)) if wide else ((26, 694, 96), (62, 712, 120), (352, 690, 92), (384, 716, 134), (314, 680, 54), (102, 684, 54))
    a.add(*(at(x, y, pine(a, h)) for x, y, h in P))
    a.add(*(at(x, y, bird(s)) for x, y, s in (((250, 440, 1.7), (300, 410, 2.1), (520, 470, 1.6)) if wide else ((92, 586, .9), (112, 574, 1.1), (300, 582, 1)))))
    gx, gy, gs = (510, 800, 1.5) if wide else (278, 742, .92)   # an open gate beside the path
    gate = line('M0 0V-56M0 -48L52 -40M0 -14L50 -10M52 -42V-4M4 -16L50 -38', '#FFFFFF', 6) + line('M3 0V-54M54 -40V-4', '#9CC4CC', 1.4) + circ(0, -58, 4.5, CO)
    a.add(at(gx, gy, ell(26, 0, 36, 4, '#5B9AA0', o=.3) + gate, s=gs))
    a.add(rect(0, H - 70, W, 71, a.lin(('#FFFFFF', 0, 0), ('#FFFFFF', 1))))
    a.save(OUT + name)
scene(); cover(400, 820, 'cover.svg'); cover(1440, 900, 'wide.svg')
a = Art(240, 40); a.add(line('M8 30H92M148 30H232', '#93CDD3', 1.6), path('M98 30A22 22 0 0 1 142 30Z', CO), *(line('M%.1f %.1fL%.1f %.1f' % (120 + pt(27, d)[0], 30 + pt(27, d)[1], 120 + pt(1, d)[0] * 34, 30 + pt(1, d)[1] * (30 if d == 270 else 33)), CO, 2) for d in (195, 225, 270, 315, 345)), at(60, 24, bird(.7)), at(178, 22, bird(.8)), at(192, 26, bird(.6))); a.save(OUT + 'divider.svg')
