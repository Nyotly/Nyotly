"""Recruitment drive (recruitment-drive-001): four doors on a bright corridor; the guest opens each one and sees a different kind of work."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/recruitment-drive-001/assets/')
NAVY, DK, GRN, LEAF, YEL, COR, SKY = '#14305C', '#0B1E3D', '#12805C', '#39B27F', '#FFC845', '#FF7A59', '#4C9BE8'
W, H = 78, 226
def chair(a, h=120, c=(LEAF, GRN), folder=True):   # a moulded waiting-room chair, three-quarter view, standing on (0,0)
    k = h / 120; o = shadow(46, 7, .22, DK) + ''.join(line(d, '#8FA3B8', 4.4) for d in ('M-26 -46L-34 0', 'M30 -46L38 -2', 'M-12 -46L-14 -8', 'M18 -46L24 -8'))
    o += path('M-34 -118Q-36 -126 -26 -126H18Q27 -126 27 -117L30 -58H-28Z', a.lin(c[0], c[1], a=60)) + path('M-28 -112Q-28 -119 -20 -119H14Q20 -119 20 -112L22 -72H-24Z', '#fff', o=.13) + ''.join(rect(-14 + i * 11, -112, 5, 16, c[1], 2.5, o=.75) for i in range(3))
    o += path('M-30 -62H32Q44 -56 42 -46Q8 -36 -34 -44Q-40 -54 -30 -62Z', a.lin(c[0], c[1])) + path('M-30 -60H32Q38 -57 39 -53Q4 -48 -35 -52Q-34 -57 -30 -60Z', '#fff', o=.25)
    if folder: o += at(2, -57, path('M-24 0L-14 -46H26L18 2Z', a.lin('#FFD974', '#F0A92B')) + path('M-17 -4L-9 -42H22L15 -2Z', '#fff') + ''.join(line(f'M{-8+i*-1.4} {-35+i*7}H{17-i*1.2}', '#B5C3D3', 1.6) for i in range(1, 4)) + circ(-2, -34, 4, SKY) + path('M-24 0L-18 -28H22L18 2Z', a.lin('#FFD974', '#F5B63C')))
    return at(0, 0, o, s=k)
def plant(a, h=130):
    o = shadow(30, 6, .22, DK) + ''.join(at(x, -44, leaf(l, w, '#4FBF8B', '#1C7A56'), r=r) for x, l, w, r in ((-3, 80, 13, -52), (3, 82, 13, 54), (-2, 96, 14, -25), (3, 92, 14, 29), (0, 108, 14, 2)))
    return at(0, 0, o + path('M-24 -50H24L17 0H-17Z', a.lin('#FFFFFF', '#CFDDE6', a=0)) + rect(-27, -56, 54, 10, '#F6FAFC', 3), s=h / 130)
def room(a, i):   # what is behind a door: stands on (0,0), W wide, H high
    f = [a.lin('#FFE9AE', '#FFD36B'), a.lin('#D5ECFF', '#9CCBF5'), a.lin('#FFE0D2', '#FFB59B'), a.lin('#D9F6E4', '#9BE0BF')][i]
    o = rect(-W/2, -H, W, H, f) + rect(-W/2, -34, W, 34, '#fff', o=.45)
    if i == 0:   # the kitchen: hanging pans, stove, chef's cap
        o += line('M-32 -176H32', '#7A5A1C', 3) + ''.join(line(f'M{x} -176v10', '#7A5A1C', 2) + line(f'M{x} -166v16', DK, 3.4) + circ(x, -140, r, a.rad('#6E7F97', NAVY, cx=.35, cy=.3, r=.8)) for x, r in ((-22, 11), (1, 9), (22, 10)))
        o += rect(-36, -78, 72, 78, a.lin('#fff', '#D7E0EA', a=0), 3) + rect(-28, -52, 56, 40, NAVY, 4) + rect(-22, -46, 44, 24, '#FFB03A', 3, o=.9) + ''.join(circ(x, -65, 3.4, COR) for x in (-22, -8, 8, 22)) + rect(-21, -103, 36, 23, a.lin('#B9C7D6', '#fff', '#8FA3B8', a=0), 3) + rect(-24, -107, 42, 5, '#8FA3B8', 2) + line('M-10 -114q-5 -6 0 -11M4 -114q-5 -6 0 -11', '#fff', 2.4)
    elif i == 1:   # the desk: screen with a chart, lamp
        o += rect(-28, -180, 56, 40, '#fff', 3) + ''.join(rect(-22 + j * 12, -146 - h, 8, h, c, 1.5) for j, (h, c) in enumerate(((10, SKY), (17, LEAF), (13, YEL), (25, COR))))
        o += rect(-37, -72, 74, 6, '#B87440', 2) + line('M-31 -66V0M31 -66V0', '#8E5628', 4) + rect(-27, -114, 46, 32, DK, 3) + rect(-24, -111, 40, 24, '#EAF6FF', 1.5) + ''.join(line(f'M-19 {-105+j*6}h{w}', c, 2.4) for j, (w, c) in enumerate(((20, SKY), (28, LEAF), (13, COR)))) + path('M-8 -82H0L3 -72H-11Z', '#5D6F87') + line('M28 -72V-96L20 -106', NAVY, 2.6) + path('M12 -104L22 -114L27 -104Z', COR) + rect(-14, -50, 28, 30, LEAF, 5) + line('M0 -20V-6M-12 -3H12', '#5D6F87', 4)
    elif i == 2:   # the stores: shelves, cartons, a trolley
        o += line('M-34 -190V-4M34 -190V-4', NAVY, 3.6) + ''.join(rect(-36, y, 72, 5, NAVY, 1) for y in (-150, -98, -44))
        for x, y, w, h, c in ((-29, -150, 26, 24, '#E7A867'), (3, -150, 24, 32, '#D08C49'), (-27, -98, 22, 32, '#D08C49'), (0, -98, 28, 22, '#F0BC82'), (-29, -44, 32, 30, '#E7A867'), (8, -44, 20, 22, '#D08C49')): o += rect(x, y - h, w, h, c, 1.5) + rect(x + w * .4, y - h, w * .2, h, '#FFF1DA', o=.75)
        o += rect(-16, -30, 34, 24, '#F0BC82', 2) + rect(-2, -30, 6, 24, '#fff', o=.7) + line('M-24 -5H26L31 -62', COR, 4) + circ(-16, -2, 5, DK) + circ(18, -2, 5, DK)
    else:   # the lab: shelf of bottles, microscope, flask
        o += rect(-32, -146, 64, 5, NAVY, 1) + ''.join(rect(x, -146 - h, 12, h, c, 3) + rect(x + 3, -151 - h, 6, 6, NAVY, 1) for x, h, c in ((-28, 24, SKY), (-11, 18, YEL), (4, 27, COR), (19, 16, '#fff')))
        o += rect(-36, -66, 72, 66, a.lin('#fff', '#CFE3DC', a=0), 3) + rect(-38, -71, 76, 7, NAVY, 2) + line('M0 -56V-8M-10 -34v8M10 -34v8', '#9DB8B0', 2)
        o += at(-13, -71, path('M-15 0H15V-5H-15Z', DK) + line('M8 -5Q20 -26 2 -38', DK, 5) + at(-2, -32, rect(-5, -20, 10, 32, NAVY, 3) + rect(-4, -26, 8, 7, '#8FA3B8', 2), r=-24) + rect(-12, -13, 18, 3.4, '#8FA3B8', 1)) + at(22, -71, path('M-3.5 -26H3.5V-15L12 0H-12L-3.5 -15Z', '#fff', o=.85) + path('M-7 -9H7L12 0H-12Z', LEAF) + rect(-5, -28, 10, 3, '#fff', 1))
    return o + path(f'M{-W/2} {-H}H{W/2}V0H{W/2-7}V{-H+8}H{-W/2}Z', DK, o=.1)
def leafdoor(a):
    f = a.lin('#1D437C', NAVY, a=20)
    return rect(-W/2, -H, W, H, f) + rect(-W/2, -H, 4, H, '#fff', o=.12) + rect(-23, -H + 22, 46, 72, a.lin('#CFE9F7', '#8FBFE0', a=50), 4) + path(f'M-23 {-H+70}L12 {-H+22}H23V{-H+34}L-23 {-H+94}Z', '#fff', o=.35) + rect(-23, -82, 46, 58, DK, 4, o=.28) + rect(W/2 - 15, -122, 5, 30, a.lin('#FFE39A', '#D79A22', a=0), 2.5) + rect(-W/2 + 6, -11, W - 12, 7, '#9DB1C7', 1.5, o=.7)
X = [57, 152, 248, 343]; Y = 586
def scene():
    a = Art(400, 820)
    a.add(rect(0, 0, 400, 590, a.lin('#EAFBF2', '#D3F3E3', '#BCE8D3')), path('M0 0H400V34H0Z', '#fff'), path('M0 34H400V40H0Z', '#A9DCC4'))
    a.add(*(rect(x - 46, 12, 92, 11, a.lin('#FFFBE6', '#FFE9A6'), 5) + at(x, 40, path('M-40 0H40L86 250H-86Z', a.lin(('#fff', 0, .55), ('#fff', 1, 0)))) for x in (104, 296)))
    a.add(rect(0, 262, 400, 328, a.lin('#4CBF8E', '#2FA374')), rect(0, 262, 400, 5, '#fff', o=.7), rect(0, 574, 400, 14, '#F2FBF7'), rect(0, 586, 400, 5, '#1D7A56', o=.5))
    a.add(rect(0, 590, 400, 230, a.lin('#E3EEF3', '#F6FAFB')))
    a.add(*(line(f'M{200+(x-200)*.62:.0f} 590L{200+(x-200)*2.1:.0f} 820', '#C4D5DE', 1) for x in range(-160, 600, 60)), *(line(f'M0 {y}H400', '#C4D5DE', 1) for y in (612, 645, 694, 764)))
    for i, x in enumerate(X):   # guide lines on the floor, one to each door
        c = [YEL, SKY, COR, LEAF][i]; b = 170 + i * 20; a.add(path(f'M{b} 830C{b} 700 {x} 720 {x} 592', 'none', stroke=c, sw=8, o=.95))
    for i, x in enumerate(X):
        c = [YEL, SKY, COR, LEAF][i]; T = Y - H
        a.add(rect(x - W/2 - 7, T - 7, W + 14, H + 9, '#F7FCFA', 3), rect(x - W/2 - 7, T - 7, W + 14, 4, '#fff'), rect(x - W/2 - 2, T - 2, W + 4, H + 2, DK))
        a.add(g(f'dr d{i}', at(x, Y, room(a, i)), g('spill', path(f'M{x-W/2} {Y+3}H{x+W/2}L{x+W/2+3} {Y+84}H{x-W/2-3}Z', a.lin((c, 0, .75), (c, 1, 0)))), g('gap', rect(x - W/2, Y - 3, W, 6, YEL)), g('leaf', at(x, Y, leafdoor(a))),
            at(x, T - 27, circ(0, 0, 13, '#fff') + circ(0, 0, 8.5, '#9DB1C7')), g('lamp', at(x, T - 27, glow(a, 34, YEL, .9) + circ(0, 0, 9.5, a.rad('#FFFBE0', YEL)))), tap=True))
    a.add(at(68, 716, chair(a, 104)), at(346, 722, plant(a, 124)))
    a.save(OUT + 'scene.svg')
def cover():   # the room behind the door: a table, two chairs, water for two, the folder already open
    a = Art(400, 480); a.add(rect(0, 0, 400, 360, a.lin('#D3F3E3', '#A5E0C5')), rect(0, 232, 400, 128, '#2FA374'), rect(0, 230, 400, 4, '#fff', o=.7))
    v = a.clip(rect(52, 52, 296, 186, '#000', 6)); a.add(rect(42, 42, 316, 206, '#fff', 8), f'<g clip-path="{v}">', rect(52, 52, 296, 186, a.lin('#8CC8F7', '#E4F5FF')), at(296, 96, sun(a, 20, ('#FFF7D6', '#FFD36B'))), at(120, 92, cloud(76)), at(228, 116, cloud(54)),
        at(52, 238, skyline(a, 296, 0, '#8FB6DA', '#FFF3C4', 8, 96)), *(at(x, 246, tree(a, h, ('#4FBF8B', '#1C7A56'))) for x, h in ((76, 66), (128, 48), (258, 54), (322, 74))), '</g>', line('M200 48V242M46 146H354', '#fff', 7), rect(34, 244, 332, 11, '#F2FBF7', 3), at(316, 245, plant(a, 74)))
    a.add(rect(0, 346, 400, 12, '#F2FBF7'), rect(0, 358, 400, 122, a.lin('#DCE8EE', '#F4FAF7')), ell(200, 432, 176, 17, DK, o=.13))
    ch = lambda c: path('M-46 -146Q-54 -146 -53 -136L-42 -66H-30L-38 -138Q-39 -146 -46 -146Z', a.lin(c[0], c[1], a=0)) + path('M-46 -72H22Q30 -70 28 -60H-38Q-46 -62 -46 -72Z', a.lin(c[0], c[1])) + line('M-34 -60L-42 0M18 -60L26 0M-28 -60L-24 -8M12 -60L10 -8', '#7F94AB', 4.6)
    a.add(at(84, 430, ch((YEL, '#EFA21F')), s=1.12), f'<g transform="translate(316 430) scale(-1.12 1.12)">{ch(("#5AA9F0", "#2B74C2"))}</g>')
    a.add(rect(192, 326, 16, 98, a.lin('#6C8098', '#A9BACB', '#5D6F87', a=0)), ell(200, 426, 48, 7, '#5D6F87'), ell(200, 326, 124, 15, '#A9683A'), ell(200, 321, 124, 15, a.lin('#F4C795', '#DE9E60', a=0)))
    gl = lambda: path('M-8 -30H8L6 0H-6Z', '#fff', o=.55) + path('M-7 -19H7L6 0H-6Z', '#6FB8F2', o=.8) + ell(0, -30, 8, 2, '#fff')
    a.add(at(112, 322, gl()), at(290, 322, gl()), at(196, 322, path('M-52 3L-40 -10H40L52 3Z', '#F0A92B') + path('M-46 1L-36 -9H-1V1Z', '#fff') + path('M46 1L36 -9H1V1Z', '#F6FAFC') + ''.join(line(f'M{-33-i*2} {-6+i*2.6}h{26+i}M8 {-6+i*2.6}h{24+i}', '#9DB1C7', 1.1) for i in range(3))), at(252, 322, rect(-15, -3, 30, 3.4, NAVY, 1.6, )))
    a.save(OUT + 'cover.svg')
def divider():   # the four guide lines
    a = Art(94, 40)
    for i, c in enumerate((YEL, SKY, COR, GRN)): x = 11 + i * 24; a.add(line(f'M{29+i*12} 40C{29+i*12} 28 {x} 34 {x} 24', c, 4), rect(x - 7, 3, 14, 20, NAVY if i else c, 2), circ(x + 3.6, 14, 1.4, '#fff'))
    a.save(OUT + 'divider.svg')
scene(); cover(); divider()
