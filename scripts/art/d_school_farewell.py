"""School farewell (school-farewell-001): a white school shirt on its hanger. Each felt pen the guest touches flies up and signs it; then the whole class signs."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/school-farewell-001/assets/')
RED, BLUE, GREEN, VIO, ORG, INK = '#E22B3C', '#1E56D6', '#0C9A57', '#8A35C8', '#F27A0C', '#1C2B5A'
def smooth(p):   # Catmull-Rom points -> cubic path
    q = [p[0]] + p + [p[-1]]; d = 'M%.1f %.1f' % p[0]
    for i in range(1, len(q) - 2): d += 'C%.1f %.1f %.1f %.1f %.1f %.1f' % (q[i][0] + (q[i+1][0]-q[i-1][0])/6, q[i][1] + (q[i+1][1]-q[i-1][1])/6, q[i+1][0] - (q[i+2][0]-q[i][0])/6, q[i+1][1] - (q[i+2][1]-q[i][1])/6, *q[i+1])
    return d
def pen_line(d, c, w): return line(d, c, w, o=.9)   # felt ink on cotton
def sig(seed, w, h, c, sw=3.4, parts=5):   # a made-up signature: one tall loop, a run of small ones, a flourish. Not a word in any script.
    r = random.Random(seed); n = r.choice((4, 5, 6, 7)); p = []; amps = [1] + [r.choice((.22, .3, .42, .6, .95)) for _ in range(n - 1)]; ws = [1.35] + [r.uniform(.55, 1.5) for _ in range(n - 1)]; q = w * .92 / sum(ws); xs = [sum(ws[:i]) * q for i in range(n + 1)]
    lean = r.uniform(.1, .5); lp = [r.uniform(.2, .75) for _ in range(n)]
    for i in range(n * 9 + 1):
        t = i / 9; k = min(n - 1, int(t)); u = t - k; ph = 2 * math.pi * u; y = -amps[k] * h * (1 - math.cos(ph)) / 2; p.append((xs[k] + ws[k] * q * u - math.sin(ph) * ws[k] * q * lp[k] - y * lean * .5, y + math.sin(t * 1.3) * h * .05))
    e = seed % 3
    if e == 0: p += [(w * 1.02, -h * .16), (w * 1.06, h * .08), (w * .6, h * .22), (w * .08, h * .3), (w * .5, h * .27), (w * 1.0, h * .2)]
    elif e == 1: p += [(w * 1.05, -h * .3), (w * 1.16, -h * .5)]
    else: p += [(w * 1.04, h * .05), (w * 1.0, h * .3), (w * .7, h * .26), (w * .86, h * .1), (w * 1.15, h * .12)]
    m = max(2, len(p) // parts); out = []
    for i in range(0, len(p) - 1, m):
        s = p[i:i + m + 1]
        if len(s) > 1: out.append(pen_line(smooth(s), c, sw))
    return out
def heart(c, s=1, w=3): return line(f'M0 {12*s}C{-20*s} {-2*s} {-12*s} {-18*s} 0 {-7*s}C{12*s} {-18*s} {20*s} {-2*s} {1*s} {13*s}', c, w)
def starl(c, s=1, w=3): return line(f'M{-9*s} {13*s}L0 {-14*s}L{9*s} {13*s}L{-14*s} {-4*s}H{14*s}Z', c, w)
def smile(c, s=1, w=3): return line(f'M{-14*s} 0A{14*s} {14*s} 0 1 1 {-14*s} {.5*s}M{-6*s} {-5*s}v{3*s}M{6*s} {-5*s}v{3*s}M{-8*s} {3*s}Q0 {12*s} {8*s} {3*s}', c, w)
def cap(c, s=1, w=3): return line(f'M{-20*s} {-3*s}L0 {-12*s}L{20*s} {-3*s}L0 {6*s}ZM{-11*s} {2*s}V{11*s}Q0 {18*s} {11*s} {11*s}V{2*s}M{20*s} {-3*s}V{10*s}', c, w)
def plane(c, s=1, w=3): return line(f'M{-18*s} {-2*s}L{18*s} {-14*s}L{4*s} {14*s}L{-3*s} {3*s}ZL{0} {0}M{18*s} {-14*s}L{-3*s} {3*s}V{14*s}L{1*s} {8*s}'.replace('ZL0 0', 'Z'), c, w)
def xii(c, s=1, w=4): return line(f'M{-22*s} {-14*s}L{-4*s} {14*s}M{-4*s} {-14*s}L{-22*s} {14*s}M{5*s} {-14*s}V{14*s}M{16*s} {-14*s}V{14*s}M{-26*s} {-17*s}Q0 {-20*s} {22*s} {-16*s}M{-25*s} {18*s}Q0 {15*s} {22*s} {18*s}', c, w)
def flower(c, s=1, w=3): return line('M' + ''.join('%.1f %.1f' % pt(7 * s, i * 72 - 36) + ('Q%.1f %.1f ' % pt(24 * s, i * 72)) for i in range(5)) + '%.1f %.1fZ' % pt(7 * s, -36), c, w) + circ(0, 0, 3 * s, 'none', stroke=c, sw=w * .8)
def note(c, s=1, w=3): return line(f'M{-8*s} {10*s}V{-12*s}L{10*s} {-15*s}V{6*s}', c, w) + ell(-11.5*s, 10*s, 4*s, 3*s, c) + ell(6.5*s, 6.5*s, 4*s, 3*s, c)
def tx(x, y, t, c, s=20, rot=0): return f'<text x="0" y="0" transform="translate({x} {y}) rotate({rot})" font-family="Permanent Marker,Kalam,cursive" font-size="{s}" fill="{c}" text-anchor="middle" opacity=".92">{t}</text>'
def button(r=5): return circ(0, 1, r + .6, '#8FA6C6', o=.6) + circ(0, 0, r, '#F9FBFE', stroke='#B4C4DB', sw=1) + ''.join(circ(x, y, .9, '#7F93B2') for x in (-1.6, 1.6) for y in (-1.6, 1.6))
def badge(s=1): return at(0, 0, path('M-15 -17H15V2C15 14 6 19 0 22C-6 19 -15 14 -15 2Z', '#1E3F9E', stroke='#F2B632', sw=2) + path('M-9 -4Q-4 -8 0 -4Q4 -8 9 -4V6Q4 2 0 6Q-4 2 -9 6Z', '#fff') + line('M0 -4V6', '#1E3F9E', 1) + star5(4, '#F2B632').join(('<g transform="translate(0 -11)">', '</g>')), s=s)
SH = ('#D4E0F0', '#AFC2DC')
def fold(d, o=.55, c=SH[0]): return path(d, c, o=o)
BODY = 'M166 236C140 246 112 252 94 262C70 278 46 322 30 356Q54 380 88 388C94 372 98 356 102 342C106 430 100 520 92 606Q140 632 200 632T308 606C300 520 294 430 298 342C302 356 306 372 312 388Q346 380 370 356C354 322 330 278 306 262C288 252 260 246 234 236Z'
def shirt(a):
    f = a.lin('#FFFFFF', '#FBFDFF', '#E9F0F9'); sh = a.lin(('#8DA6C9', 0, .0), ('#8DA6C9', .72, .0), ('#8DA6C9', 1, .5), a=0); o = at(0, 8, path(BODY, '#173A78', o=.2)) + path(BODY, f)
    o += f'<g clip-path="{a.clip(path(BODY))}">' + rect(200, 240, 110, 400, sh) + rect(90, 240, 24, 400, a.lin(('#8DA6C9', 0, .4), ('#8DA6C9', 1, 0), a=0)) + fold('M104 346C126 380 130 470 118 600C112 560 118 420 104 346Z') + fold('M296 346C270 390 268 490 284 610C292 560 284 420 296 346Z', .7) + fold('M150 430C158 500 156 560 146 630H156C166 560 164 500 150 430Z', .45) + fold('M246 440C240 500 244 570 252 630H242C234 570 234 500 246 440Z', .45) \
        + fold('M96 266C108 290 108 318 102 344L92 330C98 310 98 290 96 266Z', .8) + fold('M304 266C292 290 292 318 298 344L308 330C302 310 302 290 304 266Z', .9) + fold('M52 330Q70 344 96 346L90 356Q66 352 48 338Z', .5) + fold('M348 330Q330 344 304 346L310 356Q334 352 352 338Z', .6) + '</g>'
    st = dict(stroke='#A9BCD8', sw=1.1, dash='3 2.4'); e = '#A9BCD8'
    o += path(BODY, 'none', stroke='#BCCBE0', sw=1.6, join='round') + line('M102 342C98 306 98 284 98 264M298 342C302 306 302 284 302 264', e, 1.3) + path('M36 350Q60 372 90 379M364 350Q340 372 310 379M95 598Q142 622 200 622T305 598', **st)
    o += rect(190, 270, 21, 361, '#FFFFFF', o=.75) + path('M190 272V631M211 272V631', stroke=e, sw=1.2) + path('M193 274V630M208 274V630', stroke='#C4D2E6', sw=.9, dash='3 2.4') + ''.join(at(200.5, y, button()) for y in (302, 360, 418, 476, 534, 592))
    o += path('M232 336H294V392L263 408L232 392Z', '#FFFFFF', stroke=e, sw=1.3) + path('M235 348H291M235 340V390L263 404L291 390V340', stroke='#B4C6DF', sw=1, dash='3 2.4') + at(263, 368, badge(.82))
    return o
def collar(a):
    k = dict(stroke='#A9BCD8', sw=1.5, join='round'); f = a.lin('#FFFFFF', '#EEF4FB')
    return path('M166 236Q200 226 234 236L200 276Z', '#C3D2E6') + path('M170 238Q200 250 230 238L200 272Z', '#DDE7F3') + path('M200 272L166 235Q156 236 150 244L172 300Z', f, **k) + path('M200 272L234 235Q244 236 250 244L228 300Z', f, **k) + path('M194 274L169 243M172 292L155 247M206 274L231 243M228 292L245 247', stroke='#B9C9DF', sw=1, dash='3 2.4')
def hanger(a): return line('M200 236V222C200 214 212 214 212 206C212 196 196 196 196 206', '#8C97A8', 4) + line('M200 236V222C200 214 212 214 212 206', '#DDE4EC', 1.4) + path('M200 230Q206 230 214 236L262 252V262L200 246L138 262V252L186 236Q194 230 200 230Z', a.lin('#E9B06A', '#B9793A'))
def felt(a, c, dk):   # felt pen, tip up at (0,-58)
    return a.sym(path('M-4 -48L-2.4 -58Q0 -62 2.4 -58L4 -48Z', c) + path('M-7 -34L-5 -48H5L7 -34Z', '#F4F6FA') + rect(-11, -36, 22, 94, '#FFFFFF', 4) + rect(-11, -22, 22, 58, c) + rect(-11, 50, 22, 9, c, 3) + rect(-11, -36, 22, 95, a.lin(('#fff', 0, .5), ('#fff', .3, .1), ('#101A40', .62, 0), ('#101A40', 1, .28), a=0), 4) + line('M-3 -14q3 -6 6 0t0 9t-6 9M-3 14h6', '#fff', 2, o=.85))
PENS = [(112, RED, '#9E1424'), (171, BLUE, '#123A96'), (230, GREEN, '#066A3B'), (289, VIO, '#5B1F88')]
def four():   # what each pen writes
    A = lambda x, y, r, L: [at(x, y, s, r=r) for s in L]
    return [A(112, 332, -9, sig(3, 70, 30, RED)) + [at(136, 372, heart(RED, .95), r=-10), tx(146, 452, 'XII', RED, 34, -7)],
            A(220, 494, -5, sig(12, 76, 32, BLUE, 3.6)) + [at(268, 532, plane(BLUE, .85)), tx(252, 572, 'best of luck', BLUE, 16, 4)],
            A(108, 508, 6, sig(27, 72, 30, GREEN)) + [at(150, 556, smile(GREEN, 1)), at(116, 560, starl(GREEN, .7), r=8)],
            A(222, 312, 4, sig(41, 66, 26, VIO, 3.2)) + [at(266, 434, flower(VIO, .95)), at(228, 442, note(VIO, .85), r=6)]]
def rest(a):   # the rest of the class
    c = [ORG, '#E83E97', '#10A5B8', RED, BLUE, GREEN, VIO]; o = []; r = random.Random(8)
    spots = [(56, 352, -52, 34), (322, 340, 40, 34), (110, 402, 5, 50), (222, 604, -6, 58), (112, 594, 6, 56), (112, 474, -6, 34)]
    for i, (x, y, ro, w) in enumerate(spots): o.append(at(x, y, ''.join(sig(60 + i * 7, w, w * .4, c[i % 7], 2.3)), r=ro))
    dood = [(178, 392, heart, .6), (238, 408, cap, .7), (292, 446, heart, .6), (182, 592, flower, .6), (170, 300, flower, .5), (230, 536, starl, .5)]
    for i, (x, y, f, s) in enumerate(dood): o.append(at(x, y, f(c[(i * 3 + 1) % 7], s, 2.3), r=r.uniform(-16, 16)))
    return o
def books(a):
    o = ell(0, 1, 46, 5, '#5A3310', o=.35)
    for i, (c, w) in enumerate((('#F2B632', 84), ('#E5484D', 76), ('#2FA36B', 80))): y = -i * 17; o += rect(-w/2, y - 17, w, 17, c, 3) + rect(-w/2 + 5, y - 13.5, w - 5, 10, '#FFFDF6') + rect(-w/2, y - 17, w, 4, '#fff', 2, o=.35)
    return o + at(0, -51, gradcap(a, 62, ('#2B3F8F', '#17255E')))
def bottle(a): return ell(0, 1, 18, 4, '#5A3310', o=.35) + rect(-15, -74, 30, 74, a.lin('#7FD3EE', '#CFF1FB', '#3FA9CF', a=0), 7) + rect(-15, -46, 30, 22, '#fff', o=.75) + rect(-10, -84, 20, 12, '#1E56D6', 2) + rect(-6, -92, 12, 9, '#F2B632', 3)
def scene(a):
    a.add(rect(0, 0, 400, 480, a.lin('#FFF0C9', '#FFE3A1')), rect(0, 430, 400, 290, a.lin('#36A7C4', '#2288A8')), rect(0, 424, 400, 9, '#1A6F8C'), rect(0, 424, 400, 3, '#7FD3EE'))
    a.add(path('M0 0L190 0L20 430H0Z', '#fff', o=.22), path('M250 0H330L160 430H90Z', '#fff', o=.16), *(line(f'M{x} 433V720', '#1A6F8C', 1.4, o=.35) for x in range(20, 400, 60)))
    a.add(rect(60, 219, 280, 15, a.lin('#E9B06A', '#B9793A'), 5), rect(60, 219, 280, 3, '#FFE0B0', 2), *(circ(x, 227, 5.5, '#8C97A8') + circ(x - 1, 226, 2.4, '#E6ECF3') for x in (92, 146, 254, 308)))
    a.add(g('hang', at(16, 40, ''.join((hanger(a), shirt(a), *(g(f'sg q{i}', *(f'<g class="s" style="--i:{j}">{s}</g>' for j, s in enumerate(L))) for i, L in enumerate(four())), g('crowd', *(f'<g class="s" style="--i:{j}">{s}</g>' for j, s in enumerate(rest(a)))), collar(a))), s=.92)))
    a.add(rect(0, 704, 400, 116, a.lin('#EDB273', '#CC8743')), rect(0, 704, 400, 5, '#FFE0B0'), *(line(f'M{x} {y}q60 -5 {w} 0', '#A9672B', 1.4, o=.4) for x, y, w in ((10, 736, 150), (200, 750, 170), (60, 786, 200), (260, 802, 120))))
    a.add(at(44, 706, books(a), s=.9), at(356, 706, bottle(a)))
    for i, (x, c, d) in enumerate(PENS): a.add(at(x, 705, ell(0, 0, 17, 4, '#5A3310', o=.35)), g(f'pen p{i}', at(x, 645, rect(-28, -66, 56, 130, '#fff', fo=0) + felt(a, c, d)), tap=True))
def cover(a):   # close to the pocket, after everybody has signed
    a.add(rect(0, 0, 400, 480, a.lin('#FFFFFF', '#F3F8FE', a=20)))
    for x, w, o in ((60, 60, .5), (150, 40, .35), (330, 70, .55)): a.add(fold(f'M{x} 0C{x+w*.6} 130 {x-w*.3} 300 {x+w*.3} 480H{x+w}C{x+w*.5} 300 {x+w*1.3} 130 {x+w*.5} 0Z', o))
    a.add(rect(22, 0, 40, 480, '#fff', o=.8), path('M22 0V480M62 0V480', stroke='#A9BCD8', sw=1.8), path('M28 0V480M56 0V480', stroke='#B9C9DF', sw=1.4, dash='6 4'), *(at(42, y, button(), s=2) for y in (60, 200, 340, 470)))
    px, py = 236, 252
    a.add(at(px, py, *[''.join(at(x, -6 + dy, felt(a, c, c), s=1.35, r=ro) for x, c, ro, dy in ((-52, ORG, -7, 0), (-18, RED, -2, -14), (18, BLUE, 2, -4), (52, GREEN, 7, -10)))]))
    a.add(at(px, py, path('M-92 6H92V146L0 188L-92 146Z', '#173A78', o=.14, t='translate(0 7)') + path('M-92 0H92V142L0 184L-92 142Z', a.lin('#FFFFFF', '#F0F6FD'), stroke='#A9BCD8', sw=2) + path('M-85 26H85M-85 7V137L0 176L85 137V7', stroke='#B4C6DF', sw=1.6, dash='6 4') + at(0, 88, badge(2.3))))
    S = lambda x, y, r, w, h, c, k, sw=4.4: at(x, y, ''.join(sig(k, w, h, c, sw)), r=r)
    a.add(S(76, 66, -8, 104, 44, RED, 3), S(262, 62, 5, 104, 40, VIO, 12), S(262, 462, -3, 116, 40, BLUE, 27), S(76, 452, 5, 90, 36, GREEN, 41), S(76, 160, 6, 58, 26, '#10A5B8', 60, 3.6), S(344, 176, -40, 60, 26, ORG, 67, 3.4), S(74, 330, -10, 58, 24, '#E83E97', 74, 3.6), S(160, 400, 24, 50, 20, ORG, 81, 3))
    a.add(at(106, 236, xii(BLUE, 1.15, 5), r=-8), at(362, 262, heart(RED, 1.5, 4.4), r=10), at(100, 284, smile(ORG, 1.2, 4)), at(364, 344, starl(GREEN, 1.4, 4.2)), at(98, 380, plane(VIO, 1.3, 4)), at(212, 48, flower(ORG, 1.1, 3.8)), at(358, 404, cap('#E83E97', 1.05, 3.8), r=8), at(224, 98, starl('#10A5B8', .8, 3.2)), at(202, 470, heart('#E83E97', .8, 3.2)))
for n, f, h in (('scene', scene, 820), ('cover', cover, 480)): a = Art(400, h); f(a); a.save(OUT + n + '.svg')
a = Art(240, 40); a.add(*(at(8 + i * 0, 26, s) for i, s in enumerate(sig(12, 80, 20, BLUE, 3))), at(118, 20, heart(RED, .8)), *(at(142, 26, s) for s in sig(27, 80, 20, GREEN, 3))); a.save(OUT + 'divider.svg')
