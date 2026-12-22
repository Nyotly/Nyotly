"""Surprise party (surprise-party-001): a secret dossier. Guests turn over four clues on a street map; red string joins them, the map tears open
and behind it is the front door under a balloon arch, with a suitcase on the mat. Not a birthday: works for a homecoming, a farewell, a new job."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/surprise-party-001/assets/')
RED, TEAL, DEEP, MAN, INK = '#D8322F', '#1C8C88', '#0B4A4C', '#E9C98F', '#3A2A1C'
def bal(a, r, c): return a.sym(circ(0, 0, r, a.rad(c[0], c[1], cx=.36, cy=.3, r=.8)) + ell(-r*.36, -r*.42, r*.12, r*.24, '#fff', o=.6, t=f'rotate(32 {R(-r*.36)} {R(-r*.42)})'))
BC = [('#FF7A68', '#C41F2A'), ('#4CC4BA', '#0F6E6E'), ('#FFF3DA', '#E2B878'), ('#FFD069', '#E08A1E')]
def pin(c=RED): return ell(5, 7, 9, 4, '#000', o=.25) + circ(0, 0, 9, '#8E1518') + circ(-1.4, -1.8, 7.2, c) + ell(-4, -5, 2.4, 1.6, '#fff', o=.75)
def plane(): return path('M-26 6L22 -14Q30 -16 28 -10Q24 -4 8 2L-2 22H-8L-4 5L-16 9L-22 16H-26L-24 8Z', '#fff') + path('M2 -6L-14 -20H-8L14 -11Z', '#CFE7E4')
def cakebox(): return rect(-24, -10, 48, 30, '#F6DDE0', 2) + path('M-27 -10L-20 -22H20L27 -10Z', '#fff') + rect(-4, -22, 8, 42, RED) + path('M0 -22C-6 -36 -22 -34 -14 -22ZM0 -22C6 -36 22 -34 14 -22Z', RED)
def lock(): return rect(-26, -24, 52, 46, '#fff', 5) + line('M-13 -24V22M0 -24V22M13 -24V22M-26 -9H26M-26 7H26', '#C9DAD6', 1.4) + rect(-26, -24, 52, 11, RED, 5) + circ(6, -1, 8, 'none', stroke=RED, sw=3)
def shh(): return circ(-13, -8, 13, 'none', stroke='#FFD069', sw=7) + line('M-3 1L22 25M12 15L19 8M19 22L26 15', '#FFD069', 6.5) + line('M-22 -14A12 12 0 0 1 -12 -21', '#fff', 2, o=.8)   # the spare key
def card(a, art, bg): return rect(-41, -45, 82, 98, '#000', 3, o=.22, t='translate(4 6)') + rect(-41, -45, 82, 98, '#FFFBF2', 3) + rect(-34, -38, 68, 66, bg, 1) + at(0, -4, art) + line('M-22 40H22', '#B9A98F', 2, o=.8)
def back(a): return rect(-41, -45, 82, 98, '#000', 3, o=.22, t='translate(4 6)') + rect(-41, -45, 82, 98, a.lin('#F7E9CC', '#E6CFA2', a=50), 3) + rect(-34, -38, 68, 84, 'none', 2, stroke='#C9A86C', sw=1.4, dash='4 4') + path('M-13 -8Q-13 -24 1 -24Q15 -24 15 -10Q15 -1 4 4V13', 'none', stroke=RED, sw=6, cap='round') + circ(4, 25, 4.4, RED)
def town(a):   # the street map, 360 x 480 from (20,226)
    o = rect(20, 226, 360, 482, a.lin('#F4E0B4', '#E3C284', a=60)); r = a.rng
    for i in range(6):
        for j in range(8):
            x, y = 24 + i*61, 232 + j*61; o += path(f'M{x} {y}h{r.randint(36,50)}l{r.randint(-4,4)} {r.randint(36,50)}h-{r.randint(38,46)}Z', r.choice(['#EBCF97', '#E6C78A', '#F0D8A6', '#D8CB98']), o=.95)
    o += path('M212 226Q190 300 250 350T290 470Q300 560 220 610T190 708H236Q236 660 272 622Q346 560 330 456Q322 380 286 340Q240 300 256 226Z', '#8CC8BE') + path('M30 372h74q14 30 -6 62h-68Z', '#A9C38A') + ''.join(circ(x, y, 7, '#7FA567') for x, y in ((44, 388), (62, 398), (82, 386), (48, 418), (74, 420), (92, 408)))
    o += line('M20 340H380M20 470Q200 500 380 452M20 594H380M150 226V708M330 226Q320 460 340 708M20 660Q160 690 380 650', '#FFF6DF', 9) + line('M20 340H380M20 470Q200 500 380 452M150 226V708', '#D9A95C', 1, dash='6 6')
    o += line('M140 226V708M260 226V708', '#B98B48', 1.2, o=.55) + rect(140, 226, 5, 482, '#fff', o=.22) + rect(260, 226, 5, 482, '#7A5423', o=.12) + line('M20 387H380M20 548H380', '#B98B48', 1.2, o=.45)
    return o
P = [(98, 306), (290, 352), (104, 500), (290, 560)]
def door(a):   # the room behind the map
    o = rect(0, 210, 400, 610, a.lin('#0F6466', '#0B4A4C')) + ''.join(rect(x, 210, 14, 610, '#fff', o=.035) for x in range(0, 400, 40)) + rect(0, 690, 400, 130, a.lin('#C98A54', '#7E4A2A')) + ''.join(line(f'M{200+(x-200)*.7:.0f} 690L{x} 820', '#6B3B20', 1.2, o=.5) for x in range(-200, 700, 70)) + rect(0, 682, 400, 10, '#083638')
    o += rect(112, 330, 176, 362, '#F6E3BE', 3) + rect(124, 342, 152, 350, a.lin('#FFF3C8', '#FFC766')) + path('M124 342L172 356V700L124 692Z', a.lin('#B52A2A', '#8A1B20', a=0)) + path('M132 372L164 380V500L132 498ZM132 520L164 522V668L132 664Z', 'none', stroke='#E3685B', sw=2) + circ(164, 516, 4, '#FFD069')
    o += path('M124 692H276L340 800H60Z', a.lin(('#FFE3A0', 0, .75), ('#FFE3A0', 1, 0)))
    o += path('M142 716H258L272 748H128Z', '#A8452F') + line('M148 722H252M136 742H264', '#F3C98B', 2, dash='5 4')
    s = rect(-32, -84, 64, 84, a.lin('#F2B63C', '#D98A1C', a=0), 9) + ''.join(rect(x, -78, 3, 72, '#B96E10', o=.6) for x in (-20, -7, 6, 19)) + line('M-14 -84V-112H14V-84', '#4A4A55', 4) + circ(-22, 3, 5, '#26262E') + circ(22, 3, 5, '#26262E') + line('M14 -100L30 -88', RED, 2) + path('M26 -92l14 4l-4 22l-16 -4Z', '#FFFBF2') + circ(31, -84, 2, RED)
    return o + at(222, 728, shadow(44, 7) + s)
def arch(a, k=1):
    r = a.rng; o = []
    for i in range(46):
        t = math.pi * (i / 45); x, y = 200 - math.cos(t) * 122, 446 - math.sin(t) * 158
        if i < 9 or i > 36: pass
        o.append((x + r.uniform(-15, 15), y + r.uniform(-13, 13), r.choice([13, 17, 22, 26])))
    for i in range(22):
        s = -1 if i % 2 else 1; o.append((200 + s * (122 + r.uniform(-14, 16)), 462 + i * 10.5, r.choice([13, 17, 22, 27])))
    r.shuffle(o); return ''.join(at(x, y, bal(a, q, BC[i % 4])) for i, (x, y, q) in enumerate(o))
def scene(a):
    a.add(rect(0, 0, 400, 820, a.rad('#17807E', '#0C5355', cy=.3, r=.85)), ''.join(line(f'M0 {y}H400', '#fff', .7, o=.05) for y in range(8, 820, 12)))
    a.add(g('spy-room', door(a) + arch(a)))
    a.add(g('spy-bunt', line('M-10 212Q200 268 410 212', RED, 2.4), ''.join(at(20 + i*40, 213 + 26*4*((20+i*40)/400)*(1-(20+i*40)/400), path('M-14 0H14L0 28Z', (RED, '#FFD069', '#FFF3DA', '#4CC4BA')[i % 4]), r=(5-i)*2.4) for i in range(10))))
    # the folder, then the map in two halves with a torn middle
    zz = [(200 + (7 if i % 2 else -7) + (i % 3) * 2 - 2, 214 + i * 25) for i in range(21)]; d = ' '.join(f'L{x} {y}' for x, y in zz)
    cl, cr = a.clip(path(f'M-60 200 {d[0:]} L-60 760Z')), a.clip(path(f'M460 200 {d} L460 760Z')); m = a.sym(rect(8, 220, 384, 496, '#C9964E', 6) + rect(8, 206, 130, 30, '#C9964E', 6) + rect(12, 224, 376, 488, a.lin('#EFCB8B', '#D9A95C'), 4) + rect(14, 220, 370, 494, '#5B3A14', 3, o=.12) + town(a))
    arts = [(plane(), TEAL), (cakebox(), '#4CC4BA'), (lock(), DEEP), (shh(), RED)]
    for side, c, idx in (('l', cl, (0, 2)), ('r', cr, (1, 3))):
        a.add(g(f'spy-half spy-{side}', f'<g clip-path="{c}">{m}</g>', *(g(f'spy-c spy-c{i+1}', at(*P[i], g('spy-bk', back(a)), r=(-5, 4, 3, -4)[i]), at(*P[i], g('spy-ft', card(a, arts[i][0], arts[i][1])), r=(-5, 4, 3, -4)[i]), circ(P[i][0], P[i][1], 46, '#fff', fo=0), tap=True) for i in idx)))
    for i in range(3):
        (x1, y1), (x2, y2) = [(x, y - 42) for x, y in P[i:i+2]]; L = math.hypot(x2-x1, y2-y1)
        a.add(at(x1, y1, g(f'spy-s spy-s{i+1}', rect(0, 2.5, L, 2.4, '#3A1A10', o=.25) + rect(0, -1.3, L, 2.8, RED, 1.4)), r=math.degrees(math.atan2(y2-y1, x2-x1))))
    a.add(*(at(x, y - 42, g('spy-pin', pin())) for x, y in P))
    # desk things that stay
    a.add(g('spy-lens', at(352, 742, line('M10 10L44 48', '#5B2F1A', 13) + line('M12 10L44 46', '#8E5230', 5) + circ(-8, -10, 31, '#BFE6E0', o=.35) + circ(-8, -10, 31, 'none', stroke='#F2C14E', sw=6) + path('M-28 -18A22 22 0 0 1 -8 -32', 'none', stroke='#fff', sw=4, so=.7, cap='round'))))
def popper(a, l=110): return path(f'M0 0L{-l*.27} {-l*.8}H{l*.27}Z', a.lin('#E8433C', '#A81C24', a=0)) + ''.join(path(f'M{-l*.27*k} {-l*.8*k}H{l*.27*k}L{l*.27*(k-.12)} {-l*.8*(k-.12)}H{-l*.27*(k-.12)}Z', '#FFD069') for k in (.86, .56, .3)) + ell(0, -l*.8, l*.27, l*.08, '#6E1218')
def cover(a):
    a.add(rect(0, 0, 400, 480, a.rad('#1E9490', '#0C5355', cy=.25, r=.9)), ''.join(line(f'M0 {y}H400', '#fff', .7, o=.05) for y in range(8, 480, 12)))
    a.add(at(196, 262, rect(-150, -176, 300, 372, '#000', 8, o=.25, t='translate(8 12)') + rect(-150, -198, 116, 40, '#D9A95C', 8) + rect(-150, -178, 300, 372, a.lin('#F0CD8E', '#D6A354', a=60), 6) + rect(-134, -160, 268, 338, '#FFFBF2', 2, t='rotate(2)') + f'<g transform="translate(-132 -158) rotate(2) scale(.73)"><g transform="translate(-20 -226)">{town(a)}</g></g>', r=-6))
    q = [(96, 128, plane(), TEAL, -9), (292, 160, shh(), RED, 7), (112, 318, lock(), DEEP, 5)]
    a.add(line('M96 78L292 110L112 268L250 330', '#3A1A10', 3, o=.25, t='translate(2 4)'), *(at(x, y, card(a, p_, c), s=1.18, r=r_) for x, y, p_, c, r_ in q), line('M96 78L292 110L112 268L262 352', RED, 3.2), *(at(x, y, pin(), s=1.2) for x, y in ((96, 78), (292, 110), (112, 268))))
    a.add(at(210, 498, popper(a, 150), r=38)); r = a.rng
    for i in range(46):
        t, d_ = math.radians(r.uniform(-86, -22)), r.uniform(20, 160); x, y = 292 + math.cos(t)*d_*.9, 392 + math.sin(t)*d_*.9; a.add(at(x, y, r.choice([rect(-5, -2.4, 10, 5, c, 1) if (c := r.choice([RED, '#FFD069', '#4CC4BA', '#FFFBF2'])) else '', circ(0, 0, 3.6, r.choice([RED, '#FFD069', '#FFFBF2']))]), r=r.randint(0, 180)))
    a.add(*(line(d, c, 4) for d, c in (('M296 380q30 -30 12 -52t22 -46', '#FFD069'), ('M306 388q44 -6 40 -40t34 -36', '#4CC4BA'), ('M300 384q18 -46 -10 -66', '#FFFBF2'))))
    a.add(at(42, 418, bal(a, 34, BC[0])), at(88, 452, bal(a, 30, BC[2])), at(20, 470, bal(a, 30, BC[1])), at(372, 34, bal(a, 30, BC[3])), at(396, 72, bal(a, 26, BC[1])))
a = Art(400, 820, 11); scene(a); a.save(OUT + 'scene.svg'); a = Art(400, 480, 5); cover(a); a.save(OUT + 'cover.svg')
a = Art(240, 40); a.add(line('M14 16L88 28L156 12L226 26', RED, 2.6), *(at(x, y, pin((RED, '#1C8C88', RED, '#1C8C88')[i])) for i, (x, y) in enumerate(((14, 16), (88, 28), (156, 12), (226, 26))))); a.save(OUT + 'divider.svg')
