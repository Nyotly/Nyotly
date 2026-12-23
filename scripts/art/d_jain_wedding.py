"""Jain wedding (jain-wedding-001): a carved white marble ceiling rose, in the manner of the old marble halls of Mount Abu, on a vermilion
wall. Ring after ring lights while the guest holds. No Tirthankara image: only lotus, elephants, niches and garlands."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/jain-wedding-001/assets/')
HI, MID, LO, DK = '#FFFFFF', '#F8F1EA', '#E0D0C4', '#AC8C7C'
def ann(r1, r0, f, **k): return path(f'M{-r1} 0A{r1} {r1} 0 1 1 {r1} 0A{r1} {r1} 0 1 1 {-r1} 0ZM{-r0} 0A{r0} {r0} 0 1 0 {r0} 0A{r0} {r0} 0 1 0 {-r0} 0Z', f, **k)
def cp(a, l, w):   # a carved petal: shadow, body, ridge, lit edge
    return at(1.1, 1.8, petal(l, w, DK, o=.55)) + petal(l, w, a.lin(LO, MID, HI, a=270), stroke=LO, sw=.4) + petal(l * .7, w * .55, a.lin(HI, MID, a=270), stroke=LO, sw=.5) + line(f'M0 {-l*.08}V{-l*.62}', LO, .7)
def elephant(h=24):   # small relief elephant walking right, feet on (0,0)
    b = lambda c: path('M-15 0V-9C-18 -18 -11 -23 -2 -22C2 -26 11 -26 13 -19C15 -14 13 -10 15 -5Q16 -2 19 -4Q19 0 15 0Q11 -1 10.500 -7L8 -9V0H3.500V-7H-5V0H-9.500V-7H-10.500V0Z', c)
    return at(0, 0, at(1.2, 1.4, b(DK)) + b(HI) + path('M4 -21Q10 -19 8 -12Q3 -12 2.500 -17Z', MID, stroke=DK, sw=.7) + circ(11, -18, .9, DK) + path('M-9 -22L-8 -14Q-4 -12 0 -14L0 -22Z', '#C4452E') + line('M-9 -16Q-4 -13 0 -16', '#F2C46A', 1) + line('M12 -11Q15 -10 17 -12', HI, 1.4) + line('M-15 -14Q-18 -11 -17 -7', LO, 1.2), s=h / 24)
def rings(a, R=188):   # five carved rings around (0,0), outermost first; returns (class, art, outer r, inner r)
    k = R / 188; m = a.rad(HI, MID, LO, r=.6); out = []
    o = circ(4, 8, 189, '#3D0C08', o=.45) + circ(0, 0, 188, m) + ring(44, 172, at(0, 0, a.sym(path('M-10.500 0A10.500 12 0 0 1 10.500 0Z', MID, stroke=DK, sw=.8) + path('M-6 0A6 7 0 0 1 6 0Z', HI, stroke=LO, sw=.7)))) + ann(172, 156, MID) + ring(60, 164, circ(0, 0, 4.6, HI, stroke=DK, sw=.7)); out.append(('jw1', o, 190, 156))
    o = circ(0, 0, 156, DK) + circ(0, 0, 154, a.rad((MID, .6), (LO, 1))) + ring(20, 122, at(0, 0, a.sym(path(pointed(27, 29), HI, stroke=DK, sw=.8) + path(pointed(19, 23), '#B9A39C') + at(0, -1, cp(a, 18, 6)))), 9) + ring(20, 122, a.sym(rect(-4, -29, 8, 29, HI, 1, stroke=DK, sw=.6) + rect(-5.500, -31, 11, 4, MID) + rect(-5.500, -4, 11, 4, MID))); out.append(('jw2', o, 156, 122))
    o = circ(0, 0, 122, DK) + circ(0, 0, 120, a.rad((LO, .7), (MID, 1))) + ring(14, 88, a.sym(at(0, -2, elephant(25)))) + ann(90, 86, HI, stroke=DK, sw=.6); out.append(('jw3', o, 122, 87))
    o = circ(0, 0, 87, DK) + circ(0, 0, 85, LO) + ring(16, 42, a.sym(cp(a, 43, 10))) + ring(16, 66, a.sym(cp(a, 20, 6)), 11.25); out.append(('jw4', o, 87, 50))
    o = circ(2, 4, 51, '#6A4A44', o=.5) + circ(0, 0, 50, m) + ring(30, 46, circ(0, 0, 2.8, HI, stroke=DK, sw=.6)) + ring(12, 6, a.sym(cp(a, 36, 11))) + ring(12, 4, a.sym(cp(a, 26, 8)), 15) + ring(8, 1, a.sym(cp(a, 16, 6))) + circ(0, 0, 6, '#F2C46A', stroke='#A8701A', sw=1) + ring(6, 3.2, circ(0, 0, .9, '#A8701A')); out.append(('jw5', o, 50, 0))
    return out
def rose_(a, s=1): return at(0, 0, ''.join(o for _, o, _, _ in rings(a)), s=s)
def leafgar(a, W, y=0):   # asopalav leaves with marigolds
    lf = a.sym(leaf(-38, 8.5, '#4E8F4C', '#23602F')); mg = marigold(a, 9, ('#FFC25A', '#EE8A22', '#C95A12')); n = round(W / 25)
    return ''.join(at(W * (i + .5) / n, y + 4 + 5 * math.sin((i + .5) * .8), lf, r=(i % 3 - 1) * 4) for i in range(n)) + ''.join(at(W * i / n, y + 7, mg) + at(W * i / n, y + 22, marigold(a, 6, ('#FFFDF6', '#F4E7D2', '#D9C4A4'))) for i in range(n + 1)) + rect(0, y - 6, W, 9, '#8E1F12') + rect(0, y + 2, W, 1.6, '#F2C46A')
def wall(a, W, H):
    t = a.tile(56, 56, ring(8, 5, petal(9, 2.6, '#F08A66', o=.13), 0) .replace('<g ', '<g ') and at(28, 28, ring(8, 4, petal(10, 2.6, '#F5A27E', o=.12)) + circ(0, 0, 18, 'none', stroke='#F5A27E', sw=.8, o=.14)))
    return rect(0, 0, W, H, a.rad('#C2442B', '#A5301D', '#6E170F', cy=.52, r=.75)) + rect(0, 0, W, H, t)
def plinth(a, W, y, H):   # carved marble ledge
    o = rect(0, y, W, H - y, a.lin(HI, MID, LO)) + rect(0, y - 7, W, 12, HI) + rect(0, y + 5, W, 3, DK, o=.5); n = round(W / 40)
    for i in range(n): x = W * (i + .5) / n; o += at(x, y + 42, a.sym(cp(a, 31, 11))) + ''.join(at(x, y + 42, a.sym(cp(a, 25, 7)), r=s * 38) for s in (-1, 1))
    o += rect(0, y + 44, W, 4, DK, o=.45) + rect(0, y + 47, W, 5, HI); e = round(W / 80)
    return o + ''.join(at(W * (i + .5) / e, y + 104, a.sym(elephant(46))) for i in range(e)) + rect(0, y + 104, W, 5, HI) + rect(0, y + 109, W, 3, DK, o=.4)
def scene():
    a = Art(400, 820, 4); a.add(wall(a, 400, 820), at(200, 432, g('jwhalo', glow(a, 300, '#FFD9A0', .75))))
    a.add(plinth(a, 400, 700, 820))
    for i, (c, o, r1, r0) in enumerate(rings(a)):
        a.add(at(200, 432, g(c, o) + g(f'jd jd{i+1}', ann(r1, r0, '#4A1C1B', rule='evenodd') if r0 else circ(0, 0, r1, '#4A1C1B')))) 
    a.add(at(200, 432, g('jwglow', glow(a, 70, '#FFE2A0', .9))))
    for x in (46, 354): a.add(at(x, 694, diya(a, 44, cls='jwf'), sx=1 if x > 200 else -1))
    a.add(at(200, 696, shadow(70, 5, .3) + ''.join(at(-54 + i * 13.5, -7 - (i % 2) * 4, rose(a, 9, ('#E86A55', '#C4341F', '#8A1D10')) if i % 2 else a.sym(jasmine(a, 9))) for i in range(9))))
    a.add(leafgar(a, 400, 4)); a.save(OUT + 'scene.svg')
def cover(W, H, name):
    a = Art(W, H, 6); a.add(rect(0, 0, W, H, '#F8F5F3'))
    if W < H:
        t = a.tile(50, 50, at(25, 25, ring(8, 3, petal(9, 2.4, '#A8321F', o=.05))))
        a.add(rect(0, 0, W, H, t), path(f'M0 {H}V690Q0 676 14 676Q22 640 60 640Q74 604 122 606Q150 574 200 562Q250 574 278 606Q326 604 340 640Q378 640 386 676Q400 676 400 690V{H}Z', a.lin('#B83C25', '#7A1A10')), path('M0 690Q0 676 14 676Q22 640 60 640Q74 604 122 606Q150 574 200 562Q250 574 278 606Q326 604 340 640Q378 640 386 676Q400 676 400 690', 'none', stroke='#D9A45A', sw=3))
        a.add(at(200, H, rose_(a, 1.14)), leafgar(a, W, 4))
    else:
        a.add(at(0, 0, wall(a, W // 2, H)), rect(W // 2 - 8, 0, 8, H, '#D9A45A'), at(W // 4, H * .53, glow(a, 460, '#FFD9A0', .5) + rose_(a, 1.72)), leafgar(a, W // 2 - 8, 4))
    a.save(OUT + name)
os.makedirs(OUT, exist_ok=True); scene(); cover(400, 820, 'cover.svg'); cover(1440, 900, 'wide.svg')
a = Art(240, 40); a.add(line('M8 30H92M148 30H232', '#C9A27A', 1), at(74, 30, elephant(20)), at(166, 30, elephant(20), sx=-1), at(120, 31, cp(a, 28, 9)), *(at(120, 31, cp(a, 24, 7), r=r) for r in (-42, 42)), line('M92 30H148', '#C9A27A', 1)); a.save(OUT + 'divider.svg')
