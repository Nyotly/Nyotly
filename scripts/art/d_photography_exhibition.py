"""Photography exhibition (photography-exhibition-001): a darkroom bench from above; hold and the print develops under the safelight."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/photography-exhibition-001/assets/')
def pine(h, c): return path(f'M0 0V{-h}' + ''.join(f'M{-h*(.05+.03*i)} {-h*(.86-.13*i)}L0 {-h*(1-.12*i)}L{h*(.05+.03*i)} {-h*(.86-.13*i)}Q0 {-h*(.92-.13*i)} {-h*(.05+.03*i)} {-h*(.86-.13*i)}Z' for i in range(7)), c, stroke=c, sw=h * .035, join='round')
def ridge(a, w, y, amp, n, seed):   # a jagged skyline, points only
    r = random.Random(seed); return [(w * i / n, y - amp * (abs(math.sin(i * 1.7 + seed)) * .6 + r.random() * .4)) for i in range(n + 1)]
def lake(a, tag=lambda k, s: s):   # 272 x 192 photograph: a high lake at first light, in greys. tag(k, art) wraps each tone
    W, H, Y = 272, 192, 112
    peaks = [(0, 74), (26, 58), (44, 66), (78, 30), (92, 40), (112, 16), (134, 44), (150, 36), (176, 62), (202, 42), (224, 60), (246, 50), (272, 70)]
    P = lambda pts, base: f'M0 {base}L' + 'L'.join(f'{x:.0f} {y:.0f}' for x, y in pts) + f'L{W} {base}Z'
    shade = 'M112 16L134 44L126 60L140 84L118 78L108 52ZM78 30L92 40L88 58L98 80L80 70L74 48ZM202 42L224 60L216 74L226 90L206 84L198 60ZM26 58L44 66L40 80L48 92L30 88ZM150 36L176 62L166 70L172 92L154 80Z'
    near = [(0, 92), (30, 86), (62, 96), (96, 90), (130, 101), (168, 94), (206, 99), (240, 88), (272, 94)]
    o = tag(.52, rect(0, 0, W, Y + 2, a.lin('#5C5F66', '#9EA1A8', '#E3E4E6')) + ''.join(ell(x, y, rx, ry, '#F7F7F8', o=op) for x, y, rx, ry, op in ((60, 26, 46, 4, .5), (90, 21, 34, 3, .6), (206, 22, 52, 4, .45), (180, 28, 40, 3, .5), (240, 34, 30, 3, .5))))
    o += tag(.42, path(P(peaks, Y), a.lin('#F5F5F6', '#C9CBD0', '#8F929A'))) + tag(.26, path(shade, '#5E616A', o=.85) + ''.join(line(f'M{x} {y}l{d} 14l-3 12', '#74777F', 1, o=.8) for x, y, d in ((112, 22, -8), (104, 40, -9), (70, 44, -6), (196, 54, -7), (20, 68, -5), (146, 46, -5))))
    o += tag(.14, path(P(near, Y + 1), a.lin('#4A4D55', '#26282D')))
    o += tag(.46, rect(0, Y, W, H - Y, a.lin('#D5D7DA', '#8A8D95', '#3B3D43')) + f'<g transform="translate(0 {2*Y}) scale(1 -1)" opacity=".55">{path(P([(x, Y-(Y-y)*.72) for x, y in peaks], Y), "#F0F1F2")}</g>')
    o += tag(.2, f'<g transform="translate(0 {2*Y}) scale(1 -1)" opacity=".8">{path(P([(x, Y-(Y-y)*.8) for x, y in near], Y), "#33353B")}</g>' + ''.join(line(f'M{x} {y}h{l}', '#2B2D32', .8, o=.55) for x, y, l in ((60, 136, 60), (150, 142, 70), (40, 150, 90), (170, 156, 60), (90, 164, 90), (30, 172, 60))))
    o += tag(.5, ''.join(line(f'M{x} {y}h{l}', '#FFFFFF', .9, o=.8) for x, y, l in ((96, 130, 34), (120, 139, 30), (104, 147, 40), (124, 158, 22), (84, 128, 16))))
    o += tag(.06, at(168, 146, path('M-26-3Q0 5 28-6Q20 6 2 6Q-18 6-26-3Z', '#0D0E10') + line('M-24-2Q0 5 26-5', '#B9BBC0', .8) + ell(1, 9, 26, 2.4, '#0D0E10', o=.4)))
    o += tag(0, path('M0 192V150Q22 146 40 158T84 176T130 192ZM272 192V160Q250 162 238 174T206 192Z', '#0B0C0E') + ''.join(at(x, y, pine(h, '#0B0C0E')) for x, y, h in ((12, 162, 128), (32, 166, 94), (50, 172, 62), (262, 176, 112), (246, 184, 74), (68, 180, 38))))
    return o
def tongs(a): return ''.join(at(0, 0, path('M-4-120Q-9-40-5 28L1 30Q0-40 2-120Z', a.lin('#8E8E90', '#E9E9EA', '#A6A6A8', a=0)) + path('M-6 22Q-7 44-2 50L3 46V26Z', '#3a3a3c'), sx=m) for m in (1, -1)) + rect(-7, -128, 14, 22, '#77777A', 4) + circ(0, -117, 2.4, '#dcdcdc')
def timer(a):
    return ell(5, 8, 56, 54, '#000', o=.5) + circ(0, 0, 54, a.lin('#6a6a6d', '#1b1b1d', a=50)) + circ(0, 0, 47, '#101012') + ''.join(at(*pt(39, i * 6 - 90), rect(-.7 if i % 5 else -1.6, -3 if i % 5 else -5, 1.4 if i % 5 else 3.2, 6 if i % 5 else 10, '#F4F4F0' if i % 5 == 0 else '#9c9c98'), r=i * 6) for i in range(60)) + g('ph-min', line('M0 0V-22', '#F4F4F0', 4), circ(0, 0, 22, '#fff', fo=0)) + g('ph-sec', line('M0 9V-37', '#FFFFFF', 2), circ(0, 0, 37, '#fff', fo=0)) + circ(0, 0, 4, '#F4F4F0') + path('M-40-26A48 48 0 0 1 10-47A60 60 0 0 0-40-26Z', '#fff', o=.16)
def film(a, n=4):   # a strip of negatives, 62 wide frames
    w = n * 62; o = rect(0, 0, w, 58, '#1A1A1C', 1) + ''.join(rect(4 + i * 10.3, y, 6, 5, '#8d8d90', 1.2) for i in range(int(w / 10.3)) for y in (3, 50))
    for i in range(n): o += at(4 + i * 62, 11, rect(0, 0, 54, 36, '#4b4b4e') + path(('M0 36V22L14 8L24 20L36 6L54 24V36Z', 'M0 36V26Q14 18 28 26T54 22V36Z', 'M0 36L20 12L34 26L44 16L54 26V36Z', 'M0 30Q27 14 54 30V36H0Z')[i % 4], '#c9c9cc') + circ(40 - i * 9, 9, 4, '#111'))
    return o
def scene(a):
    a.add(rect(0, 0, 400, 820, a.lin('#4B4B4E', '#3A3A3D', '#242426')), *(line(f'M0 {y}H400', '#55555a', .6, o=.5) for y in range(20, 820, 41)))
    r = a.rng; a.add(*(ell(x, y, s, s * .8, '#77777c', o=.5) + ell(x - s * .3, y - s * .3, s * .3, s * .2, '#fff', o=.8) for x, y, s in ((r.choice((r.uniform(14, 60), r.uniform(340, 386), r.uniform(60, 340))), r.uniform(90, 250), r.uniform(1.5, 4)) for _ in range(16))))
    a.add(ell(200, 440, 210, 180, a.rad(('#000', 0, .6), ('#000', .75, .5), ('#000', 1, 0))))
    X, Y, W, H = 28, 282, 344, 268
    tray = path(f'M{X+16} {Y}H{X+W-34}L{X+W+8} {Y-12}L{X+W} {Y+28}V{Y+H-16}Q{X+W} {Y+H} {X+W-16} {Y+H}H{X+16}Q{X} {Y+H} {X} {Y+H-16}V{Y+16}Q{X} {Y} {X+16} {Y}Z', a.lin('#FFFFFF', '#C9C9CC', '#8B8B8F', a=70)) + rect(X + 11, Y + 11, W - 22, H - 22, a.lin('#6b6b70', '#a5a5aa', a=70), 12) + rect(X + 17, Y + 17, W - 34, H - 34, a.lin('#8f8f94', '#75757a'), 8) + ''.join(rect(X + 40 + i * 44, Y + 20, 3, H - 40, '#fff', 1.5, o=.12) for i in range(7))
    pr = lambda s, extra='': rect(-146, -106, 296, 214, '#000', 1, o=.35) + rect(-150, -110, 300, 220, '#F4F4F2', 1) + f'<g transform="translate(-136 -96)">{rect(0, 0, 272, 192, "#EDEDEA")}{s}</g>' + extra
    a.add(g('ph-tray', tray, g('ph-print', at(200, 416, pr(lake(a, lambda k, s: g('ph-t', s, st=f'--k:{k}'))))),
        g('ph-wave', rect(X + 17, Y + 17, W - 34, H - 34, '#8a8a8f', 8, o=.16), *(line(f'M{60+i*34} {Y+30+i*31}q30-9 62 0t66-2', '#fff', 2.4, o=.55) for i in range(6)), *(line(f'M{300-i*40} {Y+44+i*36}q18-6 40 0', '#fff', 1.4, o=.5) for i in range(5)))))
    a.add(at(318, 590, tongs(a), r=-24))
    a.add(at(84, 640, timer(a)), at(170, 640, film(a, 4), r=-5))
    a.add(at(268, 742, circ(4, 6, 30, '#000', o=.4) + circ(0, 0, 30, a.lin('#d9d9dc', '#5b5b60', a=50)) + circ(0, 0, 22, a.rad('#f6f6f6', '#9a9a9f', cx=.4, cy=.35)) + path('M-14-10Q-4-20 10-16', stroke='#fff', sw=3, cap='round')))
    a.add(rect(0, 0, 400, 820, a.rad(('#000', 0, 0), ('#000', .6, .25), ('#000', 1, .8), cx=.5, cy=.5, r=.7)))
    a.add(g('ph-red', rect(0, 0, 400, 820, a.rad('#FF3B22', '#F01E12', '#B80E0A', cx=.5, cy=.4, r=.75)), st='mix-blend-mode:multiply'), g('ph-glow', at(200, 8, glow(a, 250, '#FF2A18', .7))))
def peg(a): return rect(-6, -12, 5.5, 30, a.lin('#F0B9A6', '#9a4a3a', a=0), 1.5) + rect(.5, -12, 5.5, 30, a.lin('#D98F7C', '#7c3528', a=0), 1.5) + rect(-7, -1, 14, 3.6, '#3a2320', 1)
def hung(a, w, h, art, b=11): return rect(4, 8, w, h, '#000', o=.5) + rect(0, 0, w, h, '#F6F4F2') + f'<g transform="translate({b} {b})">{art}</g>' + path(f'M0 0H{w}V{h}Z', '#FF2A18', o=.07) + ''.join(at(x, 0, peg(a)) for x in (w * .2, w * .8))
def cover(a):   # the fixed prints on the drying line, room light on, safelight still glowing
    B = '#100809'; a.add(rect(0, 0, 400, 480, a.lin('#3A0D0C', '#260B0B', B)), at(64, 62, glow(a, 230, '#FF3A24', .9)))
    a.add(at(64, 34, rect(-36, -40, 72, 14, '#1b1111', 3) + path('M-30-26H30L38 22H-38Z', '#241515') + rect(-27, -20, 54, 34, a.lin('#FF7A5E', '#FF2F1A'), 4) + rect(-27, -20, 54, 9, '#FFD0C2', 4, o=.5)))
    a.add(line('M-10 104Q200 138 410 96', '#D9CFCB', 1.6))
    moon = rect(0, 0, 108, 150, a.lin('#1B1C20', '#5D6068', '#B9BCC2')) + circ(70, 42, 15, '#F5F5F4') + circ(75, 39, 13, '#33353b', o=.18) + path('M0 104L22 84L40 98L66 70L88 92L108 80V150H0Z', '#5b5e66') + path('M0 122L30 108L60 122L84 106L108 118V150H0Z', '#24262a') + ''.join(at(x, 150, pine(h, '#0B0C0E')) for x, h in ((12, 44), (26, 30), (92, 52)))
    tree = rect(0, 0, 108, 150, a.lin('#D9DADC', '#F5F5F5')) + path('M0 112Q50 98 108 116V150H0Z', '#FFFFFF') + path('M0 128Q60 112 108 130V150H0Z', '#DADCE0') + line('M54 116Q52 90 55 64M54 92Q40 80 34 62M54 86Q70 74 76 56M54 74Q46 60 46 44M55 70Q62 56 62 40M38 72L28 68M72 66L84 62M46 56L38 46M62 52L70 42M34 62L26 52M76 56L82 46', '#1a1b1e', 2.4) + path('M54 116Q80 122 104 134L60 118Z', '#8b8e95', o=.6)
    a.add(at(-44, 116, hung(a, 130, 172, moon), r=4), at(316, 112, hung(a, 130, 172, tree), r=-5))
    a.add(at(64, 124, g('ph-hung', hung(a, 272, 200, f'<g transform="scale(.919 .927)">{lake(a)}</g>')), r=-.6))
    a.add(rect(0, 386, 400, 94, a.lin('#5a1712', '#2a0c0b', B)), rect(0, 384, 400, 3, '#FF8A74', o=.6), path('M96 402H304L326 440H74Z', a.lin('#EDE6E3', '#9a8a86')), path('M106 407H294L311 434H89Z', a.lin('#7a1d15', '#C93A28')), line('M130 418q28-5 60 0t70-1M112 427q40-5 80 0', '#FFC4B8', 1.6, o=.8), path('M90 392h220v6h-220Z', '#000', o=.0))
a = Art(); scene(a); a.save(OUT + 'scene.svg')
a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
