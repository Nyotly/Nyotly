"""Uttarayan (uttarayan-001): Ahmedabad's old-city terraces in cut paper; the guest launches a kite and cuts a rival's string."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/uttarayan-001/assets/')
RED, YEL, PNK, GRN, BLU, INK, WH = '#E63B2E', '#FFC21F', '#F0569B', '#1F9E6B', '#1766B0', '#17324F', '#FFFDF5'
def pap(d, c, s=3, o=.2, e=.4): return path(d, INK, o=o, t=f'translate({s*.7:.1f} {s})') + path(d, c, stroke='#fff', sw=.9, so=e)   # a piece of cut paper with its shadow and lit edge
def box(x, y, w, h): return f'M{x} {y}H{x+w}V{y+h}H{x}Z'
def patang(a, w, c, kind=0, s=3):   # Indian fighter kite: paper on a spine and a bent bow; six paper patterns
    A, B, C = c; h = w * 1.02; T, Rr, Bt, L = (0, -h * .5), (w * .5, -h * .03), (0, h * .5), (-w * .5, -h * .03)
    d = f'M0 {-h*.5}L{w*.5} {-h*.03}L0 {h*.5}L{-w*.5} {-h*.03}Z'; o = pap(f'M0 {h*.46}L{-w*.13} {h*.66}H{w*.13}Z', B, s * .7) + pap(d, A, s)
    q = lambda *p: 'M' + 'L'.join(f'{x*w:.1f} {y*h:.1f}' for x, y in p) + 'Z'
    if kind == 0: o += path(q((0, -.5), (.5, -.03), (0, -.03)), B) + path(q((0, .5), (-.5, -.03), (0, -.03)), B)
    elif kind == 1: o += path(q((-.17, .16), (0, .32), (.17, .16), (0, 0)), B) + ''.join(circ(s_ * w * .2, -h * .08, w * .085, WH) + circ(s_ * w * .2, -h * .08, w * .042, C) for s_ in (-1, 1)) + path(q((-.18, -.33), (0, -.5), (.18, -.33)), B)
    elif kind == 2: o += path(q((-.5, -.03), (-.36, -.16), (.14, .37), (0, .5)), B) + path(q((-.26, -.255), (-.13, -.38), (.36, .115), (.23, .25)), B)
    elif kind == 3: o += path(q((0, -.3), (.3, -.03), (0, .28), (-.3, -.03)), B) + path(q((0, -.15), (.15, -.03), (0, .11), (-.15, -.03)), C)
    elif kind == 4: o += path(f'M{-w*.17} {-h*.02}A{w*.18} {w*.18} 0 1 0 {w*.17} {-h*.02}A{w*.2} {w*.2} 0 0 1 {-w*.17} {-h*.02}Z', B) + path(q((-.13, .37), (0, .5), (.13, .37)), C) + path(q((-.13, -.38), (0, -.5), (.13, -.38)), C)
    else: o += path(q((0, -.5), (.5, -.03), (.33, -.03), (0, -.34), (-.33, -.03), (-.5, -.03)), B) + path(q((0, .5), (.24, .245), (0, .1), (-.24, .245)), C)
    return o + line(f'M0 {-h*.5}V{h*.5}', '#5A3A22', max(1, w * .014)) + line(f'M{-w*.5} {-h*.03}Q0 {-h*.4} {w*.5} {-h*.03}', '#5A3A22', max(1, w * .014)) + path(d, 'none', stroke='#fff', sw=max(.6, w * .008), so=.6)
KS = [((RED, YEL, INK), 3), (('#6B3FA0', WH, YEL), 2), ((PNK, YEL, BLU), 0), ((YEL, RED, INK), 1), ((WH, BLU, RED), 5), ((BLU, YEL, RED), 2)]
def far(a, x, y, w, k, r, ex, ey, cls='sway'):   # a small kite with its string going down to somebody's roof
    c, kind = KS[k % 6]; return line(f'M{x} {y}Q{(x+ex)/2+12} {(y+ey)/2+26} {ex} {ey}', '#fff', .9, o=.75) + g(f'{cls} s{k%3}', at(x, y, patang(a, w, c, kind, 2), r=r))
def firki(a, w=92):   # wooden spool wound with pink manja, lying on its handles; centre on (0,0)
    o = pap(f'M{-w*.95} -4H{w*.95}V4H{-w*.95}Z', '#B4713A', 3) + pap(f'M{-w*.36} {-w*.2}Q0 {-w*.26} {w*.36} {-w*.2}V{w*.2}Q0 {w*.26} {-w*.36} {w*.2}Z', '#E62E83', 3)
    o += ''.join(line(f'M{-w*.36+i*w*.072:.1f} {-w*.2-.6}q{w*.05} {w*.2} 0 {w*.41}', '#FF9CC6' if i % 2 else '#B3175E', 1.3, o=.8) for i in range(1, 10))
    for s in (-1, 1): o += pap(f'M{s*w*.36} {-w*.31}Q{s*w*.36+s*9} {-w*.31} {s*w*.36+s*9} {-w*.25}V{w*.25}Q{s*w*.36+s*9} {w*.31} {s*w*.36} {w*.31}Z', YEL, 2) + line(f'M{s*w*.36+s*4} {-w*.22}V{w*.22}', RED, 2) + circ(s * w * .95, 0, 5.5, '#8A4F22')
    return o
def folk(a, top, bot, arms=0, hair=INK, cap=None):   # small paper figure, 46 high, seen from far, feet on (0,0)
    sk = '#B87446'; o = line('M-3 0V-18M3 0V-18', bot, 4.4) + pap('M-6.500 -16L-5.500 -34Q0 -37 5.500 -34L6.500 -16Z', top, 1.4)
    o += {0: line('M5 -33L12 -40L10 -49M-5 -33L-10 -26L-3 -23', sk, 2.6), 1: line('M5 -33L13 -43M-5 -33L-13 -43', sk, 2.6), 2: line('M5 -33L14 -34L19 -41M-5 -33L-12 -27', sk, 2.6)}[arms]
    return o + circ(0, -41, 4.8, sk) + path('M-5 -41A5 5 0 0 1 5 -41Q0 -44.500 -5 -41Z', cap or hair) + (line('M3 -42.500L8 -42', cap, 1.8) if cap else '')
def minars(a, c, w=1):   # the shaking minarets of Ahmedabad with the arch between them
    o = ''
    for s in (-1, 1):
        x = s * 34; o += pap(f'M{x-7} 0L{x-5} -104H{x+5}L{x+7} 0Z', c, 2) + ''.join(pap(f'M{x-10} {-y}H{x+10}L{x+7} {-y+7}H{x-7}Z', c, 1.4) for y in (34, 62, 90)) + pap(f'M{x-6} -104Q{x-7} -114 {x} -124Q{x+7} -114 {x+6} -104Z', c, 1.4) + line(f'M{x} -124v-7', c, 1.6)
    return pap('M-29 0V-58H29V0H13V-22Q13 -38 0 -44Q-13 -38 -13 -22V0Z', c, 2) + ''.join(path(f'M{-24+i*8} -58l4 -6l4 6Z', c) for i in range(6)) + o
def pol(a, w, h, c, trim, wood='#8A4F22', win=INK, seed=1):   # carved-wood pol house with a terrace, base centre on (0,0)
    n = 3 if w > 84 else 2; o = pap(box(-w / 2, -h, w, h), c, 3) + pap(box(-w / 2 - 5, -h - 9, w + 10, 9), trim, 2)
    for f in range(int((h - 12) // 52)):
        y = -h + 16 + f * 52
        if f == 0: o += pap(box(-w * .43, y - 3, w * .86, 40), wood, 2) + ''.join(path(f'M{-w*.43+w*.86*(i+.5)/7:.1f} {y+37}l-3 7h6Z', wood) for i in range(7))
        for i in range(n):
            x = -w * .4 + w * .8 * (i + .5) / n; ww = w * .8 / n * .62; o += path(f'M{x-ww/2:.1f} {y+33}V{y+12}Q{x-ww/2:.1f} {y+2} {x:.1f} {y}Q{x+ww/2:.1f} {y+2} {x+ww/2:.1f} {y+12}V{y+33}Z', win if f % 2 == 0 else trim) + line(f'M{x:.1f} {y+2}V{y+33}M{x-ww/2:.1f} {y+18}H{x+ww/2:.1f}', c if f else '#C98A4A', 1.3)
    return o
def cl(w, c='#fff', s=2): return pap(f'M{-w*.5} 0C{-w*.56} {-w*.16} {-w*.32} {-w*.2} {-w*.28} {-w*.16}C{-w*.22} {-w*.36} {w*.08} {-w*.36} {w*.12} {-w*.18}C{w*.28} {-w*.28} {w*.4} {-w*.14} {w*.34} {-w*.1}C{w*.52} {-w*.12} {w*.54} 0 {w*.46} 0Z', c, s, .1)
def tukkal(a, h=34, c=(YEL, RED)): return glow(a, h, '#FFD45A', .6) + pap(f'M{-h*.3} {-h*.42}H{h*.3}L{h*.22} {h*.42}H{-h*.22}Z', a.lin('#FFF0B0', c[0], c[1]), 1.6) + line(f'M{-h*.1} {-h*.42}L{-h*.08} {h*.42}M{h*.1} {-h*.42}L{h*.08} {h*.42}', c[1], .9, o=.6) + rect(-h * .32, -h * .47, h * .64, h * .08, WH) + rect(-h * .24, h * .4, h * .48, h * .07, WH)
def jaali(a, y, w=400, h=150, c='#F6C9A4', hole='#C77E5A', trim='#FFF1DC'):   # our own parapet, cut like a stone screen
    o = pap(box(-6, y, w + 12, h + 20), c, 4) + pap(box(-6, y - 14, w + 12, 16), trim, 3)
    for i in range(5):
        x = 40 + i * 80; o += path(f'M{x-29} {y+h-14}V{y+48}Q{x-29} {y+26} {x} {y+15}Q{x+29} {y+26} {x+29} {y+48}V{y+h-14}Z', hole)
        o += line(f'M{x} {y+h-14}Q{x-3} {y+76} {x} {y+30}M{x} {y+84}q-20 -4 -20 -24M{x} {y+84}q20 -4 20 -24M{x} {y+62}q-13 -3 -14 -17M{x} {y+62}q13 -3 14 -17M{x} {y+108}q-22 -2 -25 -22M{x} {y+108}q22 -2 25 -22', c, 4.4) + ''.join(circ(x + dx, y + dy, 3.4, c) for dx, dy in ((-20, 58), (20, 58), (-14, 43), (14, 43), (0, 29), (-25, 84), (25, 84)))
    return o
def snack(a):   # peanut and til chikki, bor and a slice of guava on a steel plate; bottom on (0,0)
    o = ell(3, 4, 50, 9, INK, o=.2) + ell(0, 0, 50, 10, '#C9D6DE') + ell(0, -2, 43, 8, '#EAF1F4')
    for x, y, r_ in ((-22, -6, -8), (-6, -5, 5), (-15, -14, 2)): o += at(x, y, pap(box(-11, -6, 22, 11), '#C9792E', 1.5) + ''.join(circ(-8 + i * 4, -3 + (i % 3) * 3, 1.7, '#FBE3B4') for i in range(5)), r=r_)
    return o + ''.join(circ(x, y, 5.6, c) + circ(x - 1.6, y - 1.8, 1.4, '#fff', o=.6) for x, y, c in ((14, -6, '#A8321A'), (24, -5, '#7FA83A'), (19, -14, '#C9571F'), (33, -4, '#A8321A')))
def town(a):
    o = at(112, 560, minars(a, '#8CC4E0'), s=.96) + ''.join(at(x, 566, pol(a, w, h, c, t, '#6FA9CA', '#5E98BC')) for x, w, h, c, t in ((22, 62, 96, '#A9D6EA', '#C6E6F3'), (196, 74, 70, '#A9D6EA', '#C6E6F3'), (268, 66, 104, '#9CCCE4', '#C6E6F3'), (340, 90, 78, '#A9D6EA', '#C6E6F3')))
    for x, h, c, t, top, bot, ar, cap in ((226, 70, '', '', RED, INK, 1, None), (330, 78, '', '', YEL, BLU, 0, WH)): o += at(x, 566 - h - 8, folk(a, top, bot, ar, cap=cap), s=.62)
    return o
def scene(a):
    a.add(rect(0, 0, 400, 820, '#6EC3EA'), pap('M-10 -10H410V118Q330 92 262 122T120 110T-10 136Z', '#4FB0E2', 3, .08, .3), pap('M-10 560V430Q70 392 150 424T300 410T410 440V560Z', '#93D4F0', 3, .06, .4))
    a.add(at(330, 236, circ(3, 4, 36, INK, o=.12) + circ(0, 0, 44, '#FFE48A', o=.5) + circ(0, 0, 34, YEL)), at(66, 246, cl(92)), at(306, 268, cl(110)), at(196, 474, cl(84, '#E4F5FC')))
    a.add(far(a, 44, 372, 32, 4, -12, 10, 480), far(a, 352, 392, 38, 1, 14, 392, 520), far(a, 260, 226, 22, 2, 10, 300, 470), far(a, 134, 236, 20, 5, -14, 90, 470), town(a))
    a.add(g('more', *(at(x, y, patang(a, w, *KS[k], 2), r=r_) for x, y, w, k, r_ in ((36, 300, 30, 0, 12), (296, 330, 34, 3, -10), (146, 454, 28, 1, -16), (372, 316, 26, 5, 12)))))
    a.add(at(28, 690, pol(a, 104, 154, '#F7A35C', '#FFE0A8')), at(352, 690, pol(a, 124, 168, '#F28BAE', '#FFE3EC')))
    a.add(at(20, 528, folk(a, GRN, '#5A3A7A', 2)), at(374, 513, folk(a, BLU, INK, 2, cap=RED)), at(330, 513, folk(a, YEL, GRN, 1)))
    a.add(at(190, 690, pol(a, 96, 120, '#FFD98A', '#FFF1CC')))
    # the rival: its string runs from the pink terrace, past ours, to the kite; the cut happens at (194, 392)
    a.add(g('low', line('M194 392L388 470', '#fff', 1.6)), g('rival', circ(96, 352, 100, '#fff', fo=0), line('M96 352L194 392', '#fff', 1.6), at(96, 352, patang(a, 82, ('#6B3FA0', WH, YEL), 2), r=-22)))
    # our kite travels along its own string: from the firki (118, 676) towards (214, 326)
    a.add(at(118, 676, g('mj', line('M0 0V-363', '#FF2E88', 2.2, st='vector-effect:non-scaling-stroke')) + g('fly', g('ours', at(0, 0, patang(a, 132, (RED, YEL, INK), 1, 4), r=-15.3))), r=15.3))
    a.add(at(194, 392, g('cut', ring(10, 13, line('M0 0V-15', YEL, 3.4)) + star5(12, '#fff'))))
    a.add(jaali(a, 690, h=118), at(118, 674, g('firki', firki(a))), at(300, 676, snack(a)))
    b = 'M-92 -20L-80 -36L-58 -30L-36 -42L-10 -32L16 -44L40 -32L66 -40L82 -26L100 -18L90 0L102 16L82 24L70 38L42 30L18 42L-8 32L-34 42L-58 30L-80 34L-88 18L-102 4Z'
    a.add(at(292, 432, g('shout', at(0, 0, pap(b, YEL, 5) + f'<text text-anchor="middle" y="11" font-family="Mogra,\'Baloo Bhai 2\',sans-serif" font-size="33" fill="{RED}">Kai po che!</text>', r=-7, s=.86))))
def cover(a):   # evening: tukkal lanterns climb the string; the nearest roofs are cut from the page's own paper
    PG = '#EAF6FB'
    a.add(rect(0, 0, 400, 480, '#1F4F8A'), pap('M-10 -10H410V84Q300 58 206 88T-10 78Z', '#173E72', 3, .1, .16), pap('M-10 480V236Q90 196 190 232T410 214V480Z', '#3F7DB8', 3, .1, .2), pap('M-10 480V322Q110 280 214 316T410 296V480Z', '#F08A6B', 3, .1, .3), pap('M-10 480V372Q120 340 230 364T410 350V480Z', '#FFC27A', 3, .08, .3))
    a.add(stars(a, 26, 400, 150, '#fff'))
    X = lambda t: 30 + 262 * t ** .82; Y = lambda t: 440 - 322 * t ** 1.12
    a.add(line('M' + 'L'.join(f'{X(i/40):.1f} {Y(i/40):.1f}' for i in range(41)), '#fff', 1.6), *(at(X(t), Y(t) + 17, tukkal(a, 34 - 9 * t, c)) for t, c in ((.2, (YEL, RED)), (.36, ('#FF9CC6', PNK)), (.52, ('#BDE88A', GRN)), (.67, (YEL, '#E4571B')), (.81, ('#FF9CC6', PNK)))))
    a.add(at(292, 118, patang(a, 128, (RED, YEL, INK), 1, 5), r=14), at(96, 124, patang(a, 58, ('#6B3FA0', WH, YEL), 2), r=-18), at(172, 62, patang(a, 34, (YEL, PNK, BLU), 0), r=12), at(358, 262, patang(a, 46, (WH, BLU, RED), 5), r=-12), at(36, 236, patang(a, 36, (PNK, YEL, BLU), 2), r=16))
    a.add(at(250, 424, minars(a, '#C4567A'), s=.94), *(at(x, 440, pol(a, w, h, c, t, '#7A3A5A', '#FFE08A')) for x, w, h, c, t in ((36, 76, 74, '#B84A72', '#D9719A'), (150, 84, 68, '#C4567A', '#E08AAA'), (356, 88, 82, '#B84A72', '#D9719A'))))
    a.add(at(150, 363, folk(a, YEL, INK, 1), s=.86), at(174, 363, folk(a, GRN, INK, 0), s=.8), at(38, 358, folk(a, WH, INK, 2), s=.86))
    a.add(pap('M-10 500V424H34V410H92V424H110V438H176V420H196V406H254V420H270V436H318V416H372V428H410V500Z', PG, -3, .16, 0), *(path(f'M{x-7} {y+26}V{y+12}Q{x-7} {y+4} {x} {y+2}Q{x+7} {y+4} {x+7} {y+12}V{y+26}Z', '#CBE6F2') for x, y in ((50, 420), (76, 420), (212, 416), (238, 416), (332, 426), (358, 426))))
a = Art(400, 820, 4); scene(a); a.save(OUT + 'scene.svg')
a = Art(400, 480, 9); cover(a); a.save(OUT + 'cover.svg')
a = Art(240, 48); a.add(line('M6 30Q60 6 120 26T234 18', '#D61F73', 1.6), *(at(x, y, patang(a, w, *KS[k], 1.4), r=r_) for x, y, w, k, r_ in ((46, 21, 22, 2, -12), (120, 25, 34, 0, 0), (194, 22, 22, 1, 12)))); a.save(OUT + 'divider.svg')
