"""Engagement (engagement-001): a cut-paper light box in blush clay and olive; two paper birds untie the bow on the ring box."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/engagement-001/assets/')
CLAY = ['#A5533C', '#BF7359', '#D4937C', '#E6B5A2', '#F3D3C5']; OL = ('#8F9665', '#717A48', '#535C32', '#3C4424')
def sheet(d, f, dep=3, dx=1.2, dy=2.2, edge=.35, **k):   # one sheet of paper: soft stacked shadow, then the sheet with a lit edge
    return ''.join(path(d, '#3A1A10', o=.09, t=f'translate({R(dx*i*1.5)} {R(dy*i*1.5)})', **k) for i in range(dep, 0, -1)) + path(d, f, stroke='#fff', sw=.8, so=edge, **k)
def arch(w, top, bot, cx=200):   # an arch window with a gentle ogee tip
    r = w / 2; return f'M{cx-r} {bot}V{top+r*.95}C{cx-r} {top+r*.32} {cx-r*.42} {top+r*.2} {cx} {top}C{cx+r*.42} {top+r*.2} {cx+r} {top+r*.32} {cx+r} {top+r*.95}V{bot}Z'
def pleaf(a, l, w, c=(OL[0], OL[1])):   # a folded paper leaf: one half in light, one in shade
    return a.sym(path(f'M1.5 2.5C{-w+1.5} {-l*.3} {-w*.7} {-l*.8} 1.5 {-l+2.5}C{w*.8} {-l*.8} {w+1.5} {-l*.3} 1.5 2.5Z', '#3A1A10', o=.16) + path(f'M0 0C{-w} {-l*.3} {-w*.7} {-l*.8} 0 {-l}Z', c[0]) + path(f'M0 0C{w} {-l*.3} {w*.7} {-l*.8} 0 {-l}Z', c[1]))
def branch(a, l=150, n=9, c=(OL[0], OL[1]), bend=.14, fruit=True):   # an olive branch growing up from (0,0)
    o = line(f'M0 0Q{l*bend} {-l*.5} 0 {-l}', c[1], 2)
    for i in range(n):
        t = .1 + .84 * i / n; x = 2 * t * (1 - t) * l * bend; y = -l * t; k = 1.05 - .45 * t
        o += ''.join(at(x, y, pleaf(a, 34, 6.4, c), s=k, r=s * (56 - 14 * t)) for s in (-1, 1))
        if fruit and i % 3 == 1: o += at(x + 7, y + 7, circ(1, 2, 4.6, '#3A1A10', o=.18) + circ(0, 0, 4.4, a.rad('#8C5A6B', '#4C2836', cx=.35, cy=.3)))
    return o + at(0, -l, pleaf(a, 34, 6.4, c), s=.62)
def dove(a, up=1.0):   # a paper bird flying to the right; beak tip at (52,-13)
    W = a.lin('#FFFFFF', '#F1DDD0', a=60); o = ''
    feather = lambda l, w, sh: path(f'M2 3C{-w+2} {-l*.35} {-w*.9} {-l*.85} 2 {-l+3}C{w} {-l*.8} {w+2} {-l*.3} 2 3Z', '#3A1A10', o=.13) + path(f'M0 0C{-w} {-l*.35} {-w*.9} {-l*.85} 0 {-l}C{w*.9} {-l*.8} {w} {-l*.3} 0 0Z', a.lin(sh[0], sh[1]), stroke='#fff', sw=.5, so=.8)
    o += ''.join(at(14, 0, feather(56 - 5 * i, 8, ('#EBCDBD', '#D9AF9B')), r=18 - 15 * i) for i in range(4))          # far wing
    o += ''.join(at(-26, 8, feather(42 - abs(i) * 3, 7.5, ('#FFF9F5', '#E7C9B9')), r=-104 + 13 * i) for i in (-2, 2, -1, 1, 0))   # tail
    body = 'M52 -13L40 -17.5C37 -25 27 -27 20 -20C8 -10 -8 -4 -34 6C-22 24 10 28 27 9C35 1 37 -7 41 -11Z'
    o += path(body, '#3A1A10', o=.16, t='translate(2 4)') + path(body, W) + path('M52 -13L40 -17.5L41 -11Z', '#C98A3C') + circ(32.5, -17, 1.9, '#3B2119') + path('M-34 6C-14 14 8 12 27 9C10 28 -22 24 -34 6Z', '#E3C3B2', o=.7)
    fan = ''.join(at(6, 2, feather(70 - 5.5 * i, 9.5, ('#FFFFFF', '#EBD0C2')), r=-8 - 15 * i) for i in range(6)) + ''.join(at(7, 3, feather(38 - 3 * i, 8, ('#FFFFFF', '#F5E3D9')), r=-2 - 17 * i) for i in range(5))
    return o + fan
def ribbon(p, c, w=11, turns=1.5, tail=False, ph=0):   # a flat satin ribbon along a cubic curve p=(x0,y0,…,x3,y3); it twists and shows its darker back
    N = 48; P = []
    for i in range(N + 1):
        t = i / N; u = 1 - t; b = (u**3, 3*u*u*t, 3*u*t*t, t**3); d = (-3*u*u, 3*u*u - 6*u*t, 6*u*t - 3*t*t, 3*t*t)
        x, y = (sum(b[k] * p[2*k+q] for k in range(4)) for q in (0, 1)); dx, dy = (sum(d[k] * p[2*k+q] for k in range(4)) for q in (0, 1)); n = math.hypot(dx, dy) or 1
        P.append((x, y, -dy / n, dx / n, math.cos(math.pi * turns * t + ph)))
    cut, o = [0] + [i for i in range(1, N + 1) if (P[i][4] > 0) != (P[i-1][4] > 0)] + [N], ''
    wd = lambda q: w * .5 * (.14 + .86 * abs(q[4])); al = []
    for a_, b_ in zip(cut, cut[1:]):
        seg = P[max(0, a_-1):b_+1]; L = [f'{q[0]+q[2]*wd(q):.1f} {q[1]+q[3]*wd(q):.1f}' for q in seg]; Rr = [f'{q[0]-q[2]*wd(q):.1f} {q[1]-q[3]*wd(q):.1f}' for q in seg]
        notch = f'L{seg[-1][0]-seg[-1][3]*-w*-.0:.1f} {seg[-1][1]:.1f}' if not tail else f'L{seg[-1][0]-seg[-1][3]*w*.6:.1f} {seg[-1][1]+seg[-1][2]*w*.6:.1f}'
        front = P[(a_ + b_) // 2][4] > 0; d_ = 'M' + 'L'.join(L) + (notch if b_ == N and tail else '') + 'L' + 'L'.join(Rr[::-1]) + 'Z'; al.append(d_)
        o += path(d_, c[0] if front else c[1]) + path('M' + 'L'.join(f'{q[0]+q[2]*wd(q)*.35:.1f} {q[1]+q[3]*wd(q)*.35:.1f}' for q in seg), 'none', stroke='#fff', sw=1.1, so=.35 if front else .12)
    return path(''.join(al), '#3A1A10', o=.15, t='translate(2.5 5)') + o
GR, RO = ('#8C9455', '#5D6636'), ('#D98B74', '#A34E3A')
def gem(a, w=34):   # a round brilliant seen from the side, table up; its point is at (0,0)
    h = w * .66; x = w / 2; c = h * .36; o = path(f'M{-x*.58} {-h}H{x*.58}L{x} {-h+c}L0 0L{-x} {-h+c}Z', '#E9F2F4')
    t = [(-x, -h + c), (-x * .5, -h + c), (0, -h + c), (x * .5, -h + c), (x, -h + c)]; u = [(-x * .58, -h), (-x * .2, -h), (x * .2, -h), (x * .58, -h)]
    tri = lambda *p, f: path('M' + 'L'.join(f'{q[0]:.1f} {q[1]:.1f}' for q in p) + 'Z', f)
    for i, f in enumerate(('#A9C6D2', '#FFFFFF', '#C9DEE5', '#8FB2C2')): o += tri(t[i], t[i + 1], (0, 0), f=f)
    for i, f in enumerate(('#FFFFFF', '#CFE2E8', '#FFFFFF')): o += tri(u[i], u[i + 1], t[i + 1], f=f)
    for i, f in enumerate(('#C3D9E2', '#EEF6F8', '#B4CFDA', '#DCEAEF')): o += tri(t[i], t[i + 1], u[min(i, 3)], f=f)
    return o + path(f'M{-x*.58} {-h}H{x*.58}L{x} {-h+c}L0 0L{-x} {-h+c}Z', 'none', stroke='#7FA0AE', sw=.7)
def solitaire(a, r=30):   # ring standing on (0,0), stone on top
    m = a.lin('#FBE3A6', '#C98F2E', '#8C5A14', '#F3CF7E', a=25); y = -r
    return circ(0, y, r, 'none', stroke=m, sw=r * .17) + circ(0, y, r * 1.07, 'none', stroke='#FFF3CF', sw=.9, so=.9) + path(f'M{-r*.3} {y-r*.95}L{-r*.4} {y-r*1.5}M{r*.3} {y-r*.95}L{r*.4} {y-r*1.5}M0 {y-r*.95}V{y-r*1.3}', 'none', stroke='#C98F2E', sw=r * .08, cap='round') + at(0, y - r * 1.0, gem(a, r * 1.2))
def lightbox(a, H, tops, bot, w0=344, step=38):
    o = rect(0, 0, 400, H, a.rad(('#FFF8F2', 0), ('#FBE7DC', .6), ('#F3D3C5', 1), cy=.55, r=.7))
    for i in range(len(tops) - 1, -1, -1):
        o += sheet(f'M-20 -20H420V{H+20}H-20Z' + arch(w0 - step * i, tops[i], bot + 40), a.lin(CLAY[i], CLAY[min(4, i)]), 4, 0, 3.2, rule='evenodd')
    return o
def ground(a, y, H, cols=(OL[0], OL[1], OL[2])):
    return ''.join(sheet(f'M-10 {y+dy}Q{90+s} {y+dy-am} 200 {y+dy+4}T410 {y+dy-6}V{H+10}H-10Z', f, 3, 0, -1.8) for dy, am, s, f in ((0, 26, 0, cols[0]), (34, 22, 60, cols[1]), (76, 16, -20, cols[2])))
def flower(a, r=15, c=('#FFF6F0', '#F0C6B5')): return a.sym(circ(2, 4, r * .8, '#3A1A10', o=.12) + ring(6, 0, petal(r, r * .46, a.lin(c[0], c[1], a=270), stroke='#fff', sw=.5)) + ring(6, 0, petal(r * .6, r * .3, c[0], stroke=c[1], sw=.5), 30) + circ(0, 0, r * .17, '#C98A3C') + ring(7, r * .24, circ(0, 0, r * .045, '#8C5A14')))
def scene():
    a = Art(400, 820)
    a.add(lightbox(a, 820, (222, 246, 272, 298), 760), g('sunp', at(200, 452, circ(0, 3, 74, '#A5533C', o=.12) + circ(0, 0, 73, '#FFFCF8'))))
    emb = lambda x, y, r, sx: at(x, y, g('', branch(a, 190, 10, ('#B05E46', '#99492F'), .2, False), o=.75), r=r, sx=sx)
    a.add(emb(-6, 232, 52, 1), emb(406, 232, -52, -1))
    a.add(at(52, 600, branch(a, 250, 13, bend=.12), r=4), at(348, 600, branch(a, 250, 13, bend=-.12), r=-4))
    a.add(ground(a, 596, 820))
    # the box: open lid (hidden), ring, body, closed lid
    lin_ = a.lin('#8E3F2C', '#6B2A1B'); cream = a.lin('#FFFAF5', '#EBD3C5')
    a.add(g('beam', path('M150 566L70 300H330L250 566Z', a.lin(('#FFF6DC', 0, 0), ('#FFF1CB', 1, .85)))))
    a.add(at(200, 660, shadow(96, 13, .3, '#1D2210')))
    a.add(g('lidup', sheet('M130 568L142 500Q200 488 258 500L270 568Z', cream, 2) + path('M141 562L151 508Q200 498 249 508L259 562Z', a.lin('#A5533C', '#7A3322')) + line('M160 556L166 514M182 556L184 508M200 556V506M218 556L216 508M240 556L234 514', '#C97A62', 1, o=.5)))
    a.add(path('M130 570H270L262 582H138Z', lin_), g('ringup', at(200, 588, glow(a, 74, '#FFF1C4', .7) + solitaire(a, 31))))
    a.add(sheet('M134 574H266V652Q266 658 260 658H140Q134 658 134 652Z', cream, 3), rect(192, 574, 8, 84, GR[1]), rect(200, 574, 8, 84, RO[1]), rect(192, 574, 5, 84, GR[0]), rect(203, 574, 5, 84, RO[0]), line('M134 578H266', '#C9A08D', 1.2, o=.6))
    a.add(g('lid', sheet('M127 556Q127 550 133 550H267Q273 550 273 556V580H127Z', a.lin('#FFFFFF', '#F1DDD0'), 3), rect(192, 550, 8, 30, GR[0]), rect(200, 550, 8, 30, RO[0])))
    # the bow, half from each family
    a.add(g('tails', ribbon((197, 552, 184, 580, 186, 600, 166, 632), GR, 12, .6, True), ribbon((203, 552, 214, 584, 214, 606, 236, 638), RO, 12, .6, True)))
    loop = lambda c, s: at(200, 550, path('M0 0C-14 -34 -62 -40 -66 -12C-68 12 -22 12 0 0Z', '#3A1A10', o=.14, t='translate(2 5)') + path('M0 0C-14 -34 -62 -40 -66 -12C-68 12 -22 12 0 0Z', a.lin(*c, a=80)) + path('M-6 -1C-20 -20 -48 -26 -54 -10C-52 2 -24 4 -6 -1Z', c[1], o=.75), sx=s)
    a.add(g('bird bl', ribbon((144, 338, 118, 420, 226, 452, 197, 548), GR, 12, 2.6), at(92, 351, dove(a))), g('bird br', ribbon((256, 338, 282, 420, 174, 452, 203, 548), RO, 12, 2.6), at(308, 351, dove(a), sx=-1)))
    a.add(g('loop la', loop(GR, 1)), g('loop lb', loop(RO, -1)), g('knot', path('M190 541Q200 536 210 541L212 558Q200 564 188 558Z', a.lin(GR[0], (GR[1], .5), (RO[1], .5), RO[0], a=0), stroke='#3A1A10', sw=.6, so=.3)))
    for x, y, s, r in ((40, 700, 1.35, -14), (78, 742, 1.05, 12), (14, 764, 1.2, 0), (356, 694, 1.3, 14), (322, 738, 1, -10), (388, 758, 1.25, 4), (128, 790, 1.2, 6), (276, 792, 1.15, -8), (200, 806, 1.3, 0), (50, 806, 1.1, 0), (350, 806, 1.1, 0)): a.add(at(x, y, flower(a, 22), s=s, r=r))
    for x, y, r in ((110, 760, -50), (290, 756, 48), (60, 690, 24), (338, 680, -24), (6, 720, -10), (394, 712, 12), (160, 800, -40), (240, 800, 40), (96, 800, -20), (310, 800, 24)): a.add(at(x, y, pleaf(a, 46, 9, (OL[1], OL[3])), r=r))
    a.save(OUT + 'scene.svg')
def cover():
    a = Art(400, 480, 3)
    a.add(lightbox(a, 480, (34, 60, 88, 116), 470, 372, 42), at(200, 236, circ(0, 3, 96, '#A5533C', o=.12) + circ(0, 0, 95, '#FFFCF8')))
    a.add(at(40, 420, branch(a, 290, 15, bend=.14), r=2), at(360, 420, branch(a, 290, 15, bend=-.14), r=-2), ground(a, 402, 480))
    a.add(ribbon((156, 197, 150, 240, 196, 226, 199, 254), GR, 9, 1.6), ribbon((244, 197, 250, 240, 204, 226, 201, 254), RO, 9, 1.6), at(200, 344, glow(a, 80, '#FFE9B0', .7) + solitaire(a, 33)))
    a.add(path('M200 256c-12-18-36-16-34-4c2 9 22 9 34 4z', a.lin(*GR)) + path('M200 256c12-18 36-16 34-4c-2 9-22 9-34 4z', a.lin(*RO)) + circ(200, 255, 5, RO[1]), at(102, 212, dove(a), s=1.05), at(298, 212, dove(a), sx=-1, s=1.05))
    for x, y, s in ((40, 398, 1.3), (82, 426, 1), (360, 396, 1.3), (318, 426, 1), (128, 440, .8), (274, 440, .8)): a.add(at(x, y, flower(a, 20), s=s))
    a.save(OUT + 'cover.svg')
def divider():
    a = Art(220, 44); a.add(at(96, 24, branch(a, 70, 6, bend=.05, fruit=False), r=-90), at(124, 24, branch(a, 70, 6, bend=-.05, fruit=False), r=90), at(110, 24, flower(a, 15))); a.save(OUT + 'divider.svg')
scene(); cover(); divider()
