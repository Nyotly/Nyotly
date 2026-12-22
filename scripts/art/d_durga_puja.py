"""Durga Puja (durga-puja-001): the blue autumn sky of Bengal and kash in flower. The guest beats two dhaks and lights the dhunuchi;
the cloud of smoke parts and Ma's face appears under a white shola crown."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/durga-puja-001/assets/')
RED, DEEP, INK = '#C1122F', '#8A0A20', '#231318'
def ma(a, s=1):
    """Durga's face in the old Bengali manner: betel-leaf face, long eyes, the third eye upright on the brow, nose ring, tall white
    shola crown. (0,0) is the middle of the face; the crown rises to about -205, the necklace ends at about 128."""
    skin = a.rad(('#FFF1C4', 0), ('#FFDF94', .65), ('#F2BE62', 1), cy=.42, r=.62); sh = a.lin('#FFFFFF', '#F1EADC'); gold = a.lin('#A8701A', '#FFE08A', '#C98B22', a=0)
    o = path('M-74 -44C-96 0 -92 62 -70 112C-62 132 -40 134 -34 110L-40 20V-60ZM74 -44C96 0 92 62 70 112C62 132 40 134 34 110L40 20V-60Z', INK)                                          # loose black hair
    o += path('M-21 60V98C-30 108 -58 108 -72 124H72C58 108 30 108 21 98V60Z', skin) + path('M-21 72Q0 92 21 72V86Q0 100 -21 86Z', '#D9973F', o=.45)
    for i, (r, y) in enumerate(((30, 92), (44, 98), (60, 103))): o += line(f'M{-r} {y}Q0 {y+r*.62} {r} {y}', RED if i % 2 else '#D9A02E', 5) + line(f'M{-r} {y}Q0 {y+r*.62} {r} {y}', '#FFF6DC', 2.4, dash='.1 5')
    # crown
    k = 'M-76 -50L-92 -86C-84 -92 -78 -90 -72 -84L-78 -122C-68 -126 -60 -120 -55 -111L-54 -148C-44 -150 -36 -142 -32 -132L-24 -172C-14 -170 -8 -186 0 -206C8 -186 14 -170 24 -172L32 -132C36 -142 44 -150 54 -148L55 -111C60 -120 68 -126 78 -122L72 -84C78 -90 84 -92 92 -86L76 -50Q0 -92 -76 -50Z'
    o += path(k, sh, stroke=RED, sw=2, join='round') + ''.join(at(x, y, ring(10, 0, petal(r, r * .3, '#FFFFFF', stroke=c, sw=.9)) + circ(0, 0, r * .3, c) + circ(0, 0, r * .13, '#FFE08A')) for x, y, r, c in ((0, -128, 24, RED), (-37, -108, 14, '#D9A02E'), (37, -108, 14, '#D9A02E'), (-62, -84, 11, RED), (62, -84, 11, RED), (0, -168, 11, '#D9A02E')))
    o += ''.join(circ(x, y, 2.6, c) for x, y, c in ((0, -208, RED), (-54, -150, RED), (54, -150, RED), (-78, -124, '#D9A02E'), (78, -124, '#D9A02E'), (-93, -87, RED), (93, -87, RED), (-24, -173, '#D9A02E'), (24, -173, '#D9A02E'))) + ''.join(line(f'M{x*1.9} {-94 + abs(x)*.75}Q{x*1.7} -108 {x*1.15} -116', RED, 1, o=.55) for x in (-20, -11, 11, 20))
    # face
    o += path('M-60 -42C-66 6 -48 54 0 82C48 54 66 6 60 -42C52 -78 -52 -78 -60 -42Z', skin, stroke='#B4521C', sw=1.2)
    o += path('M-61 -30C-60 -56 -46 -68 0 -69C46 -68 60 -56 61 -30C52 -50 34 -58 0 -60C-34 -58 -52 -50 -61 -30Z', INK) + path('M-3.4 -66L0 -52L3.4 -66Z', '#E0162F')
    o += path('M-78 -46Q0 -96 78 -46L74 -34Q0 -80 -74 -34Z', gold, stroke='#8A5A12', sw=.8) + ''.join(circ(x, -61 + (x / 74) ** 2 * 22, 3.4 if i % 2 else 4.4, RED if i % 2 == 0 else '#FFFFFF', stroke='#8A5A12', sw=.6) for i, x in enumerate(range(-66, 67, 12)))
    for m in (-1, 1):
        e = path('M9 -16C22 -33 44 -34 58 -22C44 -28 24 -26 9 -16Z', INK)                                                                                   # brow
        e += path('M8 6C18 -10 38 -14 58 -9C48 8 24 16 8 6Z', '#FFFFFF') + circ(32, -.4, 8.8, INK) + circ(32, -.4, 5, '#4A2414') + circ(32, -.4, 2.8, '#000') + circ(34.6, -3.4, 2, '#fff')
        e += path('M6 7C16 -13 38 -18 63 -13C42 -12 22 -7 10 7Z', INK) + line('M9 7C24 17 46 9 57 -8', INK, 1.5) + line('M13 -9Q30 -23 52 -17', '#B4521C', 1, o=.7) + path('M8 6q3 -3 6 -1q-2 3 -6 1Z', '#E58A8A')
        e += at(68, 18, circ(0, 0, 13, sh, stroke=RED, sw=1.6) + ring(8, 0, petal(10, 3.4, '#fff', stroke='#D9A02E', sw=.7)) + circ(0, 0, 3, RED) + path('M-7 13H7L4 34H-4Z', gold) + circ(0, 37, 3.4, RED)); o += at(0, 0, e, sx=m)
    o += path('M0 -20C-9 -30 -9 -44 0 -56C9 -44 9 -30 0 -20Z', '#FFFFFF', stroke=INK, sw=1.8) + circ(0, -38, 5.4, INK) + circ(0, -38, 2, '#000') + circ(1.6, -40, 1.3, '#fff') + line('M-10 -22Q-15 -38 -8 -54M10 -22Q15 -38 8 -54', RED, 1.8)   # third eye
    o += line('M-4 -8C-6 10 -7 20 -11 26Q-9 33 0 34Q9 33 11 26', '#B4521C', 1.7) + circ(-4.5, 30.5, 1.4, '#8A3A14') + circ(4.5, 30.5, 1.4, '#8A3A14') + circ(0, -10, 4.6, RED)
    o += path('M-17 49C-9 42 -4 43 0 45.5C4 43 9 42 17 49C9 60 -9 60 -17 49Z', '#C81E34') + line('M-19 48Q0 55 19 48', '#7E0A1C', 1.4) + line('M-7 64Q0 67 7 64', '#C98A3A', 1.2)
    o += circ(-20, 37, 11.5, 'none', stroke='#C98B22', sw=2.2) + ''.join(circ(-20 + 11.5 * math.cos(t), 37 + 11.5 * math.sin(t), 1.8, c) for t, c in ((1.1, RED), (1.7, '#fff'), (2.3, RED))) + line('M-31 34Q-52 28 -62 4', '#D9A02E', 1.4)                    # nath
    return at(0, 0, o, s=s)
def chal(a, r=168):   # the white shola arch behind her
    o = path(f'M{-r} 0A{r} {r} 0 0 1 {r} 0Z', '#FFFFFF') + ''.join(circ(*pt(r, 180 + i * 180 / 24), 12, '#FFFFFF', stroke=RED, sw=1.6) for i in range(25)) + path(f'M{-r} 0A{r} {r} 0 0 1 {r} 0', '#FFFFFF')
    for q, c, w in ((.95, RED, 3), (.9, '#D9A02E', 1.4), (.66, RED, 2)): o += path(f'M{-r*q} 0A{r*q} {r*q} 0 0 1 {r*q} 0', stroke=c, sw=w)
    o += path(f'M{-r*.66} 0A{r*.66} {r*.66} 0 0 1 {r*.66} 0Z', a.rad(('#FFE9A8', 0), ('#F8B7A8', .7), ('#E4566A', 1), cy=1, r=1))
    fl = a.sym(ring(10, 0, petal(14, 4.4, '#FFFFFF', stroke=RED, sw=1)) + circ(0, 0, 4, '#D9A02E')); lf = a.sym(line('M0 9Q6 0 0 -9M-6 6Q0 2 6 6', RED, 1.4) + circ(0, -12, 2, '#2B78B8'))
    return o + ''.join(at(*pt(r * .785, 180 + (i + .5) * 180 / 13), fl if i % 2 else lf, r=(i + .5) * 180 / 13 - 90) for i in range(13)) + ''.join(circ(*pt(r, 180 + i * 180 / 24), 3.2, RED) for i in range(25))
def kash(a, h=150, bend=12, seed=1):   # one stem of kash grass in flower
    r = random.Random(seed); o = line(f'M0 0Q{bend*.2} {-h*.5} {bend} {-h*.72}', '#8FA562', 1.8)
    for i in range(30):
        t = i / 29; x = bend * (.95 + t * 1.5); y = -h * (.58 + .42 * t); l = 15 * (1 - t * .72) * h / 150 + 3
        for s in (-1, 1): o += line(f'M{x:.1f} {y:.1f}q{s*l*.5+bend*.1:.1f} {-l*.25:.1f} {s*l*.8+bend*.25:.1f} {-l*r.uniform(.75,1.15):.1f}', '#FFFFFF' if (i + s) % 3 else '#E9E4E6', 2, o=.95)
    return o
def field(a, y, n, h, seed, x0=0, x1=400):
    r = random.Random(seed); syms = [a.sym(kash(a, 150, b, 5 + i)) for i, b in enumerate((10, 16, 22))]; o = ''
    for i in range(n): x = x0 + (x1 - x0) * (i + .5) / n + r.uniform(-7, 7); o += at(x, y + r.uniform(-5, 6), syms[i % 3], s=round(h / 150 * r.uniform(.82, 1.18), 2), sx=None if r.random() < .72 else -1)
    return o + ''.join(line(f'M{x:.0f} {y+6}q{r.uniform(-9,14):.0f} {-h*.3:.0f} {r.uniform(-16,24):.0f} {-h*r.uniform(.3,.52):.0f}', r.choice(('#7F9A55', '#9DB56C', '#5F7F49')), 2.2) for x in [x0 + (x1 - x0) * j / (n * 3) for j in range(n * 3)])
def megh(a, w, o_=1): f = a.lin('#FFFFFF', ('#FFFFFF', .55), '#D4E8F6'); return ''.join(ell(x * w, y * w, r * w, r * w * q, f, o=o_) for x, y, r, q in ((-.34, .02, .17, .7), (.34, .03, .18, .66), (-.16, -.07, .2, .85), (.14, -.1, .23, .9), (0, .03, .3, .52), (.24, -.02, .16, .8)))
def dhak(a, w=150):   # Bengal's big barrel drum with its plume of white feathers; (0,0) is its middle, skin to the left
    b = a.lin('#7A2E12', '#D07A3C', '#A3501F', '#4E1A0A'); h = w * .56; o = ''
    for i, d in enumerate((-34, -20, -7, 6, 19, 32)): o += at(w * .36, -h * .4, path(f'M0 0C-7 -20 -9 -{44+i%2*8} 0 -{62+i%2*9}C9 -{44+i%2*8} 7 -20 0 0Z', a.lin('#FFFFFF', '#DCE6EC'), stroke='#C5D2DA', sw=.6) + line(f'M0 0V-{54+i%2*9}', '#C5D2DA', .8), r=d)
    o += rect(w * .28, -h * .47, w * .16, h * .13, RED, 4) + path(f'M{-w*.46} {-h*.36}Q0 {-h*.64} {w*.46} {-h*.34}V{h*.34}Q0 {h*.64} {-w*.46} {h*.36}Z', b)
    ys = lambda x: h * (.36 + .14 * (1 - (x / (w * .46)) ** 2))
    for i in range(7): x1, x2, x3 = (-w * .44 + w * .88 * q / 7 for q in (i, i + .5, i + 1)); o += line(f'M{x1:.1f} {-ys(x1):.1f}L{x2:.1f} {ys(x2):.1f}L{x3:.1f} {-ys(x3):.1f}', '#FFF1D8', 1.7)
    o += path(f'M{-w*.1} {-ys(w*.1):.1f}Q0 {-h*.51} {w*.1} {-ys(w*.1):.1f}V{ys(w*.1):.1f}Q0 {h*.51} {-w*.1} {ys(w*.1):.1f}Z', '#FFFFFF') + ''.join(rect(-w * .1, -h * .48 + i * h * .12, w * .2, h * .05, RED) for i in range(8))            # gamchha tied round it
    o += ell(w * .46, 0, w * .07, h * .35, '#5E220E') + ell(-w * .46, 0, w * .115, h * .39, '#5E220E') + ell(-w * .465, 0, w * .1, h * .355, a.rad('#FFF8E8', '#E6CFA4')) + ell(-w * .465, 0, w * .045, h * .16, '#C9A878', o=.7)
    return o
def sticks(w=150): return at(-w * .62, -w * .3, line(f'M0 0L{w*.34} {-w*.2}', '#E9C48A', 5) + line(f'M0 0L{w*.34} {-w*.2}', '#B98B4E', 1.4)) + at(-w * .66, w * .12, line(f'M0 0L{w*.36} {w*.13}', '#E9C48A', 5) + line(f'M0 0L{w*.36} {w*.13}', '#B98B4E', 1.4))
def dhunuchi(a, h=100):   # clay incense burner with coconut husk
    c = a.lin('#7A2E12', '#E08A50', '#B4562A', '#6B240E', a=0); o = shadow(h * .32) + path(f'M{-h*.27} 0Q{-h*.24} {-h*.1} {-h*.07} {-h*.14}L{-h*.06} {-h*.4}H{h*.06}L{h*.07} {-h*.14}Q{h*.24} {-h*.1} {h*.27} 0Z', c) + ell(0, -h * .28, h * .1, h * .035, c)
    o += path(f'M{-h*.4} {-h*.86}C{-h*.36} {-h*.52} {-h*.2} {-h*.4} 0 {-h*.38}C{h*.2} {-h*.4} {h*.36} {-h*.52} {h*.4} {-h*.86}Z', c) + ell(0, -h * .86, h * .4, h * .085, '#5E220E') + ell(0, -h * .86, h * .35, h * .062, '#2A120C') + line(f'M{-h*.36} {-h*.72}Q0 {-h*.6} {h*.36} {-h*.72}', '#FFF1D8', 2) + ''.join(circ(x * h, -h * (.555 - x * x * .5), 2, '#FFF1D8') for x in (-.2, -.1, 0, .1, .2))
    return o + ''.join(path(f'M{x*h} {-h*.84}q{-h*.05} {-h*.12} {h*.02} {-h*.17}q{h*.06} {h*.03} {h*.05} {h*.16}Z', c2) for x, c2 in ((-.24, '#8A5A2C'), (-.1, '#A8743C'), (.04, '#7A4C22'), (.17, '#9A6832')))
def shiuli(a, r=9): return a.sym(ring(6, 0, path(f'M0 0C{-r*.5} {-r*.3} {-r*.62} {-r*.8} {-r*.1} {-r}C{r*.3} {-r*.95} {r*.36} {-r*.4} 0 0Z', '#FFFFFF', stroke='#D6DEE4', sw=.5)) + circ(0, 0, r * .24, '#F0701E'))
def nilkantha(s=1): return at(0, 0, path('M-22 0Q-8 -9 6 -4L24 -10L12 2Q0 9 -22 0Z', '#1F5FA8') + path('M-6 -3Q-4 -26 -22 -30Q-10 -14 8 -3Z', '#3FA3DC') + path('M2 -3Q14 -22 6 -34Q22 -20 12 -2Z', '#1F5FA8') + path('M-22 0l-9 1l8 3Z', '#3b2a24'), s=s)   # the roller, flying ahead with the news
def fumes(a, w=120, h=230): f = a.rad(('#FFFFFF', 0, .95), ('#FFFFFF', .5, .6), ('#FFFFFF', 1, 0)); return ''.join(ell(x * w, -y * h, r * w, r * w * .92, f) for x, y, r in ((0, .06, .2), (.1, .2, .28), (-.1, .36, .36), (.16, .5, .42), (-.18, .66, .5), (.12, .8, .58), (-.02, .96, .62)))
SKY = ('#5FB2E6', ('#97D0F2', .3), ('#D3ECFA', .55), '#F4FAFD')
def scene():
    a = Art(400, 820)
    a.add(rect(0, 0, 400, 820, a.lin('#DDF0FB', ('#B4DDF5', .3), ('#8DCBEF', .55), '#EAF6FC')))
    a.add(at(62, 238, megh(a, 130, .95)), at(352, 262, megh(a, 150, .95)), at(92, 300, nilkantha(.95)), at(322, 330, at(0, 0, nilkantha(.6))))
    a.add(rect(0, 548, 400, 40, a.lin('#5FAFDC', '#BFE2F4')), ''.join(line(f'M{x} {y}h{w}', '#fff', 1.4, o=.6) for x, y, w in ((30, 560, 40), (120, 572, 50), (250, 562, 44), (330, 574, 40))), hills(400, 550, 12, '#5E8F6B', 5, 4), ''.join(at(x, 551, tree(a, h_, ('#5E8F6B', '#4A7A5C'), '#4A6A50')) for x, h_ in ((18, 40), (46, 30), (356, 36), (386, 46))), at(330, 566, path('M-24 0Q0 9 24 0L19 7H-19Z', '#5A2A18') + path('M2 0V-34Q22 -20 18 -3Z', '#FFFFFF') + line('M2 0V-36', '#5A2A18', 1.4)))
    a.add(g('ma', g('chal', at(200, 540, chal(a, 160))), at(200, 446, ma(a, .98)), at(92, 566, megh(a, 190)), at(308, 568, megh(a, 190)), at(200, 590, megh(a, 210))))
    a.add(g('megh m0', at(116, 420, megh(a, 270))), g('megh m1', at(286, 450, megh(a, 280))), g('megh m2', at(200, 520, megh(a, 330))))
    a.add(field(a, 626, 5, 104, 5, 0, 128), field(a, 626, 5, 104, 11, 272, 400), field(a, 628, 6, 48, 13, 128, 272), rect(0, 622, 400, 200, a.lin('#A9BE77', '#6F8F55', '#3F6346')))
    a.add(g('fume', at(200, 616, fumes(a, 130, 260))))
    a.add(field(a, 700, 5, 128, 21, -8, 96), field(a, 700, 5, 128, 33, 304, 408), path('M0 690Q120 676 200 680T400 688V820H0Z', a.lin('#86A564', '#4C7349', '#2C4C3C')))
    r = a.rng; a.add(''.join(line(f'M{x:.0f} {y:.0f}q2 -8 {r.uniform(-5,6):.0f} -13', '#A9C67E', 1.6, o=.6) for x, y in [(r.uniform(0, 400), r.uniform(700, 800)) for _ in range(70)]))
    for i, (x, m) in enumerate(((92, 1), (308, -1))):
        a.add(at(x, 690, shadow(58, 11, .3)), g(f'hit ht{i}', circ(x, 648, 56, '#fff', fo=0), tap=True), g(f'dhak dk{i}', at(x, 648, at(0, 0, dhak(a, 116), r=-10), sx=-m)), g(f'kathi kt{i}', at(x, 648, circ(0, 0, 70, '#fff', fo=0) + at(0, 0, sticks(116)), sx=-m)))
        a.add(g(f'taal tl{i}', at(x + m * 58, 638, circ(0, 0, 30, 'none', stroke=RED, sw=3) + circ(0, 0, 44, 'none', stroke=RED, sw=2) + circ(0, 0, 58, 'none', stroke=RED, sw=1.2))))
    a.add(g('dhun', at(200, 726, circ(0, -50, 46, '#fff', fo=0) + dhunuchi(a, 104)), tap=True), g('agun', at(200, 726 - 96, glow(a, 64, '#FFB04A', .9) + at(-13, 4, flame(26)) + at(12, 4, flame(30)) + at(0, 6, flame(42)))))
    for i in range(26): x, y = r.uniform(8, 392), r.uniform(752, 800); a.add(at(x, y, shiuli(a, 9), r=r.randint(0, 60), s=.9))
    a.save(OUT + 'scene.svg')
def cover():   # Ma, close, in her white shola arch among kash and shiuli
    a = Art(400, 480); BG = '#F6FBFE'
    a.add(rect(0, 0, 400, 480, a.lin('#6DB9E8', ('#A9D9F4', .5), BG)), at(52, 70, megh(a, 150)), at(356, 96, megh(a, 160)), at(48, 178, nilkantha(.9)))
    a.add(at(200, 408, chal(a, 186)), at(200, 268, ma(a, 1.12)), field(a, 470, 5, 150, 7, -14, 78), field(a, 470, 5, 150, 9, 322, 414))
    a.add(at(90, 462, megh(a, 200)), at(318, 464, megh(a, 200)), at(200, 474, megh(a, 230)), rect(0, 430, 400, 50, a.lin((BG, 0, 0), (BG, .8, 1), (BG, 1, 1))))
    a.save(OUT + 'cover.svg')
scene(); cover()
a = Art(240, 40); a.add(line('M6 20H84M156 20H234', RED, 5), line('M6 26.5H84M156 26.5H234', RED, 1.4), *(at(x, 21, a.sym(shiuli(a, 11)), r=d) for x, d in ((100, 10), (140, 40))), at(120, 19, shiuli(a, 15))); a.save(OUT + 'divider.svg')
