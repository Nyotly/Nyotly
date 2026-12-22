"""Dealer meet (dealer-meet-001): a depot hub seen from the air at dusk; one touch lights every road and six trucks drive in."""
import os, sys, math; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/dealer-meet-001/assets/')
Y = '#FFC629'
def truck(a, c=('#FFFFFF', '#D5DEDC'), cab='#E8562A', s=1):   # from above, driving to the left (towards -x)
    o = rect(-20, -6, 60, 19, '#021f22', 3, o=.38) + rect(-26, -8, 9, 16, '#12282b', 2) + rect(-15, -9, 52, 18, a.lin(c[0], c[1]), 2)
    o += ''.join(line(f'M{x} -8.4V8.4', '#0b3a3e', .7, o=.22) for x in range(-7, 36, 7)) + rect(-15, -9, 52, 3, '#fff', 1, o=.5)
    o += rect(-31, -8.4, 15, 16.8, a.lin(cab, '#8E2C10'), 3.5) + path('M-30-6.4Q-32 0-30 6.4L-26.6 5.4V-5.4Z', '#0f2b30') + rect(-24, -5.5, 6, 11, '#fff', 1.5, o=.22)
    return a.sym(o + rect(-29, -10.6, 3, 3, '#12282b', 1) + rect(-29, 7.6, 3, 3, '#12282b', 1))
def shed(a, w, h, c=('#E9EFEC', '#9DB3B0'), rib='#6e8b88'):   # a warehouse roof from above, centred
    return rect(-w/2+7, -h/2+8, w, h, '#02191c', 2, o=.4) + rect(-w/2, -h/2, w, h/2, c[0], 1) + rect(-w/2, 0, w, h/2, c[1], 1) + ''.join(line(f'M{-w/2+i*w/8} {-h/2}V{h/2}', rib, .7, o=.45) for i in range(1, 8)) + ''.join(rect(-w/2 + w*(.12+.3*i), -h*.3, w*.16, h*.13, '#0f4a50') for i in range(3)) + line(f'M{-w/2} 0H{w/2}', '#fff', 1.2)
