"""School foundation day (school-foundation-day-001): a full-screen old photograph; ringing the brass bell brings back the colour and the school grows."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/school-foundation-day-001/assets/')
NOW = dict(wall='#C4553A', wall2='#A23E28', trim='#FFF3DE', trim2='#E3CDA9', dark='#4A2A2A', glass='#BFE3EE', roof='#B4452B', roof2='#8E3120', door='#2F7A4F', line='#8E3120')
OLD = dict(wall='#B99B74', wall2='#A08259', trim='#E9D9BB', trim2='#CDB68E', dark='#4F3A26', glass='#8E7552', roof='#8B6B45', roof2='#6B4F31', door='#6B4F31', line='#957850')
def bricks(a, c): return a.tile(20, 12, line('M0 0H20M0 6H20M5 0V6M15 6V12', c, .8, o=.55))
def arches(p, n, w, h, x0):   # the open verandah
    o = ''
    for i in range(n):
        x = x0 + i * w; o += path(f'M{x+5} 0V{-h*.55}A{w/2-5} {w/2-5} 0 0 1 {x+w-5} {-h*.55}V0Z', p['dark']) + path(f'M{x+5} 0V{-h*.55}A{w/2-5} {w/2-5} 0 0 1 {x+w-5} {-h*.55}V0', 'none', stroke=p['trim'], sw=3) + rect(x + w * .36, -h * .55, w * .28, h * .55, p['door'], 1)
        o += rect(x - 3, -h * .57, 6, h * .57, p['trim']) + rect(x - 5, -h * .6, 10, 4, p['trim2'])
    return o + rect(x0 + n * w - 3, -h * .57, 6, h * .57, p['trim']) + rect(x0 + n * w - 5, -h * .6, 10, 4, p['trim2'])
def ground_floor(a, p, br): return rect(-128, -72, 256, 72, p['wall']) + rect(-128, -72, 256, 72, br) + arches(p, 5, 49.6, 66, -124) + rect(-134, -80, 268, 9, p['trim']) + rect(-134, -73, 268, 3, p['trim2']) + rect(-138, -5, 276, 7, p['trim2'])
def tiled_roof(p):
    return path('M-146 -76L-104 -122H104L146 -76Z', p['roof']) + ''.join(line(f'M{x*1.36:.0f} -77L{x} -121', p['roof2'], 1.6, o=.75) for x in range(-100, 101, 12)) + line('M-106 -122H106', p['roof2'], 5) + line('M-146 -76H146', p['roof2'], 4)
def window(p, x, y, w=22, h=34): return path(f'M{x-w/2} {y}V{y-h*.7}A{w/2} {w/2} 0 0 1 {x+w/2} {y-h*.7}V{y}Z', p['glass'], stroke=p['trim'], sw=3) + line(f'M{x} {y}V{y-h*.98}M{x-w/2} {y-h*.45}H{x+w/2}', p['trim'], 1.6) + rect(x - w/2 - 4, y, w + 8, 4, p['trim'])
def upper(a, p, br):   # the storey, clock gable and pennant added over the years
    o = line('M0 -192V-228', '#6b5a52', 2.4) + path('M0 -228L30 -220L0 -211Z', '#2F7A4F') + path('M-46 -148L0 -194L46 -148Z', p['wall2']) + line('M-50 -148L0 -197L50 -148', p['trim'], 5)
    return o + rect(-126, -152, 252, 76, p['wall']) + rect(-126, -152, 252, 76, br) + rect(-133, -158, 266, 9, p['trim']) + rect(-133, -151, 266, 3, p['trim2']) + ''.join(window(p, x, -92) for x in (-99, -50, 0, 50, 99)) + circ(0, -164, 12, '#fff', stroke=p['trim2'], sw=3) + line('M0 -164V-172M0 -164L6 -161', p['dark'], 2)
def wing(a, p, br): return rect(0, -112, 96, 112, p['wall2']) + rect(0, -112, 96, 112, br) + rect(-4, -118, 104, 8, p['trim']) + ''.join(window(p, x, y, 18, 28) for x in (24, 64) for y in (-68, -16)) + rect(0, -58, 96, 5, p['trim2'])
def bigtree(a, h, c, trunk, dots='#9FCB6B'):
    r = random.Random(4); o = path(f'M{-h*.07} 0Q{-h*.02} {-h*.2} {-h*.05} {-h*.46}L{h*.05} {-h*.46}Q{h*.02} {-h*.2} {h*.08} 0Z', trunk) + line(f'M0 {-h*.36}L{-h*.16} {-h*.55}M0 {-h*.32}L{h*.17} {-h*.54}', trunk, h * .035)
    for k, (x, y, q) in enumerate(((-.26, -.56, .2), (.26, -.56, .2), (0, -.55, .24), (-.18, -.76, .2), (.2, -.75, .2), (0, -.88, .19))): o += circ(x * h, y * h, q * h, c[0]) + circ((x + .03) * h, (y + .03) * h, q * h * .94, c[1]) + circ((x - .02) * h, (y - .03) * h, q * h * .74, c[2])
    return o + ''.join(ell(r.uniform(-.34, .34) * h, r.uniform(-.98, -.45) * h, h * .022, h * .012, dots) for _ in range(26))
def brass_bell(a, h=118):   # hangs from (0,0)
    b = a.lin('#7E4E10', '#FBE29A', '#D69A2C', '#8A5714', a=0)
    return f'<g transform="scale({h/118:.3f})">' + path('M-9 0Q-9 -13 0 -13Q9 -13 9 0V6H-9Z', 'none', stroke='#8A5714', sw=5) + circ(0, 104, 9, '#6E430E') + path('M0 4C-22 6 -30 22 -32 46C-34 70 -42 82 -54 92H54C42 82 34 70 32 46C30 22 22 6 0 4Z', b) + path('M-24 24C-28 44 -28 66 -40 84L-28 86C-20 70 -20 40 -14 20Z', '#FFF6D2', o=.55) + rect(-57, 90, 114, 9, b, 4) + line('M-33 50Q0 57 33 50M-34 57Q0 64 34 57', '#7E4E10', 1.6, o=.7) + path('M-54 92Q0 99 54 92', 'none', stroke='#FFF6D2', sw=1.4, so=.6) + '</g>'
def twigs(a, cs, seed, n=30):   # neem-like leaves along a bough
    r = random.Random(seed); lf = path('M0 0C-6 -6 -6 -18 0 -26C6 -18 6 -6 0 0Z', cs[0]) + line('M0 -2V-22', cs[1], 1); lf2 = path('M0 0C-6 -6 -6 -18 0 -26C6 -18 6 -6 0 0Z', cs[2]) + line('M0 -2V-22', cs[1], 1); A, B = a.sym(lf), a.sym(lf2)
    return ''.join(at(-6 + 412 * t, 232 - 24 * math.sin(t * 3) + r.uniform(-14, 16), A if i % 2 else B, r=r.uniform(90, 270), s=r.uniform(.8, 1.35)) for i, t in enumerate((k + .5) / n for k in range(n)))
def stone(a, w=176, h=74):   # the foundation stone
    f = '"Zilla Slab",Rockwell,"Roboto Slab",Georgia,serif'
    return rect(-w/2 - 8, -10, w + 16, 14, '#8D9488', 2) + path(f'M{-w/2} -8V{-h+8}Q{-w/2} {-h} {-w/2+9} {-h}H{w/2-9}Q{w/2} {-h} {w/2} {-h+8}V-8Z', a.lin('#F1F3EC', '#C6CDC0', a=70)) + rect(-w/2 + 7, -h + 7, w - 14, h - 22, 'none', 3, stroke='#7E8779', sw=1.6) + ''.join(f'<text x="0" y="{y}" font-family=\'{f}\' font-weight="700" font-size="{s}" letter-spacing="2" text-anchor="middle" fill="#3D4A3F">{t}</text>' for y, s, t in ((-h + 32, 16.5, 'FOUNDATION'), (-h + 50, 16.5, 'STONE')))
def picture(a, W, gy, old, p, br, trees=True):   # sky, land and school standing on y = gy
    if old: sky, hill, land, path_ = ('#D9C4A0', '#EFE2C6'), ('#C3AC84', '#B39B72'), ('#BFA67C', '#9B8159'), '#DCCBA6'
    else: sky, hill, land, path_ = ('#7CC5E6', '#D8F1F4'), ('#A9D5B4', '#7FBE8C'), ('#6DB35B', '#3E8A48'), '#F0DDB6'
    H = a.h; o = rect(0, 0, W, gy, a.lin(*sky)) + hills(W, gy - 60, 70, hill[0], 2, 200) + hills(W, gy - 26, 50, hill[1], 3, 160, 1) + rect(0, gy - 8, W, H - gy + 8, a.lin(*land)) + path(f'M{W/2-26} {gy}H{W/2+26}Q{W/2+44} {(gy+H)/2} {W/2+120} {H}H{W/2-120}Q{W/2-44} {(gy+H)/2} {W/2-26} {gy}Z', path_)
    return o
def deckle(x0, y0, x1, y1, step=9, j=1.7, seed=3):
    r = random.Random(seed); q = lambda: r.uniform(-j, j); n, m = int((x1 - x0) / step), int((y1 - y0) / step)
    p = [(x0 + i * step, y0 + q()) for i in range(n)] + [(x1 + q(), y0 + i * step) for i in range(m)] + [(x1 - i * step, y1 + q()) for i in range(n)] + [(x0 + q(), y1 - i * step) for i in range(m)]
    return 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in p) + 'Z'
def scene():
    a = Art(400, 820); G = 626; bo, bn = bricks(a, OLD['line']), bricks(a, NOW['line'])
    # then: one row of rooms, a tiled roof, a sapling in its brick guard, a bicycle
    o = picture(a, 400, G, True, OLD, bo) + at(200, G, tiled_roof(OLD) + ground_floor(a, OLD, bo))
    o += at(46, G + 6, line('M0 0Q3 -30 -1 -52', '#5C4427', 3) + ''.join(at(0, -52 + y, leaf(18, 6, '#8A7046', '#6B4F31'), r=r) for y, r in ((0, -50), (0, 45), (2, 0), (14, -80), (18, 75))) + rect(-15, -22, 30, 22, '#A98B62') + rect(-15, -22, 30, 22, bo) + rect(-17, -25, 34, 5, '#CDB68E'))
    o += at(338, G + 22, ''.join(circ(x, -14, 13, 'none', stroke='#54402A', sw=2.2) + ring(8, 0, line('M0 0V-12', '#54402A', .6)).join((f'<g transform="translate({x} -14)">', '</g>')) for x in (-22, 22)) + line('M-22 -14L-8 -36H14L22 -14L0 -14L-8 -36M0 -14L14 -36M12 -42H20M-14 -39H-4', '#54402A', 2.4))
    r = random.Random(9); o += ''.join(line(f'M{x} {y}q{r.uniform(-4,4):.0f} {l/2:.0f} {r.uniform(-3,3):.0f} {l:.0f}', '#FFF6DF', .8, o=.55) for x, y, l in ((r.uniform(30, 370), r.uniform(80, 660), r.uniform(20, 120)) for _ in range(12))) + ''.join(circ(r.uniform(30, 370), r.uniform(60, 760), r.uniform(.6, 2), '#7A5C36', o=.4) for _ in range(26))
    a.add(o)
    # now: the same verandah, a storey more, wings, grown trees, a garden
    n = picture(a, 400, G, False, NOW, bn) + g('fd-cloud', at(74, 300, cloud(80)), at(330, 356, cloud(64)))
    n += g('fd-wing', at(-24, G, wing(a, NOW, bn)), at(328, G, wing(a, NOW, bn))) + g('fd-up', at(200, G, upper(a, NOW, bn))) + at(200, G, ground_floor(a, NOW, bn))
    n += g('fd-tree', at(38, G + 16, bigtree(a, 190, ('#2C6E3F', '#3C8A4B', '#5CA85A'), '#6B4423'))) + g('fd-tree', at(368, G + 18, bigtree(a, 176, ('#2C6E3F', '#3C8A4B', '#5CA85A'), '#6B4423')))
    n += ''.join(at(x, y, ell(0, 0, 20, 12, '#2C7A44') + ell(-3, -3, 15, 8, '#4E9E54') + ''.join(circ(q, -5 + abs(q) * .3, 2.8, c) for q in (-12, -4, 4, 12))) for x, y, c in ((112, 650, '#FFD24A'), (288, 650, '#FFD24A'), (74, 690, '#F2719A'), (328, 690, '#F2719A'), (40, 740, '#FFD24A'), (362, 740, '#FFD24A')))
    a.add(g('fd-now', n), g('fd-bunt', at(66, 470, bunting(a, 268, 0, 11, 13, ('#2F7A4F', '#FFC83D', '#FFFFFF', '#D8482F')))))
    a.add(g('fd-frame', path('M-20 -20H420V840H-20Z' + deckle(27, 54, 373, 778), '#FBF6EA', rule='evenodd'), path(deckle(27, 54, 373, 778), 'none', stroke='#8E7552', sw=.8, so=.6), *(at(x, y, path('M0 0H34L0 34Z', '#2B211A') + path('M4 3H24L4 23Z', '#fff', o=.12), r=r) for x, y, r in ((17, 44, 0), (383, 44, 90), (383, 788, 180), (17, 788, 270)))))
    a.add(at(200, 712, shadow(110, 9, .3, '#17301F') + stone(a)), g('fd-gar', garland(a, 110, 640, 290, 640, 3, 17, mg := lambda i: marigold(a, 7) if i % 2 else marigold(a, 7, ('#FFE27A', '#F7B51E', '#D98A12'))), *(at(x, 640 + 10.5 * i, mg(i)) for x in (108, 292) for i in range(1, 6)), *(at(x, 704, leaf(18, 5), r=180) for x in (108, 292))))
    # sound of the bell, as the rings of a tree
    for i, rr in enumerate((62, 88, 116, 148)): a.add(g(f'fd-ring fd-r{i}', path('M' + 'L'.join('%.1f %.1f' % (200 + rr * (1 + .035 * math.sin(3 * t + i) + .02 * math.sin(7 * t)) * math.cos(t), 322 + rr * (1 + .035 * math.sin(3 * t + i) + .02 * math.sin(7 * t)) * math.sin(t)) for t in (k * math.tau / 60 for k in range(60))) + 'Z', 'none', stroke='#FFF3C9', sw=5 - i * .7)))
    a.add(path('M-10 236C60 206 150 200 220 214C290 226 350 222 412 200V222C350 246 280 246 210 236C140 226 70 232 -10 262Z', a.lin('#8C6240', '#5A3A22')), line('M20 236C90 214 160 212 220 224M250 230C300 236 350 230 396 214', '#B98A60', 1.6, o=.6), g('fd-leaf', twigs(a, ('#4E9E54', '#2C6E3F', '#79BE5F'), 5, 34)))
    a.add(line('M193 214Q190 240 200 252M207 215Q210 240 200 252', '#D9B67A', 6), line('M193 214Q190 240 200 252M207 215Q210 240 200 252', '#A87F44', 1, dash='3 4'))
    a.add(g('fd-bell', brass_bell(a).join(('<g transform="translate(200 260)">', '</g>')), svg_origin=True), g('fd-rope', line('M200 366V566', '#E6C88E', 6), line('M200 366V566', '#A87F44', 1.2, dash='4 5'), at(200, 562, path('M-9 0H9L11 44Q0 52 -11 44Z', a.lin('#B4452B', '#E0745A', '#8E3120', a=0)) + rect(-11, -5, 22, 8, '#F2C14E', 3) + rect(-12, 36, 24, 6, '#F2C14E', 2) + ''.join(line(f'M{x} 47v16', '#E6C88E', 2.4) for x in (-7, -2, 3, 8)))))
    a.save(OUT + 'scene.svg')
def cover():   # the trick every old student knows: hold the old photograph up in front of the same building
    a = Art(400, 480); G = 392; bo, bn = bricks(a, OLD['line']), bricks(a, NOW['line'])
    a.add(picture(a, 400, G, False, NOW, bn), at(70, 74, cloud(90)), at(330, 120, cloud(70)), at(-18, G, wing(a, NOW, bn), s=1.1), at(312, G, wing(a, NOW, bn), s=1.1), at(200, G, upper(a, NOW, bn) + ground_floor(a, NOW, bn), s=1.28))
    a.add(at(18, G + 12, bigtree(a, 240, ('#2C6E3F', '#3C8A4B', '#5CA85A'), '#6B4423')), at(388, G + 12, bigtree(a, 220, ('#2C6E3F', '#3C8A4B', '#5CA85A'), '#6B4423')))
    c = a.clip(rect(82, 236, 236, 170, '#000')); old = Art(400, 480); old.defs, old.memo, old.n = a.defs, a.memo, 900; ph = picture(old, 400, G, True, OLD, bo) + at(200, G, tiled_roof(OLD) + ground_floor(a, OLD, bo), s=1.28); a.n = max(a.n, old.n)
    a.add(at(0, 0, f'<g transform="rotate(-2.4 200 320)">' + rect(74, 232, 256, 190, '#17301F', 2, o=.25) + path(deckle(68, 222, 332, 420), '#FBF6EA') + f'<g clip-path="{c}">{ph}</g>' + rect(82, 236, 236, 170, 'none', stroke='#8E7552', sw=1, so=.6) + ''.join(at(x, y, path('M0 0H24L0 24Z', '#2B211A'), r=r) for x, y, r in ((62, 216, 0), (338, 216, 90), (338, 426, 180), (62, 426, 270))) + '</g>'))
    a.add(rect(0, 440, 400, 40, a.lin(('#F1F8EE', 0, 0), ('#F1F8EE', 1, 1)))); a.save(OUT + 'cover.svg')
scene(); cover()
a = Art(240, 44); rr = lambda R_, c, w: path('M' + 'L'.join('%.1f %.1f' % (120 + R_ * (1 + .05 * math.sin(3 * t)) * math.cos(t), 22 + R_ * (1 + .05 * math.sin(3 * t)) * math.sin(t)) for t in (k * math.tau / 40 for k in range(40))) + 'Z', c, stroke='#8E4A2B', sw=w)
a.add(line('M6 22H92M148 22H234', '#2F7A4F', 2), rr(20, '#EBC79A', 3), rr(15, 'none', 1.3), rr(10.5, 'none', 1.3), rr(6, 'none', 1.3), circ(120, 22, 2, '#8E4A2B'), at(84, 22, leaf(16, 5, '#4E9E54', '#2C6E3F'), r=-60), at(156, 22, leaf(16, 5, '#4E9E54', '#2C6E3F'), r=60)); a.save(OUT + 'divider.svg')
