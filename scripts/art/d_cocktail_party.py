"""Cocktail party (cocktail-party-001): a seventies bar in tangerine and teal; shake, pour a sunset, and the striped sun comes up."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/cocktail-party-001/assets/')
STR = ('#C8401F', '#F0702A', '#F9A72B', '#FFE3AE')
SUNSET = (('#FFE07A', 0), ('#FFB637', .3), ('#FF7A2C', .62), ('#E23A3E', .88), ('#B81F45', 1))
def wheel(a, r=40, c=('#F47B20', '#FFE9B8', '#FFA62E')):   # a citrus wheel, lit from upper left
    seg = a.sym(path(f'M0 {-r*.09}L{-r*.27} {-r*.7}Q0 {-r*.86} {r*.27} {-r*.7}Z', a.lin('#FFC45A', c[2]), stroke=c[2], sw=r*.05, join='round') + line(f'M{-r*.09} {-r*.62}L{-r*.03} {-r*.34}M{r*.1} {-r*.64}L{r*.05} {-r*.44}', '#FFE6A8', r * .035))
    return circ(0, 0, r, c[0]) + circ(0, 0, r * .91, c[1]) + ring(8, 0, seg) + circ(0, 0, r * .06, c[1]) + path(f'M{-r*.94} {-r*.1}A{r*.95} {r*.95} 0 0 1 {-r*.1} {-r*.94}', stroke='#FFD08A', sw=r * .045, cap='round')
def ice(a, s, r): return at(0, 0, rect(-s / 2, -s / 2, s, s, a.lin(('#fff', 0, .62), ('#fff', 1, .2), a=50), s * .16, stroke='#fff', sw=1.2, so=.65) + line(f'M{-s*.3} {s*.26}V{-s*.28}H{s*.1}', '#fff', 1.8, o=.8), r=r)
def mint(a): return ''.join(at(0, 0, leaf(l, w, '#4FA36A', '#1F6B4C'), r=d) for l, w, d in ((38, 12, -46), (38, 12, 40), (44, 13, -8), (24, 9, 74), (24, 9, -78)))
def straw(a, l, c='#E23A3E'): return f'<g clip-path="{a.clip(rect(-4.5, -l, 9, l, "#000", 2))}">' + rect(-5, -l, 10, l, '#FFF4DF') + ''.join(path(f'M-5 {-i*18}L5 {-i*18-7}V{-i*18-16}L-5 {-i*18-9}Z', c) for i in range(int(l / 18) + 1)) + rect(1, -l, 4, l, '#7A2A10', o=.14) + '</g>'
def tall(a, w, h, full=None, cls=None, fx=''):   # collins glass on (0,0); the drink can slide up inside
    d = f'M{-w*.5} {-h}L{-w*.42} {-6}Q{-w*.41} 0 {-w*.34} 0H{w*.34}Q{w*.41} 0 {w*.42} -6L{w*.5} {-h}Z'; inn = f'M{-w*.46} {-h*.9}L{-w*.385} {-h*.075}Q0 {-h*.045} {w*.385} {-h*.075}L{w*.46} {-h*.9}Z'
    drink = rect(-w * .5, -h * .9, w, h * .86, a.lin(*SUNSET)) + ell(0, -h * .9 + 3, w * .47, 6, '#FFF2B8') + ''.join(circ(x * w, -y * h, 2.2, '#FFF6D8', o=.7) for x, y in ((-.3, .5), (.22, .36), (-.12, .24), (.32, .62), (.02, .44), (-.24, .7)))
    o = shadow(w * .56, w * .09, .4) + path(d, '#E9FFFB', o=.2) + f'<g clip-path="{a.clip(path(inn, "#000"))}">' + (g(cls, drink) if cls else drink) + '</g>' + fx
    return o + at(-w * .14, -h * .7, ice(a, w * .36, 14)) + at(w * .16, -h * .52, ice(a, w * .36, -18)) + at(-w * .1, -h * .32, ice(a, w * .34, 32)) + path(d, stroke='#F2FFFC', sw=2, so=.75) + ell(0, -h, w * .5, w * .045, 'none', stroke='#F2FFFC', sw=2.2, so=.95) + line(f'M{-w*.39} {-h*.86}L{-w*.33} {-h*.2}', '#fff', w * .055, o=.6) + line(f'M{w*.38} {-h*.8}L{w*.35} {-h*.5}', '#fff', 2.4, o=.55)
def saucer(a, h, c=('#FF8A5C', '#D8324A')):
    b = h * .4; return shadow(h * .24, h * .04, .35) + ell(0, -2, h * .22, h * .035, '#EFFFFB', o=.85) + rect(-h * .013, -h * .56, h * .026, h * .55, '#EFFFFB', o=.85) + path(f'M{-b} {-h}Q{-b*.95} {-h*.58} 0 {-h*.54}Q{b*.95} {-h*.58} {b} {-h}Z', '#E9FFFB', o=.3) + path(f'M{-b*.96} {-h*.91}Q{-b*.82} {-h*.6} 0 {-h*.565}Q{b*.82} {-h*.6} {b*.96} {-h*.91}Z', a.lin(*c)) + ell(0, -h * .91, b * .96, h * .035, '#FFC6A0') + ell(0, -h, b, h * .042, 'none', stroke='#F2FFFC', sw=2.2) + line(f'M{-b*.8} {-h*.86}Q{-b*.66} {-h*.7} {-b*.3} {-h*.62}', '#fff', 3.4, o=.6)
def shaker(a):   # three-part steel shaker, 0,0 at its foot, 252 tall
    m = a.lin(('#5E7E80', 0), ('#F6FFFD', .2), ('#A9C6C4', .38), ('#54787A', .62), ('#D8ECE8', .82), ('#4A6A6E', 1), a=0)
    cap = path('M-24-214V-240Q-23-254 0-254Q23-254 24-240V-214Z', m) + rect(-26, -218, 52, 7, m, 3) + ell(-9, -244, 5, 2.6, '#fff', o=.9)
    sh = path('M-56-142Q-56-176-27-196V-212H27V-196Q56-176 56-142Z', m) + rect(-58, -146, 116, 9, m, 4) + line('M-26-196H26', '#45676A', 1.4)
    b = path('M-55-138L-43-8Q-42 0-34 0H34Q42 0 43-8L55-138Z', m)
    band = ''.join(path(f'M{-(54.5-y*.092-.1)} {-138+y}L{-(54.5-(y+11)*.092)} {-127+y}H{54.5-(y+11)*.092}L{54.5-y*.092} {-138+y}Z', c) for y, c in ((34, STR[0]), (46, STR[1]), (58, STR[2]), (70, STR[3])))
    return g('cpCap', cap) + b + band + path('M-55-138L-43-8Q-42 0-34 0H34Q42 0 43-8L55-138Z', a.lin(('#0A3A40', 0, .34), ('#fff', .2, .42), ('#fff', .34, 0), ('#0A3A40', .62, .28), ('#fff', .83, .2), ('#0A3A40', 1, .36), a=0)) + sh
def tiles(a, y, h, W=400, s=50):   # half-round seventies tiles
    t = a.tile(s * 2, s * 2, rect(0, 0, 2 * s, 2 * s, '#0B4A50') + ''.join(at(x * s, yy * s, path(f'M0 {s}A{s} {s} 0 0 1 {s} 0V{s}Z' if (x + yy) % 2 == 0 else f'M0 0A{s} {s} 0 0 0 {s} {s}V0Z', c) + path(f'M{s*.5} {s}A{s*.5} {s*.5} 0 0 1 {s} {s*.5}V{s}Z' if (x + yy) % 2 == 0 else f'M{s*.5} 0A{s*.5} {s*.5} 0 0 0 {s} {s*.5}V0Z', c2)) for x, yy, c, c2 in ((0, 0, '#F0702A', '#FFE3AE'), (1, 0, '#137C80', '#F9A72B'), (0, 1, '#137C80', '#F9A72B'), (1, 1, '#C8401F', '#FFE3AE'))))
    return f'<g transform="translate(0 {y})">{rect(0, 0, W, h, t)}</g>'
def lamp(x, y, s=1): return at(x, y, line('M0-420V-50', '#0A3A40', 2.4) + path('M-46 0A46 46 0 0 1 46 0Z', '#F0702A') + path('M-46 0A46 46 0 0 1-8-45Q-30-28-30 0Z', '#FF9A4E') + rect(-9, -54, 18, 12, '#C8401F', 3) + ell(0, 0, 46, 8, '#FFE3AE'), s=s)
def bar(a, y, W=400): return rect(0, y, W, 18, a.lin('#FFF0CF', '#E7C48A')) + rect(0, y + 18, W, 7, '#0A3A40', o=.55)
def cherries(): return line('M-12-10Q-6-44 16-52Q14-28 14-10', '#2E7A54', 2.4) + ''.join(circ(x, -9, 11, '#C2203C') + ell(x - 4, -13, 3, 2, '#FFB0A6') for x in (-12, 14))
def half(a, r): return ell(0, 1, r * 1.1, r * .16, '#0A3A40', o=.35) + path(f'M{-r} {-r*.08}A{r} {r} 0 0 0 {r} {-r*.08}Z', '#F47B20', t=f'translate(0 {-r*.86})') + at(0, -r * .92, '<g transform="scale(1 .3)">' + wheel(a, r) + '</g>')
a = Art(); Y = 680
a.add(rect(0, 0, 400, 820, a.lin('#0C4E55', '#11767A', '#17908C')), at(200, Y, ''.join(circ(0, 0, r, 'none', stroke='#0A464C', sw=2, so=.6) for r in (236, 206, 176, 146))))
a.add(g('cpGlow', at(200, Y - 40, glow(a, 330, '#FFB04A', .55))), *(g(f'cpArc a{i}', path(f'M{200-r} {Y}A{r} {r} 0 0 1 {200+r} {Y}Z', c), svg_origin=True) for i, (r, c) in enumerate(((236, STR[0]), (206, STR[1]), (176, STR[2]), (146, STR[3])))))
a.add(g('cpLamps', lamp(50, 336, .8), lamp(350, 336, .8)), bar(a, Y), tiles(a, Y + 25, 140))
a.add(at(362, Y + 3, cherries()), at(42, Y + 5, half(a, 24)))
a.add(g('cpStream', path('M277 440Q283 446 283 470V662H290V470Q291 446 284 436Z', a.lin('#FFE9A0', '#FFB637'))), at(286, Y + 5, g('cpMint', at(24, -190, mint(a), r=22)) + at(-6, -34, straw(a, 206), r=11) + tall(a, 104, 196, cls='cpLiq')), g('cpWheel', at(246, 494, wheel(a, 36), r=12)))
a.add(at(124, Y + 5, shadow(50, 8, .4)), g('cpShaker', at(124, Y + 5, shaker(a)), svg_origin=True)); a.save(OUT + 'scene.svg')
def party(a, W, H):   # three glasses against the striped sun
    y = H - 78; a.add(rect(0, 0, W, H, a.lin('#0E5C62', '#17908C')), at(W * .5, y, glow(a, 330, '#FFB04A', .6)), *(path(f'M{W/2-r} {y}A{r} {r} 0 0 1 {W/2+r} {y}Z', c) for r, c in ((262, STR[0]), (224, STR[1]), (186, STR[2]), (148, STR[3]))))
    a.add(bar(a, y), tiles(a, y + 25, 80, W)); a.add(at(W * .5 + 26, y - 262, mint(a), r=20), at(W * .5 - 2, y - 40, straw(a, 276), r=9), at(W * .5, y + 8, tall(a, 128, 264)), at(W * .5 - 58, y - 252, wheel(a, 48), r=14))
    a.add(at(W * .5 - 126, y + 10, saucer(a, 190)), at(W * .5 - 146, y - 172, '<g transform="scale(.9 .3)">' + wheel(a, 26) + '</g>'), at(W * .5 + 118, y + 10, saucer(a, 158, ('#FFD35C', '#F0702A'))), at(W * .5 + 120, y - 134, cherries(), s=.8), at(W * .5 + 176, y + 10, half(a, 22)))
a = Art(400, 480); party(a, 400, 480); a.save(OUT + 'cover.svg')
a = Art(240, 40); a.add(*(path(f'M{120-r} 34A{r} {r} 0 0 1 {120+r} 34Z', c) for r, c in ((30, STR[0]), (24, STR[1]), (18, STR[2]), (11, '#11767A'))), *(rect(x, y, 82, 4, c, 2) for x in (4, 154) for y, c in ((18, STR[0]), (24, STR[1]), (30, STR[2])))); a.save(OUT + 'divider.svg')