def wood(a, r=10, c=('#1F7F6B', '#0F5A50')): return a.sym(circ(r*.35, r*.4, r, '#02191c', o=.35) + circ(0, 0, r, c[1]) + circ(-r*.16, -r*.18, r*.74, c[0]) + circ(-r*.32, -r*.34, r*.34, '#3BA184'))
SP = [(-128, 204, '#E8562A', ('#FFFFFF', '#D5DEDC')), (-52, 204, '#2F6FB2', (Y, '#E39A08')), (-172, 168, '#1A8F86', ('#FFFFFF', '#D5DEDC')), (9, 168, '#E8562A', ('#FFFFFF', '#D5DEDC')), (133, 214, '#2F6FB2', (Y, '#E39A08')), (47, 214, '#1A8F86', ('#FFFFFF', '#D5DEDC'))]
def scene():
    a = Art(400, 820, 11); r = a.rng; H = (200, 478)
    a.add(rect(0, 0, 400, 820, '#0B4F54'))
    # patchwork of fields
    xs = [-10, 62, 128, 196, 268, 334, 412]; ys = [-10, 70, 150, 232, 316, 392, 470, 548, 626, 706, 830]
    P = {(i, j): (x + (r.uniform(-14, 14) if 0 < i < 6 else 0), y + r.uniform(-14, 14)) for i, x in enumerate(xs) for j, y in enumerate(ys)}
    for i in range(6):
        for j in range(10):
            q = [P[i, j], P[i+1, j], P[i+1, j+1], P[i, j+1]]; cx, cy = sum(p[0] for p in q)/4, sum(p[1] for p in q)/4
            q = [(cx + (x-cx)*.965, cy + (y-cy)*.965) for x, y in q]; d = 'M' + 'L'.join('%.1f %.1f' % p for p in q) + 'Z'
            a.add(path(d, r.choice(('#0E5F63', '#11696B', '#0C575C', '#146F69', '#0D6163', '#1A7A6F'))))
            if r.random() < .62: k = r.choice(('a', 'b')); a.add(path(d, a.tile(7, 7, line('M0 7L7 0', '#2C9A8C', 1, o=.4)) if k == 'a' else a.tile(8, 8, line('M0 4H8', '#7CCBB4', .9, o=.28))))
    a.add(line('M-10 372C70 392 60 560 -10 590', '#0A3E4C', 26), line('M-10 372C70 392 60 560 -10 590', '#1C7F95', 19), line('M-10 368C64 390 54 560 -10 584', '#6CC6D2', 2, o=.5))
    # roads
    for ang, L, cab, box in SP:
        a.add(at(*H, rect(50, -15, 400, 30, '#073338', o=.7) + rect(50, -12.5, 400, 25, '#24474B') + line('M60 -10.6H450M60 10.6H450', '#BFD9D3', 1, o=.55) + line('M66 0H450', '#E8F3EE', 1.4, dash='8 7', o=.7), r=ang))
    for ang, L, cab, box in SP: a.add(at(*H, g('dlRoute', rect(74, -7, 330, 14, Y, 7, o=.2), rect(74, -3, 330, 6, Y, 3), rect(74, -1, 330, 2, '#FFF6CF', 1), st=f'--w:{abs(ang)%5*70}ms'), r=ang))
    # depots, homes and trees beside the roads
    for n, (x, y, rot, w, h) in enumerate(((104, 290, 8, 54, 34), (298, 292, -6, 54, 34), (52, 420, -4, 44, 30), (352, 545, 6, 48, 32), (84, 690, 10, 54, 34), (306, 690, -8, 56, 34))):
        a.add(at(x + (-26 if n in (0, 4) else 26 if n in (1, 5) else 0), y, shed(a, w, h, ('#E9EFEC', '#9DB3B0') if n % 2 else ('#F4B79A', '#C96F4B')), r=rot), g('dlPin', at(x + (-26 if n in (0, 4) else 26 if n in (1, 5) else 0), y, glow(a, 46, Y, .75) + circ(0, 0, 7, Y) + circ(0, 0, 3, '#0B4F54')), st=f'--w:{n*90}ms'))
    for x, y in ((200, 306), (182, 330), (222, 322), (236, 296), (128, 368), (148, 352), (268, 360), (24, 336), (376, 348), (384, 410), (362, 428), (20, 628), (42, 604), (376, 612), (200, 640), (182, 662), (226, 656), (150, 604), (252, 606), (204, 690), (128, 744), (276, 748), (20, 772), (382, 762), (60, 795), (340, 800), (200, 780), (110, 252), (290, 250), (160, 262), (20, 260), (385, 262)):
        a.add(at(x, y, wood(a, r.choice((9, 11, 13)))))
    for x, y, rot in ((176, 292, 12), (246, 338, -20), (166, 690, 30), (236, 700, -14), (330, 470, 5), (84, 524, 20), (296, 536, -10)): a.add(at(x, y, rect(-6, -4, 16, 13, '#02191c', 1, o=.35) + rect(-9, -7, 16, 7, '#F2916A', 1) + rect(-9, 0, 16, 7, '#B9512E', 1), r=rot))
    # the hub: ring road, docks and the main hall
    a.add(g('dlHalo', at(*H, glow(a, 190, Y, .8))))
    a.add(at(*H, circ(6, 9, 88, '#02191c', o=.4) + circ(0, 0, 86, '#24474B') + circ(0, 0, 83, 'none', stroke='#BFD9D3', sw=1.1, so=.7) + circ(0, 0, 73, 'none', stroke='#E8F3EE', sw=1.3, dash='8 7', so=.7) + circ(0, 0, 62, '#DDE8E3') + circ(0, 0, 62, 'none', stroke='#8FA9A5', sw=2)))
    a.add(g('dlRing', at(*H, circ(0, 0, 73, 'none', stroke=Y, sw=13, so=.25) + circ(0, 0, 73, 'none', stroke=Y, sw=5) + circ(0, 0, 73, 'none', stroke='#FFF6CF', sw=1.6))))
    hexp = lambda R0, rot=0: 'M' + 'L'.join('%.1f %.1f' % pt(R0, rot + 60*i) for i in range(6)) + 'Z'
    seg = ''.join(path('M0 0L%.1f %.1fL%.1f %.1fZ' % (*pt(50, 60*i), *pt(50, 60*i+60)), c) for i, c in enumerate(('#C98B05', '#B57C04', '#D99A0B', '#FFD24F', '#FFDE7C', '#F2B31C')))
    a.add(at(*H, at(7, 10, path(hexp(50), '#02191c', o=.4)) + ring(6, 53, rect(-9, -5, 18, 8, '#fff', 1.5) + rect(-7, -4, 14, 3, '#5F7E7B'), 30) + seg + ''.join(line('M0 0L%.1f %.1f' % pt(50, 60*i), '#FFF3C4', 1.4) for i in range(6)) + path(hexp(20), '#0B4F54') + path(hexp(20), 'none', stroke='#FFF3C4', sw=2)))
    a.add(g('dlSky', at(*H, path(hexp(18), a.rad('#FFFFFF', '#FFE58A')) + ring(6, 33, rect(-6, -3, 12, 6, '#FFFBE6', 1), 30) + glow(a, 70, '#FFF3C4', .7))))
    for k, (ang, L, cab, box) in enumerate(SP): a.add(at(*H, g('dlTruck', at(L - 4, 0, truck(a, box, cab)), st=f'--d:-{L-4-112}px;--w:{k*110}ms'), r=ang))
    # the road sign that takes the name
    a.add(rect(26, 66, 352, 194, '#02191c', 16, o=.4), rect(22, 58, 356, 194, a.lin('#0A6B5B', '#075247'), 16), rect(28, 64, 344, 182, 'none', 11, stroke='#fff', sw=3))
    a.save(OUT + 'scene.svg')
