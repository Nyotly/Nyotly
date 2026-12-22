"""Little Chef Day (little-chef-day-001): a big mixing bowl on blue gingham; stir, and cookies in chef hats jump on to the tray."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/little-chef-day-001/assets/')
WOOD = ('#E9B675', '#C98A45', '#9A5F28')
def gingham(a, s=36, c='#2F6FC4'): return a.tile(s, s, rect(0, 0, s, s, '#FFFFFF') + rect(0, 0, s / 2, s, c, o=.42) + rect(0, 0, s, s / 2, c, o=.42) + rect(0, 0, s / 2, s / 2, c, o=.3))
def chef_hat(a, w=60):   # stands on (0,0)
    f = a.lin('#FFFFFF', '#FFFFFF', '#D9E3F2', a=20); k = dict(stroke='#A9BAD2', sw=max(.8, w * .018), join='round')
    o = path(f'M{-w*.3} {-w*.2}C{-w*.62} {-w*.24} {-w*.64} {-w*.68} {-w*.3} {-w*.66}C{-w*.24} {-w*.98} {w*.24} {-w*.98} {w*.3} {-w*.66}C{w*.64} {-w*.68} {w*.62} {-w*.24} {w*.3} {-w*.2}Z', f, **k)
    o += line(f'M{-w*.15} {-w*.24}Q{-w*.2} {-w*.4} {-w*.16} {-w*.52}M{w*.02} {-w*.24}V{-w*.56}M{w*.17} {-w*.24}Q{w*.22} {-w*.4} {w*.17} {-w*.5}', '#B9C8DD', max(.8, w * .02))
    return o + path(f'M{-w*.31} {-w*.24}Q0 {-w*.17} {w*.31} {-w*.24}L{w*.29} 0Q0 {w*.07} {-w*.29} 0Z', a.lin('#FFFFFF', '#E3EBF6'), **k)
def cookie(a, r=24, chips=0, face=True):
    o = ell(0, r * .98, r * .8, r * .13, '#12305E', o=.22) + circ(0, 0, r, '#A9662B') + circ(-r * .02, -r * .04, r * .96, a.rad('#F6CC86', '#E0A354', '#C98440', cx=.38, cy=.3, r=.8))
    for x, y, s in (((-.62, -.3, .13), (.6, -.36, .14), (.1, -.7, .12), (-.5, .52, .12), (.58, .42, .13)), ((-.55, -.5, .13), (.45, -.62, .12), (.72, .1, .12), (.3, .7, .13), (-.7, .28, .12)), ((-.2, -.7, .13), (.66, -.2, .13), (-.72, -.08, .12), (-.35, .68, .13), (.52, .56, .12)))[chips % 3]:
        o += ell(x * r, y * r, s * r, s * r * .86, '#5A2C14') + ell(x * r - s * r * .3, y * r - s * r * .3, s * r * .3, s * r * .2, '#A8683C')
    if face: o += ''.join(circ(x * r, -r * .08, r * .085, '#3A1C10') + circ(x * r + r * .03, -r * .11, r * .03, '#fff') + ell(x * 1.65 * r, r * .14, r * .13, r * .08, '#E8705A', o=.75) for x in (-.3, .3)) + line(f'M{-r*.2} {r*.14}Q0 {r*.4} {r*.2} {r*.14}', '#3A1C10', r * .07)
    return o
def jar(a, h, c, dots, lid='#E4502E', w=.72):   # glass jar on (0,0)
    w = h * w; o = rect(-w / 2, -h * .84, w, h * .84, '#EFF8FF', 6, stroke='#9FC0DE', sw=1.2) + rect(-w / 2 + 3, -h * .6, w - 6, h * .57, c, 4)
    o += ''.join(circ(-w / 2 + 8 + (i * 9.7) % (w - 16), -h * .1 - (i * 7.3) % (h * .44), 2.6, dots) for i in range(16)) if dots else ''
    return o + rect(-w * .54, -h, w * 1.08, h * .18, lid, 4) + rect(-w * .54, -h, w * 1.08, h * .06, '#fff', 3, o=.28) + rect(-w / 2 + 4, -h * .78, 4, h * .64, '#fff', 2, o=.7)
def whisk(l=110): return rect(-4, 0, 8, l * .42, '#E4502E', 4) + ''.join(path(f'M0 {l*.4}C{-x} {l*.62} {-x} {l} 0 {l}C{x} {l} {x} {l*.62} 0 {l*.4}Z', 'none', stroke='#7F93AE', sw=1.8) for x in (l * .24, l * .13, l * .03))
def spatula(a, l=110): return rect(-3.5, 0, 7, l * .66, a.lin(*WOOD, a=0), 3) + rect(-13, l * .6, 26, l * .4, '#3AA66B', 9) + rect(-8, l * .66, 4, l * .27, '#fff', 2, o=.4)
def spoon(a, l=230): return ell(0, 8, 17, 24, a.lin(*WOOD, a=0)) + rect(-5.5, -l, 11, l, a.lin(*WOOD, a=0), 5) + rect(-2.5, -l + 6, 2.5, l - 20, '#fff', 1, o=.3)
def bowl_back(a): return ell(0, 0, 134, 40, '#1C4E96') + ell(0, 2, 126, 35, '#DCEBFA') + ell(0, 7, 118, 30, '#B4CFEB')
def bowl_front(a):
    b = a.lin('#3E82D8', '#5B9CEB', '#2A66B8', '#1C4E96', a=0)
    o = path('M-134 0C-132 86 -78 136 -52 142H52C78 136 132 86 134 0C110 54 -110 54 -134 0Z', b) + path('M-134 0C-110 54 110 54 134 0L132 14C108 66 -108 66 -132 14Z', '#fff', o=.9)
    return o + ''.join(circ(x, y, 7, '#fff', o=.92) for x, y in ((-92, 72), (-54, 86), (-14, 91), (26, 90), (64, 83), (98, 68), (-72, 108), (-34, 116), (6, 119), (46, 114), (80, 102))) + path('M-118 40C-110 84 -84 116 -62 130C-92 108 -108 76 -112 44Z', '#fff', o=.35)
def lemon(a, r=15): return shadow(r * 1.1, 3, .2, '#12305E') + path(f'M{-r*1.45} {-r*.95}Q{-r*1.1} {-r*1.1} {-r*.95} {-r*1.5}C{-r*.4} {-r*2.1} {r*.5} {-r*2.1} {r*.95} {-r*1.45}Q{r*1.15} {-r*1.1} {r*1.45} {-r*.95}Q{r*1.1} {-r*.8} {r*.95} {-r*.5}C{r*.4} {r*.1} {-r*.5} {r*.1} {-r*.95} {-r*.45}Q{-r*1.1} {-r*.8} {-r*1.45} {-r*.95}Z', a.rad('#FFF07A', '#F2BE16', cx=.38, cy=.3, r=.8)) + ell(-r * .35, -r * 1.35, r * .3, r * .14, '#fff', o=.6)
def banana_slice(r=12): return ell(0, 0, r, r * .68, '#F0D37E') + ell(0, -1, r * .86, r * .55, '#FFF6D2') + ''.join(ell(*pt(r * .3, k * 120), 1.4, 1, '#B98A3A') for k in range(3))
def strawberry(a, r=15): return path(f'M0 {r*1.2}C{-r*1.3} {r*.3} {-r*1.1} {-r*.8} 0 {-r*.6}C{r*1.1} {-r*.8} {r*1.3} {r*.3} 0 {r*1.2}Z', a.rad('#FF7A5E', '#D92B2B', cx=.35, cy=.25, r=.9)) + ''.join(ell(x * r, y * r, 1, 1.6, '#FFE08A') for x, y in ((-.4, -.1), (.1, -.2), (.5, 0), (-.2, .35), (.3, .4), (0, .8))) + ring(5, 0, at(0, 0, leaf(r * .7, r * .2)), 0).join(('<g transform="translate(0 %s)">' % R(-r * .62), '</g>'))
def tray(a, w, h): return ell(0, h * .34, w * 1.0, h, '#12305E', o=.2) + ell(0, 0, w, h, a.lin('#F4F8FC', '#A9B9CC')) + ell(0, -2, w * .94, h * .86, a.lin('#8EA2BA', '#C9D6E4', '#E4ECF5'))
def wall(a, W, H):
    t = a.tile(50, 50, line('M0 0H50M0 0V50', '#FFF6C9', 2.4)); return rect(0, 0, W, H, a.lin('#FFDF6B', '#FFE98F')) + rect(0, 0, W, H, t)
def shelf(a, y):
    o = rect(18, y + 10, 364, 10, '#C98A0A', o=.18) + ''.join(at(x, y, z) for x, z in ((62, jar(a, 58, '#F2C27A', '#9A5F28')), (108, jar(a, 44, '#FFFFFF', None, '#3AA66B', .9)), (292, jar(a, 48, '#8A4A22', '#5A2C14', '#2F6FC4', .85)), (340, jar(a, 62, '#FBE9F0', '#E8508A', '#E4502E', .66))))
    return o + rect(22, y, 356, 11, a.lin(*WOOD[:2]), 4)
def scene(a):
    a.add(wall(a, 400, 820)); a.add(shelf(a, 318))
    a.add(*(circ(x, 334, 3, '#7F93AE') for x in (48, 88, 312, 352)), at(48, 334, whisk(104), r=3), at(90, 334, spatula(a, 92), r=-2), at(312, 334, whisk(82), r=-3), at(353, 334, path('M-4 0H4V56H-4Z', '#2F6FC4') + circ(0, 72, 21, a.rad('#E9F1FA', '#8EA2BA')) + ''.join(circ(x * 7, 72 + y * 7, 1.8, '#5F7590') for x in (-1, 0, 1) for y in (-1, 0, 1)), r=2))
    a.add(rect(0, 500, 400, 330, '#fff'), at(0, 500, f'<g transform="scale(1 .72)">{rect(0, 0, 400, 460, gingham(a))}</g>'), rect(0, 500, 400, 46, a.lin(('#12305E', 0, .3), ('#12305E', 1, 0))))
    a.add(at(200, 588, shadow(120, 17, .3, '#12305E')), at(200, 450, bowl_back(a)))
    clip = a.clip(ell(200, 459, 116, 28, '#000')); sw = lambda c1, c2: circ(0, 0, 120, c1) + ''.join(path(f'M0 0C40 {-r_} 90 {-20} 112 40C70 14 40 30 0 0Z', c2, o=.8, t=f'rotate({q})') for q, r_ in ((0, 60), (90, 50), (180, 60), (270, 50))) + circ(0, 0, 14, c2)
    a.add(f'<g clip-path="{clip}">', at(200, 459, f'<g transform="scale(1 .27)">{g("swirl", sw("#FFF0BE", "#F7DA8C"))}</g>'), g('choc', at(200, 459, f'<g transform="scale(1 .27)">{g("swirl", sw("#C98440", "#8A4A22"))}</g>')),
        *(g(f'add i{i}', at(x, y, z)) for i, (x, y, z) in enumerate(((132, 452, strawberry(a, 11)), (166, 466, banana_slice(12)), (252, 466, strawberry(a, 12)), (276, 452, banana_slice(11))))), '</g>')
    a.add(g('spoon', at(200, 464, spoon(a, 200), r=17)), at(200, 450, bowl_front(a)))
    a.add(at(36, 588, lemon(a, 15), r=-10), at(68, 602, lemon(a, 13), r=8), at(352, 574, strawberry(a, 15)), at(330, 590, strawberry(a, 12), r=-20))
    a.add(at(200, 672, tray(a, 178, 34)))
    for i, x in enumerate((62, 131, 200, 269, 338)): a.add(g(f'ck k{i}', at(x, 662 + (10 if i in (1, 2, 3) else 0) + (4 if i == 2 else 0), cookie(a, 29, i)), g('hat', at(x - 1, 639 + (10 if i in (1, 2, 3) else 0) + (4 if i == 2 else 0), chef_hat(a, 42), r=(-8, 5, -4, 6, 9)[i]))))
def cover(a, W=400, H=480, wide=False):
    a.add(wall(a, W, H), shelf(a, 128), bunting(a, 400, 0, 12, 12, ('#E4502E', '#2F6FC4', '#3AA66B', '#FFFFFF')))
    a.add(rect(0, 288, W, 200, '#fff'), at(0, 288, f'<g transform="scale(1 .72)">{rect(0, 0, 400, 270, gingham(a))}</g>'), rect(0, 288, W, 34, a.lin(('#12305E', 0, .25), ('#12305E', 1, 0))))
    a.add(at(92, 322, shadow(60, 9, .25, '#12305E')), at(92, 252, f'<g transform="scale(.5)">{bowl_back(a)}{ell(0, 9, 112, 26, "#8A4A22")}{at(20, 0, spoon(a, 190), r=24)}{bowl_front(a)}</g>'))
    a.add(at(316, 318, shadow(34, 7, .25, '#12305E') + path('M-27 0Q-32 -50 -24 -92H24Q32 -50 27 0Q0 8 -27 0Z', '#EAF4FF', stroke='#9FC0DE', sw=1.4) + path('M-26 -3Q-30 -40 -25 -70Q0 -62 25 -70Q30 -40 26 -3Q0 5 -26 -3Z', '#FFFFFF') + ell(0, -92, 24, 6, '#CFE2F4') + line('M8 -110L-6 -20', '#E4502E', 5) + line('M8 -110L-6 -20', '#fff', 5, dash='5 9', st='stroke-linecap:butt')))
    a.add(at(200, 398, tray(a, 186, 42)))
    for i, (x, y, r) in enumerate(((118, 352, 34), (282, 352, 34), (200, 350, 42), (66, 392, 36), (334, 392, 36), (150, 402, 40), (250, 402, 40))): a.add(at(x, y, cookie(a, r, i) + at(-1, -r * .8, chef_hat(a, r * 1.42), r=(-6, 7, -2, -12, 11, 4, -5)[i])))
a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg')
a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
a = Art(240, 44); a.add(rect(0, 24, 240, 8, gingham(a, 8)), at(120, 40, chef_hat(a, 44)), at(66, 28, cookie(a, 11, 0, False)), at(174, 28, cookie(a, 11, 1, False))); a.save(OUT + 'divider.svg')
