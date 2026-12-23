"""Save the date (save-the-date-001): a flat-colour travel poster of the Shimla hills. A wooden rubber stamp prints the date on the sun
(the date itself is live text). Cover: the same hills from the window of the little train, two glasses of tea on the sill."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/save-the-date-001/assets/')
T0, T1, T2, T3, CR, AP, BR, BD = '#0F4347', '#1F6A6B', '#4C958E', '#9CC4AE', '#FBEFD6', '#F0B67A', '#BF4A2D', '#7E2A1A'
def ridge(pts, c, H): return path('M' + 'L'.join(f'{x} {y}' for x, y in pts) + f'V{H}H{pts[0][0]}Z', c)
def peak(x, y, w, h, c, sh, snow=CR):   # one flat peak with a shaded side and a snow cap
    o = path(f'M{x-w} {y+h}L{x-w*.34} {y+h*.38}L{x} {y}L{x+w*.4} {y+h*.42}L{x+w} {y+h}Z', c) + path(f'M{x} {y}L{x+w*.4} {y+h*.42}L{x+w} {y+h}H{x+w*.1}L{x+w*.02} {y+h*.5}L{x+w*.12} {y+h*.3}Z', sh)
    return o + path(f'M{x} {y}L{x-w*.27} {y+h*.31}L{x-w*.16} {y+h*.27}L{x-w*.1} {y+h*.36}L{x-w*.02} {y+h*.26}L{x+w*.07} {y+h*.36}L{x+w*.12} {y+h*.3}Z', snow) + path(f'M{x} {y}L{x+w*.12} {y+h*.3}L{x+w*.19} {y+h*.36}L{x+w*.3} {y+h*.32}Z', T3)
def deodar(a, h, c=(T0, T1)):   # layered cedar, lit from the left
    o = rect(-h * .025, -h * .1, h * .05, h * .1, BD)
    for i in range(6): w = h * (.27 - .036 * i); y = -h * (.08 + .148 * i); t = y - h * .23; o += path(f'M{-w} {y}Q{-w*.5} {y+h*.03} 0 {y-h*.01}Q{w*.5} {y+h*.03} {w} {y}Q{w*.3} {y-h*.07} 0 {t}Q{-w*.3} {y-h*.07} {-w} {y}Z', c[0]) + path(f'M{-w} {y}Q{-w*.5} {y+h*.03} {-w*.1} {y}Q{-w*.12} {y-h*.12} 0 {t}Q{-w*.3} {y-h*.07} {-w} {y}Z', c[1])
    return a.sym(o)
def viaduct(a, x0, x1, y, h, n):   # stone arches in two tiers
    w = (x1 - x0) / n; o = rect(x0, y, x1 - x0, h, AP) + rect(x0, y, x1 - x0, 7, CR) + rect(x0, y + 7, x1 - x0, 3, BD, o=.5)
    for i in range(n):
        cx = x0 + (i + .5) * w; aw = w * .7
        for yy, hh in ((y + h * .56, h * .4), (y + h, h * .34)): o += at(cx, yy, path(f'M{-aw/2} 0V{-hh+aw/2}A{aw/2} {aw/2} 0 0 1 {aw/2} {-hh+aw/2}V0Z', T1) + path(f'M{aw/2} 0V{-hh+aw/2}A{aw/2} {aw/2} 0 0 0 {aw*.22} {-hh+aw*.09}V0Z', BR, o=.55))
        o += line(f'M{cx-w*.5} {y+h*.58}H{cx+w*.5}', BR, 1.6, o=.7)
    return o
def coach(a, w=62, c=BR):   # stands on the rail (0,0) at its middle
    return rect(-w / 2, -29, w, 24, c, 3) + rect(-w / 2 - 2, -33, w + 4, 6, CR, 3) + rect(-w / 2, -14, w, 3, CR) + ''.join(rect(-w / 2 + 5 + i * (w - 6) / 4, -26, (w - 6) / 4 - 4, 10, '#FFE7A8', 1.5) for i in range(4)) + ''.join(circ(x, -3, 4, BD) + circ(x, -3, 1.4, CR) for x in (-w * .34, -w * .2, w * .2, w * .34)) + rect(w / 2, -9, 6, 3, BD)
def engine(a):   # small steam engine facing right
    return rect(-32, -34, 22, 29, BR, 2) + rect(-35, -39, 28, 6, CR, 3) + rect(-28, -30, 13, 11, '#FFE7A8', 1.5) + rect(-12, -25, 42, 17, T3, 6) + rect(-34, -9, 66, 5, BD) + path('M14 -24L11 -42H23L20 -24Z', BD) + rect(9, -45, 16, 5, BR, 1.5) + path('M-3 -25Q2 -34 7 -25Z', AP) + ''.join(rect(x, -25, 2, 17, AP) for x in (-1, 10, 24)) + circ(31, -17, 4, '#FFE7A8') + path('M32 -4L43 0H30Z', BR) + ''.join(circ(x, -4, q, BD) + circ(x, -4, q * .4, CR) for x, q in ((-24, 5), (-10, 6.5), (6, 6.5), (20, 5)))
def cottage(a, s=1, c=CR): return at(0, 0, rect(-24, -24, 48, 24, c) + rect(6, -24, 18, 24, AP, o=.6) + path('M-31 -22L-16 -44H20L31 -22Z', BR) + path('M20 -44L31 -22H4L10 -44Z', BD) + rect(-14, -52, 7, 13, BD) + ''.join(rect(x, -18, 8, 9, '#FFE7A8', stroke=BD, sw=1) for x in (-19, -6, 13)) + rect(3, -16, 8, 16, T1), s=s)
def rhodo(a, r=11):   # rhododendron head
    return a.sym(ring(8, r * 1.05, petal(r * 1.5, r * .36, T1), 11) + ''.join(at(*pt(r * .62, k * 60), ring(5, 0, petal(r * .55, r * .26, (BR, '#D8643F')[k % 2]))) for k in range(6)) + ring(5, 0, petal(r * .6, r * .28, '#E98261')) + circ(0, 0, r * .1, CR))
def hillsides(a, W, H, sy):   # sky, sun, peaks; sy: the sun's height
    a.add(rect(0, 0, W, H, T0))
    for r, c in ((330, '#175256'), (262, T1), (204, '#34807B'), (156, T2)): a.add(circ(W / 2, sy, r, c))
    a.add(circ(W / 2, sy, 104, CR))
def scene():
    a = Art(400, 820, 5); hillsides(a, 400, 820, 330)
    a.add(g('sdmark', at(200, 330, at(0, 0, circ(0, 0, 91, 'none', stroke=BR, sw=4.5) + circ(0, 0, 82, 'none', stroke=BR, sw=1.6) + ''.join(at(*pt(86.4, k * 15), circ(0, 0, 1.1, BR)) for k in range(24)) + line('M-52 -30H52M-52 30H52', BR, 1.8) + at(0, -52, star5(9, BR)) + ''.join(at(s * 24, -47, star5(5, BR)) for s in (-1, 1)) + path('M0 62C-19 49 -13 37 0 46C13 37 19 49 0 62Z', BR), r=-8))))
    a.add(peak(80, 448, 130, 150, T3, T2), peak(330, 440, 140, 160, T3, T2), peak(205, 470, 120, 130, '#CFE0C6', T3))
    a.add(ridge([(0, 560), (50, 536), (96, 556), (150, 528), (214, 560), (270, 534), (330, 558), (400, 530)], T2, 820), ridge([(0, 590), (70, 572), (140, 594), (230, 570), (320, 592), (400, 574)], T1, 820))
    r = a.rng; a.add(*(at(x, 598 + r.randint(-14, 4), deodar(a, 40, (T0, T2)), s=round(r.uniform(.7, 1.1), 2)) for x in range(4, 400, 17)))
    a.add(at(346, 592, cottage(a, .7)), at(56, 596, cottage(a, .62)))
    a.add(viaduct(a, -10, 410, 636, 104, 6))
    a.add(g('sdtrain', at(204, 636, coach(a)), at(136, 636, coach(a)), at(68, 636, coach(a)), at(272, 636, engine(a)), g('sdsteam', *(circ(284 - i * 19, 580 - i * 5 - (i % 2) * 6, 8 + i * 3, CR, o=round(.95 - i * .1, 2)) for i in range(7)))))
    a.add(ridge([(-5, 742), (60, 722), (140, 748), (220, 728), (300, 750), (405, 720)], T0, 820), ridge([(-5, 790), (90, 772), (200, 792), (310, 770), (405, 788)], '#0A3033', 820))
    for x, y, h in ((22, 770, 190), (66, 790, 130), (382, 766, 205), (338, 792, 140)): a.add(at(x, y, deodar(a, h, ('#0A3033', T1))))
    a.add(*(at(x, y, rhodo(a), s=s) for x, y, s in ((112, 794, 1.2), (142, 808, .9), (292, 800, 1.15), (262, 812, .85), (90, 812, 1), (316, 815, 1))))
    # the wooden stamp, waiting above the sun
    w = a.lin('#8A4A24', '#E3A266', '#C07A42', '#6E3517', a=0)
    a.add(g('sdstamp', at(200, 352, circ(0, -70, 90, '#fff', fo=0) + ell(6, 30, 92, 13, BD, o=.22) + path('M-20 -86Q-14 -52 -22 -20H22Q14 -52 20 -86Z', w) + ell(0, -112, 38, 35, a.rad('#F0B981', '#A85F30', '#6E3517', cx=.36, cy=.3, r=.8)) + rect(-24, -84, 48, 8, BD, 4) + path('M-84 -2Q-80 -24 -46 -26H46Q80 -24 84 -2V8H-84Z', w) + rect(-88, 6, 176, 12, BD, 4) + rect(-84, 17, 168, 8, BR, 3) + ell(-13, -126, 9, 6, '#fff', o=.45) + line('M-60 -12Q0 -20 60 -12', '#F6CFA0', 1.4, o=.7))))
    a.save(OUT + 'scene.svg')
def teaglass(a): return shadow(24, 4, .25, '#0A3033') + path('M-19 -52L-14 0H14L19 -52Z', '#FFFFFF', o=.38) + path('M-17.500 -42L-14 -3H14L17.500 -42Z', a.lin('#D08A4E', '#A95A2C')) + ell(0, -42, 17.5, 3.6, '#E0A56C') + ell(0, -52, 19, 4, 'none', stroke='#fff', sw=1.6, so=.9) + line('M-12 -46L-9 -6', '#fff', 2.4, o=.6) + line('M-9 -62Q-15 -72 -8 -80T-9 -96M7 -62Q1 -72 8 -80T7 -94', '#fff', 2.2, o=.6)
def cover():
    a = Art(400, 480, 11); hillsides(a, 400, 480, 176)
    a.add(at(200, 176, circ(0, 0, 91, 'none', stroke=BR, sw=3.5, o=.85) + circ(0, 0, 83, 'none', stroke=BR, sw=1.2, o=.85) + g('sdtwo', *(at(x * 23, 4, path('M0 24C-34 2 -24 -22 0 -7C24 -22 34 2 0 24Z', c), r=x * 9) for x, c in ((-1, BR), (1, '#D8643F'))))), peak(64, 214, 140, 150, T3, T2), peak(338, 196, 150, 170, T3, T2), peak(196, 238, 120, 120, '#CFE0C6', T3))
    a.add(ridge([(0, 330), (60, 300), (120, 322), (180, 296), (250, 324), (320, 300), (400, 322)], T2, 480), ridge([(0, 352), (90, 336), (180, 356), (270, 336), (400, 356)], T1, 480)); r = a.rng
    a.add(*(at(x, 366 + r.randint(-10, 8), deodar(a, 48, (T0, T2)), s=round(r.uniform(.7, 1.15), 2)) for x in range(30, 390, 19)), at(286, 354, cottage(a, .9)), at(120, 362, cottage(a, .66)))
    a.add(at(60, 392, deodar(a, 150, ('#0A3033', T1))), at(350, 396, deodar(a, 170, ('#0A3033', T1))))
    win = 'M0 0H400V480H0ZM46 78Q46 44 80 44H320Q354 44 354 78V372H46Z'
    a.add(path(win, a.lin('#C9553A', BR, '#A23C22'), rule='evenodd'), path('M46 78Q46 44 80 44H320Q354 44 354 78V372H46Z', 'none', stroke=CR, sw=7), path('M38 74Q38 36 78 36H322Q362 36 362 74V372H38Z', 'none', stroke=BD, sw=2.4), line('M46 118H354', CR, 6), line('M46 122H354', BD, 1.4, o=.5))
    a.add(*(circ(x, y, 3.2, AP, stroke=BD, sw=.8) for x in (20, 380) for y in (30, 110, 190, 270, 350)))
    cur = lambda s: at(200, 0, path('M-196 14H-92Q-104 120 -150 176Q-166 196 -168 214L-196 214Z', a.lin(CR, '#E9D2A6', CR, '#D9BC8A', a=0)) + ''.join(line(f'M{x} 16Q{x-14} 120 {x-34+(-x-92)*.3:.0f} 206', '#C9A872', 1.2, o=.7) for x in (-112, -134, -156, -176)) + rect(-196, 190, 32, 9, T1, 3), sx=s)
    a.add(cur(1), cur(-1), rect(0, 6, 400, 9, a.lin('#F6D9A6', '#B8792C'), 4))
    a.add(rect(0, 372, 400, 20, a.lin('#E8B27C', '#B87843')), rect(0, 392, 400, 88, a.lin(T1, T0)), rect(0, 392, 400, 6, BD, o=.45), *(line(f'M{x} 398V480', '#0A3033', 1.4, o=.5) for x in range(20, 400, 40)))
    a.add(at(176, 384, teaglass(a)), at(226, 386, teaglass(a)))
    a.add(at(306, 382, path('M-34 -4L20 -14L26 2L-28 12Z', CR, stroke=BD, sw=.8) + line('M12 -12L18 3', BR, 1.4, dash='2 2') + line('M-24 -1L4 -6M-22 5L-2 1', T1, 1.6)), at(96, 384, rhodo(a, 15), s=1), at(122, 390, rhodo(a, 11)))
    a.save(OUT + 'cover.svg')
os.makedirs(OUT, exist_ok=True); scene(); cover()
a = Art(240, 40); a.add(line('M6 32H234', BD, 2), *(line(f'M{x} 32v5', BD, 2) for x in range(12, 234, 12)), at(0, 32, at(168, 0, engine(a), s=.62) + at(124, 0, coach(a), s=.62) + at(80, 0, coach(a, c=T1), s=.62))); a.save(OUT + 'divider.svg')
