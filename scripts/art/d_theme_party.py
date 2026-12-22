"""Theme party · "Superhit": a hand-painted 1970s film poster tears down the middle; behind it a film camera, rays, daisies and platform boots."""
import os
from kit import *
D = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/theme-party-001/assets/')
O, OY, P, PD, PL, L, K, C = '#FF7A1A', '#FFB52E', '#4B148F', '#2A0A57', '#7A35D6', '#C6F032', '#FF4F8B', '#FFF1D6'
def rays(n, r, c, a0=0): return ''.join(path('M0 0L%.1f %.1fL%.1f %.1fZ' % (*pt(r, a0 + i * 360 / n), *pt(r, a0 + (i + .5) * 360 / n)), c) for i in range(n))
def daisy(a, r, c=C, m=OY): return a.sym(ring(8, 0, petal(r, r * .4, c), 0) + circ(0, 0, r * .3, m) + circ(-r * .07, -r * .07, r * .13, '#fff', o=.5))
def dots(a, x, y, w, h, c, up=True):   # printed halftone, dots grow towards one end
    n = int(h / 11); s = ''
    for j in range(n):
        r = 4.6 * ((j + 1) / n if up else 1 - j / n); s += ''.join(circ(x + i * 11 + (j % 2) * 5.5, y + j * 11, r, c) for i in range(int(w / 11) + 1)) if r > .5 else ''
    return s
def swirl(d, cs, w): return ''.join(path(d, stroke=c, sw=w * (len(cs) - i) * 1, cap='butt') for i, c in enumerate(cs))
def hero(a):   # an invented 1970s star: hair, tinted glasses, moustache, very large collar. Centre line x=200
    hair, sk, sh = a.lin('#5A1FA0', '#2A0A57', '#1B0540'), a.lin('#FF9A4D', '#E85A2C', a=15), '#B52E5C'
    o = path('M112 512C62 500 48 436 66 392C44 322 84 244 152 250C176 222 244 224 262 250C326 248 356 322 334 392C352 436 338 500 288 512Z', hair)
    o += ''.join(line(d, PL, 5, o=.75) for d in ('M92 480C70 440 80 400 92 372C78 320 108 280 150 274', 'M308 480C330 440 320 400 308 372C322 320 292 280 250 274', 'M176 256C196 246 226 248 240 258'))
    o += path('M-20 830L18 668Q40 610 118 596L200 640L282 596Q360 610 382 668L420 830Z', a.lin(L, '#8FC21A')) + ''.join(at(x, y, daisy(a, r, '#FF4F8B' if i % 2 else C, P)) for i, (x, y, r) in enumerate(((60, 700, 22), (112, 756, 18), (40, 780, 17), (340, 700, 22), (290, 760, 18), (364, 782, 17), (108, 668, 11), (300, 670, 11))))
    o += path('M152 520H248V600L200 700L152 600Z', sh) + path('M152 520H214L200 700L152 600Z', '#D9482F') + path('M172 640Q200 662 228 640', stroke=OY, sw=5) + at(200, 664, circ(0, 0, 13, OY) + circ(0, 0, 8, '#D98612') + star5(6, C))
    o += path('M156 556L92 586L52 654L150 690L196 760L200 696Z', a.lin('#fff', C)) + path('M244 556L308 586L348 654L250 690L204 760L200 696Z', C) + line('M156 556L200 696L196 760L150 690L52 654', P, 3) + line('M244 556L200 696L204 760L250 690L348 654', P, 3)
    o += path('M118 380C116 300 284 300 282 380C286 440 276 500 244 532Q200 562 156 532C124 500 114 440 118 380Z', sk) + path('M200 326C284 316 284 356 282 380C286 440 276 500 244 532Q224 547 200 548C232 520 238 470 214 440Z', sh, o=.42)
    o += path('M112 372C104 430 122 474 146 492C142 456 134 420 138 372Z', PD) + path('M288 372C296 430 278 474 254 492C258 456 266 420 262 372Z', PD)
    o += path('M108 392C102 306 150 286 204 304C262 280 300 312 292 392C276 352 246 344 214 354C176 330 130 344 108 392Z', hair) + line('M140 330C166 312 188 316 206 326M226 330C246 318 264 326 276 344', PL, 4, o=.8)
    o += path('M190 432Q180 452 192 456Q200 461 208 456', stroke='#8F1F4A', sw=4, cap='round') + path('M200 470C184 458 154 462 136 500C160 490 182 494 200 486C218 494 240 490 264 500C246 462 216 458 200 470Z', PD) + path('M176 500Q200 520 226 499Q216 516 200 516Q184 516 176 500Z', '#fff')
    le = 'M-36-25H32Q42-25 40-8Q34 28 2 31Q-32 30-39-6Q-42-25-36-25Z'; gl = a.lin('#7A35D6', '#FF4F8B', '#FFB52E')
    for m in (-1, 1): o += at(200 + m * 45, 404, path(le, gl) + path('M-30-19H-4L-26 14Q-36 0-34-14Z', '#fff', o=.38) + path(le, stroke=OY, sw=5) + path(le, stroke='#fff', sw=1.2, so=.7), sx=m)
    return o + line('M188 384H212M190 396Q200 390 210 396', OY, 5) + line('M118 386L106 380M282 386L294 380', OY, 5)
