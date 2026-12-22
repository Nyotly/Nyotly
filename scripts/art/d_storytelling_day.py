"""Storytelling Day (storytelling-day-001): a blanket tent at night; the torch goes on and shadow animals cross the sheet."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/storytelling-day-001/assets/')
SH = '#3B2350'; LIT = '#FFD98A'
def elephant(c=SH, l=LIT):   # side view, faces right, stands on (0,0), about 130 wide
    return path('M-45 0V-36C-52 -68 -26 -82 4 -78C14 -96 46 -94 54 -72C59 -56 56 -40 61 -25C64 -15 71 -16 72 -25L79 -23C80 -2 57 -2 52 -20C49 -30 48 -38 44 -43C39 -37 33 -35 27 -35V0H8V-25C0 -21 -14 -21 -23 -25V0Z', c) + line('M-47 -56Q-58 -46 -55 -26', c, 3.4) + circ(-55, -24, 3.6, c) \
        + path('M8 -74C-6 -68 -6 -44 8 -38C22 -40 28 -56 24 -72Q16 -80 8 -74Z', l, o=.3) + line('M24 -72C28 -56 22 -40 8 -38C-6 -44 -6 -68 8 -74', l, 1.6, o=.8) + circ(42, -68, 2.5, l) + path('M47 -46Q56 -40 64 -46Q58 -34 46 -38Z', l) + line('M-40 -2H-28M13 -2H24', l, 2, o=.7)
def rabbit(c=SH, l=LIT):   # sits, faces right
    return ell(-2, -20, 25, 20, c) + ell(14, -28, 13, 20, c) + ell(25, -50, 15, 12.5, c) + at(18, -57, petal(38, 9, c), r=-16) + at(24, -58, petal(38, 9, c), r=6) + circ(-27, -18, 8, c) + ell(20, -4, 12, 4.6, c) + ell(-6, -4, 18, 5, c) + at(24.4, -62, petal(27, 4, l, o=.45), r=6) + circ(30, -52, 2, l) + line('M-20 -8C-22 -26 0 -32 6 -14', l, 1.5, o=.7) + line('M36 -47L46 -50M36 -45L46 -44', c, 1.2)
def whale(c=SH, l=LIT):   # swims left
    return path('M-62 2C-64 -32 -22 -42 14 -28C32 -20 44 -12 57 -15C54 -28 46 -34 39 -42C53 -44 64 -37 67 -26C73 -37 86 -41 97 -37C92 -23 82 -14 71 -9C60 12 28 28 -12 27C-42 27 -61 20 -62 2Z', c) + path('M-6 14Q10 34 28 36Q20 20 12 10Z', c, stroke=l, sw=1.2, so=.7) + circ(-42, -4, 2.8, l) + line('M-60 9Q-44 14 -34 8', l, 1.6) + line('M-50 20Q-30 14 -12 20M-40 25Q-26 19 -10 25', l, 1.1, o=.7) \
        + line('M-22 -38C-22 -50 -26 -56 -34 -57M-22 -38C-22 -50 -18 -57 -9 -57', c, 3.2) + circ(-37, -53, 2, c) + circ(-6, -53, 2, c)
def moon(a, r=30): return glow(a, r * 2.6, '#BFD2FF', .5) + circ(0, 0, r, a.rad('#FFFDF0', '#F4E7B8', cx=.38, cy=.35, r=.8)) + ''.join(circ(x * r, y * r, q * r, '#E2D195', o=.6) for x, y, q in ((-.3, .2, .16), (.3, -.3, .11), (.25, .4, .13), (-.45, -.35, .08)))
def patch(a):   # patchwork quilt: four little cloths, 48 px repeat
    return a.tile(48, 48, rect(0, 0, 24, 24, '#E8574A') + rect(24, 0, 24, 24, '#2E9C95') + rect(0, 24, 24, 24, '#F2A63B') + rect(24, 24, 24, 24, '#7A5BC4') + ''.join(circ(x, y, 2, '#fff', o=.85) for x in (6, 12, 18) for y in (6, 12, 18)) + line('M24 6H48M24 12H48M24 18H48', '#fff', 1.6, o=.6) + at(12, 36, ring(5, 0, petal(8, 3, '#fff', o=.85))) + line('M30 24V48M36 24V48M42 24V48M24 30H48M24 36H48M24 42H48', '#fff', 1, o=.5) + rect(0, 0, 48, 48, 'none', stroke='#fff', sw=1, dash='3 3', so=.7) + line('M24 0V48M0 24H48', '#fff', 1, dash='3 3', o=.7))
def torch(a, h=74):   # stands on (0,0), points up
    m = a.lin('#B92F2B', '#F0665A', '#A32522', a=0); return rect(-11, -h * .72, 22, h * .72, m, 5) + ''.join(rect(-11, -8 - i * 6, 22, 2, '#7E1B1B', o=.6) for i in range(4)) + rect(-6, -h * .56, 12, 15, '#FFD34F', 6) + path(f'M-11 {-h*.7}L-21 {-h*.94}H21L11 {-h*.7}Z', m) + rect(-23, -h, 46, 8, '#E9EDF7', 3)
def book(a, w, h, c, r=0): return at(0, 0, rect(-w / 2, -h, w, h, c, 3) + rect(-w / 2 + 5, -h + 3, w - 5, h - 6, '#FFF9E8') + line(f'M{-w/2+8} {-h/2}H{w/2-1}', '#D9CDB0', 1) + rect(-w / 2, -h, 9, h, c, 3), r=r)
def child(a, plaits, c='#1B1840', top='#2B2A66'):   # seen from behind, sitting; (0,0) is the floor
    o = path('M-40 0C-44 -34 -34 -58 -12 -62H12C34 -58 44 -34 40 0Z', top) + rect(-8, -72, 16, 16, c) + circ(0, -88, 24, c) + ell(-24, -86, 4, 6, c) + ell(24, -86, 4, 6, c)
    if plaits: o += ''.join(''.join(ell(s * (20 + i * 1.8), -76 + i * 10, 6.5 - i * .4, 7, c) for i in range(4)) + path(f'M{s*27} -38l{s*9} -5v10zM{s*27} -38l{s*-9} -5v10z', '#E8574A') for s in (-1, 1)) + line('M0 -111V-70', '#3A3672', 1.4)
    else: o += path('M-22 -96C-18 -118 20 -120 24 -92C12 -102 -10 -102 -22 -96Z', c) + line('M-10 -108Q0 -114 12 -108', '#3A3672', 2)
    return o
def teddy(a, c=('#C98A4B', '#8A5426')): f = a.rad(*c, cx=.4, cy=.3, r=.9); return ell(-17, -4, 13, 8, c[1]) + ell(17, -4, 13, 8, c[1]) + ell(0, -26, 25, 27, f) + circ(-17, -76, 9, c[1]) + circ(17, -76, 9, c[1]) + circ(0, -62, 22, f) + ell(-25, -30, 8, 15, c[1], t='rotate(20 -25 -30)') + ell(25, -30, 8, 15, c[1], t='rotate(-20 25 -30)') + circ(0, -12, 7, '#F2DDBE') + path('M0 -43l-13 -7v14zM0 -43l13 -7v14z', '#2E9C95') + circ(0, -43, 4, '#1E7771')
def scene(a):
    a.add(rect(0, 0, 400, 820, a.lin('#1A2460', '#2C3A8C', '#4A4FA8')), stars(a, 60, 400, 260), at(368, 178, moon(a, 19)))
    a.add(at(0, 0, hills(400, 560, 90, '#26306F', 2, 300)), at(-20, 560, tree(a, 210, ('#2B3A86', '#223072'), '#1B2560').replace('#A9CF7E', '#3D4A9C')), at(408, 566, tree(a, 250, ('#2B3A86', '#223072'), '#1B2560').replace('#A9CF7E', '#3D4A9C')))
    a.add(rect(0, 585, 400, 240, a.lin('#3C2F7E', '#241C58')), *(line(f'M0 {y}H400', '#5145A0', 1, o=.5) for y in (610, 642, 684, 734, 790)), g('spill', at(200, 640, f'<g transform="scale(1 .42)">{glow(a, 230, "#FFC55E", .85)}</g>')))
    # the tent: patchwork roof falling behind, two crossed bamboo poles, one white sheet in front
    q = patch(a); a.add(path('M64 262L336 262L392 600H8Z', '#171C4C', o=.5), path('M66 258H334L390 594H10Z', q), path('M66 258H334L390 594H10Z', a.lin(('#1A1A55', 0, .55), ('#1A1A55', .5, .12), ('#1A1A55', 1, .55), a=0)))
    for s in (1, -1): a.add(at(200, 0, line('M-152 604L-126 228M-112 604L-144 232', '#B98A4E', 6) + line('M-152 604L-126 228', '#E8C489', 1.8) + line('M-140 258h10M-139 262h10', '#7A4C1E', 3), sx=s))
    sheet = 'M84 262Q200 284 316 262Q330 430 352 590Q276 578 200 588Q124 578 48 590Q70 430 84 262Z'; cp = a.clip(path(sheet, '#000'))
    a.add(path(sheet, a.lin('#A9B4E4', '#7F8CCB')), g('lit', path(sheet, a.rad(('#FFF6D2', 0), ('#FFE09A', .5), ('#F3A94A', 1), cx=.5, cy=.6, r=.68))))
    a.add(''.join(line(d, '#5B64A8', 2, o=.3) for d in ('M112 270Q104 430 84 580', 'M288 270Q296 430 318 580', 'M160 276Q158 330 150 380', 'M244 276Q246 340 254 380')))
    a.add(g('beam', path('M184 640L56 330Q200 290 344 330L216 640Z', a.lin(('#FFE9A8', 0, .0), ('#FFE9A8', .55, .3), ('#FFF3C9', 1, .75)))))
    a.add(f'<g clip-path="{cp}">', line('M56 566Q200 552 346 566', SH, 1.4, o=.0), g('an whale', at(196, 372, whale(), s=.98)), g('an ele', at(262, 566, elephant(), s=1.12, sx=-1)), g('an rab', at(118, 568, rabbit(), s=1.0)), *(g(f'an st s{i}', at(x, y, star5(r, SH))) for i, (x, y, r) in enumerate(((112, 318, 7), (292, 330, 9), (268, 424, 6), (120, 440, 8)))), '</g>')
    a.add(line('M78 262Q200 286 322 262', '#E8C489', 7), line('M78 260Q200 284 322 260', '#FFF0CC', 1.6), *(at(x, y, rect(-3, -8, 6, 19, '#F2A63B' if i % 2 else '#E8574A', 2)) for i, (x, y) in enumerate(((100, 266), (152, 272), (200, 274), (248, 272), (300, 266)))))
    a.add(at(200, 706, shadow(62, 9, .4, '#120D38') + book(a, 104, 17, '#2E9C95') + at(3, -17, book(a, 88, 15, '#F2A63B'))), at(200, 674, torch(a, 56)), g('bulb', at(200, 617, glow(a, 44, '#FFF3C9', 1) + ell(0, 0, 19, 5, '#FFFDF0'))))
    a.add(at(70, 716, ell(0, 2, 62, 15, '#C2453C') + ell(0, -2, 60, 13, '#E8574A') + child(a, True)), at(334, 716, ell(0, 2, 62, 15, '#1F6F6A') + ell(0, -2, 60, 13, '#2E9C95') + child(a, False, '#1B1840', '#31307A')), at(268, 712, shadow(26, 5, .4, '#120D38') + teddy(a), s=.78))
    a.add(g('rim', at(70, 716, line('M12 -111Q24 -106 25 -90', '#FFD98A', 2.4)), at(334, 716, line('M-14 -112Q-25 -106 -25 -90M-14 -61Q-36 -54 -40 -26', '#FFD98A', 2.4)), at(70, 716, line('M14 -61Q36 -54 40 -26', '#FFD98A', 2.4))))
def cover(a):   # the story leaves the tent: animals of light rise from an open book
    a.add(rect(0, 0, 400, 480, a.lin('#1A2460', '#3646A0', '#6B62C4')), stars(a, 70, 400, 330), at(338, 78, moon(a, 30)))
    a.add(at(0, 0, hills(400, 372, 90, '#2B357C', 2, 200)), at(0, 0, hills(400, 402, 50, '#232C6C', 3, 200, 1)))
    a.add(path('M150 396C40 330 6 230 40 60C120 20 280 20 360 60C394 230 360 330 250 396Z', a.lin(('#FFE9A8', 0, 0), ('#FFD98A', .55, .1), ('#FFD98A', .8, .3), ('#FFF3C9', 1, .85))), at(200, 392, glow(a, 170, '#FFD98A', .9)))
    swirl = line('M200 380C120 350 70 300 110 250C150 200 300 230 306 170C310 120 220 110 160 130', '#FFE9A8', 2, o=.65, dash='1 9'); a.add(swirl)
    a.add(at(150, 132, whale('#2E9C95', '#FFF6DC'), s=1.25), at(288, 268, elephant('#E8574A', '#FFF6DC'), s=1.1, sx=-1), at(104, 304, rabbit('#F2A63B', '#FFF6DC'), s=1.08))
    a.add(*(at(x, y, star5(r, '#FFE08A')) for x, y, r in ((58, 196, 8), (256, 84, 7), (322, 178, 9), (194, 226, 7), (150, 318, 6), (244, 326, 8), (40, 292, 5), (356, 300, 6))))
    a.add(rect(0, 424, 400, 60, '#1C2358'), at(200, 440, shadow(120, 10, .4, '#0F1238')), at(200, 432, book_open(a, 220, '#FFFBEA', '#E8574A')))
a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg')
a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
a = Art(240, 46); a.add(line('M8 40H232', '#2C3A8C', 2), at(120, 40, elephant('#2C3A8C', '#FFE08A'), s=.42), at(66, 40, rabbit('#C2453C', '#FFE08A'), s=.42), at(180, 25, whale('#1F6F6A', '#FFE08A'), s=.36)); a.save(OUT + 'divider.svg')
