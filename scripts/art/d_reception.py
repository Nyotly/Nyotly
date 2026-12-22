"""Reception (reception-001): a moonlit palace porch. The car draws up, the carpet rolls down the steps to its door and the chandelier in the hall lights. White orchids, ink blue, silver."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/reception-001/assets/')
INK, SIL = '#0B1636', '#DCE6F5'
def silver(a, ang=0): return a.lin('#6C7DA3', '#F6FAFF', '#A9B8D6', '#5A6B93', a=ang)

def orchid(a, r=16):   # white phalaenopsis, facing us
    f = a.lin('#FFFFFF', '#F3F6FF', '#C3CEE8'); f2 = a.rad(('#C9D3EC', 0), ('#F7F9FF', .5), ('#FFFFFF', 1), cx=.5, cy=.9, r=.9)
    o = ''.join(at(0, 0, petal(r, r * .46, f, stroke='#AEBBDA', sw=.4) + line(f'M0 {-r*.2}V{-r*.8}', '#B9C5E2', .5), r=d) for d in (0, 128, -128))
    for s in (-1, 1): o += path(f'M0 0C{s*r*.2} {-r*.7} {s*r*.95} {-r*.85} {s*r*1.12} {-r*.25}C{s*r*1.12} {r*.3} {s*r*.45} {r*.42} 0 0Z', f2, stroke='#AEBBDA', sw=.4) + line(f'M{s*r*.18} {-r*.06}Q{s*r*.6} {-r*.3} {s*r*.98} {-r*.22}M{s*r*.18} 0Q{s*r*.6} 0 {s*r*.9} {r*.08}', '#C3CEE8', .5)
    o += path(f'M0 {-r*.05}C{-r*.34} {r*.02} {-r*.3} {r*.3} {-r*.08} {r*.34}L0 {r*.6}L{r*.08} {r*.34}C{r*.3} {r*.3} {r*.34} {r*.02} 0 {-r*.05}Z', '#7C6BC4') + circ(0, r * .1, r * .1, '#F7D774') + circ(0, -r * .06, r * .1, '#fff')
    return a.sym(o)
def spray(a, pts, r=14, n=7, buds=3):   # orchids along an arching stem given as one quadratic curve
    (x0, y0), (x1, y1), (x2, y2) = pts; q = lambda t: ((1-t)**2*x0+2*t*(1-t)*x1+t*t*x2, (1-t)**2*y0+2*t*(1-t)*y1+t*t*y2)
    o = line(f'M{x0} {y0}Q{x1} {y1} {x2} {y2}', '#5F7F6B', 1.8); O = orchid(a, 16)
    for k in range(buds): x, y = q(1 - k * .045); o += at(x, y + 3, ell(0, 0, 2.6 + k, 3.6 + k, '#E6EDDC'), r=20)
    for k in range(n): t = .86 - k * .74 / n; x, y = q(t); s = -1 if k % 2 else 1; o += f'<g transform="translate({x+s*r*.45:.1f} {y+r*.3:.1f}) rotate({s*12}) scale({r/16*(.72+.28*k/n):.2f})">{O}</g>'
    return o
def leaves(a, s=1): return ''.join(f'<g transform="rotate({d}) scale({s})">{leaf(64, 11, "#4F7F6E", "#1F4A47")}</g>' for d in (-82, -58, 84, 60, -28, 32))
def urn(a, h=70): f = silver(a); w = h * .4; return shadow(w * 1.1, 5, .5) + path(f'M{-w*.6} 0H{w*.6}V{-h*.08}H{w*.3}C{w*.2} {-h*.2} {w*1.1} {-h*.4} {w} {-h*.78}H{w*1.15}V{-h*.88}H{-w*1.15}V{-h*.78}H{-w}C{-w*1.1} {-h*.4} {-w*.2} {-h*.2} {-w*.3} {-h*.08}H{-w*.6}Z', f) + ''.join(line(f'M{x*w} {-h*.74}Q{x*w} {-h*.4} {x*w*.3} {-h*.18}', '#6C7DA3', .9, o=.7) for x in (-.6, -.3, 0, .3, .6)) + rect(-w * 1.15, -h * .88, w * 2.3, h * .1, a.lin('#fff', '#8FA0C4'))

def chandelier(a, w=120, lit=False, body=True):   # hangs from (0,0); about 1.05 w tall. body: metal and crystal; lit: flames and light
    o = ''; m = silver(a); X = [(-1, 0), (-.72, .07), (-.36, .105), (0, .12), (.36, .105), (.72, .07), (1, 0)]
    T = ((w * .5, w * .62, 1), (w * .3, w * .36, .8))   # (radius, height, scale) of the two tiers
    if body:
        o += rect(-w * .012, 0, w * .024, w * .9, m) + path(f'M{-w*.07} {w*.12}H{w*.07}L{w*.03} {w*.17}H{-w*.03}Z', m)
        for r, y, s in T:
            top = w * .15 if r > w * .4 else w * .13
            o += ''.join(line(f'M{x*w*.03:.1f} {top:.1f}Q{x*r*.5:.1f} {top+(y-top)*.86:.1f} {x*r:.1f} {y+q*r:.1f}', '#EAF1FF', w * .017, dash=f'.1 {w*.026:.1f}', o=.95) for x, q in X)
            for (x, q), (x2, q2) in zip(X, X[1:]): o += line(f'M{x*r:.1f} {y+q*r:.1f}Q{(x+x2)*r/2:.1f} {y+(q+q2)*r/2+w*.12*s:.1f} {x2*r:.1f} {y+q2*r:.1f}', '#FFFFFF', w * .017, dash=f'.1 {w*.026:.1f}')
            o += ''.join(path(f'M0 {y+w*.12:.1f}C{x*r*.4:.1f} {y+w*.22:.1f} {x*r:.1f} {y+w*.2:.1f} {x*r:.1f} {y+q*r:.1f}', 'none', stroke=m, sw=w * .016) for x, q in X if x) + path(f'M{-r} {y}A{r} {r*.12} 0 0 0 {r} {y}', 'none', stroke='#B9C8E6', sw=w * .012)
            for x, q in X: o += at(x * r, y + q * r, path(f'M{-w*.024*s:.2f} 0H{w*.024*s:.2f}L{w*.012:.2f} {w*.02:.2f}H{-w*.012:.2f}Z', m) + rect(-w * .011, -w * .05 * s, w * .022, w * .05 * s, '#F6FAFF') + path(f'M0 {w*.03:.2f}L{w*.013:.2f} {w*.062:.2f}L0 {w*.095:.2f}L{-w*.013:.2f} {w*.062:.2f}Z', a.lin('#fff', '#9DB2DC'), stroke='#fff', sw=.3))
        r, y = T[0][0] * .62, T[0][1] + w * .1
        o += ''.join(line(f'M{x*r:.1f} {y+q*r:.1f}Q{x*r*.7:.1f} {y+w*.2:.1f} 0 {y+w*.28:.1f}', '#F4F8FF', w * .016, dash=f'.1 {w*.025:.1f}') for x, q in X) + circ(0, y + w * .3, w * .03, a.rad('#fff', '#8FA6D4', cx=.35, cy=.3)) + path(f'M0 {y+w*.33}l{w*.016} {w*.035}L0 {y+w*.42}l{-w*.016} {-w*.055}Z', '#E6EEFF')
    if lit:
        o += at(0, w * .55, glow(a, w * .95, '#FFF0CC', .6))
        for r, y, s in T: o += ''.join(at(x * r, y + q * r - w * .05 * s, a.sym(glow(a, w * .1, '#FFE9B0', .95) + flame(w * .075, ('#FFC25A', '#FFE9A8', '#FFFFFF')))) for x, q in X)
        o += ''.join(at(x * w, y * w, a.sym(path(f'M0 {-w*.045:.1f}Q0 0 {w*.045:.1f} 0Q0 0 0 {w*.045:.1f}Q0 0 {-w*.045:.1f} 0Q0 0 0 {-w*.045:.1f}Z', '#FFFFFF'))) for x, y in ((-.2, .55), (.24, .3), (.12, .86), (-.33, .78), (.38, .7), (-.1, .24)))
    return o
def car(a):   # vintage saloon facing left, wheels on y 0, x 0–250; dressed with orchids
    body = a.lin('#FFFFFF', '#E3EAF6', '#93A4C8', '#D5DFF0'); ch = silver(a, 90)
    o = ell(126, 1, 128, 7, '#040817', o=.6)
    o += path('M10 -18C6 -34 18 -44 42 -47L88 -51C98 -52 102 -58 110 -70C117 -80 127 -84 143 -84H176C194 -84 203 -72 210 -54C230 -51 242 -42 243 -22V-13H10Z', body, stroke='#5A6B93', sw=.7)
    o += path('M104 -53C108 -60 112 -67 117 -73C121 -77 127 -78 135 -78H146V-53Z', a.lin('#223A70', '#8EA6D8', a=60)) + path('M151 -78H175C188 -78 195 -70 201 -53H151Z', a.lin('#223A70', '#8EA6D8', a=60)) + line('M112 -58L126 -76M160 -55L172 -77', '#fff', 2, o=.35)
    o += line('M42 -45L98 -49H208Q228 -47 240 -36', '#5A6B93', .8) + line('M148 -52V-16M100 -48V-16M203 -50Q206 -34 200 -18', '#7B8CB2', .8) + rect(108, -44, 10, 2.4, ch, 1) + rect(155, -44, 10, 2.4, ch, 1)
    o += path('M14 -12C14 -34 30 -40 48 -40C74 -40 80 -20 100 -13H166C172 -30 180 -38 196 -38C220 -38 232 -26 236 -12Z', a.lin('#24407F', '#13244F', '#0B1636'), stroke='#B9C8E6', sw=1) + rect(94, -13, 76, 5, ch, 2)
    for x in (48, 196): o += circ(x, -16, 17.5, '#0A1024') + circ(x, -16, 13.4, '#F4F7FD') + circ(x, -16, 9.6, ch) + at(x, -16, ring(12, 0, line('M0 -3V-9', '#5A6B93', .8)) + circ(0, 0, 3.2, a.rad('#fff', '#8FA0C4')))
    o += path('M8 -42Q4 -30 8 -16H15V-44Z', ch) + ''.join(line(f'M{x} -42V-17', '#5A6B93', .6) for x in (10, 12.4)) + circ(20, -37, 6, ch) + circ(18.6, -37, 4.2, '#FFF6DA') + rect(2, -15, 18, 4, ch, 2) + rect(230, -15, 18, 4, ch, 2) + circ(240, -31, 2.6, '#C94B5E')
    o += line('M22 -46Q60 -60 100 -57M116 -84Q160 -94 204 -66', '#FFFFFF', 1.4, o=.9) + ''.join(f'<g transform="translate({x} {y}) scale({s})">{orchid(a, 16)}</g>' for x, y, s in ((30, -49, .34), (44, -53, .42), (60, -55, .5), (76, -55, .42), (90, -55, .34), (134, -86, .36), (150, -89, .46), (167, -88, .4), (182, -83, .32)))
    return o
def balustrade(a, x, y, w, h=20, n=8): f = a.lin('#C7D4EC', '#6F82AE', a=0); return rect(x, y, w, 4, '#C7D4EC') + rect(x, y + h - 4, w, 4, '#8598C2') + ''.join(at(x + w * (i + .5) / n, y + h - 4, path(f'M-2 0C-5 {-h*.25} -1 {-h*.35} -1.4 {-(h-8)}H1.4C1 {-h*.35} 5 {-h*.25} 2 0Z', f)) for i in range(n))
def archpath(w, h): r = w / 2; return f'M{-r} 0V{-h+r}A{r} {r} 0 0 1 {r} {-h+r}V0Z'
def hall(a, w, h, cid):   # what we see through the great door: a lit hall with a gallery, drawn standing on (0,0)
    o = path(archpath(w, h), a.lin('#1C3064', '#31508F', '#5F7DB8')); r = w / 2
    o += ''.join(at(x * w, 0, rect(-5, -h * .52, 10, h * .52, a.lin('#8FA6D6', '#4A639C', a=0)) + rect(-7, -h * .54, 14, 5, '#C7D4EC')) for x in (-.4, -.25, .25, .4)) + rect(-r, -h * .57, w, 7, '#9DB1DB') + rect(-r, -h * .545, w, 1.4, '#E6EEFF')
    o += path(f'M{-r*.32} 0V{-h*.32}A{r*.32} {r*.32} 0 0 1 {r*.32} {-h*.32}V0Z', a.lin('#C7D4EC', '#7F97CC')) + path(f'M{-r} 0H{r}V-10H{-r}Z', '#8FA6D6')
    return f'<g clip-path="{cid}">{o}</g>'
YS = [478 + 26 * i for i in range(8)]; hw = lambda y: 84 + (y - 478) * .42; cw = lambda y: 34 + (y - 478) * .17   # half widths of the steps and of the carpet
def facade(a):
    wall = a.lin('#5F76AB', '#3E548C', '#26396D'); o = rect(0, 232, 400, 250, wall)
    o += ''.join(rect(0, y, 400, .7, '#22346A', o=.5) for y in range(262, 478, 18))
    o += balustrade(a, -10, 208, 420, 22, 26) + rect(-4, 228, 408, 6, '#D3DEF2') + rect(-4, 234, 408, 9, '#7F93C2') + ''.join(rect(x, 243, 5, 5, '#A9BBE0') for x in range(2, 400, 11)) + rect(0, 248, 400, 3, '#22346A', o=.6)
    for x in (6, 94, 306, 394): o += rect(x - 10, 262, 20, 216, a.lin('#4A609A', '#B9C9EA', '#6A80B6', a=0)) + ''.join(line(f'M{x+k} 268V470', '#445A92', .8, o=.6) for k in (-4.5, 0, 4.5)) + path(f'M{x-14} 252H{x+14}L{x+10} 264H{x-10}Z', '#D3DEF2') + rect(x - 13, 470, 26, 9, '#9DB1DB')
    for x in (50, 350):
        o += at(x, 440, path(archpath(50, 144), '#C7D4EC') + path(archpath(40, 136), '#0F1E48') + g('win', path(archpath(40, 136), a.lin('#FFE9B8', '#F2C878')), path('M-20 0V-110Q-4 -70 -18 -40V0ZM20 0V-110Q4 -70 18 -40V0Z', '#FFFFFF', o=.4)) + line('M0 0V-136M-20 -40H20M-20 -78H20', '#5A6FA6', 1.4)) + balustrade(a, x - 28, 440, 56, 22, 7)
    return o
def steps(a, x0=0):
    o = ''
    for i, (y, y2) in enumerate(zip(YS, YS[1:])): w = hw(y2); o += rect(200 - w, y + 9, 2 * w, 17.5, a.lin('#8193C0', '#4B6099')) + path(f'M{200-hw(y)-3} {y}H{200+hw(y)+3}L{200+w} {y+10}H{200-w}Z', a.lin('#C9D6EF', '#F1F6FF')) + rect(200 - w, y + 9, 2 * w, 1.4, '#fff')
    return o
def carpet(a, y, y2, i):
    c, c2 = cw(y), cw(y2); f = a.lin('#2F56A8', '#1C3A82'); o = path(f'M{200-c} {y-.5}H{200+c}L{200+c2} {y+10}H{200-c2}Z', f) + rect(200 - c2, y + 9.5, 2 * c2, 17, a.lin('#1A3376', '#0F2050'))
    return o + ''.join(path(f'M{200+s*(c-4)} {y-.5}L{200+s*(c2-4)} {y+10}V{y2+.5}', 'none', stroke='#DCE6F5', sw=1.8) for s in (-1, 1)) + at(200, y + 18, ring(6, 0, petal(5.5, 1.7, '#A9BBE0')))
def ground(a, y): return rect(0, y, 400, 820 - y, a.lin('#1A2B5C', '#0B1636', '#060C22')) + ''.join(ell(200, y + 8 + k * 26, 250 + k * 30, 5 + k * 2, '#6F86BE', o=.1) for k in range(6))
def night(a, W, H, n): return rect(0, 0, W, H, a.lin('#070E26', '#12214F', '#2C4482')) + stars(a, n, W, H * .75, '#E6EEFF')

# the opening
a = Art(400, 820, 4); a.add(night(a, 400, 300, 46), facade(a), ground(a, 478))
D = a.clip(at(0, 0, path(archpath(152, 214), '#000')).replace('<g transform="translate(0 0)">', '').replace('</g>', ''))
a.add(at(200, 478, path(archpath(176, 228), '#D3DEF2') + path(archpath(164, 221), '#7F93C2') + hall(a, 152, 214, D) + g('hallit', f'<g clip-path="{D}">{path(archpath(152, 214), a.rad(("#FFF3D6", 0, .85), ("#FFDFA0", .5, .45), ("#FFDFA0", 1, .05), cy=.35, r=.8))}</g>')))
a.add(path('M192 250H208L212 268H188Z', '#EEF3FC'), at(200, 262, chandelier(a, 124)), g('cl', at(200, 262, chandelier(a, 124, True, False))))
a.add(steps(a), g('spill', path('M124 478H276L380 660H20Z', a.lin(('#FFE9B8', 0, .55), ('#FFE9B8', 1, 0)))), *(g(f'cp p{i}', carpet(a, y, y2, i)) for i, (y, y2) in enumerate(zip(YS, YS[1:]))))
a.add(g('roll', at(200, 478, ell(0, 8, 44, 4, '#060C22', o=.5) + rect(-36, -9, 72, 15, a.lin('#3F69C2', '#1C3A82', '#0F2050'), 7) + ell(-36, -1.5, 3.6, 7.5, '#DCE6F5') + ell(36, -1.5, 3.6, 7.5, '#DCE6F5') + ell(-36, -1.5, 1.6, 3.6, '#1C3A82') + ell(36, -1.5, 1.6, 3.6, '#1C3A82'))))
for s in (-1, 1):   # orchids at the foot of the steps
    p = at(0, 0, rect(-24, -52, 48, 52, a.lin('#B9C9EA', '#4B6099', a=0)) + rect(-28, -58, 56, 8, '#E3EBFA') + rect(-28, -5, 56, 7, '#8598C2') + rect(-16, -44, 32, 32, 'none', stroke='#DCE6F5', sw=.8, o=.6) + at(0, -58, urn(a, 58)) + at(0, -106, leaves(a, .62)) + spray(a, ((-3, -108), (-52, -196), (-34, -92)), 13, 6) + spray(a, ((3, -108), (6, -230), (46, -132)), 14, 7) + spray(a, ((0, -108), (24, -170), (30, -70)), 12, 5))
    a.add(at(200 + s * 158, 662, p, sx=s))
a.add(g('car', at(72, 716, g('beam', path('M18 -37L-120 -64V6Z', a.lin(('#FFF6DA', 0, 0), ('#FFF6DA', 1, .5), a=0))) + car(a)))); a.save(OUT + 'scene.svg')

# the page's first picture: inside, under the chandelier, orchids at the foot of two staircases
def balus(a, x1, y1, x2, y2, cxy, n):   # one curved stair rail
    q = lambda t: ((1-t)**2*x1+2*t*(1-t)*cxy[0]+t*t*x2, (1-t)**2*y1+2*t*(1-t)*cxy[1]+t*t*y2); o = ''
    for k in range(n + 1): x, y = q(k / n); h = 30 + 16 * k / n; o += line(f'M{x:.1f} {y:.1f}V{y+h:.1f}', '#8FA6D6', 1.3) + circ(x, y + h * .5, 1.9, '#DCE6F5')
    return o + line(f'M{x1} {y1}Q{cxy[0]} {cxy[1]} {x2} {y2}', silver(a), 5) + line(f'M{x1} {y1+30}Q{cxy[0]} {cxy[1]+38} {x2} {y2+46}', '#A9BBE0', 2)
def cub(p, t): u = 1 - t; return tuple(u**3*a_ + 3*u*u*t*b_ + 3*u*t*t*c_ + t**3*d_ for a_, b_, c_, d_ in zip(*p))
def treads(s):   # the edges of the steps, from the inner to the outer side of the flight
    out = ''
    for i in range(1, 13):
        (x1, y1), (x2, y2) = cub(((8, -84), (70, -70), (100, -40), (120, 8)), i / 13), cub(((36, -104), (110, -92), (150, -50), (196, 8)), i / 13)
        out += line(f'M{s*x1:.1f} {y1:.1f}L{s*x2:.1f} {y2:.1f}', '#4A63A0', 1.5) + line(f'M{s*x1:.1f} {y1-1.6:.1f}L{s*x2:.1f} {y2-1.6:.1f}', '#FFFFFF', .8)
    return out
def inside(a, W, H, cx, cw_, by, k):   # k: scale of the lower part, by: floor line
    a.add(rect(0, 0, W, H, a.lin('#0B1636', '#122455', '#1A3170', '#0E1C45')), at(cx, 0, glow(a, cw_ * 1.9, '#5F82CC', .75)))
    fl = path('M-150 0C-150 -46 -110 -92 -44 -104H44C110 -92 150 -46 150 0Z', a.lin('#38559A', '#1C3270')) + ''.join(path(f'M{s*36} {-104}C{s*110} -92 {s*150} -50 {s*196} 8H{s*120}C{s*100} -40 {s*70} -70 {s*8} -84Z', a.lin('#DCE6F5', '#6F86BE')) + treads(s) + balus(a, s * 30, -136, s * 200, -36, (s * 140, -128), 11) for s in (-1, 1))
    fl += path('M-30 0V-52A30 30 0 0 1 30 -52V0Z', a.lin('#FFE9B8', '#C9A25C')) + path('M-30 0V-52A30 30 0 0 1 30 -52V0', 'none', stroke='#DCE6F5', sw=3) + ell(0, 10, 230, 20, a.lin('#4A66A8', '#14255A')) + balustrade(a, -34, -128, 68, 26, 7)
    a.add(at(cx, by, fl, s=k))
a = Art(400, 820, 9); inside(a, 400, 820, 200, 200, 790, 1)
a.add(rect(0, 560, 400, 150, a.lin(('#142860', 0, .0), ('#142860', .5, .35), ('#142860', 1, 0))), at(200, -28, chandelier(a, 226)), at(200, -28, chandelier(a, 226, True, False)))
for s in (-1, 1): a.add(at(200 + s * 176, 826, leaves(a, 1.1) + spray(a, ((0, 0), (-60, -190), (-96, -44)), 19, 7) + spray(a, ((0, 0), (10, -250), (-52, -120)), 20, 7) + spray(a, ((4, 0), (30, -200), (10, -178)), 18, 5), sx=s))
a.save(OUT + 'cover.svg')
a = Art(1440, 900, 9); inside(a, 1440, 900, 400, 420, 850, 2)
a.add(rect(620, 0, 820, 900, a.lin(('#0E1B45', 0, 0), ('#0E1B45', .22), ('#0B1636', 1), a=0)), at(400, -40, chandelier(a, 440)), at(400, -40, chandelier(a, 440, True, False)))
for x, s in ((44, -1), (1400, 1)): a.add(at(x, 908, leaves(a, 2) + spray(a, ((0, 0), (-110, -340), (-190, -80)), 34, 7) + spray(a, ((0, 0), (20, -460), (-100, -230)), 36, 7) + spray(a, ((4, 0), (60, -380), (30, -330)), 32, 5), sx=s))
a.save(OUT + 'wide.svg')
a = Art(240, 44); a.add(line('M6 24H84M156 24H234', '#8FA0C4', 1), *(at(x, 24, path('M0 -5L3 0L0 5L-3 0Z', '#5F7DB8')) for x in (92, 148)), at(120, 22, orchid(a, 17))); a.save(OUT + 'divider.svg')