def cover():
    a = Art(400, 480, 5)
    a.add(rect(0, 0, 400, 480, a.lin('#0B4F54', '#0F6A6C')), rect(0, 0, 400, 480, a.tile(16, 16, circ(4, 4, .8, '#fff', o=.09) + circ(12, 11, .7, '#021f22', o=.3))))
    a.add(rect(0, 0, 400, 132, '#02191c', o=.35), rect(0, 0, 400, 112, a.lin('#FFD968', '#F0AC12')), *(line(f'M{x} 0V112', '#A86F02', 1, o=.35) for x in range(6, 400, 13)), rect(0, 40, 400, 5, '#fff', o=.5), *(rect(28 + i*98, 10, 52, 22, a.lin('#0E5F63', '#2C9A8C', a=30), 2, stroke='#fff', sw=2) for i in range(4)))
    a.add(rect(0, 104, 400, 16, '#EEF4F1'), rect(0, 118, 400, 5, '#7F9A97'))
    cols = [(('#FFFFFF', '#D5DEDC'), '#E8562A'), ((Y, '#E39A08'), '#2F6FB2'), (('#FFFFFF', '#D5DEDC'), '#1A8F86'), (('#F7A583', '#D7683C'), '#F4F7F5')]
    for i in range(5): a.add(rect(0 + i*100 - 3, 124, 6, 236, Y, 2), rect(i*100 - 3, 124, 6, 236, '#fff', 2, o=.12))
    for i, (b, c) in enumerate(cols):
        a.add(rect(20 + i*100, 112, 60, 14, '#12282b', 2), at(50 + i*100, 218 + (44 if i == 2 else 0), truck(a, b, c), s=2.75, r=-90))
    a.add(line('M-10 432H410', '#FFF6CF', 4, dash='26 20', o=.85), rect(0, 384, 400, 3, '#BFD9D3', o=.5))
    a.add(at(110, 456, truck(a, cols[1][0], '#E8562A'), s=1.35), at(318, 410, truck(a, cols[0][0], '#2F6FB2'), s=1.35, r=180))
    a.save(OUT + 'cover.svg')
scene(); cover()
a = Art(240, 40); a.add(rect(0, 13, 240, 16, '#24474B', 3), line('M8 21H232', '#fff', 1.6, dash='9 8'), at(126, 21, truck(a, (Y, '#E39A08'), '#E8562A'), s=.8)); a.save(OUT + 'divider.svg')
