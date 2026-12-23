"""Custom occasion (custom-occasion-001): a blank paper theatre. Lift out the paper sun, moon and star and the set builds itself. Nothing in it belongs to one occasion."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/custom-occasion-001/assets/')
T1, T2, T3, T4, T5 = '#0B4A50', '#146169', '#2B838A', '#6FB3B4', '#B4D9D5'
A1, A2, A3, CR = '#E9824A', '#F6A873', '#FBCDA5', '#FFF4E6'
SH = '#06282C'
def paper(d, c, dx=0, dy=5, o=.2, rule=None, hi='#fff'):   # a sheet of cut paper: two soft shadows, the sheet, a lit edge
    return ''.join(at(dx * k, dy * k, path(d, SH, o=round(o * q, 2), rule=rule)) for k, q in ((1.9, .4), (1, .8))) + path(d, c, rule=rule, stroke=hi, sw=.8, so=.35)
def sheet(a, W, H, hole, c, **k): return paper(f'M-10 -10H{W+10}V{H+10}H-10Z{hole}', c, rule='evenodd', **k)
def arch(x0, x1, top, bot, n=9, q=.16):   # an opening with a scalloped top
    w = (x1 - x0) / n; r = (x1 - x0) / 2; cx = (x0 + x1) / 2
    ys = [top + (1 - math.cos(math.asin(max(-1, min(1, (x0 + i * w - cx) / r))))) * r * .55 for i in range(n + 1)]
    return f'M{x0} {bot}V{ys[0]:.1f}' + ''.join(f'A{w*.56:.1f} {w*.56:.1f} 0 0 1 {x0+(i+1)*w:.1f} {ys[i+1]:.1f}' for i in range(n)) + f'V{bot}Z'
def hill(W, y, amp, n, ph=0, H=900, x0=0):
    pts = [(x0 + W * i / 40, y - amp * (math.sin(i / 40 * math.pi * n + ph) * .7 + math.sin(i / 40 * math.pi * n * 2.1 + ph * 2) * .3)) for i in range(41)]
    return f'M{x0} {H}' + ''.join(f'L{x:.0f} {v:.1f}' for x, v in pts) + f'V{H}Z'
def sunp(r, c=A1, c2=A2): return paper('M' + 'L'.join('%.1f %.1f' % pt(r * (1.42 if i % 2 == 0 else 1.1), i * 11.25) for i in range(32)) + 'Z', c2) + paper(f'M{-r} 0A{r} {r} 0 1 1 {r} 0A{r} {r} 0 1 1 {-r} 0Z', c, dy=3)
def moonp(r, c=CR): return paper(f'M{r*.5} {-r*.866}A{r} {r} 0 1 0 {r*.5} {r*.866}A{r} {r} 0 0 1 {r*.5} {-r*.866}Z', c)
def starp(r, c='#FFD48A'): return paper('M' + 'L'.join('%.1f %.1f' % pt(r if i % 2 == 0 else r * .46, -90 + i * 36) for i in range(10)) + 'Z', c) + ''.join(line('M0 0L%.1f %.1f' % pt(r * .9, -90 + i * 72), '#D98B3A', .7, o=.55) for i in range(5))
def cloudp(w, c='#fff'): return paper(f'M{-w*.5} 0C{-w*.62} {-w*.2} {-w*.34} {-w*.3} {-w*.26} {-w*.2}C{-w*.2} {-w*.42} {w*.14} {-w*.42} {w*.16} {-w*.2}C{w*.3} {-w*.32} {w*.56} {-w*.2} {w*.5} 0Z', c)
def twig(l, n, c, d):   # paper leaves on a folded stem
    return line(f'M0 0Q{l*.1} {-l*.5} 0 {-l}', d, 2) + ''.join(at(l * .045 * math.sin(math.pi * i / n), -l * (i + .6) / n, paper(f'M0 0C{l*.02} {-l*.13} {l*.16} {-l*.2} {l*.27} {-l*.16}C{l*.24} {-l*.04} {l*.12} {l*.03} 0 0Z', c, dy=3, o=.16) + line(f'M2 -1L{l*.2:.0f} {-l*.12:.0f}', d, .7, o=.5), sx=-1 if i % 2 else 1) for i in range(n)) + at(0, -l, path(f'M0 {l*.03}C{-l*.09} {-l*.08} {-l*.05} {-l*.2} 0 {-l*.25}C{l*.05} {-l*.2} {l*.09} {-l*.08} 0 {l*.03}Z', c))
def bloomp(r, c, d): return ''.join(at(0, 0, paper(petal_d(r), c, dy=2, o=.14), r=i * 60) for i in range(6)) + circ(0, 0, r * .3, d) + circ(0, 0, r * .16, CR)
def petal_d(r): return f'M0 0C{-r*.6} {-r*.3} {-r*.55} {-r} 0 {-r}C{r*.55} {-r} {r*.6} {-r*.3} 0 0Z'
def tree(h, c): return line(f'M0 0V{-h*.5}', T1, h * .05) + paper(f'M0 {-h}C{h*.34} {-h*.8} {h*.32} {-h*.28} 0 {-h*.26}C{-h*.32} {-h*.28} {-h*.34} {-h*.8} 0 {-h}Z', c, dy=2, o=.16) + line(f'M0 {-h*.3}V{-h*.86}M0 {-h*.5}l{h*.1} {-h*.09}M0 {-h*.62}l{-h*.1} {-h*.09}', T1, .9, o=.4)
def scene(a):
    clip = a.clip(rect(34, 96, 332, 504, '#000'))
    a.add(rect(0, 0, 400, 820, '#FFFDF8'))
    a.add(g('coLit', rect(0, 0, 400, 640, a.lin(('#FFD9B4', .1), ('#FFEBD6', .5), ('#FFC592', .74))), at(200, 474, glow(a, 210, '#FFF6DC', .95))))
    a.add(f'<g clip-path="{clip}">', *(line(f'M{x} 90V600', '#D8CFC2', .7, o=.55) for x in (118, 200, 282)),
        g('coSun', at(200, 462, sunp(50))),
        g('coHill coH1', paper(hill(400, 486, 24, 2.2, .6), T5), *(at(x, y, tree(h, T4)) for x, y, h in ((92, 486, 56), (118, 492, 42), (312, 486, 60), (286, 494, 40)))),
        g('coHill coH2', paper(hill(400, 526, 20, 2.6, 2.6), T4), *(at(x, y, tree(h, T3)) for x, y, h in ((66, 540, 74), (338, 526, 66)))),
        g('coHill coH3', paper(hill(400, 566, 13, 3, 1), T3)),
        g('coCl coC1', at(104, 420, cloudp(84))), g('coCl coC2', at(312, 410, cloudp(66, '#FFF4E6'))), g('coCl coC3', at(80, 226, cloudp(58, '#FFF9F0'))),
        g('coMoon', line('M298 40V150', T2, 1.2), at(296, 172, moonp(25))),
        g('coStar', line('M104 40V140', T2, 1.2), at(104, 164, starp(25)), *(line(f'M{x} 40V{y}', T2, .9, o=.8) + at(x, y + 9, starp(r, c)) for x, y, r, c in ((146, 132, 10, A1), (250, 124, 11, '#fff'), (334, 214, 10, A1), (66, 196, 9, '#fff'), (200, 126, 8, '#FFD48A')))), '</g>')
    # the frame of the little theatre, three sheets deep
    a.add(sheet(a, 400, 640, arch(52, 348, 104, 590, 11), A3), sheet(a, 400, 640, arch(43, 357, 93, 596, 9), A1), sheet(a, 400, 820, arch(32, 368, 78, 604, 7), T2))
    a.add(*(at(x, y, twig(l, n, c, T1), r=r) for x, y, l, n, r, c in ((8, 612, 150, 8, 6, T3), (30, 616, 96, 6, 26, A2), (392, 612, 150, 8, -6, T3), (370, 616, 96, 6, -26, A2))))
    a.add(at(18, 604, bloomp(21, CR, A1)), at(382, 604, bloomp(21, CR, A1)), at(48, 612, bloomp(13, A1, '#FFD48A')), at(352, 612, bloomp(13, A1, '#FFD48A')))
    # stage front with three cut-outs
    a.add(paper('M-10 596' + ''.join(f'q15 -9 30 0' for _ in range(14)) + 'V830H-10Z', T1), rect(0, 612, 400, 2, A2, o=.8))
    a.add(paper('M24 618H376V690H24Z', CR, dy=4), rect(29, 623, 342, 62, 'none', 0, stroke=A2, sw=1, dash='3 4'))
    for i, (x, big) in enumerate(((92, sunp(19)), (206, moonp(24)), (308, starp(26)))):
        hole = [circ(0, 0, 23, T2), path('M12 -20.8A24 24 0 1 0 12 20.8A24 24 0 0 1 12 -20.8Z', T2), path('M' + 'L'.join('%.1f %.1f' % pt(26 if j % 2 == 0 else 12, -90 + j * 36) for j in range(10)) + 'Z', T2)][i]
        a.add(at(x, 655, hole), g(f'coP coP{i}', at(x, 654, circ(0, 0, 33, '#fff', fo=0) + (moonp(24, T4) if i == 1 else big)), tap=True))
    a.add(*(at(x, 770, twig(60, 5, T2, T3), r=r) for x, r in ((40, 60), (360, -60))))
def frame(a, W, H):
    wide = W > H; m = 1 if not wide else 1.5; s = (30, 20, 11) if not wide else (74, 50, 28)
    a.add(rect(0, 0, W, H, '#FFF4E6'))
    by = H * .86; a.add(at(W * .5, by - 6, sunp(34 * m)), paper(hill(W, by + 6, 15 * m, 2.4 if not wide else 5, .6), T5), *(at(W * x, by + 8 * m, tree(h * m, T4)) for x, h in ((.17, 46), (.24, 34), (.8, 50))), paper(hill(W, by + 34 * m, 12 * m, 3 if not wide else 6, 2.4), T4), *(at(W * x, by + 36 * m, tree(h * m, T3)) for x, h in ((.13, 40), (.88, 44))), paper(hill(W, by + 60 * m, 9 * m, 3 if not wide else 7, 1), T3))
    for x, y, art in ((.2, .088, starp(15 * m)), (.8, .092, moonp(17 * m, A2)), (.34, .062, starp(7 * m, A1)), (.66, .066, starp(7 * m, A1)), (.5, .05, starp(6 * m, T4))): a.add(line(f'M{W*x:.0f} 0V{H*y*(1.75 if wide else 1)-12*m:.0f}', T2, 1), at(W * x, H * y * (1.75 if wide else 1), art))
    for k, (q, c) in enumerate(zip(s, (A3, A1, T2))): a.add(sheet(a, W, H, arch(s[0] - k * (s[0] - s[1]) * .9, W - (s[0] - k * (s[0] - s[1]) * .9), (s[0] - k * (s[0] - s[1]) * .9) * .9, H - (s[0] - k * (s[0] - s[1]) * .9), (11, 9, 7)[k] if not wide else (17, 13, 11)[k]) if not wide else box(s[0] - k * 22, W, H), c))
    for sx, x in ((1, 0), (-1, W)): a.add(at(x, H, ''.join(at(p, q, twig(l * m, 7, c, T1), r=r) for p, q, l, r, c in ((6, 4, 128, 8, T3), (20, 4, 84, 30, A2))) + at(16 * m, -12 * m, bloomp(20 * m, CR, A1)) + at(44 * m, -6 * m, bloomp(12 * m, A1, '#FFD48A')), sx=sx))
def box(i, W, H):   # laptop: a scalloped rectangular opening
    n = 15; w = (W - 2 * i) / n; m = 9; h = (H - 2 * i) / m
    return f'M{i} {i}' + ''.join(f'a{w*.56:.1f} {w*.56:.1f} 0 0 1 {w:.1f} 0' for _ in range(n)) + ''.join(f'a{h*.6:.1f} {h*.6:.1f} 0 0 1 0 {h:.1f}' for _ in range(m)) + ''.join(f'a{w*.56:.1f} {w*.56:.1f} 0 0 1 {-w:.1f} 0' for _ in range(n)) + ''.join(f'a{h*.6:.1f} {h*.6:.1f} 0 0 1 0 {-h:.1f}' for _ in range(m)) + 'Z'
a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg')
for n, W, H in (('cover', 400, 820), ('wide', 1440, 900)):
    a = Art(W, H); frame(a, W, H); a.save(OUT + n + '.svg'); s = open(OUT + n + '.svg').read(); open(OUT + n + '.svg', 'w').write(s.replace('<svg ', '<svg preserveAspectRatio="none" ', 1))
a = Art(200, 44); a.add(line('M6 22H52M148 22H194', T3, 1.4), at(74, 22, sunp(8)), at(101, 22, moonp(11, T4)), at(127, 23, starp(12, A2))); a.save(OUT + 'divider.svg')
