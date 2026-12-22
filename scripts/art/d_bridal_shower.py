"""Bridal shower (bridal-shower-001): a white cane chair in a sage garden under a lace veil; the guest lifts the veil and finds the bride's peonies. Tea, no drinks."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/bridal-shower-001/assets/')
PINK = ('#FFE9EC', '#F7B9C6', '#E07C98', '#B8446A'); CREAM = ('#FFFFFF', '#FFEFEA', '#F4C9C4', '#D98F92'); DEEP = ('#F9B3C2', '#E0698C', '#B9355F', '#7F1D42'); LACE = '#FFFFFF'

def ruffle(l, w, f, st): return path(f'M0 0C{-w} {-l*.2} {-w*1.25} {-l*.86} {-w*.55} {-l*.98}Q{-w*.36} {-l*1.03} {-w*.2} {-l*.92}Q0 {-l*1.05} {w*.22} {-l*.93}Q{w*.4} {-l*1.04} {w*.6} {-l*.95}C{w*1.25} {-l*.84} {w} {-l*.2} 0 0Z', f, stroke=st, sw=.5, so=.55)
def sc(k, art): return f'<g transform="scale({k:.2f})">{art}</g>'
def peony(a, r=30, c=PINK): return sc(r / 30, peony30(a, 30, c))
def peony30(a, r, c):   # a full double peony, seen a little from above
    f1, f2, f3 = a.lin(c[2], c[1], c[0], a=270), a.lin(c[3], c[2], c[1], a=270), a.lin(c[2], c[0], a=270)
    o = ''.join(at(0, 0, ruffle(r, r * .5, f1, c[3]), r=i * 51.4 + 8) for i in range(7)) + ''.join(at(0, r * .04, ruffle(r * .8, r * .42, f1, c[3]), r=i * 60 + 30) for i in range(6))
    o += circ(0, 0, r * .5, a.rad((c[3], 0, .9), (c[3], 1, 0))) + ''.join(at(0, r * .06, ruffle(r * .62, r * .33, f3, c[3]), r=i * 51.4) for i in range(7)) + ''.join(at(0, r * .1, ruffle(r * .46, r * .26, f2, c[3]), r=i * 72 + 20) for i in range(5))
    o += ''.join(at(x * r, y * r, ruffle(r * l, r * w, f3 if k % 2 else f1, c[3]), r=d) for k, (x, y, l, w, d) in enumerate(((-.14, .16, .34, .2, -34), (.16, .16, .34, .2, 36), (0, .2, .34, .22, 0), (-.08, .26, .24, .16, -16), (.1, .27, .24, .16, 18), (0, .32, .2, .15, 0))))
    return a.sym(o + path(f'M{-r*.3} {r*.24}Q0 {r*.5} {r*.32} {r*.22}Q{r*.1} {r*.36} {-r*.3} {r*.24}Z', c[3], o=.35))
def bud(a, r, c=PINK): return a.sym(circ(0, 0, r, a.rad(c[0], c[1], c[2], cx=.4, cy=.3, r=.8)) + line(f'M{-r*.6} {-r*.3}Q0 {-r*.9} {r*.5} {-r*.4}M{-r*.2} {-r*.9}Q{r*.4} 0 {-r*.1} {r*.8}', c[3], .7, o=.6) + at(0, r * .9, leaf(r * 1.3, r * .5, '#7E9C78', '#4F6E50'), r=-38) + at(0, r * .9, leaf(r * 1.3, r * .5, '#7E9C78', '#4F6E50'), r=40))
def euca(a, l=80): return sc(l / 100, euca100(a, 100, 6))
def euca100(a, l, n):   # eucalyptus twig growing up from (0,0)
    o = line(f'M0 0Q{l*.1} {-l*.5} 0 {-l}', '#6E8B6C', 1.4)
    for i in range(n): t = i / n; o += ''.join(at(l * .1 * math.sin(math.pi * t) * .9, -l * (.14 + .82 * t), ell(0, -l * .1 * (1.1 - .5 * t), l * .075 * (1.15 - .5 * t), l * .1 * (1.1 - .5 * t), '#A9C3AC' if (i + (s > 0)) % 2 else '#86A68B'), r=s * 62) for s in (-1, 1))
    return a.sym(o + at(0, -l, ell(0, -4, 3, 5, '#A9C3AC')))
def pleaf(a, l=50): return sc(l / 50, a.sym(''.join(at(0, 0, leaf(50 * q, 6.5, '#6E9168', '#3F6246'), r=d) for d, q in ((-34, .8), (34, .8), (0, 1)))))
def medallion(a, r):   # one lace flower
    return a.sym(ring(8, r * .18, petal(r * .7, r * .24, LACE, fo=.55, stroke=LACE, sw=.9)) + circ(0, 0, r * .2, 'none', stroke=LACE, sw=1) + ring(16, r * .98, circ(0, 0, r * .05, LACE)))
def sprigl(a, l): return a.sym(line(f'M0 0Q{l*.2} {-l*.5} 0 {-l}', LACE, 1) + ''.join(at(l * .08, -l * y, petal(l * .3, l * .09, LACE, fo=.6), r=d) for y, d in ((.2, -55), (.3, 55), (.48, -50), (.58, 50), (.78, -42), (.84, 42))) + at(0, -l, ring(5, 0, petal(l * .16, l * .07, LACE))))
def veil(a):   # draped over the whole chair: top (200,276), hem y 700
    P = 'M200 278C262 278 300 330 306 410C312 500 322 610 338 684'; h = ''; xs = [338 - i * 276 / 10 for i in range(11)]
    ys = lambda x: 684 + 14 * (1 - ((x - 200) / 138) ** 2)
    for x1, x2 in zip(xs, xs[1:]): h += f'A14 17 0 0 1 {x2:.1f} {ys(x2):.1f}'
    body = P + h + 'C78 610 88 500 94 410C100 330 138 278 200 278Z'
    o = path(body, a.lin(('#FFFFFF', 0, .8), ('#FFFFFF', .35, .5), ('#FFFFFF', .8, .5), ('#FFFFFF', 1, .72)))
    for x, x2, w, op in ((120, 84, 15, .3), (150, 116, 12, .34), (182, 168, 9, .3), (222, 236, 13, .36), (254, 296, 10, .3), (280, 314, 13, .32)): o += path(f'M{200+(x-200)*.5:.0f} 292C{x} 400 {x2+(x-x2)*.3:.0f} 560 {x2-w} 686H{x2+w}C{x2+(x-x2)*.4+8:.0f} 560 {x+8} 400 {200+(x-200)*.5+3:.0f} 292Z', '#fff', o=op)
    cl = a.clip(f'<path d="{body}"/>')
    o += f'<g clip-path="{cl}">' + ''.join(at(x, y, sprigl(a, 26), r=r) for x, y, r in ((150, 372, -12), (212, 352, 8), (256, 400, 14), (120, 452, -16), (178, 440, 4), (236, 476, 10), (292, 512, 18), (100, 548, -18), (152, 536, -6), (206, 556, 3), (262, 580, 12), (312, 604, 20), (90, 622, -20), (130, 616, -8), (186, 632, 0), (244, 640, 8))) + '</g>'
    o += ''.join(at((x1 + x2) / 2, (ys(x1) + ys(x2)) / 2 - 8, medallion(a, 13)) for x1, x2 in zip(xs, xs[1:])) + line(f'M72 652Q200 674 328 652', LACE, 1.2, dash='.1 4') + line('M70 660Q200 682 330 660', LACE, 1)
    return o + path('M338 684' + h, 'none', stroke=LACE, sw=2.4, dash='.1 4', cap='round') + path(P, 'none', stroke='#fff', sw=1.4, o=.9) + path('M200 278C138 278 100 330 94 410C88 500 78 610 62 684', 'none', stroke='#fff', sw=1.4, o=.9)
def swag(a, w, n, d, r=13):   # lace valance hanging from the top edge
    o = ''; s = w / n
    for i in range(n):
        o += path(f'M{i*s} -6H{(i+1)*s}V{d*.25}Q{(i+.5)*s} {d*1.6} {i*s} {d*.25}Z', '#fff', o=.62) + ''.join(line(f'M{(i+k)*s:.1f} -4Q{(i+k)*s:.1f} {d*.4:.1f} {(i+.5+(k-.5)*.5)*s:.1f} {d*(.88-abs(k-.5)*.7):.1f}', '#fff', 1.2, o=.7) for k in (.15, .32, .5, .68, .85))
        for k in range(1, 10): t = k / 10; o += at((i + t) * s, d * .25 + d * 1.35 * 2 * t * (1 - t), ring(6, 0, petal(r * .5, r * .2, LACE, stroke='#DDE8DA', sw=.4)))
    return o
def chair(a):   # white cane peacock chair; seat centre (200,566), feet y 678
    w = '#FFFFFF'; f = a.lin('#FFFFFF', '#E4E9DF', '#FFFFFF', a=0); c = '#A9B9A4'; o = ell(200, 680, 92, 12, '#4B6349', o=.35)
    o += ell(200, 424, 100, 126, '#8FAC88') + ''.join(line('M%.1f %.1fL%.1f %.1f' % (200 + 22 * math.cos(t), 470 + 26 * math.sin(t), 200 + 97 * math.cos(t), 424 + 123 * math.sin(t)), w, 2) for t in (math.radians(i * 10) for i in range(36)))
    for k, sw in ((.36, 2.4), (.62, 2), (.66, 2), (.88, 2)): o += ell(200, 470 - 46 * k, 100 * k, 126 * k, 'none', stroke=w, sw=sw)
    o += ell(200, 424, 101, 127, 'none', stroke=c, sw=8) + ell(200, 424, 101, 127, 'none', stroke=w, sw=6) + ''.join(circ(200 + 109 * math.cos(t), 424 + 135 * math.sin(t), 7, 'none', stroke=w, sw=2.4) for t in (math.radians(i * 9) for i in range(40)) if math.sin(t) < .72)
    o += path('M126 566C132 604 160 612 158 626C156 644 132 652 124 678H276C268 652 244 644 242 626C240 612 268 604 274 566Z', '#86A581') + ''.join(line(f'M{200+x*74} 570Q{200+x*42} 622 {200+x*76} 677', w, 2.2) for x in (-1, -.75, -.5, -.25, 0, .25, .5, .75, 1)) + rect(154, 616, 92, 9, f, 4) + ell(200, 677, 78, 8, 'none', stroke=w, sw=5)
    o += path('M104 520C92 560 118 574 132 570M296 520C308 560 282 574 268 570', 'none', stroke=w, sw=8, cap='round') + ell(200, 566, 78, 20, f, stroke=c, sw=1) + ell(200, 560, 70, 16, a.lin('#FBD9DF', '#EFA9B9')) + path('M130 560Q132 576 200 580Q268 576 270 560Q262 574 200 577Q138 574 130 560Z', '#D9829A')
    return o
def bouquet(a):
    o = ''.join(at(200 + x, 516 + y, euca(a, l), r=r) for x, y, l, r in ((-40, 0, 96, -58), (-26, -14, 104, -34), (0, -20, 104, -6), (28, -14, 100, 28), (42, 2, 92, 56), (-52, 18, 78, -86), (54, 18, 78, 84)))
    o += ''.join(at(200 + x, 520 + y, pleaf(a, 54), r=r) for x, y, r in ((-52, -6, -72), (-36, -34, -40), (40, -34, 40), (54, -4, 74), (6, -48, 6), (-40, 26, -112), (44, 26, 112)))
    o += line('M196 556C170 590 186 612 164 640M204 556C214 592 240 600 232 648M200 556C196 600 208 616 200 652', '#F7B9C6', 5) + line('M196 556C170 590 186 612 164 640M204 556C214 592 240 600 232 648', '#E07C98', 1, o=.6)
    P = ((-58, -14, 26, CREAM), (60, -10, 25, PINK), (-30, -50, 27, PINK), (34, -48, 27, CREAM), (0, -72, 23, DEEP), (-46, 24, 24, DEEP), (48, 25, 25, DEEP), (0, 34, 27, PINK), (-2, -14, 35, CREAM))
    o += ''.join(at(200 + x, 520 + y, bud(a, 8, c), r=r) for x, y, r, c in ((-64, -56, -40, DEEP), (66, -54, 40, PINK), (-24, -92, -14, PINK), (30, -90, 18, DEEP)))
    return o + ''.join(at(200 + x, 520 + y, peony(a, r, c), r=(k * 47) % 60 - 30) for k, (x, y, r, c) in enumerate(P))
def teapot(a, h=40): f = a.lin('#FFFFFF', '#FBE3E4', '#E7B9C0', a=0); return path(f'M{h*.5} {-h*.2}C{h*.8} {-h*.25} {h*.75} {-h*.62} {h*1.02} {-h*.7}L{h*.96} {-h*.8}C{h*.62} {-h*.76} {h*.6} {-h*.5} {h*.42} {-h*.5}Z', f) + path(f'M{-h*.46} {-h*.6}C{-h*.95} {-h*.7} {-h*.9} {-h*.12} {-h*.4} {-h*.2}', 'none', stroke='#F4CFD3', sw=h * .09) + path(f'M{-h*.22} 0H{h*.22}C{h*.66} {-h*.1} {h*.6} {-h*.66} {h*.26} {-h*.74}H{-h*.26}C{-h*.6} {-h*.66} {-h*.66} {-h*.1} {-h*.22} 0Z', f) + path(f'M{-h*.28} {-h*.73}Q0 {-h*.98} {h*.28} {-h*.73}Z', '#FFF') + circ(0, -h * .92, h * .07, '#E07C98') + at(0, -h * .36, peony(a, h * .2, PINK)) + line(f'M{-h*.44} {-h*.12}Q0 {h*.0} {h*.44} {-h*.12}', '#D9A05B', 1)
def stand(a):   # three-tier cake stand with macarons and tarts; stands on (0,0)
    o = rect(-1.4, -76, 2.8, 76, '#D9B26A') + circ(0, -79, 4, 'none', stroke='#D9B26A', sw=1.8)
    mac = lambda c, d: a.sym(path('M-6 -5Q-6 -10 0 -10Q6 -10 6 -5Z', c) + rect(-6, -5, 12, 2, '#fff') + path('M-6 -3Q-6 1 0 1Q6 1 6 -3Z', d))
    for y, w, its in ((-4, 34, 5), (-32, 26, 4), (-58, 17, 3)):
        o += ''.join(at((i - (its - 1) / 2) * w * 2 / (its + .6), y - 1, mac(*(('#F7B9C6', '#E07C98'), ('#CFE0C6', '#9DB78F'), ('#FFF0D2', '#EBCB8E'))[(i + its) % 3])) for i in range(its)) + ell(0, y, w, 4.4, a.lin('#FFFFFF', '#DCE4D8'), stroke='#D9B26A', sw=.8)
    return o
def table(a): return ell(0, 74, 50, 8, '#4B6349', o=.3) + path('M-50 -2Q-48 34 -56 72Q-42 80 -30 72Q-16 82 0 73Q16 82 30 72Q42 80 56 72Q48 34 50 -2Z', a.lin('#FFFFFF', '#F3F5EE', '#D7E0D1')) + ''.join(line(f'M{x} 4Q{x*1.05} 40 {x*1.1} 70', '#C6D2BF', 1.2) for x in (-38, -18, 4, 24, 42)) + ell(0, -2, 51, 10, '#FFFFFF', stroke='#D7E0D1', sw=1) + ''.join(at(-50 + i * 11.1, 5 + 5 * (1 - ((i - 4.5) / 4.5) ** 2), ring(6, 0, petal(5, 2, '#fff', stroke='#BECDB7', sw=.5))) for i in range(10)) + at(-20, -2, teapot(a, 34)) + at(24, -2, stand(a))
def hedge(a, W, y, H):   # clipped sage hedge with a soft leafy top
    t = a.tile(46, 46, ''.join(at(x, y_, leaf(17, 5.2, c, '#6D8C68'), r=r) for x, y_, r, c in ((8, 20, 20, '#A5BE9C'), (24, 14, -40, '#93B08A'), (40, 22, 70, '#B2C8A8'), (14, 42, 110, '#8FAC86'), (32, 40, -10, '#A9C1A0'), (4, 4, 160, '#9DB894'), (44, 44, -80, '#93B08A'))))
    r = a.rng; row = lambda d, cs: ''.join(at(x, y + d + r.uniform(-4, 4) - 7 * math.sin(x / 34), a.sym(leaf(22, 7.5, c, '#7F9E79')), r=r.uniform(-65, 65)) for x in range(-4, W + 6, 7) for c in (r.choice(cs),))
    return row(6, ('#C3D5B9', '#B5CAAB', '#CBDCC2')) + rect(0, y + 5, W, H, '#9DB894') + rect(0, y + 5, W, H, t) + row(16, ('#B9CEAF', '#A9C1A0')) + row(27, ('#A9C1A0', '#9DB894', '#B2C8A8')) + rect(0, y + 60, W, H - 60, a.lin(('#5F7F5E', 0, 0), ('#4F7150', 1, .55)))
def bush(a, n=9, w=90, seed=0):   # a peony bush spreading from (0,0)
    r = a.rng; o = ''.join(at(r.uniform(-w / 2, w / 2), r.uniform(-34, 0), pleaf(a, 46), r=r.uniform(-60, 60)) for _ in range(n)); C = (PINK, DEEP, CREAM)
    return o + ''.join(at(-w / 2 + w * (k + .5) / 5, -34 - 26 * math.sin(math.pi * (k + .5) / 5) + (k % 2) * 16, peony(a, (17, 21, 24, 19, 16)[k], C[(k + seed) % 3]), r=k * 31) for k in range(5))

# the opening
a = Art(400, 820, 3)
a.add(rect(0, 0, 400, 820, a.lin('#F3F6EC', '#E3ECDC', '#D3E0CB')), at(60, 40, glow(a, 260, '#FFF6DC', .95)), hedge(a, 400, 236, 420))
a.add(at(200, 640, f'<g transform="scale(1 .999)">{path(pointed(292, 410), a.lin("#A9C1A0", "#84A47F", "#6A8C69"))}</g>'), at(200, 640, path(pointed(292, 410), 'none', stroke='#FFFFFF', sw=7)), at(200, 640, path(pointed(312, 426), 'none', stroke='#FFFFFF', sw=2)))
for i in range(23):   # small climbing peonies up the white arch
    s = -1 if i % 2 else 1; k = i // 2; y = 640 - k * 34; 
    if k < 7: a.add(at(200 + s * 151, y, pleaf(a, 24), r=s * (40 + k * 9)), *( [at(200 + s * 150, y - 16, peony(a, 9, (CREAM, PINK)[k % 2]))] if k % 2 == 0 else []))
a.add(at(200, 226, pleaf(a, 36), r=-80), at(200, 226, pleaf(a, 36), r=80), at(200, 228, pleaf(a, 30), r=180), at(180, 232, peony(a, 13, CREAM)), at(222, 233, peony(a, 13, DEEP)), at(201, 224, peony(a, 18, PINK)))
a.add(rect(0, 636, 400, 190, a.lin('#C7D8B9', '#A9C29B', '#86A67C')), ell(200, 690, 190, 34, '#EFEBDD', o=.75), ''.join(line(f'M{x} {y}q-2 -7 -4 -9M{x} {y}q1 -8 3 -10', '#7F9E72', 1, o=.7) for x, y in ((a.rng.uniform(4, 396), a.rng.uniform(730, 815)) for _ in range(60))))
a.add(at(52, 660, bush(a, 9, 92)), chair(a), g('bloom', bouquet(a)))
a.add(g('veil', veil(a)), at(346, 652, table(a), s=.9), g('valance', swag(a, 400, 3, 40)), at(20, 826, bush(a, 8, 120, 1)), at(388, 830, bush(a, 8, 120, 2))); a.save(OUT + 'scene.svg')

# the page's first picture: the bouquet close up, veil drawn aside, a lace edge that belongs to the page below
a = Art(400, 480, 6); BG = '#FCF3F1'
a.add(rect(0, 0, 400, 480, a.lin('#DDE8D5', '#B9CEB0', '#9DB894')), hedge(a, 400, -20, 520), rect(0, 0, 400, 480, a.lin(('#EEF3E8', 0, .55), ('#EEF3E8', .6, .1), ('#EEF3E8', 1, 0))), at(110, 60, glow(a, 230, '#FFF8E4', .85)))
a.add(at(200, 290, bouquet(a), s=1.6).replace(f'translate(200 290)', 'translate(-120 -560)'))
a.add(swag(a, 400, 2, 62, 16))
for s in (-1, 1): a.add(at(200 + s * 200, 0, path('M0 0H-70C-62 120 -30 200 -8 260C-22 330 -26 420 -20 480H0Z', '#fff', o=.58) + ''.join(line(f'M{x} 0C{x*.9} 120 {x*.4} 200 {-4+x*.05} 262', '#fff', 1.4, o=.8) for x in (-56, -40, -24, -10)) + ''.join(at(-70 + 62 * (1 - math.cos(k / 14 * math.pi / 2)) + 2, k * 18.4, medallion(a, 9)) for k in range(14)) + line('M-14 262Q-6 270 2 262', '#E07C98', 7), sx=s))
a.add(path('M0 452' + ''.join(f'A20 20 0 0 1 {40*(i+1)} 452' for i in range(10)) + 'V480H0Z', BG), *(at(20 + 40 * i, 452, circ(0, -6, 3.4, '#C7D8BE') + circ(-10, -1, 2.2, '#C7D8BE') + circ(10, -1, 2.2, '#C7D8BE')) for i in range(10))); a.save(OUT + 'cover.svg')
a = Art(240, 48); a.add(line('M12 26Q60 14 98 26M142 26Q180 14 228 26', '#8FAC86', 1.4), *(at(x, y, leaf(13, 3.6, '#A5BE9C', '#7F9E79'), r=r) for x, y, r in ((30, 22, 60), (50, 19, 120), (70, 19, 60), (90, 23, 130), (210, 22, -60), (190, 19, -120), (170, 19, -60), (150, 23, -130))), at(120, 25, peony(a, 20, PINK))); a.save(OUT + 'divider.svg')
