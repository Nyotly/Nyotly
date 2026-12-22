"""Chhath arghya (chhath-arghya-001): the sun goes down into a wide river, a night of floating lamps, then the sun of usha arghya.
Two vratis stand in the water with their soops. Everything lies in three skies and three waters laid over each other."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/chhath-arghya-001/assets/')
def vrati(a, c=('#C23A3A', '#4E1238'), rim='#FFC46A', hem='#FFC24A', s=1, lamp='flame'):   # side view, facing right, waist-deep; the water line is y = 0
    f = a.lin(*c); body = 'M-27 2C-32 -26 -29 -56 -22 -76C-19 -92 -18 -106 -13 -115C-7 -127 10 -128 16 -117C18 -113 17 -110 17.5 -107.500L21.500 -101.500L17.500 -99.500L18 -96L15.500 -91.500C12 -89 9.500 -89 10 -84C19 -78 22 -64 21 -50C21 -30 25 -14 30 2Z'.replace('.500', '.5')
    arm = 'M2 -72Q10 -52 26 -54L52 -64'
    sk, dk = '#6E3428', '#2A1230'
    items = at(50, -78, path('M-7 6C-10 -8 10 -8 7 6Z', '#6B3A1C') + path('M-2 -4L-5 -13L0 -7L5 -14L3 -4Z', '#A8702E')) + line('M62 -72q9 -10 5 -19M66 -72q10 -8 8 -18M70 -73q10 -5 12 -14', '#E9A92C', 4.4)
    soop = path('M32 -66Q34 -72 40 -71L88 -80Q92 -78 89 -72L82 -63Q60 -53 38 -59Z', a.lin('#C98B45', '#6B3A2A'), stroke=rim, sw=1.2) + line('M40 -63L84 -70', '#5E2A1E', 1, dash='3 3', o=.7)
    def bl(b, l): return path(f'M-1.5 0Q{b*.4} {-l} {b} {-l*.86}Q{b*1.5} {-l*.7} {b*1.7} {-l*.2}Q{b*1.2} {-l*.62} {b*.8} {-l*.66}Q{b*.4} {-l*.6} 1.5 0Z', '#3F5A2C')
    cane = ''.join(line(f'M{x} -62L{x+d} {-62-h}', '#6E8A3A', 4) + line(f'M{x} -62L{x+d} {-62-h}', '#4A1F3A', 4.4, dash='1.6 9') + at(x + d, -62 - h, bl(-15, 30) + bl(15, 32) + bl(-6, 42) + bl(8, 40)) for x, d, h in ((44, -10, 74), (47, 5, 84)))
    face = path('M-2 -120C8 -126 15 -121 16 -117C18 -113 17 -110 17.5 -107.5L21.5 -101.5L17.5 -99.5L18 -96L15.5 -91.5C12 -89 9.5 -89 10 -82L-4 -78Z', sk)
    pallu = 'M13 -121C6 -131 -8 -128 -14 -115C-20 -100 -19 -88 -23 -76C-30 -56 -32 -26 -27 2H-8C-14 -24 -12 -46 -4 -62C4 -72 7 -80 3 -90C2 -102 5 -114 13 -121Z'
    o = at(1.8, -1.2, path(body, rim) + line(arm, rim, 9)) + cane + path(body, f) + face + path(pallu, f) + line('M13 -121C5 -114 2 -102 3 -90C7 -80 4 -72 -4 -62C-12 -46 -14 -24 -8 0', hem, 3.4) + line('M8 -114C1 -104 0 -92 -1 -86M-2 -66C-14 -46 -18 -24 -13 -2', '#fff', 1, o=.45, dash='.2 4') + line('M8 -50C6 -30 8 -14 12 0M16 -44C14 -28 18 -12 21 0', dk, 1.2, o=.35)
    o += line('M12 -112Q14 -113 16 -112', dk, 1.2) + circ(15.4, -116, 1.5, '#F0522B') + items + soop + line('M2 -72Q9 -54 22 -54', c[0], 11) + line('M22 -54L52 -64', sk, 7.5) + line('M25 -55L26.5 -55.500'.replace('.500', '.5'), '#E2471B', 9) + line('M31 -57L32.5 -57.500'.replace('.500', '.5'), '#FFC24A', 9)
    return at(0, 0, o + g(lamp, at(80, -80, glow(a, 26) + flame(15))) + ell(1, 1, 38, 4.5, dk, o=.45) + line('M-46 4H-30M34 4H58M-38 9H46M-30 -1H-12M8 -2H26', rim, 1.4, o=.6), s=s)
def bank(a, W, y, c, seed=3):   # the far side: trees, a few roofs, a small temple
    r = random.Random(seed); o = path(f'M0 {y}V{y-7}' + ''.join(f'Q{x+9} {y-7-r.uniform(3,17):.0f} {x+18} {y-7}' for x in range(0, W, 18)) + f'V{y}Z', c)
    return o + ''.join(rect(W * x, y - h, w, h, c) for x, w, h in ((.1, 16, 17), (.17, 11, 13), (.83, 18, 15), (.9, 12, 21))) + at(W * .75, y, path('M-9 0V-14C-9 -26 -3 -32 0 -37C3 -32 9 -26 9 -14V0Z', c) + line('M0 -36V-44', c, 1.4))
def ripples(a, W, y0, y1, c, n=34, seed=1, o=.6):
    r = random.Random(seed); out = ''
    for i in range(n): t = r.random() ** 1.4; y = y0 + 4 + t * (y1 - y0 - 6); w = 10 + 60 * t * r.uniform(.5, 1.2); x = r.uniform(-10, W); out += line(f'M{x:.0f} {y:.0f}q{w*.25:.0f} {-1-2*t:.1f} {w*.5:.0f} 0t{w*.5:.0f} 0', c, .8 + 1.6 * t, o=round(o * r.uniform(.4, 1), 2))
    return out
def glitter(x, y0, y1, w, cs, seed=4):   # the sun's road on the water
    r = random.Random(seed); o = ''; y = y0 + 3
    while y < y1: t = (y - y0) / (y1 - y0); k = w * (.55 + .7 * t) * r.uniform(.45, 1); h = 1.6 + 4 * t; o += ell(x + r.uniform(-7, 7) * (1 + t), y, k, h, r.choice(cs), o=round(.95 - .6 * t, 2)); y += h * 2.1 + 1.6
    return o
def sundisc(a, r, c, g_): return glow(a, r * 3.6, g_, .75) + circ(0, 0, r * 1.3, g_, o=.25) + circ(0, 0, r, a.lin(*c))
def leafboat(a, s=1): return at(0, 0, ell(0, 3, 26, 3.5, '#FFC46A', o=.4) + path('M-17 -4Q0 -10 17 -4Q12 6 0 6Q-12 6 -17 -4Z', '#4F7A3A', stroke='#1E2F1C', sw=1) + ''.join(circ(x, -5, 3, c) for x, c in ((-9, '#F29A1C'), (-4, '#E4405F'), (6, '#F29A1C'), (11, '#FFD36B'))) + at(0, -6, glow(a, 30) + flame(15)), s=s)
def boat(c): return path('M-34 0Q-30 9 -20 9H20Q32 8 40 -5Q20 1 0 0T-34 0Z', c) + line('M-6 0V-34', c, 1.8) + path('M-6 -32Q14 -24 12 -5L-6 -3Z', c, o=.9)
def scene(a):
    W, H, hz = 400, 820, 486
    sky = lambda *c: rect(0, 0, W, hz + 2, a.lin(*c)); water = lambda *c: rect(0, hz, W, H - hz, a.lin(*c))
    a.add(sky(('#33165A', 0), ('#7A2A73', .34), ('#D9484A', .64), ('#FF9440', .86), ('#FFC76A', 1)), ''.join(path(f'M{x} {y}q{w*.3} {-h} {w*.55} {-h*.3}t{w*.45} {h*.3}q{-w*.5} {h*.5} {-w} 0Z', c, o=.55) for x, y, w, h, c in ((-30, 300, 190, 16, '#FF9A6B'), (240, 268, 190, 13, '#F27A6B'), (60, 366, 150, 9, '#FFC08A'), (270, 392, 160, 10, '#FFD09A'))))
    a.add(g('ar-night', sky(('#080B2B', 0), ('#141B4F', .5), ('#2B2F72', .85), ('#4A3F86', 1)), stars(a, 90, 400, 440)))
    a.add(g('ar-dawn', sky(('#343A8C', 0), ('#6E5BA8', .3), ('#D97F9A', .62), ('#FFB37A', .84), ('#FFE3A0', 1)), ''.join(path(f'M{x} {y}q{w*.3} {-h} {w*.55} {-h*.3}t{w*.45} {h*.3}q{-w*.5} {h*.5} {-w} 0Z', c, o=.6) for x, y, w, h, c in ((-20, 316, 170, 13, '#FFC2B0'), (250, 296, 170, 14, '#F7A9B4'), (30, 398, 130, 8, '#FFE0B0'), (276, 412, 130, 8, '#FFE0B0')))))
    a.add(g('ar-set', at(200, 330, sundisc(a, 50, ('#FFE38A', '#FF8A2B', '#F0522B'), '#FF9A3C'))))
    a.add(g('ar-rise', at(200, 398, ring(24, 66, path('M-2.500 0L0 -20L2.500 0Z'.replace('.500', '.5'), '#FFF0B8', o=.8)) + sundisc(a, 50, ('#FFFBE0', '#FFD75E', '#FFA63D'), '#FFE08A'))))
    a.add(bank(a, W, hz + 1, '#3A1744'), water(('#FFA552', 0), ('#C24A56', .18), ('#5A2468', .5), ('#241046', 1)), g('ar-refl', glitter(200, hz, 742, 40, ('#FFE08A', '#FFB04A', '#FF8A3C'))), ripples(a, W, hz, 800, '#FFC58A'))
    a.add(g('ar-night', water(('#3B3A80', 0), ('#1B2159', .25), ('#0B0E33', 1)), ripples(a, W, hz, 800, '#8C95DE', 30, 5, .4)))
    a.add(g('ar-dawn', water(('#FFDC9A', 0), ('#EE9A92', .2), ('#8A63A8', .55), ('#343A7E', 1)), glitter(200, hz, 742, 44, ('#FFFBE0', '#FFE9A0', '#FFD07A'), 9), ripples(a, W, hz, 800, '#FFE9CF', 34, 8)))
    a.add(g('ar-boat', at(166, 502, boat('#2C1238'), s=.44)))
    a.add(at(74, 640, vrati(a, s=1.22)), at(330, 604, vrati(a, ('#F0A62C', '#8A3420'), hem='#C2272F', s=.92), sx=-1))
    a.add(g('ar-lamps', *(g(f'ar-l l{i}', at(x, y, leafboat(a, s))) for i, (x, y, s) in enumerate(((188, 572, .5), (222, 540, .4), (196, 604, .7), (262, 662, .95), (150, 676, 1.05), (352, 668, .9), (40, 690, .9))))))
    # the ghat's lowest steps with one soop waiting
    for k in range(3): y = 730 + k * 30; a.add(rect(0, y, W, 32, a.lin('#6B3550', '#3A1840', '#241030')), rect(0, y, W, 4, '#E08A62', o=.65), ''.join(line(f'M{x+k*23} {y+6}V{y+29}', '#1E0D2B', 1, o=.6) for x in range(20, 400, 74)))
    for x, y in ((40, 730), (92, 734), (308, 734), (362, 730)): a.add(at(x, y + 2, diya(a, 34)))
def cover(a, W, H, hz, wide=False):
    BG = '#FFF0E2'; cx = W * (.5 if not wide else .72); s = 1 if not wide else 1.5
    a.add(rect(0, 0, W, H, a.lin(('#E9E0F6', 0), ('#F8E3E6', .35), ('#FFE3C4', .62), ('#FFD48F', hz / H), ('#FFD48F', 1))), at(cx, hz - 26 * s, glow(a, 260 * s, '#FFF3C4', .95) + ring(24, 62 * s, path(f'M{-2.4*s} 0L0 {-20*s}L{2.4*s} 0Z', '#FFC55A', o=.8)) + circ(0, 0, 48 * s, a.lin('#FFF3B8', '#FFC24A', '#FF8F3A'))))
    a.add(''.join(path(f'M{x*W} {y*H}q{w*.3} {-h} {w*.55} {-h*.3}t{w*.45} {h*.3}q{-w*.5} {h*.5} {-w} 0Z', '#fff', o=.6) for x, y, w, h in ((-.06, .1, 150 * s, 13), (.72, .07, 170 * s, 13), (.8, .56, 120 * s, 9), (-.05, .6, 110 * s, 9))))
    a.add(''.join(line(f'M{x*W-8} {y*H-3}q5 -4 8 3q3 -7 8 -3', '#5A2A6B', 1.6, o=.7) for x, y in (((.12, .165), (.18, .15), (.86, .17)) if not wide else ((.62, .2), (.655, .17), (.9, .24)))))
    a.add(bank(a, W, hz + 1, '#A8628F'), rect(0, hz, W, H - hz, a.lin(('#FFE0A0', 0), ('#F2A08C', .25), ('#8A5AA0', .7), ('#6B3F8E', 1))), glitter(cx, hz, H - 20, 42 * s, ('#FFFBE0', '#FFE9A0', '#FFD07A')), ripples(a, W, hz, H - 8, '#FFF0D8', 30 if not wide else 70))
    if wide:
        a.add(at(cx - 330, hz + 128, vrati(a, s=2.1)), at(cx + 300, hz + 76, vrati(a, ('#F0A62C', '#8A3420'), hem='#C2272F', s=1.5), sx=-1), at(150, hz + 40, boat('#7A3F78'), s=1.3))
        for x, y, q in ((cx - 90, hz + 90, 1.1), (cx + 60, hz + 130, 1.5), (cx - 480, hz + 130, 1.4), (cx + 170, hz + 60, .9), (300, hz + 110, 1.2)): a.add(at(x, y, leafboat(a, q)))
    else:
        a.add(at(66, hz + 86, vrati(a, s=1)), at(340, hz + 62, vrati(a, ('#F0A62C', '#8A3420'), hem='#C2272F', s=.8), sx=-1))
        for x, y, q in ((176, hz + 64, .6), (238, hz + 92, .8), (150, hz + 130, 1), (300, hz + 140, 1)): a.add(at(x, y, leafboat(a, q)))
a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg')
a = Art(400, 820); cover(a, 400, 820, 640); a.save(OUT + 'cover.svg')
a = Art(1440, 900); cover(a, 1440, 900, 610, True); a.save(OUT + 'wide.svg')
a = Art(240, 40); a.add(line('M8 30H88M152 30H232', '#B0486B', 1.6), line('M24 36H78M162 36H216', '#E9803A', 1.4), a.add and '', path('M96 30A24 24 0 0 1 144 30Z', a.lin('#FFC24A', '#F0652B')), *(at(120, 30, path('M-1.6 -27L0 -35L1.6 -27Z', '#F0652B'), r=d) for d in (-75, -50, -25, 0, 25, 50, 75)), line('M92 30H148M100 35H140', '#7A2457', 2)); a.save(OUT + 'divider.svg')