def poster(a): # full screen, 400 x 820
    return rect(0, 0, 400, 820, a.lin(OY, O, '#F0541E')) + at(200, 420, rays(18, 620, '#FFC94A')) + dots(a, -4, 560, 410, 260, '#D9361E') + circ(200, 420, 186, P) + circ(200, 420, 172, K) + circ(200, 420, 158, OY) + ring_at(200, 420, 179, 24) + hero(a) + rect(198.6, 0, 1.4, 820, '#fff', o=.28) + rect(200, 0, 2, 820, P, o=.22) + rect(0, 409, 400, 1.4, '#fff', o=.22) + rect(0, 410.4, 400, 2, P, o=.18)
def ring_at(x, y, r, n): return ''.join(circ(x + pt(r, i * 360 / n)[0], y + pt(r, i * 360 / n)[1], 4, C) for i in range(n))
Z = [(200 + (9 if i % 2 else -9) + ((i * 7) % 5 - 2) * 2.2, i * 820 / 26) for i in range(27)]; ZL = 'L'.join('%.1f %.1f' % p for p in Z)
def boot(a, m=1, c1=C, c2=K):   # platform boot, sole on (0,0), toe to the right
    o = shadow(48, 6, .4, '#14032E') + path('M-34-34H48Q54-16 52 0H8L4-14H-14L-18 0H-40Q-40-20-34-34Z', a.lin(OY, O)) + ''.join(rect(-38 + i * 0, -32 + i * 9, 90, 3, P, o=.8) for i in range(2)) + path('M-18 0L-14-14H4L8 0Z', '#4B148F', o=.0)
    o += path('M-34-34C-40-90-30-130-36-176H26C22-130 18-104 20-88C46-80 54-58 50-34Z', a.lin(c1, '#fff', c1, a=0)) + path('M-36-176H26L25-162H-35Z', c2) + line('M-4-162C-8-120-6-92 6-70', c2, 3) + at(-8, -116, star5(15, c2)) + path('M20-88C46-80 54-58 50-34H34C36-60 30-78 8-86Z', c2)
    return at(0, 0, o, sx=m)
def camera(a):   # an old studio film camera on a tripod, feet on (0,0), about 300 tall
    b, dk = a.lin('#8B45E6', '#5A1FA8', '#3A1077'), PD
    o = shadow(110, 9, .45, '#14032E') + line('M0-150L-78 0M0-150L78 0', '#14032E', 13) + line('M0-150L-78 0M0-150L78 0', OY, 8) + line('M0-150V-10', '#14032E', 13) + line('M0-150V-10', O, 8) + line('M-44-66H44', OY, 4) + rect(-26, -166, 52, 22, dk, 5)
    reel = lambda r, c: circ(0, 0, r + 5, dk) + circ(0, 0, r, c) + ring(6, r * .6, circ(0, 0, r * .23, dk)) + circ(0, 0, r * .15, C) + path(f'M{-r*.86} {-r*.2}A{r*.88} {r*.88} 0 0 1 {-r*.1} {-r*.87}', stroke='#fff', sw=3, so=.6, cap='round')
    o += g('tpReel', at(-42, -292, reel(46, L))) + g('tpReel', at(46, -300, reel(38, K)))
    o += rect(-78, -258, 150, 96, b, 12) + rect(-78, -258, 150, 96, 'none', 12, stroke=dk, sw=5) + rect(-66, -246, 72, 72, '#FFB52E', 6) + rect(-66, -246, 72, 72, 'none', 6, stroke=dk, sw=3) + at(-30, -210, daisy(a, 26, C, O)) + ''.join(circ(26 + i * 14, -236, 4.5, (L, K, OY)[i]) for i in range(3)) + rect(20, -222, 40, 7, dk, 3) + rect(20, -210, 40, 7, dk, 3)
    o += rect(72, -238, 22, 54, dk, 3) + path('M94-246L136-264V-158L94-176Z', a.lin('#7A35D6', '#2A0A57')) + rect(133, -268, 9, 114, OY, 3) + rect(-100, -232, 24, 20, dk, 4) + rect(-108, -236, 12, 28, OY, 4)
    return o
