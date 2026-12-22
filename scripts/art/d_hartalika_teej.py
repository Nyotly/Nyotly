"""Hartalika Teej (hartalika-teej-001): a phulera of five flowers is lowered over a shivling made of river sand; four lamps, one for each watch of the night."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/hartalika-teej-001/assets/')
def tube(a): return a.sym(path('M-2.6 5C-3 0-2.4-4 0-8C2.4-4 3 0 2.6 5Z', '#F4F0DC') + path('M0 5C1.6 0 1.8-4 0-8C2.4-4 3 0 2.6 5Z', '#D5DDB4') + circ(0, 5, 2.2, '#86A65B'))          # tuberose bud (rajnigandha)
def pea(a, r=9): return a.sym(path(f'M0 {r*.7}C{-r*1.2} {r*.4} {-r*1.1} {-r} 0 {-r}C{r*1.1} {-r} {r*1.2} {r*.4} 0 {r*.7}Z', '#3E58C9') + path(f'M0 {r*.6}C{-r*.6} {r*.2} {-r*.5} {-r*.55} 0 {-r*.55}C{r*.5} {-r*.55} {r*.6} {r*.2} 0 {r*.6}Z', '#7F93EE') + ell(0, r * .15, r * .16, r * .34, '#FFF3C2'))   # aparajita
def mum(a, r=9): return a.sym(circ(0, 0, r * .7, '#C9396B') + ring(14, r * .3, petal(r * .75, r * .17, '#F07FA6')) + ring(9, r * .1, petal(r * .6, r * .15, '#FFC4D6')) + circ(0, 0, r * .16, '#C9396B'))
def fl(a, i, k=1): return a.sym(at(0, 0, [marigold(a, 9), mum(a), at(0, 0, a.sym(rose(a, 9, ('#E8485E', '#C21F3A', '#7E0F26')))), pea(a), marigold(a, 9, ('#FFF6C8', '#F8DE6A', '#D9A92A'))][i % 5], s=k))
def strand(a, l, end=0):   # one hanging string: tuberose buds with a flower at every fifth place
    o = line(f'M0 0V{l}', '#7FA05A', 1); n = int(l / 11)
    for i in range(n): o += at(0, 8 + i * 11, tube(a)) if i % 4 != 3 else at(0, 8 + i * 11, fl(a, i // 4 + end, .78))
    return o + at(0, l + 6, fl(a, end, 1.25)) + at(0, l + 20, a.sym(leaf(-20, 5)))
def phulera(a, w=250, lens=(172, 146, 104, 70, 52, 42, 52, 70, 104, 146, 172)):   # hoop centre at (0,0)
    rx, ry = w / 2, w * .085; o = ''
    for i in range(6): t = math.pi * (1 + (i + .5) / 6); o += at(math.cos(t) * rx, math.sin(t) * ry, strand(a, 24 + 10 * (i % 2), i))                 # far side, short
    o += ell(0, 0, rx, ry, 'none', stroke='#8A6A34', sw=5)
    for i in range(24): t = math.pi * (1 + i / 24); o += at(math.cos(t) * rx, math.sin(t) * ry, at(0, 0, a.sym(leaf(15, 4.6)), r=i * 47)) if i % 2 else at(math.cos(t) * rx, math.sin(t) * ry, fl(a, i // 2, .8))
    for i, l in enumerate(lens): t = math.pi * (1 - i / (len(lens) - 1)); o += at(math.cos(t) * rx * .985, math.sin(t) * ry, strand(a, l, i))
    for i in range(6): t1, t2 = math.pi * (1 - i / 6), math.pi * (1 - (i + 1) / 6); o += garland(a, math.cos(t1) * rx, math.sin(t1) * ry, math.cos(t2) * rx, math.sin(t2) * ry, 17, 9, lambda k: tube(a) if k % 3 else fl(a, k // 3 + i, .5))
    for i in range(40): t = math.pi * i / 39; o += at(math.cos(t) * rx, math.sin(t) * ry - 1, at(0, 0, a.sym(leaf(17, 5)), r=i * 61))
    for i in range(23): t = math.pi * i / 22; o += at(math.cos(t) * rx, math.sin(t) * ry, fl(a, i, 1.15 if i % 2 else 1))
    return o
def shivling(a, h=100):   # sand, with tripund and a bel leaf; stands on (0,0)
    s = a.lin('#8F6B3E', '#DDB87C', '#F0D29A', '#B98E52', a=0); t = a.lin('#F5DDA9', '#C79C5D'); r = random.Random(3)
    o = shadow(h * .74, h * .09, .4) + path(f'M{-h*.56} 0Q{-h*.6} {-h*.1} {-h*.42} {-h*.12}H{h*.42}Q{h*.6} {-h*.1} {h*.56} 0Z', s) + path(f'M{-h*.3} {-h*.11}L{-h*.24} {-h*.27}H{h*.24}L{h*.3} {-h*.11}Z', s)
    o += path(f'M{-h*.52} {-h*.33}Q{-h*.5} {-h*.25} {-h*.2} {-h*.24}H{h*.3}Q{h*.6} {-h*.25} {h*.78} {-h*.31}L{h*.76} {-h*.37}Q{h*.5} {-h*.38} {h*.4} {-h*.42}H{-h*.4}Q{-h*.52} {-h*.4} {-h*.52} {-h*.33}Z', s) + path(f'M{-h*.5} {-h*.36}Q{-h*.36} {-h*.46} 0 {-h*.46}Q{h*.4} {-h*.46} {h*.76} {-h*.37}Q{h*.5} {-h*.31} 0 {-h*.3}Q{-h*.4} {-h*.3} {-h*.5} {-h*.36}Z', t) + ell(0, -h * .375, h * .3, h * .055, '#A67B43')
    o += path(f'M{-h*.24} {-h*.36}V{-h*.76}C{-h*.24} {-h*1.08} {h*.24} {-h*1.08} {h*.24} {-h*.76}V{-h*.36}Q0 {-h*.29} {-h*.24} {-h*.36}Z', s)
    o += ''.join(circ(r.uniform(-.23, .22) * h, -h * r.uniform(.36, .9), r.choice((.5, .7, 1)), r.choice(('#FFF0C8', '#8F6B3E', '#7A5A32')), o=.55) for _ in range(70)) + ''.join(circ(r.uniform(-.5, .5) * h, -h * r.uniform(.01, .12), r.choice((.5, .8)), '#7A5A32', o=.5) for _ in range(30))
    o += ''.join(line(f'M{-h*.15} {-h*y}Q0 {-h*(y-.03)} {h*.15} {-h*y}', '#FFFBEF', h * .026) for y in (.78, .72, .66)) + ell(0, -h * .715, h * .026, h * .04, '#C3272B')
    return o + ''.join(at(0, -h * .97, leaf(h * .26, h * .07, '#6FB04C', '#2F7A3A'), r=d) for d in (-62, 62, 0))                                                                                              # bel patra
def bangles(a, r=20, cs=('#D62A45', '#1F9A56', '#D62A45', '#F0C24B', '#1F9A56')): return ''.join(ell(0, -i * r * .22, r, r * .4, 'none', stroke=c, sw=r * .17) + path(f'M{-r*.7} {-i*r*.22+r*.26}Q0 {-i*r*.22+r*.46} {r*.5} {-i*r*.22+r*.32}', stroke='#fff', sw=.9, so=.7) for i, c in enumerate(cs))
def basket(a, w=78):   # suhaag things for Parvati: bangles, red chunri, sindoor, comb
    c = a.lin('#8A5A24', '#D9A85C', '#8A5A24', a=0)
    o = shadow(w * .5) + path(f'M{-w*.5} {-w*.42}C{-w*.56} {-w*.8} {-w*.1} {-w*.74} 0 {-w*.6}C{w*.14} {-w*.86} {w*.56} {-w*.72} {w*.48} {-w*.42}Z', a.lin('#E23A50', '#9E1530')) + line(f'M{-w*.44} {-w*.52}C{-w*.4} {-w*.68} {-w*.12} {-w*.62} {-w*.02} {-w*.5}M{w*.04} {-w*.5}C{w*.16} {-w*.7} {w*.4} {-w*.64} {w*.42} {-w*.5}', '#F5C84C', 2, dash='.2 4')
    o += at(-w * .2, -w * .5, bangles(a, w * .2)) + at(w * .22, -w * .46, bangles(a, w * .17, ('#F0C24B', '#1F9A56', '#1F9A56', '#D62A45')))
    return o + path(f'M{-w*.54} {-w*.46}H{w*.54}L{w*.4} 0H{-w*.4}Z', c) + ''.join(line(f'M{-w*(.52-.03*i)} {-w*(.38-.1*i)}H{w*(.52-.03*i)}', '#6E4315', 1.6, dash='7 4', o=.7) for i in range(4)) + rect(-w * .56, -w * .5, w * 1.12, w * .08, '#E3B66B', 4)
def lamp(a, i, w=50): return at(0, 0, ell(6, -4, 60, 15, a.rad(('#FFC65A', 0, .5), ('#FFC65A', 1, 0)), cls='tj-pool') + diya(a, w, cls=f'tj-fl f{i}'))
def leafbed(a, w=250): return ''.join(at(x * w, 2, leaf(w * .34, w * .06, '#4FA05A', '#1F6B3A'), r=d) for x, d in ((-.16, -84), (.16, 84), (-.06, -96), (.06, 96))) + ''.join(at(x * w, -1, leaf(w * .2, w * .045, '#7BC06A', '#2F7F42'), r=d) for x, d in ((-.12, -74), (.12, 74)))
def night(a, w, h, s=1):   # what is seen through the arch: stars, snow peak, deodar trees
    o = rect(-w/2, -h, w, h, a.lin('#071C2B', '#0E3A44', '#2C6A5C')) + at(-w/2, -h, stars(a, 70, w, h * .6))
    o += path(f'M{-w/2} {-h*.2}L{-w*.3} {-h*.36}L{-w*.17} {-h*.29}L{w*.06} {-h*.52}L{w*.2} {-h*.36}L{w*.31} {-h*.42}L{w/2} {-h*.24}V0H{-w/2}Z', '#1D4F58') + path(f'M{w*.06} {-h*.52}L{-w*.03} {-h*.43}L{w*.03} {-h*.44}L{w*.07} {-h*.4}L{w*.1} {-h*.44}L{w*.15} {-h*.42}Z', '#BFD9D6', o=.8) + path(f'M{-w*.3} {-h*.36}L{-w*.35} {-h*.32}L{-w*.3} {-h*.33}L{-w*.26} {-h*.335}Z', '#BFD9D6', o=.6)
    r = random.Random(5)
    for i in range(15): x = -w/2 + w * i / 14; hh = h * r.uniform(.17, .28); o += path(f'M{x-hh*.2} 0L{x} {-hh}L{x+hh*.2} 0Z', '#0C2E2C')
    return o
def shrine(a, cx, base, k=1, lit=False):
    o = at(cx, base, shadow(170 * k, 20 * k, .5) + rect(-140 * k, -26 * k, 280 * k, 14 * k, a.lin('#D4384F', '#8E1B2E'), 3) + rect(-140 * k, -13 * k, 280 * k, 4 * k, '#F0C24B') + rect(-126 * k, -12 * k, 18 * k, 14 * k, '#6B3414') + rect(108 * k, -12 * k, 18 * k, 14 * k, '#6B3414'))
    return o + at(cx, base - 26 * k, g('tj-lit', at(0, -60 * k, glow(a, 170 * k, '#FFD98A', .55))) + at(0, 0, leafbed(a), s=k) + at(0, -2, shivling(a, 104 * k)) + ''.join(at(x * k, 0, fl(a, i, k)) for i, x in enumerate((-96, -80, 86, 101))))
def scene(a):
    wall = a.tile(56, 56, at(28, 28, ring(4, 6, petal(9, 3, '#2F7F5A', o=.35))) + circ(0, 0, 1.6, '#D9C27A', o=.3) + circ(56, 56, 1.6, '#D9C27A', o=.3) + circ(0, 56, 1.6, '#D9C27A', o=.3) + circ(56, 0, 1.6, '#D9C27A', o=.3))
    a.add(rect(0, 0, 400, 820, a.lin('#0A2F24', '#125040', '#0D3B2D')), rect(0, 0, 400, 590, wall), rect(0, 0, 400, 210, a.lin(('#0A2F24', 0), ('#0A2F24', .6, .85), ('#0A2F24', 1, 0))))
    a.defs.append(f'<clipPath id="tjarch"><path transform="translate(200 588)" d="{cusped(284, 332, 9)}"/></clipPath>')
    a.add(at(200, 588, path(cusped(316, 356, 9), a.lin('#D8B36A', '#8C5F22'))), at(200, 588, path(cusped(302, 344, 9), '#0B2A21')), f'<g clip-path="url(#tjarch)">{at(200, 588, night(a, 340, 420))}</g>')
    a.add(rect(0, 588, 400, 232, a.lin('#1D4A38', '#0A2A20')), ''.join(line(f'M{200+(x-200)*.75} 588L{200+(x-200)*2.2} 820', '#0A2F24', 1.4, o=.5) for x in range(-100, 520, 50)), ''.join(line(f'M0 {y}H400', '#0A2F24', 1.2, o=.5) for y in (606, 634, 676, 736)), rect(0, 584, 400, 6, '#D8B36A'))
    a.add(at(22, 640, banana_plant(a, 300)), at(378, 640, banana_plant(a, 300)))
    a.add(shrine(a, 200, 622))
    a.add(at(64, 668, kalash(a, 82)), at(334, 668, basket(a, 76)))
    a.add(g('tj-ph', line('M75 268Q44 140 14 -6M325 268Q356 140 386 -6', '#C9A65A', 2.4), at(200, 268, phulera(a))))
    for i, x in enumerate((52, 146, 238, 332)): a.add(at(x, 712 if i in (0, 3) else 700, lamp(a, i, 46)))
def cover(a, wide=False):
    W, H = (1440, 900) if wide else (400, 820); bg = '#0B3227'
    a.add(rect(0, 0, W, H, bg)); cx = 380 if wide else 200
    a.add(rect(0, 0, W, H, a.rad(('#1B6049', 0), ('#0B3227', 1), cx=.264 if wide else .5, cy=.62 if wide else .9, r=.42 if wide else .5)))
    if wide:
        a.add(at(0, 0, stars(a, 60, 700, 420)), at(cx, 800, g('l', glow(a, 330, '#FFD98A', .4))), at(70, 850, banana_plant(a, 470)), at(690, 850, banana_plant(a, 470)), line('M168 150L90 -6M592 150L670 -6', '#C9A65A', 3), at(cx, 150, phulera(a), s=1.7), shrine(a, cx, 800, 1.7), at(130, 850, kalash(a, 130)), at(636, 850, basket(a, 120)))
        for x in (230, 330, 430, 530): a.add(at(x, 862, lamp(a, 0, 62)))
    else:
        for x, l, i in ((8, 470, 0), (28, 250, 1), (50, 60, 2), (350, 60, 3), (372, 250, 4), (392, 470, 0)): a.add(at(x, 24, strand(a, l, i)))
        a.add(garland(a, -10, 6, 410, 6, 34, 26, lambda i: tube(a) if i % 2 else fl(a, i // 2, 1.2)), garland(a, -10, -2, 410, -2, 14, 34, lambda i: at(0, 0, a.sym(leaf(20, 6)), r=i * 53)), garland(a, -10, 0, 410, 0, 14, 30, lambda i: fl(a, i, 1.15)))
        a.add(at(200, 800, glow(a, 200, '#FFD98A', .4)), shrine(a, 200, 806, .8))
        for x in (24, 340): a.add(at(x, 806, lamp(a, 0, 40)))
a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg')
a = Art(400, 820); cover(a); a.save(OUT + 'cover.svg')
a = Art(1440, 900); cover(a, True); a.save(OUT + 'wide.svg')
a = Art(240, 40); a.add(line('M8 20H92M148 20H232', '#7FA05A', 1.2), *(at(x, 20, tube(a), r=90 if x < 120 else -90, s=1.1) for x in (14, 30, 46, 194, 210, 226)), *(at(x, 20, fl(a, i, 1)) for i, x in enumerate((66, 86, 154, 174))), at(120, 30, bangles(a, 17))); a.save(OUT + 'divider.svg')
