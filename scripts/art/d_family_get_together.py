"""Family get-together (family-get-together-001): a long family table from above; the runner is pulled open and lunch appears."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/family-get-together-001/assets/')
BL, DB, YE, CR, RE = '#2458A8', '#163A78', '#F6C343', '#FFF8E3', '#D9532C'
def steel(a, r): return circ(2, 5, r, '#1d0f06', o=.28) + circ(0, 0, r, a.lin('#FFFFFF', '#AEB8C0', '#E9EEF1', '#8D99A3', a=50)) + circ(0, 0, r*.91, a.lin('#93A0AA', '#F4F7F9', '#C5CED5', a=50))
def bowl(a, r, fill, *top): return circ(1, 3, r, '#1d0f06', o=.22) + circ(0, 0, r, a.lin('#FFFFFF', '#A5B0B9', '#E4EAEE', a=50)) + circ(0, 0, r*.84, fill) + ''.join(top) + path(f'M{-r*.62} {-r*.3}A{r*.7} {r*.7} 0 0 1 {-r*.1} {-r*.68}', stroke='#fff', sw=r*.07, cap='round', o=.55)
def dal(a, r): return bowl(a, r, a.rad('#FFD252', '#E39A1B'), line(f'M{-r*.4} {r*.1}Q{-r*.1} {-r*.3} {r*.2} 0T{r*.5} {-r*.2}', '#C4531B', r*.07, o=.8), *(at(x*r, y*r, leaf(r*.24, r*.09), r=k) for x, y, k in ((-.2, .4, 30), (.25, .3, -50), (.05, -.3, 110))), *(circ(x*r, y*r, r*.05, '#6B2B10') for x, y in ((-.4, -.2), (.4, .3), (0, .1), (-.1, .55))))
def paneer(a, r): return bowl(a, r, a.rad('#E8743A', '#B8411B'), *(at(x*r, y*r, rect(-r*.17, -r*.17, r*.34, r*.34, '#FFF6E0', r*.05) + rect(-r*.17, r*.07, r*.34, r*.1, '#E9CFA0', r*.04), r=k) for x, y, k in ((-.35, -.15, 20), (.12, -.42, -15), (.4, .12, 40), (-.05, .2, 8), (-.3, .48, -30))), *(circ(x*r, y*r, r*.085, '#6FA83B') for x, y in ((-.1, -.18), (.32, -.18), (-.55, .2), (.15, .55), (.6, -.12), (-.38, -.5), (.38, .45))))
def halwa(a, r): return bowl(a, r, a.rad('#F08A3C', '#CF5A1A'), *(line(f'M{x*r} {y*r}l{r*.2} {k*r}', '#FFB56B', r*.06, o=.8) for x, y, k in ((-.5, -.1, .1), (-.2, -.4, -.1), (.1, .1, .12), (-.3, .4, -.08), (.3, -.3, .1), (.2, .5, 0))), *(ell(x*r, y*r, r*.13, r*.07, '#FFF0CC') for x, y in ((0, -.1), (.35, .2), (-.35, .15))), circ(r*.12, -r*.45, r*.07, '#7BA63C'), circ(-r*.05, r*.4, r*.07, '#7BA63C'))
def raita(a, r): return bowl(a, r, '#FDFBF2', *(circ(x*r, y*r, r*.09, '#8CBF5A') for x, y in ((-.3, -.1), (.3, .2), (0, -.4), (-.1, .4))), *(circ(x*r, y*r, r*.05, RE) for x, y in ((.2, -.15), (-.4, .25), (.05, .1))))
def chutney(a, r): return bowl(a, r, a.rad('#7DB548', '#437A28'), at(0, 0, leaf(r*.5, r*.2, '#A6D36C', '#5B9A35'), r=40))
def rice(r): return circ(0, 0, r, '#F3E6C8') + circ(-r*.06, -r*.08, r*.86, '#FFFDF4') + ''.join(at(*pt(r*(.2 + .15*(i % 4)), i*47), ell(0, 0, r*.11, r*.045, '#E6D5AE'), r=i*61) for i in range(14)) + circ(r*.2, -r*.2, r*.06, '#6FA83B') + circ(-r*.3, r*.2, r*.06, '#6FA83B')
def puri(a, r): return a.sym(circ(1, 2.5, r, '#4a2308', o=.3) + circ(0, 0, r, a.rad('#FFDF95', '#E9A640', '#C97A22', cx=.4, cy=.36, r=.68)) + ''.join(circ(x*r, y*r, q*r, '#B96A1C', o=.28) for x, y, q in ((.3, .35, .13), (-.4, .3, .09), (.1, -.5, .1), (.5, -.15, .07))) + path(f'M{-r*.55} {-r*.25}A{r*.62} {r*.62} 0 0 1 {0} {-r*.62}', stroke='#FFF4CF', sw=r*.1, cap='round', o=.8))
def basket(a, r): return circ(2, 5, r, '#1d0f06', o=.28) + circ(0, 0, r, '#A8692C') + ring(30, r*.93, a.sym(ell(0, 0, r*.115, r*.07, '#E2B068'))) + circ(0, 0, r*.84, CR) + circ(0, 0, r*.84, a.tile(9, 9, rect(0, 0, 4.5, 9, BL, o=.22) + rect(0, 0, 9, 4.5, BL, o=.22))) + ''.join(at(x*r, y*r, puri(a, r*.4)) for x, y in ((-.34, -.22), (.32, -.3), (.36, .24), (-.28, .34), (.02, .02)))
def tumbler(a, r, c='#FFFDF4', cls='gt-food'): return circ(1.5, 4, r, '#1d0f06', o=.28) + circ(0, 0, r, a.lin('#fff', '#9BA7B0', '#EEF2F4', a=50)) + circ(0, 0, r*.82, '#7E8A94') + g(cls, circ(0, 0, r*.8, c), circ(r*.2, -r*.15, r*.1, '#7BA63C'), circ(-r*.25, r*.2, r*.08, '#B98A3A'))
def thali(a, r, cls='gt-food', k=1): return steel(a, r) + g(cls, at(-r*.02, r*.3, rice(r*.36)), at(-r*.48, -r*.24, dal(a, r*.27)), at(r*.02, -r*.52, paneer(a, r*.29)), at(r*.5, -r*.18, raita(a, r*.25)), at(r*.52, r*.36, puri(a, r*.3)), at(-r*.58, r*.3, chutney(a, r*.17)))
def ludo(a, s=100):   # a home-made board, seen from above, centre (0,0)
    c = s/15; o = rect(-s/2 - 5 + 2, -s/2 - 5 + 5, s + 10, s + 10, '#1d0f06', 4, o=.28) + rect(-s/2 - 5, -s/2 - 5, s + 10, s + 10, '#8A4B22', 4) + rect(-s/2, -s/2, s, s, CR)
    o += path(''.join(f'M{-s/2+i*c:.1f} {-s/2+6*c:.1f}V{-s/2+9*c:.1f}M{-s/2+6*c:.1f} {-s/2+i*c:.1f}H{-s/2+9*c:.1f}' for i in range(16)) + ''.join(f'M{-s/2} {-s/2+i*c:.1f}H{s/2}M{-s/2+i*c:.1f} {-s/2}V{s/2}' for i in (6, 7, 8, 9)), stroke='#7C6A55', sw=.6)
    for k, col in enumerate((RE, '#3E8E4E', YE, BL)):
        q = rect(-s/2, -s/2, 6*c, 6*c, col) + rect(-s/2 + c, -s/2 + c, 4*c, 4*c, CR, c*.5) + ''.join(circ(-s/2 + c*x, -s/2 + c*y, c*.7, col) for x in (2, 4) for y in (2, 4)) + rect(-s/2 + c, -c/2, 5*c, c, col) + rect(-s/2 + c, -c*1.5, c, c, col) + path(f'M{-1.5*c} {-1.5*c}L0 0L{-1.5*c} {1.5*c}Z', col)
        o += at(0, 0, q, r=k*90)
    for x, y, col in ((-4.0, -1, RE), (1, -5, '#3E8E4E'), (5, 1, YE), (-1, 4, BL)): o += circ(x*c + .8, y*c + 1.6, c*.62, '#1d0f06', o=.35) + circ(x*c, y*c, c*.62, col, stroke='#fff', sw=1) + circ(x*c, y*c, c*.24, '#fff', o=.8)
    return o
def dice(s, dots): return rect(-s/2 + 1.5, -s/2 + 3, s, s, '#1d0f06', s*.2, o=.3) + rect(-s/2, -s/2, s, s, '#fff', s*.2, stroke='#cfc6b4', sw=.8) + ''.join(circ(x*s*.27, y*s*.27, s*.09, RE if len(dots) == 1 else '#2b2b33') for x, y in dots)
SIX = [(x, y) for x in (-1, 1) for y in (-1, 0, 1)]; FIVE = [(-1, -1), (1, 1), (0, 0), (1, -1), (-1, 1)]
def tilefloor(a, bold):   # patterned cement tile: bold for the cover, a quiet tone on tone behind the names
    s = 56; b, k1, k2 = (CR, BL, YE) if bold else (BL, '#2F66B8', '#3A72C2')
    return a.tile(s, s, rect(0, 0, s, s, b) + ''.join(circ(x, y, s*.36, k1) + circ(x, y, s*.25, b) + circ(x, y, s*.15, k2) for x in (0, s) for y in (0, s)) + at(s/2, s/2, ring(4, 0, petal(s*.33, s*.12, k1), 0) + ring(4, 0, petal(s*.2, s*.07, k2), 45) + circ(0, 0, s*.05, b)) + path(f'M0 0H{s}M0 0V{s}', stroke='#d9c99c' if bold else DB, sw=1, so=.55))
def wood(a, x, y, w, h):
    r = a.rng; o = rect(x, y, w, h, a.lin('#C98A4B', '#B87536'), 14); n = 5; p = w/n
    for i in range(n): o += (rect(x + i*p, y + 4, 1.4, h - 8, '#7A4519', o=.55) if i else '') + ''.join(line(f'M{x+i*p+r.uniform(8, p-8):.0f} {y+r.uniform(8, h*.6):.0f}q{r.uniform(-3, 3):.0f} 40 0 {r.uniform(60, h*.38):.0f}', '#8F5524', 1.1, o=.35) for _ in range(5))
    return o + rect(x + 2, y + 2, w - 4, h - 4, 'none', 12, stroke='#E9B679', sw=2, so=.6)
def runner(a, y, h, w=136):
    e = a.tile(17, 20, rect(0, 0, 17, 20, BL) + path('M8.5 3L14 10L8.5 17L3 10Z', CR) + circ(8.5, 10, 2, RE)); body = a.tile(34, 34, rect(0, 0, 34, 34, YE) + at(17, 17, ring(6, 0, petal(9, 3, '#D9822B'), 0) + circ(0, 0, 2, RE)) + ''.join(circ(x, z, 2.2, '#D9822B') for x in (0, 34) for z in (0, 34)))
    return rect(-w/2 + 4, y + 3, w, h, '#1d0f06', o=.22) + f'<g transform="translate({-w/2} 0)">' + rect(0, y, w, h, body) + rect(0, y, 17, h, e) + rect(w - 17, y, 17, h, e) + rect(17, y, 2.5, h, RE) + rect(w - 19.5, y, 2.5, h, RE) + '</g>'
def tassels(w=136): return ''.join(line(f'M{-w/2+4+i*8} 0q2 7 0 15', CR if i % 2 else BL, 2.6) for i in range(17))
def roll(a, w=136): return rect(-w/2 - 3, -14, w + 10, 36, '#1d0f06', 14, o=.28) + rect(-w/2 - 4, -17, w + 8, 34, a.lin('#B9781C', '#FFDF87', '#F6C343', '#A9661A'), 6) + ''.join(rect(x, -17, 17, 34, a.lin('#0F2C5E', '#5C8BD6', BL, '#0F2C5E')) for x in (-w/2, w/2 - 17)) + ''.join(at(x, 0, ring(6, 0, petal(8, 2.8, '#C96A1E')) + circ(0, 0, 2, RE)) for x in (-34, 0, 34)) + ''.join(ell(s*(w/2 + 4), 0, 4, 17, '#E9B23A', stroke='#8A5414', sw=1) + ell(s*(w/2 + 4), 0, 2, 9, 'none', stroke='#8A5414', sw=1) for s in (-1, 1))
def chair(a, c): return rect(-34 + 3, -32 + 6, 66, 66, '#0B2148', 14, o=.35) + rect(-34, -32, 66, 64, a.lin('#8A4B22', '#B87536', a=0), 13) + rect(-26, -26, 50, 52, c, 10) + ''.join(circ(x, y, 1.8, '#fff', o=.6) for x in (-13, 0, 13) for y in (-13, 0, 13)) + rect(-42, -34, 13, 68, '#7A3F1A', 6)
def scene(a):
    a.add(rect(0, 0, 400, 820, BL), rect(0, 0, 400, 820, tilefloor(a, False)), rect(0, 0, 400, 820, a.rad(('#5D92DB', 0, .35), (BL, .6, 0), (DB, 1, .45), cx=.5, cy=.18, r=.85)))
    ys = (342, 466, 590, 714)
    for i, y in enumerate(ys):
        a.add(g('gt-ch gt-cl', at(6, y, chair(a, YE if i % 2 else RE))), g('gt-ch gt-cr', at(394, y, chair(a, RE if i % 2 else YE), sx=-1)))
    a.add(rect(34, 246, 340, 640, '#0B2148', 18, o=.4), wood(a, 28, 236, 344, 640))
    for i, y in enumerate(ys):
        for sx, x in ((-1, 84), (1, 316)): a.add(at(x, y, thali(a, 40, f'gt-food f{i}')), at(x - sx*26, y - 52, tumbler(a, 12, '#FFFDF4' if i % 2 else '#F9DF8A', f'gt-food f{i}')))
    top, L = 262, 456
    clip = a.clip(rect(100, top - 600, 200, 600, '#000'))
    a.add(g('gt-win', f'<g clip-path="url(#CLIP)">'.replace('url(#CLIP)', clip) + g('gt-cloth', at(200, 0, runner(a, top, L))) + '</g>'), at(200, top + 2, rect(-68, -2, 136, 5, RE)))
    for i, (x, y, art) in enumerate(((200, 326, basket(a, 46)), (200, 426, dal(a, 41)), (170, 498, chutney(a, 19)), (230, 498, bowl(a, 19, a.rad('#E4502A', '#A92C12'), *(circ(x, y, 3, '#7C1D0B') for x, y in ((-5, -3), (5, 2), (-1, 6), (3, -7)))) ), (200, 568, paneer(a, 41)), (200, 672, ludo(a, 104)))): a.add(g(f'gt-d d{i}', at(x, y, art)))
    a.add(g('gt-dice', at(172, 616 - 8, dice(17, SIX), r=18), at(238, 612, dice(17, FIVE), r=-24)))
    a.add(g('gt-steam', *(line(f'M{x} {y}q-9 -13 0 -25t0 -25', '#fff', 4, o=.55) for x, y in ((188, 424), (208, 416), (188, 566), (208, 558)))))
    a.add(g('gt-tas', at(200, top + L, tassels())))
    a.add(g('gt-roll', at(200, top + 8, roll(a))))
def cover(a):
    a.add(rect(0, 0, 400, 480, tilefloor(a, True)))
    a.add(f'<g transform="translate(200 240) rotate(-14)">{rect(-300, -86, 600, 180, "#0B2148", o=.2)}{rect(-300, -92, 600, 180, a.tile(40, 40, rect(0, 0, 40, 40, YE) + at(20, 20, ring(6, 0, petal(11, 3.6, "#D9822B")) + circ(0, 0, 2.6, RE)) + "".join(circ(x, y, 2.6, "#D9822B") for x in (0, 40) for y in (0, 40))))}{"".join(rect(-300, y, 600, 22, a.tile(22, 22, rect(0, 0, 22, 22, BL) + path("M11 3L18 11L11 19L4 11Z", CR) + circ(11, 11, 2.4, RE))) + rect(-300, y2, 600, 3, RE) for y, y2 in ((-92, -67), (66, 60)))}</g>')
    a.add(at(322, 86, basket(a, 66)), at(72, 398, ludo(a, 150), r=-14), at(196, 238, thali(a, 132)), at(62, 116, tumbler(a, 38, '#F9DF8A')), at(338, 382, halwa(a, 50)), at(150, 428, dice(30, SIX), r=24), at(196, 446, dice(30, FIVE), r=-14), at(28, 210, marigold(a, 17)), at(372, 226, marigold(a, 19)), at(388, 262, marigold(a, 13, ('#FFF6DC', '#F4DDA6', '#D8B25E'))))
for n, f, h in (('scene', scene, 820), ('cover', cover, 480)): a = Art(400, h); f(a); a.save(OUT + n + '.svg')
a = Art(240, 40); a.add(line('M8 20H92M148 20H232', BL, 1.6), *(at(x, 20, path('M0 -5L5 0L0 5L-5 0Z', YE, stroke=BL, sw=1)) for x in (50, 190)), at(120, 20, thali(a, 18))); a.save(OUT + 'divider.svg')
s = 60; a = Art(s, s); a.add(rect(0, 0, s, s, CR), *(circ(x, y, 21, BL) + circ(x, y, 14, CR) + circ(x, y, 8, YE) for x in (0, s) for y in (0, s)), at(30, 30, ring(4, 0, petal(19, 7, BL)) + ring(4, 0, petal(12, 4, YE), 45))); a.save(OUT + 'tile.svg')