def film(d, a): return line(d, '#14032E', 30) + path(d, stroke=C, sw=25, dash='3 6') + line(d, '#14032E', 19) + path(d, stroke=O, sw=14, dash='16 5')
def waves(y0, h=820, w=400):   # the striped road of the seventies
    cs = [PD, K, O, OY, L, P]; s = ''
    for i, c in enumerate(cs): y = y0 + i * 24; s += path(f'M-10 {y+40}C{w*.2} {y-50} {w*.4} {y-40} {w*.55} {y+10}S{w*.85} {y+60} {w+10} {y-10}V{h+60}H-10Z', c)
    return s
# ── scene
a = Art(); a.add(rect(0, 0, 400, 820, a.rad('#6A25C4', P, '#350D6B', cy=.55, r=.75)), at(200, 452, g('tpRays', rays(20, 720, '#6D2CC9'))), g('tpSun', at(200, 452, circ(0, 0, 176, K) + circ(0, 0, 158, O) + circ(0, 0, 138, OY) + circ(0, 0, 116, C) + ring_at(0, 0, 167, 28))), waves(636))
a.add(g('tpFilm', film('M-20 560C60 470 110 640 200 590S330 500 430 610', a)), g('tpCam', at(196, 700, camera(a), s=1.02)), g('tpBoot b1', at(70, 748, boot(a), s=.86)), g('tpBoot b2', at(338, 752, boot(a, -1, L, P), s=.86)))
a.add(*(g('tpD', at(x, y, daisy(a, r, c, m)), st=f'--d:{i}') for i, (x, y, r, c, m) in enumerate(((44, 330, 30, L, P), (360, 316, 36, C, K), (28, 440, 20, C, O), (374, 420, 22, OY, P), (62, 250, 17, K, OY), (338, 244, 15, L, K), (146, 786, 22, C, O), (258, 792, 18, K, C)))))
i = a.sym(poster(a)); a.add(g('tpH tpR', g('tpE', path('M412 -2L' + 'L'.join('%.1f %.1f' % (x - 9, y) for x, y in Z) + 'L412 822Z', '#FFF8EA')), f'<g clip-path="{a.clip(path("M402 0L" + ZL + "L402 820Z", "#000"))}">{i}</g>'))
a.add(g('tpH tpL', g('tpE', path('M-12 -2L' + 'L'.join('%.1f %.1f' % (x + 7, y) for x, y in Z) + 'L-12 822Z', '#1B0540', o=.3, t='translate(8 0)'), path('M-12 -2L' + 'L'.join('%.1f %.1f' % (x + 8 + (k % 3) * 2, y + 2) for k, (x, y) in enumerate(Z)) + 'L-12 822Z', '#FFF8EA')), f'<g clip-path="{a.clip(path("M-2 0L" + ZL + "L-2 820Z", "#000"))}">{i}</g>')); a.save(D + 'scene.svg')
# ── cover: the star is here
a = Art(400, 480); a.add(rect(0, 0, 400, 480, P), at(200, 220, rays(20, 420, '#7A35D6')), circ(200, 226, 196, L), circ(200, 226, 180, O), circ(200, 226, 160, OY), f'<g transform="translate(18 -40) scale(.91)">{hero(a)}</g>')
a.add(*(at(x, y, daisy(a, r, c, m)) for x, y, r, c, m in ((40, 58, 34, K, C), (362, 70, 30, C, O), (26, 180, 18, C, P), (380, 176, 20, L, P), (52, 452, 40, C, K), (352, 456, 44, OY, P), (300, 28, 14, L, K), (108, 26, 13, OY, P)))); a.save(D + 'cover.svg')
a = Art(240, 40); a.add(line('M10 20H230', PD, 24), path('M6 20H234', stroke=C, sw=20, dash='3 6'), line('M10 20H230', PD, 15), *(at(x, 20, daisy(a, 17, c, m)) for x, c, m in ((48, L, P), (120, C, O), (192, K, C)))); a.save(D + 'divider.svg')
