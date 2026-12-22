"""Janmashtami (janmashtami-001): midnight in the prison at Mathura. A peacock cradle hangs in the arch; the guest pulls its cord,
the clock comes to twelve, the half moon rises, the barred gates open on the Yamuna."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/janmashtami-001/assets/')
GOLD = ('#9A6A17', '#FFE39A', '#C58E2B', '#7A4F0E')
def mor(a):   # peacock neck and head, base at (0,0), looking left
    b = a.lin('#0B3C8C', '#1C86C9', '#0C4C9C', a=0)
    o = ''.join(line(f'M-20 -66Q{-20+x*.5} -78 {-19+x} -88', '#1C86C9', 1.2) + circ(-19 + x, -90, 2.6, '#27B6A4') + circ(-19 + x, -90, 1.2, '#F6C445') for x in (-9, -2, 5, 12))
    o += path('M-12 6C-10 -14 10 -22 2 -42C-2 -50 -8 -52 -10 -56C-14 -72 -30 -70 -32 -59C-30 -52 -24 -50 -20 -44C-14 -34 -34 -18 -34 6Z', b) + path('M-31 -62L-45 -56L-31 -54Z', '#F6C445')
    o += ell(-25, -60, 4.6, 3.2, '#fff') + circ(-26, -60, 1.7, '#10203a') + line('M-31 -66Q-24 -70 -16 -65', '#fff', 1.2, o=.8)
    for i in range(4): o += line(f'M{-26+i*2} {-8-i*8}q8 -5 16 -{1+i}', '#5FE0CF', 1.3, o=.75)
    return o
def mukut(a, w=74):   # little crown for Laddu Gopal, stands on (0,0)
    m = a.lin(*GOLD, a=0); k = w / 74
    o = path('M-34 0Q0 9 34 0L39 -30Q30 -26 25 -18Q20 -40 0 -54Q-20 -40 -25 -18Q-30 -26 -39 -30Z', m, stroke='#7A4F0E', sw=1) + path('M-34 0Q0 9 34 0L33 -9Q0 0 -33 -9Z', '#B0243C') + line('M-33 -10Q0 -1 33 -10', '#FFF0BE', 1.6)
    o += ''.join(circ(x, -4 + (1 - abs(x) / 30) * 4, 1.7, '#FFF6DC') for x in range(-28, 29, 8)) + path('M0 -42Q9 -30 0 -19Q-9 -30 0 -42Z', '#12806F', stroke='#FFF0BE', sw=1.2) + ''.join(circ(s * 38, -32, 3, '#FFF6DC') + circ(s * 16, -19, 3, '#B0243C') for s in (-1, 1)) + circ(0, -55, 3.6, '#FFF6DC')
    return at(0, 0, o, s=k)
def cradle(a):   # hangs from (0,0); seat about y 225
    m = a.lin(*GOLD, a=0); d = a.lin('#FFE39A', '#B97F22', '#7A4F0E'); o = ''
    for s in (-1, 1):
        o += line(f'M0 0L{s*92} 214', '#C58E2B', 3) + line(f'M0 0L{s*92} 214', '#FFE39A', 1.2, dash='3 5')
        for i in range(13): t = .12 + i * .066; o += at(s * 92 * t, 214 * t, marigold(a, 7.5, ('#FFD447', '#F2A21B', '#C9700C')) if i % 3 else at(0, 0, jasmine(a, 9)))
    o += circ(0, 0, 9, m) + circ(0, 0, 4, '#7A4F0E')
    o += path('M-90 206Q0 176 90 206V226H-90Z', '#7E1430')                                                          # inner back
    o += path('M-84 210C-60 186 60 186 84 210C70 226 -70 226 -84 210Z', a.lin('#FFE27A', '#F2AC1E')) + line('M-70 206Q0 184 70 206', '#FFF3C0', 1.6, o=.8) + ''.join(at(x, 200 + abs(x) * .08, circ(0, 0, 2.2, '#C9352F')) for x in (-52, -30, 30, 52))   # yellow cushion
    o += at(17, 158, feather(a, 86), r=16) + at(0, 199, mukut(a, 78))
    o += at(2, 201, flute(a, 136), r=-7)
    o += path('M-100 204C-96 250 -58 268 0 268C58 268 96 250 100 204Q0 236 -100 204Z', d, stroke='#7A4F0E', sw=1.2) + line('M-97 214Q0 246 97 214', '#FFF0BE', 2) + line('M-82 240Q0 268 82 240', '#7A4F0E', 1.4, o=.6)
    for x in range(-72, 73, 24): y = 246 - x * x * .0035; o += at(x, y, ring(8, 0, petal(8, 3, '#0F7F74')) + circ(0, 0, 2.6, '#FFF0BE')); 
    for i in range(12): x = -88 + i * 16; o += at(x, 266 - x * x * .0052, line('M0 0V8', '#C58E2B', 1) + circ(0, 10, 2.6, '#FFF0BE'))
    for s in (-1, 1): o += at(s * 94, 210, mor(a), sx=s, s=.95)
    return o
def half_moon(a, r=24):   # Ashtami: the waning half moon that rises at midnight, bright side towards the horizon
    return glow(a, r * 3.4, '#CDEBE2', .75) + circ(0, 0, r, '#2E6B78', o=.75) + at(0, 0, path(f'M0 {-r}A{r} {r} 0 0 0 0 {r}Q{r*.16} 0 0 {-r}Z', a.lin('#FFFBE6', '#F0DFA6')) + circ(-r * .45, -r * .3, r * .13, '#E2CB8A', o=.7) + circ(-r * .35, r * .35, r * .1, '#E2CB8A', o=.7), r=-52)
def yamuna(a, W, y0, hor, y1, rain=True, mx=104):   # what the arch shows: storm clouds, Gokul on the far bank, the river
    o = rect(0, y0, W, y1 - y0, a.lin('#0A3A4E', '#15707A', '#5FB3A6')) + g('moon', at(mx, hor - 104, half_moon(a, 24)))
    for x, y, w, c in ((90, hor - 182, 170, '#0E4257'), (330, hor - 188, 190, '#0D3E52'), (178, hor - 122, 110, '#1A5E6E'), (345, hor - 92, 110, '#1F6B78')): o += at(x, y, g('cl', cloud(w, c, .95)))
    o += hills(W, hor, 34, '#0F4A4C', 4, 20) + ''.join(at(x, hor + 2, path(f'M{-w} 0V{-w*.7}L{-w*1.25} {-w*.7}L0 {-w*1.7}L{w*1.25} {-w*.7}H{w}V0Z', '#0B3638') + rect(-w * .28, -w * .55, w * .56, w * .55, '#FFC85A', 1)) for x, w in ((112, 11), (142, 8), (250, 10), (278, 7))) + at(196, hor + 2, tree(a, 48, ('#0D4340', '#0A3634'), '#0A2E2E')) + at(86, hor + 3, palm(a, 58, ('#0D4340', '#0A3634'))) + at(312, hor + 3, palm(a, 64, ('#0D4340', '#0A3634')))
    o += rect(0, hor, W, y1 - hor, a.lin('#2E8C8C', '#0B4A5C')) + ''.join(line(f'M{x} {y}q8 -4 16 0t16 0t16 0', '#BDEBDD', 1.4, o=.45) for x, y in ((60, hor + 14), (150, hor + 24), (240, hor + 12), (300, hor + 30), (90, hor + 40), (200, hor + 46), (262, hor + 58), (130, hor + 62)))
    if rain: o += g('rain', ''.join(line(f'M{x} {y}l-5 20', '#CFF1EA', 1, o=.42) for x, y in [(a.rng.uniform(40, 380), a.rng.uniform(y0 - 60, y1)) for _ in range(70)]))
    return o
def gate(w, h):   # barred iron door, from (0,0) right and down
    o = ''.join(rect(6 + i * (w - 12) / 6 - 2.6, 0, 5.2, h, '#0A1A22') + rect(6 + i * (w - 12) / 6 - 1.6, 0, 1.2, h, '#5E7F88') for i in range(7))
    return o + ''.join(rect(0, y, w, 9, '#0A1A22') + rect(0, y + 1.4, w, 1.4, '#5E7F88') + ''.join(circ(6 + i * (w - 12) / 6, y + 4.5, 2.2, '#7FA0A8') for i in range(7)) for y in (h * .3, h * .62, h * .93))
def makhan(a, w=78): return at(0, 0, matki(a, w, ('#D8793B', '#7A2E12')) + path(f'M{-w*.3} {-w*.76}C{-w*.34} {-w*.96} {-w*.1} {-w*1.08} 0 {-w*1.0}C{w*.14} {-w*1.1} {w*.36} {-w*.94} {w*.3} {-w*.76}Q0 {-w*.68} {-w*.3} {-w*.76}Z', a.lin('#FFFFFF', '#F3E8C8')) + path(f'M{w*.16} {-w*.75}q{w*.1} 0 {w*.09} {w*.2}q{-w*.04} {w*.08} {-w*.08} 0q0 {-w*.12} {-w*.1} {-w*.17}Z', '#FFFDF2'))
def foot(c='#FFF6DC'): return path('M-3 13C-8 9 -5 0 -6.5 -7C-6 -12 7 -12 7 -6C7 1 5 8 3 13C1 16 -1 16 -3 13Z', c) + ''.join(circ(x, y, r, c) for x, y, r in ((-6, -15, 3), (-1, -17, 2.4), (3.2, -16.4, 2.1), (6.6, -14.4, 1.8), (9, -11.6, 1.5)))   # Bal Krishna's footprint, toes up
def clock(a, r=27):
    o = circ(0, 0, r + 5, a.lin(*GOLD, a=30)) + ring(12, r + 5, circ(0, 0, 2.3, '#FFE39A')) + circ(0, 0, r, '#FFF7E0') + ring(12, r * .82, rect(-.8, -2.4, 1.6, 4.8, '#0B4A5C'))
    return o + ring(8, 0, petal(r * .34, 3.4, '#BFE3DA')) + g('hh', at(0, 0, circ(0, 0, 40, '#000', fo=0) + path(f'M-2.4 0L0 {-r*.52}L2.4 0Z', '#0B3C4C'))) + g('mh', circ(0, 0, 40, '#000', fo=0) + path(f'M-1.8 0L0 {-r*.8}L1.8 0Z', '#B0243C')) + circ(0, 0, 3, '#B0243C')
def scene():
    a = Art(400, 820); base, w, h = 612, 304, 330
    a.add(rect(0, 0, 400, 820, a.lin('#06303E', '#0B4452', '#083443')))
    for r in range(15):   # stone blocks
        y = 20 + r * 40; a.add(line(f'M0 {y}H400', '#041F2A', 1.4, o=.5), ''.join(line(f'M{x} {y}v40', '#041F2A', 1.4, o=.4) for x in range(-20 + (r % 2) * 46, 420, 92)))
        if r > 4: a.add(''.join(rect((-20 + (r % 2) * 46) + 92 * i + 2, y + 2, 88, 36, '#2F8790', 2, o=round(a.rng.uniform(.03, .16), 2)) for i in range(5)))
    a.add(rect(0, 0, 400, 230, a.lin('#06303E', ('#06303E', .7, .9), ('#06303E', 1, 0))), at(200, 470, glow(a, 330, '#2FA7A0', .35)))
    cp = a.clip(f'<path d="{cusped(w, h, 9)}" transform="translate(200 {base})"/>')
    a.add(at(200, base, path(cusped(w + 34, h + 20, 9), a.lin('#1D6A74', '#0C3F4C')) + path(cusped(w + 14, h + 8, 9), a.lin(*GOLD, a=0)) + path(cusped(w + 6, h + 4, 9), '#0A2F3A')))
    a.add(f'<g clip-path="{cp}">' + yamuna(a, 400, base - h, 508, base) + g('gate gl', at(48, base - h, gate(152, h))) + g('gate gr', at(200, base - h, gate(152, h))) + '</g>')
    a.add(rect(0, base, 400, 210, a.lin('#0E5560', '#062A36')), rect(0, base, 400, 5, '#3C9C9C', o=.7), at(200, 690, ell(0, 0, 190, 40, a.rad(('#5FD0C0', 0, .35), ('#5FD0C0', 1, 0)))))
    a.add(at(200, 268, clock(a)))
    for i, (x, y, s) in enumerate(((248, 716, 1.05), (158, 696, .96), (238, 672, .86), (168, 650, .78))): a.add(g(f'ft f{i}', at(x, y, foot('#FFE9A8'), s=s, r=(6 if x > 200 else -6), sx=1 if x > 200 else -1)))
    for x in (38, 362): a.add(at(x, 652, lamp_samai(a, 176)))
    a.add(at(88, 700, shadow(46) + makhan(a, 74)), at(318, 704, shadow(40) + makhan(a, 60)), at(290, 712, ell(0, 0, 26, 7, '#C58E2B') + ell(0, -2, 22, 5, '#8A5A12') + ''.join(circ(x, -6 - abs(x) % 3, 5, '#FFFDF2') for x in (-13, -5, 4, 12)) + circ(0, -12, 5, '#FFFDF2')))
    a.add(g('jhula', at(200, 312, cradle(a)), svg_origin=True))
    a.add(g('cord', line('M0 0Q14 40 0 92', '#B0243C', 5).replace('d="', 'transform="translate(200 580)" d="') + line('M0 0Q14 40 0 92', '#FFD447', 1.6, dash='4 6', t='translate(200 580)')), g('tass', at(200, 672, circ(0, 0, 9, '#FFD447') + circ(0, 0, 4, '#B0243C') + path('M-9 8H9L15 44Q0 50 -15 44Z', a.lin('#E23F5E', '#8E1230')) + ''.join(line(f'M{x*.6} 10L{x} 45', '#FFD447', 1.1, o=.7) for x in (-10, -5, 0, 5, 10)) + rect(-10, 6, 20, 5, '#FFD447', 2))))
    a.add(g('lit', at(200, 500, glow(a, 210, '#FFE9A0', .55))))
    a.save(OUT + 'scene.svg')
def cover():   # the gates are open, the rain has passed, the cradle seen close
    a = Art(400, 480); cp = a.clip('<path d="' + cusped(372, 470, 11) + '" transform="translate(200 482)"/>'); BG = '#E6F4EF'
    a.add(rect(0, 0, 400, 480, a.lin('#0B4452', '#0E5C66')), at(200, 482, path(cusped(392, 480, 11), a.lin(*GOLD, a=0)) + path(cusped(382, 475, 11), '#0A2F3A')))
    a.add(f'<g clip-path="{cp}">' + at(0, 0, yamuna(a, 400, 0, 352, 480, False)) + at(108, 96, half_moon(a, 30)) + stars(a, 26, 400, 190) + '</g>')
    a.add(at(200, 280, glow(a, 210, '#FFE9A0', .5)), at(200, 26, cradle(a), s=1.38))
    a.add(rect(0, 380, 400, 100, a.lin((BG, 0, 0), (BG, .85, 1), (BG, 1, 1))))
    a.save(OUT + 'cover.svg')
scene(); cover()
a = Art(240, 44); a.add(at(120, 25, flute(a, 170)), at(150, 34, feather(a, 40), r=38), at(58, 25, jasmine(a, 8)), at(182, 25, jasmine(a, 7))); a.save(OUT + 'divider.svg')
