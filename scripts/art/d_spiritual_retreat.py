"""Spiritual retreat (spiritual-retreat-001): a breath circle over the young Ganga; the mist leaves the mountains as the guest breathes in."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/spiritual-retreat-001/assets/')
def jag(a, p, q, d, n=4):   # a rough mountain edge from p to q (midpoint displacement)
    if n == 0: return [q]
    m = ((p[0] + q[0]) / 2 + a.rng.uniform(-d, d) * .3, (p[1] + q[1]) / 2 + a.rng.uniform(-d, d)); return jag(a, p, m, d / 2, n - 1) + jag(a, m, q, d / 2, n - 1)
P = lambda pts: 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)
def snow(a, pts, base, light, dark, rock):   # pts: valley, peak, valley, peak … ; sun from the left, so right faces are in shade
    edge = [pts[0]]; faces = ''
    for i in range(len(pts) - 1):
        seg = jag(a, pts[i], pts[i + 1], 9); edge += seg
        if i % 2:   # going down from a peak: the shaded face, with ribs of rock
            px, py = pts[i]; h = base - py; inner = jag(a, (px + 4, base), (px, py), 15, 4)
            faces += path(P([(px, py)] + seg + [(pts[i + 1][0] + 12, base), (px + 4, base)] + inner) + 'Z', dark)
            for k in range(5):
                x0, y0 = px - 4 - k * 9, py + h * (.16 + .13 * k); faces += path(P([(x0, y0)] + jag(a, (x0, y0), (x0 - h * .13, y0 + h * .3), 5, 2) + jag(a, (x0 - h * .13, y0 + h * .3), (x0 + 5, y0 + h * .12), 4, 2)) + 'Z', rock, o=.4)
                x1, y1 = px + 8 + k * 9, py + h * (.2 + .13 * k); faces += path(P([(x1, y1)] + jag(a, (x1, y1), (x1 + h * .15, y1 + h * .3), 5, 2) + jag(a, (x1 + h * .15, y1 + h * .3), (x1 - 3, y1 + h * .12), 4, 2)) + 'Z', light, o=.42)
    return path(P(edge) + f'L{pts[-1][0]} {base}L{pts[0][0]} {base}Z', light) + faces
def slope(a, pts, c, base): e = [pts[0]]; [e.extend(jag(a, pts[i], pts[i + 1], 5, 4)) for i in range(len(pts) - 1)]; return path(P(e) + f'V{base}H{pts[0][0]}Z', c)
def deodar(c, c2, h=30): return rect(-.9, -h * .12, 1.8, h * .12, '#6F7F6C') + ''.join(path(f'M0 {-h*(1-.17*k)}Q{-h*.05*(k+1)} {-h*(.86-.17*k)} {-h*.062*(k+1.4)} {-h*(.72-.165*k)}Q0 {-h*(.78-.165*k)} {h*.062*(k+1.4)} {-h*(.72-.165*k)}Q{h*.05*(k+1)} {-h*(.86-.17*k)} 0 {-h*(1-.17*k)}Z', c if k % 2 else c2) for k in (3, 2, 1, 0))
def wood(a, line_, c, c2, n, lo=16, hi=30):   # a row of deodars along (x0,y0)-(x1,y1)
    x0, y0, x1, y1 = line_; out = ''; art = a.sym(deodar(c, c2))
    for t in sorted(a.rng.random() for _ in range(n)): out += at(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + a.rng.uniform(-3, 7), art, s=a.rng.uniform(lo, hi) / 30)
    return out
def mist(a, w, h, o=.95): return ''.join(ell(x * w, y * h, rx * w, ry * h, a.rad(('#F6F8F5', 0, o), ('#F1F5F2', .5, o * .72), ('#EDF3F1', 1, 0))) for x, y, rx, ry in ((0, 0, .5, .5), (-.24, .1, .34, .42), (.26, -.08, .36, .44), (.05, .2, .5, .34)))
def bowl(a, w=54):   # hammered singing bowl on a ring cushion, with its striker
    b = a.lin('#6F5330', '#D9B878', '#F1DBA6', '#A8813F', '#5E4526', a=0); dots = ''.join(circ(-w * .4 + (i % 9) * w * .1, -w * (.17 + .1 * (i // 9)), w * .018, '#7A5B30', o=.5) for i in range(18))
    return shadow(w * .66, o=.3) + ell(0, -w * .05, w * .44, w * .11, a.lin('#4F7A86', '#2F5561')) + path(f'M{-w*.5} {-w*.42}C{-w*.5} {-w*.1} {-w*.26} {-w*.05} 0 {-w*.05}C{w*.26} {-w*.05} {w*.5} {-w*.1} {w*.5} {-w*.42}Z', b) + dots + ell(0, -w * .42, w * .5, w * .1, '#8A6A3A') + ell(0, -w * .41, w * .43, w * .075, '#4F3A22') + line(f'M{w*.1} {-w*.44}L{w*.82} {-w*.62}', '#7A4E2C', w * .085) + line(f'M{w*.1} {-w*.44}L{w*.3} {-w*.49}', '#A5483A', w * .11)
def lota(a, h=38): m = a.lin('#7A4A28', '#D99A66', '#F3C79C', '#A8663C', '#6B3F22', a=0); return shadow(h * .42, o=.3) + path(f'M{-h*.2} 0H{h*.2}C{h*.62} {-h*.16} {h*.52} {-h*.62} {h*.2} {-h*.7}Q{h*.18} {-h*.82} {h*.34} {-h*.94}H{-h*.34}Q{-h*.18} {-h*.82} {-h*.2} {-h*.7}C{-h*.52} {-h*.62} {-h*.62} {-h*.16} {-h*.2} 0Z', m) + ell(0, -h * .94, h * .34, h * .055, '#5E3A20') + line(f'M{-h*.44} {-h*.36}Q0 {-h*.26} {h*.44} {-h*.36}', '#7A4A28', 1, o=.7)
def cairn(a, s=1):   # river stones, one on another
    o = shadow(34 * s, 6 * s, .28); y = 0
    for w, h, c, d in ((60, 21, '#8C9A98', '#5E6E6F'), (45, 17, '#B9C0B8', '#7F8C88'), (33, 14, '#7E9095', '#536469'), (21, 11, '#D3D3C6', '#969D93'), (11, 7, '#A9B5B2', '#74827F')): o += ell((w % 7 - 3) * s, y - h * s / 2, w * s / 2, h * s / 2, a.lin(c, d, a=70)) + line(f'M{-w*.28*s} {y-h*s*.78}Q0 {y-h*s*.98} {w*.18*s} {y-h*s*.86}', '#fff', 1, o=.4); y -= (h - 1.5) * s
    return o
def jhula(a, x0, x1, y):   # the hanging footbridge
    s = (x1 - x0); t0, t1, top = x0 + 30, x1 - 30, y - 44; c = '#5C6B6A'; o = ''
    f = lambda t: top + (y - 5 - top) * 4 * t * (1 - t)
    o += path(f'M{x0-20} {y-2}L{t0} {top}Q{(t0+t1)/2} {2*(y-5)-top} {t1} {top}L{x1+20} {y-2}', 'none', stroke=c, sw=1.5) + ''.join(line(f'M{t0+(t1-t0)*i/26:.1f} {f(i/26):.1f}V{y}', c, .6, o=.8) for i in range(1, 26))
    o += rect(x0 - 20, y - 1, s + 40, 3.4, '#6B7876') + rect(x0 - 20, y + 2.4, s + 40, 1.2, '#46524F')
    for t in (t0, t1): o += path(f'M{t-5} {y+22}V{top-2}h10V{y+22}h-3V{top+16}q-2-4-4 0V{y+22}Z', '#D8D3C4') + rect(t - 6.5, top - 5, 13, 4, '#B8AE98') + path(f'M{t+1.5} {top-1}h3.5V{y+20}h-3.5Z', '#8F9186', o=.5)
    return o
def ashram(a):   # white-washed houses, a small temple and the ghat; stands on (0,0), about 150 wide
    w, sh, roof = a.lin('#FBF7EC', '#E4DDCB'), '#C9C2B0', '#B77B5C'; o = at(98, -30, shikhara(a, 74, ('#F6EBD6', '#C8B08C'), '#E08A3C'))
    for x, y, ww, h in ((0, -28, 46, 44), (40, -30, 40, 30), (118, -22, 38, 32)):
        o += rect(x, y - h, ww, h, w) + rect(x + ww * .72, y - h, ww * .28, h, sh, o=.55) + path(f'M{x-4} {y-h}L{x+5} {y-h-9}H{x+ww-5}L{x+ww+4} {y-h}Z', roof) + ''.join(path(f'M{x+6+i*11} {y-6}v-10q3-5 6 0v10Z', '#6E8C90') for i in range(int((ww - 8) / 11))) + (''.join(rect(x + 6 + i * 11, y - h + 6, 6, 8, '#87A3A5') for i in range(3)) if h > 40 else '')
    return o + ''.join(rect(-14 - i * 7, -30 + i * 6, 176 + i * 12, 6.4, a.lin('#F1E9D8', '#BDB6A4')) for i in range(6))
def ripple(cx, cy, rx, n, c='#fff', step=1.36, o=.6): return ''.join(ell(cx, cy, rx * step ** i, rx * .2 * step ** i, 'none', stroke=c, sw=1.4 - .12 * i, so=round(o * (1 - i / (n + 1)), 2)) for i in range(n))
def rays(a, y0, y1, n, spread, c='#fff'): r = a.rng; return ''.join(line(f'M{(x:=200+(r.uniform(-1,1))*spread*(.25+.9*t)):.1f} {(y:=y0+(y1-y0)*t):.1f}h{(6+34*t)*r.uniform(.5,1.2):.1f}', c, .8 + t, o=round(r.uniform(.2, .6), 2)) for t in [((i + .5) / n) for i in range(n)])
def birds(c='#4F6A70'): return ''.join(at(x, y, line('M-6-2Q-3-5 0 0Q3-5 6-2', c, 1.3), s=s) for x, y, s in ((0, 0, 1), (17, -8, .8), (29, 3, .7), (-16, -9, .7), (42, -7, .6)))
def scene(a):
    a.add(rect(0, 0, 400, 820, a.lin(('#9FBCC6', 0), ('#C3D3D2', .22), ('#F1DCC3', .43), ('#F6E9D6', .6), ('#DCE5DF', 1))))
    a.add(g('rt-sun', at(142, 344, glow(a, 150, '#FFE2B0', .95) + circ(0, 0, 25, a.rad('#FFFDF3', '#FFE3AE')))))
    a.add(snow(a, [(-20, 470), (28, 366), (70, 414), (120, 338), (168, 402), (222, 292), (276, 392), (318, 348), (352, 402), (424, 352), (450, 450)], 520, '#F7F7F1', '#A9BFC9', '#7F98A4'))
    a.add(rect(0, 300, 400, 230, a.lin(('#E9EEE9', 0, 0), ('#E3EBE6', 1, .85))))
    a.add(slope(a, [(-10, 440), (60, 452), (130, 486), (196, 520), (262, 486), (330, 446), (410, 420)], a.lin('#9DB7B1', '#B9CBC2'), 620))
    a.add(slope(a, [(-10, 474), (50, 476), (120, 512), (186, 540), (200, 560)], '#7E9F90', 640), wood(a, (0, 482, 178, 540), '#6F9382', '#648876', 34, 14, 24), slope(a, [(204, 556), (236, 526), (300, 492), (410, 456)], '#769888', 640), wood(a, (232, 532, 404, 470), '#6A8E7C', '#5E8271', 36, 14, 26))
    a.add(path('M196 538C188 556 250 566 232 590C206 622 60 640 -10 690V830H410V650C340 628 262 606 262 584C262 562 206 554 208 538Z', a.lin('#EFE3CF', '#A9C7CB', '#6F9DA9', '#4C7F8E')))
    a.add(path('M196 540C194 556 246 566 238 588C226 616 150 640 110 700L190 700C196 640 250 612 250 586C250 566 206 556 204 540Z', '#FFF6E2', o=.42))
    a.add(slope(a, [(-10, 560), (60, 556), (130, 566), (196, 584), (214, 592)], '#5F8570', 612), wood(a, (0, 566, 60, 562), '#547A66', '#4A6F5C', 9, 30, 44), path('M-10 596Q120 596 222 590Q180 622 -10 672Z', '#88A08A'))
    a.add(at(16, 636, ashram(a)), path('M-14 640Q90 650 188 634Q100 664 -14 690Z', '#C8C4B4', o=.8))
    a.add(slope(a, [(258, 596), (300, 580), (350, 556), (410, 538)], '#54795F', 597), wood(a, (296, 588, 408, 558), '#4C7159', '#41654F', 14, 32, 54), path('M258 594Q330 596 410 588V660Q330 632 258 594Z', '#7F9A82'))
    a.add(jhula(a, 150, 330, 566), rays(a, 610, 740, 26, 150))
    for x, y, s in ((300, 648, 1), (330, 660, 1.5), (268, 640, .7), (372, 676, 1.8)): a.add(at(x, y, ell(0, 3, 15, 4, '#2F5561', o=.35) + path('M-14 2C-15-7-5-11 3-9C12-8 16-2 14 2Q0 7-14 2Z', a.lin('#C9CEC4', '#7C8B88')), s=s))
    # the stone ghat in front
    a.add(path('M-10 700L410 684V830H-10Z', a.lin('#D9D5C6', '#A8A694')), path('M-10 700L410 684V692L-10 709Z', '#F2EEE0'), path('M-10 764L410 754V830H-10Z', a.lin('#C4C1B0', '#8E8E7E')), path('M-10 764L410 754V760L-10 771Z', '#EDE8D8'), *(line(f'M{x} {707-x*.04}L{x-6} {763-x*.024}', '#8F8E7D', 1, o=.5) for x in (60, 158, 262, 352)))
    a.add(path('M128 727L286 721L306 745L112 752Z', a.lin('#6E9484', '#4F7767')), path('M128 727L286 721L287.500 723.500L126 729.500Z', '#A9C5B4'), path('M112 752L306 745V748L112 755.500Z', '#3D6153'), line('M126 733L294 727M118 747L302 740', '#CFE0D2', 1, o=.6))
    a.add(at(206, 734, bowl(a, 48)), at(66, 742, lota(a, 40)), at(346, 734, cairn(a, .82)))
    a.add(at(40, 398, g('rt-m rt-ml', mist(a, 420, 190))), at(350, 330, g('rt-m rt-mr', mist(a, 440, 170))), at(80, 520, g('rt-m rt-ml rt-m2', mist(a, 460, 150))), at(330, 480, g('rt-m rt-mr rt-m2', mist(a, 480, 200))), at(200, 606, g('rt-m rt-md', mist(a, 520, 110, .85))))
    a.add(at(286, 268, g('rt-birds', birds())))
    ringart = circ(0, 0, 118, a.rad(('#fff', 0, .62), ('#fff', .7, .34), ('#fff', 1, .1))) + circ(0, 0, 117, 'none', stroke='#fff', sw=2.6) + circ(0, 0, 96, 'none', stroke='#fff', sw=1.2, so=.75) + circ(0, 0, 73, 'none', stroke='#fff', sw=.9, so=.6)
    ticks = ''.join(line(f'M{pt(124,d)[0]:.1f} {pt(124,d)[1]:.1f}L{pt(129,d)[0]:.1f} {pt(129,d)[1]:.1f}', '#2F5F70', 1.6, o=.55) for d in range(0, 360, 15))
    a.add(at(200, 408, circ(0, 0, 126, 'none', stroke='#2F5F70', sw=.8, so=.28) + ticks), at(200, 408, g('rt-air', circ(0, 0, 128, '#fff', fo=0), g('rt-breath', ringart))), at(200, 408, g('rt-out', circ(0, 0, 118, 'none', stroke='#fff', sw=2))))
def cover(a):
    B = '#EEF3EF'; a.add(rect(0, 0, 400, 820, a.lin((B, 0), (B, .56), ('#F6E8D2', .7), ('#E4E9E2', 1))))
    a.add(at(286, 588, glow(a, 120, '#FFDFA8', .9) + circ(0, 0, 20, '#FFF7E0')))
    a.add(snow(a, [(-20, 640), (40, 588), (84, 622), (140, 566), (196, 624), (250, 594), (300, 628), (362, 580), (430, 630)], 690, '#FBFAF4', '#BACBD0', '#96ABB2'), rect(0, 560, 400, 130, a.lin(('#EEF3EF', 0, 0), ('#E6EDE8', 1, .9))))
    a.add(slope(a, [(-10, 630), (80, 648), (180, 668), (280, 652), (410, 628)], '#A9C0B6', 720), wood(a, (0, 640, 160, 668), '#8FAC9E', '#84A293', 26, 14, 26), wood(a, (240, 664, 400, 636), '#8FAC9E', '#84A293', 26, 14, 26))
    a.add(rect(0, 676, 400, 150, a.lin('#F3E6CF', '#A9C8CC', '#6D9CA8')), rect(0, 675, 400, 1.4, '#fff', o=.7), ''.join(ell(286 + math.sin(i * 2.4) * 5, 682 + i * i * .62, 17 + i * 2.6, 1.6 + i * .22, '#FFF4DA', o=round(.85 - .045 * i, 2)) for i in range(15)))
    a.add(ripple(132, 762, 46, 7, o=.85), at(132, 768, cairn(a, 1.25)), at(132, 772, ell(0, 0, 44, 5, '#3E6E7B', o=.35)), rays(a, 690, 812, 22, 170))
    a.add(at(330, 552, birds('#6F8A8E'), s=.9)); r = a.rng
    for i in range(26): x = r.uniform(334, 404); h = r.uniform(50, 118); a.add(line(f'M{x:.1f} 824Q{x-4:.1f} {824-h*.6:.1f} {x-r.uniform(4,22):.1f} {824-h:.1f}', r.choice(('#6F9382', '#4F7767', '#A9B98A')), r.uniform(1.2, 2.4)))
for n, f in (('scene', scene), ('cover', cover)): a = Art(400, 820, 11); f(a); a.save(OUT + n + '.svg')
a = Art(240, 40); a.add(*(ell(120, 24, 16 * 1.55 ** i, 3.4 * 1.55 ** i, 'none', stroke='#4F8293', sw=1.3, so=round(.9 - .17 * i, 2)) for i in range(5)), at(120, 26, cairn(a, .42))); a.save(OUT + 'divider.svg')
