"""Pet birthday (pet-birthday-001): an Indie dog and a grey cat wait beside a bone-topped cake; the guest throws the ball."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/pet-birthday-001/assets/')
TE, TD, TL = '#1D7F80', '#0E5558', '#58B0AC'
TAN, TAD, TAL, CR, INK, CO = '#D99A5B', '#B5743A', '#EDB97F', '#FFF4E2', '#3A2418', '#F0623F'
GR, GD, GL = '#8C949E', '#666E79', '#B4BBC3'
def paw(r, c, **k): return at(0, 0, path(f'M0 {-r*.1}C{r*.5} {-r*.1} {r*.75} {r*.42} {r*.6} {r*.68}C{r*.42} {r*.95} {r*.2} {r*.72} 0 {r*.72}C{-r*.2} {r*.72} {-r*.42} {r*.95} {-r*.6} {r*.68}C{-r*.75} {r*.42} {-r*.5} {-r*.1} 0 {-r*.1}Z', c, **k) + ''.join(at(x * r, y * r, ell(0, 0, r * .2, r * .29, c, **k), r=q) for x, y, q in ((-.72, -.08, -24), (-.28, -.5, -8), (.28, -.5, 8), (.72, -.08, 24))))
def bone(l, c='#FFF8EA', d='#D9C3A0'): w = l * .13; return path(f'M{-l*.32} {-w}H{l*.32}C{l*.34} {-w*2.6} {l*.56} {-w*2.2} {l*.48} 0C{l*.56} {w*2.2} {l*.34} {w*2.6} {l*.32} {w}H{-l*.32}C{-l*.34} {w*2.6} {-l*.56} {w*2.2} {-l*.48} 0C{-l*.56} {-w*2.2} {-l*.34} {-w*2.6} {-l*.32} {-w}Z', c, stroke=d, sw=1.4, join='round')
def hat(a, h, c1, c2, pom): return path(f'M{-h*.36} 0Q0 {h*.16} {h*.36} 0L0 {-h}Z', a.lin(c1, c1, c2, a=0)) + ''.join(circ(x * h, y * h, h * .05, CR) for x, y in ((-.14, -.14), (.1, -.24), (-.05, -.44), (.17, -.02), (.05, -.64))) + ''.join(circ(*[v * h for v in (math.cos(t) * .09, -1 + math.sin(t) * .09)], h * .07, pom) for t in range(0, 7)) + circ(0, -h, h * .07, '#fff', o=.5)
def eye(x, y, r, s=1): return circ(x, y, r, '#24140C') + circ(x + r * .3, y - r * .35, r * .34, '#fff') + circ(x - r * .3, y + r * .4, r * .16, '#fff', o=.8)
def doghead(a, up=False):   # face to the guest; (0,0) is the middle of the face; about 124 wide
    f = a.lin(TAL, TAN, TAD, a=70); o = ''
    for s in (-1, 1): o += at(0, 0, path('M-50 -26C-60 -52 -60 -78 -54 -92C-36 -86 -20 -70 -14 -54Z', a.lin(TAN, TAD)) + path('M-47 -34C-53 -52 -53 -68 -50 -78C-38 -72 -28 -62 -23 -52Z', '#E8A79A') + path('M-54 -92C-36 -86 -26 -77 -20 -68C-32 -60 -48 -62 -57 -70C-57 -80 -56 -88 -54 -92Z', '#A5642F'), sx=s)
    o += path('M-52 -14C-54 -46 -30 -62 0 -62C30 -62 54 -46 52 -14C52 8 34 20 28 34C22 48 10 52 0 52C-10 52 -22 48 -28 34C-34 20 -52 8 -52 -14Z', f)
    o += path('M-5 -61C-6 -34 -14 -20 -25 -4C-36 12 -28 40 -14 47Q0 54 14 47C28 40 36 12 25 -4C14 -20 6 -34 5 -61Z', a.lin('#FFFFFF', '#FFF2DF')) + ''.join(ell(s * 24, -22, 12, 9, TAD, o=.35) + eye(s * 24, -14, 7.4) + line(f'M{s*17} -31Q{s*24} -36 {s*32} -31', TAD, 3) for s in (-1, 1))
    o += path('M-15 27Q0 40 15 27Q13 53 0 54Q-13 53 -15 27Z', '#7A2A22') + path('M-9 36Q0 30 9 36V50Q8 62 0 62Q-8 62 -9 50Z', a.lin('#E8697A', '#F596A0')) + line('M0 38V54', '#C94A5E', 1.4)
    o += path('M0 14C-3 28 -20 32 -27 22M0 14C3 28 20 32 27 22', '#FFFDF6', stroke=INK, sw=2.4, cap='round') + path('M-13 2C-13 -6 13 -6 13 2C13 10 4 15 0 15C-4 15 -13 10 -13 2Z', INK) + ell(-4, -.5, 4, 2, '#fff', o=.55) + ''.join(circ(s * x, y, 1.1, TAD) for s in (-1, 1) for x, y in ((14, 18), (19, 14), (20, 20)))
    return o
def dog(a, head=True):   # sitting, front view, stands on (0,0), about 236 high
    f = a.lin(TAL, TAN, TAD, a=60); o = ell(4, -1, 82, 11, INK, o=.28)
    o += g('pbTail', path('M36 -20C76 -14 100 -44 88 -84C84 -98 68 -98 70 -84C74 -56 56 -44 32 -42Z', TAD) + path('M88 -84C84 -98 68 -98 70 -84C71 -76 71 -72 69 -67C76 -62 84 -62 90 -67C90 -73 90 -78 88 -84Z', '#FFF4E2'))
    o += ''.join(ell(s * 44, -30, 29, 33, a.lin(TAN, TAD)) + ell(s * 54, -8, 24, 10, TAL) for s in (-1, 1)) + path('M-46 -24C-56 -84 -44 -150 0 -150C44 -150 56 -84 46 -24C36 -6 -36 -6 -46 -24Z', f)
    o += path('M0 -140C-26 -132 -30 -92 -22 -62Q0 -44 22 -62C30 -92 26 -132 0 -140Z', a.lin('#FFFFFF', '#FFEFD8')) + ''.join(path(f'M{s*8} -84C{s*6} -50 {s*6} -26 {s*7} -8Q{s*20} -1 {s*33} -8C{s*34} -30 {s*37} -60 {s*36} -88Z', a.lin(TAN, TAL)) + path(f'M{s*3} -6C{s*2} -20 {s*36} -20 {s*37} -6Q{s*36} 3 {s*20} 3Q{s*4} 3 {s*3} -6Z', '#FFF6E8') + line(f'M{s*15} -8V1M{s*25} -8V1', '#D9B68A', 1.5) for s in (-1, 1))
    return o + path('M-34 -139Q0 -120 34 -139L33 -127Q0 -108 -33 -127Z', TE) + at(0, -110, circ(0, 0, 11, a.lin('#FFE08A', '#D9992A')) + at(0, -1, paw(6.5, '#8A5A12'))) + g('pbDog', at(0, -176, doghead(a) + at(4, -58, hat(a, 46, CO, '#C9421F', '#FFD467'), r=5)))
def cathead(a):   # about 100 wide
    f = a.lin(GL, GR, GD, a=70); o = ''
    for s in (-1, 1): o += at(0, 0, path('M-44 -16C-48 -42 -47 -60 -43 -68C-30 -60 -18 -50 -10 -40Z', a.lin(GR, GD)) + path('M-40 -26C-42 -42 -42 -50 -39 -56C-31 -50 -24 -44 -19 -38Z', '#E8A7A7'), sx=s)
    o += path('M-46 -4C-48 -32 -26 -44 0 -44C26 -44 48 -32 46 -4C44 22 22 34 0 34C-22 34 -44 22 -46 -4Z', f) + ''.join(line(d, GD, 3.4) for d in ('M0 -42V-28', 'M-11 -41L-8 -29', 'M11 -41L8 -29', 'M-45 -4L-33 -3', 'M45 -4L33 -3', 'M-43 6L-33 4', 'M43 6L33 4'))
    o += ell(-9, 14, 13, 11, '#FFFDF8') + ell(9, 14, 13, 11, '#FFFDF8') + ell(0, 24, 11, 8, '#FFFDF8')
    for s in (-1, 1): o += ell(s * 20, -6, 9.5, 10.5, a.lin('#D6E77A', '#8DB23C')) + ell(s * 20, -6, 3.6, 8.6, '#1D1712') + circ(s * 20 + 2.6, -10, 2.4, '#fff') + line(f'M{s*20-10} -7Q{s*20} -20 {s*20+10} -7', '#3E444C', 2.2)
    return o + path('M-6 6H6Q4 13 0 13Q-4 13 -6 6Z', '#E07A7A') + line('M0 13V18M0 18Q-6 25 -12 20M0 18Q6 25 12 20', '#3E444C', 2) + ''.join(line(f'M{s*20} {y}L{s*56} {y2}', '#F4F6F8', 1.3) for s in (-1, 1) for y, y2 in ((13, 6), (17, 17), (20, 27)))
def cat(a):   # sitting, stands on (0,0), about 190 high
    f = a.lin(GL, GR, GD, a=60); o = ell(0, -1, 62, 9, INK, o=.28)
    o += g('pbCTail', path('M30 -16C68 -14 74 -56 58 -86C50 -100 36 -92 42 -80C54 -56 46 -38 22 -36Z', GD) + path('M58 -86C50 -100 36 -92 42 -80L46 -72Q56 -72 62 -78Q60 -83 58 -86Z', '#FFFDF8'))
    o += path('M-40 -16C-52 -70 -36 -112 0 -112C36 -112 52 -70 40 -16C34 0 -34 0 -40 -16Z', f) + ''.join(line(f'M{s*43} {y}Q{s*32} {y+2} {s*28} {y+8}', GD, 4) for s in (-1, 1) for y in (-62, -46, -30)) + path('M0 -106C-20 -98 -20 -72 -14 -52Q0 -44 14 -52C20 -72 20 -98 0 -106Z', '#FFFDF8')
    o += ''.join(path(f'M{s*4} -58V-6Q{s*14} 0 {s*25} -6L{s*27} -58Z', a.lin(GR, GL)) + path(f'M{s*1} -5C{s*1} -15 {s*28} -15 {s*28} -5Q{s*27} 2 {s*14} 2Q{s*2} 2 {s*1} -5Z', '#FFFDF8') + line(f'M{s*10} -6V0M{s*18} -6V0', '#C9CDD2', 1.3) for s in (-1, 1))
    return o + path('M-27 -103Q0 -88 27 -103L26 -94Q0 -78 -26 -94Z', CO) + at(0, -80, circ(0, 0, 6.5, a.lin('#FFE08A', '#D9992A')) + line('M-4 1H4M0 1V5', '#8A5A12', 1.2)) + g('pbCat', at(0, -136, cathead(a) + at(-3, -40, hat(a, 38, '#FFD467', '#E8A62B', CO), r=-6)))
def petcake(a, w, lit='pbFl'):   # stands on (0,0); two tiers, paw prints, a bone and one candle; total height about 1.2 w
    b = a.lin('#C98A4B', '#F0C48C', '#D99F60', a=0); ic = a.lin('#8FD0C9', '#BFE8E1', '#7CC3BC', a=0); o = ell(0, 1, w * .66, w * .07, INK, o=.25) + ell(0, -3, w * .64, w * .075, '#fff') + ell(0, -5, w * .58, w * .055, '#E6EFEA')
    for tw, y0, th in ((w, -4, w * .4), (w * .66, -4 - w * .4, w * .32)):
        o += path(f'M{-tw/2} {y0-th}V{y0}Q0 {y0+w*.08} {tw/2} {y0}V{y0-th}Z', b) + ell(0, y0 - th, tw / 2, w * .055, '#CDEFE9')
        n = 9; k = tw / n; dr = (.36, .2, .42, .24, .34, .2, .44, .22, .34); o += path(f'M{-tw/2} {y0-th}' + ''.join(f'V{y0-th+th*dr[i]*.7+math.sin((i+.5)/n*math.pi)*w*.05:.1f}q{k/2:.1f} {k*.62:.1f} {k:.1f} 0' for i in range(n)) + f'V{y0-th}Q0 {y0-th+w*.1} {-tw/2} {y0-th}Z', ic)
    o += ''.join(at(x * w, -w * .13 + (1 - abs(x) * 2) * w * .035, paw(w * .05, INK, o=.85), r=x * 30) for x in (-.32, 0, .32)) + ''.join(at(x * w, -w * .53, bone(w * .15), r=x * -40) for x in (-.15, .15))
    return o + at(-w * .15, -w * .76, bone(w * .36, CR), r=-62) + at(w * .13, -w * .72, candle(a, w * .34, (CO, '#FFE8C2'), False)) + g(lit, at(w * .13, -w * 1.06, glow(a, w * .34, '#FFD98A', .9) + flame(w * .16)))
def ball(r=20): return circ(0, 0, r, '#D5E84A') + path(f'M{-r*.98} {-r*.2}A{r} {r} 0 0 0 {r*.5} {r*.87}A{r} {r} 0 0 1 {-r*.98} {-r*.2}Z', '#A9BE2A') + line(f'M{-r*.82} {-r*.56}Q{-r*.1} {-r*.1} {-r*.5} {r*.86}M{r*.82} {-r*.56}Q{r*.1} {r*.1} {r*.6} {r*.8}', '#fff', r * .13) + ell(-r * .1, -r * .6, r * .34, r * .16, '#fff', o=.55)
def wall(a, W, H, fl):
    t = a.tile(64, 72, at(16, 20, paw(8, '#fff', o=.1), r=-14) + at(48, 56, bone(20, '#ffffff', 'none').replace('fill="#ffffff"', 'fill="#fff" fill-opacity=".09"'), r=24))
    a.add(rect(0, 0, W, fl, a.lin('#2A9391', TE, '#176D70')), rect(0, 0, W, fl, t), at(W * .36, fl * .42, glow(a, W * .9, '#BDF0E4', .32)))
def flags(a, y, cls):
    cs = (CO, '#FFD467', CR, '#EDB97F'); return g(cls, line(f'M-6 {y}Q200 {y+66} 406 {y}', '#FFF4E2', 1.8), *(at(400 * (i + .5) / 9, y + 132 * ((i + .5) / 9) * (1 - (i + .5) / 9), path('M-15 0H15V24L0 36L-15 24Z', cs[i % 4]) + at(0, 13, paw(7.5, TD if i % 4 else '#fff')), r=(4 - i) * -2.2) for i in range(9)))
def frame_(w, h, art): return rect(-w / 2 + 3, -h / 2 + 5, w, h, INK, 4, o=.28) + rect(-w / 2, -h / 2, w, h, CR, 4) + rect(-w / 2 + 6, -h / 2 + 6, w - 12, h - 12, TL, 2) + art
def scene(a):
    wall(a, 400, 820, 560)
    a.add(at(62, 316, frame_(68, 78, at(0, 2, paw(20, CR))), r=-3), at(338, 344, frame_(62, 54, at(0, 0, path('M-20 0C-10 -13 8 -12 14 0L23 -9V9L14 0C8 12 -10 13 -20 0Z', CR) + circ(-11, -2, 2, TD))), r=3), at(200, 300, g('')))
    a.add(rect(0, 548, 400, 14, '#F7E3C4'), rect(0, 560, 400, 3, '#A8763F'), rect(0, 563, 400, 260, a.lin('#E9BE87', '#D39C5E')), *(line(f'M0 {y}H400', '#B98048', 1.2, o=.5) for y in (594, 634, 686, 752)), *(line(f'M{x} {y}V{y2}', '#B98048', 1.2, o=.5) for x, y, y2 in ((70, 563, 594), (250, 563, 594), (160, 594, 634), (340, 594, 634), (40, 634, 686), (270, 634, 686), (130, 686, 752), (330, 686, 752), (210, 752, 820))))
    a.add(ell(200, 664, 196, 50, '#8A5226', o=.3), ell(200, 658, 194, 48, CO), ell(200, 657, 182, 43.5, '#FFE3B8'), ell(200, 657, 172, 40, CO), ell(200, 657, 160, 36, '#F5835F'))
    a.add(flags(a, 6, 'pbFlags'))
    a.add(at(206, 640, path('M-52 -46H52L46 0H-46Z', a.lin(TL, TE, a=0)) + ell(0, -46, 54, 10, '#8FD0C9') + ell(0, 0, 46, 8, TD, o=.5) + at(0, -20, paw(11, CR))))
    a.add(at(206, 596, petcake(a, 92)))
    a.add(at(94, 652, dog(a)), at(320, 654, cat(a)))
    a.add(g('pbSh', at(214, 676, ell(0, 0, 20, 5, INK, o=.35))), g('pbX', g('pbBall', at(214, 655, ball(21)))))
def cover(a):
    wall(a, 400, 480, 480); a.add(flags(a, 4, ''))
    a.add(rect(0, 392, 400, 100, '#FFF1DC'), rect(0, 390, 400, 5, '#fff'), *(rect(x, 395, 20, 85, '#F9D9AE', o=.6) for x in range(0, 400, 40)))
    a.add(at(92, 392, at(0, -6, path('M-78 10C-80 -60 -50 -92 0 -92C50 -92 80 -60 78 10Z', TAN) + path('M0 -80C-34 -70 -36 -30 -32 10H32C36 -30 34 -70 0 -80Z', '#FFF7EA') + path('M-46 -88Q0 -62 46 -88L45 -72Q0 -46 -45 -72Z', '#FFD467')) + at(4, -128, doghead(a), s=1.42, r=5) + at(20, -206, hat(a, 72, CO, '#C9421F', '#FFD467'), r=10)))
    a.add(at(322, 392, path('M-58 4C-58 -50 -36 -76 0 -76C36 -76 58 -50 58 4Z', GR) + path('M0 -70C-22 -60 -24 -30 -20 4H20C24 -30 22 -60 0 -70Z', '#FFFDF8') + at(-4, -98, cathead(a), s=1.36, r=-6) + at(-14, -148, hat(a, 58, '#FFD467', '#E8A62B', CO), r=-12)))
    a.add(rect(0, 390, 400, 5, '#fff'), rect(0, 395, 400, 90, '#FFF1DC'), *(rect(x, 395, 20, 85, '#F9D9AE', o=.55) for x in range(0, 400, 40)))
    a.add(*(at(x, 394, ell(-13, 0, 14, 10, c) + ell(13, 0, 14, 10, c) + line('M-17 1V8M-9 1V8M9 1V8M17 1V8', '#C9A982', 1.4)) for x, c in ((70, '#FFF6E8'), (336, '#FFFFFF'))), at(208, 412, petcake(a, 118, '')), at(378, 398, ball(15)), at(22, 408, bone(40, CR, '#C99A66'), r=-14))
a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg')
a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
a = Art(240, 40); a.add(*(at(24 + i * 24, 14 if i % 2 else 27, paw(8, TE if i % 2 else CO), r=82) for i in range(8) if i < 7), at(214, 20, bone(38, '#EDB97F', '#B5743A'))); a.save(OUT + 'divider.svg')
a = Art(24, 24); a.add(at(12, 11, paw(10, '#fff'))); a.save(OUT + 'paw.svg')
a = Art(40, 24); a.add(at(20, 12, bone(36))); a.save(OUT + 'bone.svg')
