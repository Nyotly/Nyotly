"""Couple celebration (couple-celebration-001): a city balcony at dusk. The guest clips four photographs of dates to a string, then the bulbs and the windows light up."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/couple-celebration-001/assets/')
_at = at
def at(x, y, *art, **k): return _at(x, y, ''.join(art), **k)
BG = '#E9E0F5'; T1, T2, T3 = '#E08A63', '#C4623E', '#8F3D22'
def city(a, w, y, layer, seed, lit=False):   # flat blocks with chhajjas, water tanks, clothes lines; layer 0 far, 1 near
    r = random.Random(seed); x = -10; o = l = ''; c, d, win = (('#B69BD6', '#A487C9', '#9A7CC2'), ('#8B6BB4', '#7757A3', '#5F4189'))[layer]
    while x < w:
        bw = r.uniform(46, 78) * (1 + .1 * layer); bh = r.uniform(80, 190) * (1 if layer else 1.35); t = y - bh; o += rect(x, t, bw, bh + 200, c) + rect(x + bw * .72, t, bw * .28, bh + 200, d) + rect(x - 3, t - 5, bw + 6, 6, d)
        k = r.random()
        if k < .45: o += rect(x + bw * .2, t - 26, bw * .34, 18, d, 3) + ''.join(rect(x + bw * q, t - 9, 2, 6, d) for q in (.24, .48))
        elif k < .7: o += line(f'M{x+bw*.4:.0f} {t-5:.0f}v-24m-8 5h16m-13 6h10', d, 1.6)
        for i in range(int((bw - 12) / 15)):
            for j in range(int((bh + 60) / 25)):
                wx, wy = x + 8 + i * 15, t + 12 + j * 25; o += path(f'M{wx:.0f} {wy+13:.0f}v-8a4 4 0 0 1 8 0v8Z', win) + rect(wx - 1.5, wy - 2.5, 11, 1.8, d)
                if r.random() > .6: l += path(f'M{wx:.0f} {wy+13:.0f}v-8a4 4 0 0 1 8 0v8Z', r.choice(('#FFD98A', '#FFE9B5', '#FFC27A')))
        x += bw + r.choice((0, 0, 5))
    return o + (g('lit', l) if lit else l)
def jali(a, w, h):   # a terracotta screen: interlocked rings, sky seen through; from (0,0)
    u = 34; t = a.tile(u, u, rect(0, 0, u, u, T2) + ''.join(path(f'M{u/2+cx*u*.5:.0f} {u/2+cy*u*.5:.0f}m0 -11q9 11 0 22q-9 -11 0 -22', '#6A3F8C') for cx, cy in ((0, 0),)) + path(f'M{u/2-11} {u/2}q11 9 22 0q-11 -9 -22 0', '#6A3F8C') + ''.join(circ(x, y, 7, '#6A3F8C') + circ(x, y, 3, T2) for x in (0, u) for y in (0, u)) + path(f'M{u/2} 0q-3 3 0 5q3 -2 0 -5M{u/2} {u}q-3 -3 0 -5q3 2 0 5M0 {u/2}q3 -3 5 0q-2 3 -5 0M{u} {u/2}q-3 -3 -5 0q2 3 5 0', T1))
    return rect(0, 0, w, h, t) + rect(0, 0, w, h, a.lin(('#3A1B52', 0, .35), ('#3A1B52', .25, 0), ('#3A1B52', 1, .25)))
def tiles(a, w, h):   # patterned cement floor tiles
    u = 40; return rect(0, 0, w, h, a.tile(u, u, rect(0, 0, u, u, '#F3E3D3') + path(f'M{u/2} 0L{u} {u/2}L{u/2} {u}L0 {u/2}Z', '#7757A3') + path(f'M{u/2} 9L{u-9} {u/2}L{u/2} {u-9}L9 {u/2}Z', '#F3E3D3') + circ(u / 2, u / 2, 5, T2) + ''.join(circ(x, y, 6, T1) for x in (0, u) for y in (0, u)))) + rect(0, 0, w, h, a.lin(('#3A1B52', 0, .5), ('#3A1B52', .5, .08)))
def monstera(l, c=('#2F7A5E', '#1C5744')):   # one split leaf, stem at (0,0), growing up
    s = lambda m: f'M0 0C{m*l*.5:.1f} {-l*.02:.1f} {m*l*.62:.1f} {-l*.3:.1f} {m*l*.56:.1f} {-l*.46:.1f}L{m*l*.2:.1f} {-l*.42:.1f}L{m*l*.53:.1f} {-l*.58:.1f}Q{m*l*.5:.1f} {-l*.7:.1f} {m*l*.42:.1f} {-l*.76:.1f}L{m*l*.16:.1f} {-l*.62:.1f}L{m*l*.34:.1f} {-l*.86:.1f}Q{m*l*.2:.1f} {-l*1.02:.1f} 0 {-l*1.08:.1f}Z'
    return path(s(-1), c[0]) + path(s(1), c[1]) + line(f'M0 {l*.1:.1f}V{-l:.1f}', '#8CC9A0', 1.3, o=.8)
def pot(a, w, c=(T1, T2, T3)): return shadow(w * .5, w * .07, .3) + path(f'M{-w*.42} {-w*.7}H{w*.42}L{w*.32} {-w*.04}Q0 {w*.06} {-w*.32} {-w*.04}Z', a.lin(c[2], c[0], c[1], c[2], a=0)) + rect(-w * .47, -w * .82, w * .94, w * .16, a.lin(c[2], c[0], c[1], a=0), 3) + ''.join(path(f'M{x*w:.1f} {-w*.44:.1f}l{w*.06:.1f} {w*.1:.1f}l{w*.06:.1f} {-w*.1:.1f}', stroke='#F7DCC8', sw=1.5, cap='round') for x in (-.32, -.17, -.02, .13, .26 - .06))
def bigplant(a, s=1): return at(0, 0, *(at(x, -58, line(f'M0 8Q{q} {-y*.5} {q*1.6} {-y}', '#2F7A5E', 2.6), at(q * 1.6, -y, monstera(l, c), r=rr)) for x, y, q, l, rr, c in ((-6, 86, -22, 52, -46, ('#1F5F4C', '#174A3C')), (6, 96, 16, 56, 34, ('#1F5F4C', '#174A3C')), (0, 58, -30, 54, -84, ('#2F7A5E', '#1F6450')), (0, 60, 30, 52, 82, ('#2F7A5E', '#1F6450')), (0, 112, -4, 60, -6, ('#3E9170', '#2A745A')), (2, 48, 8, 50, 28, ('#4AA07C', '#2F7A5E')), (-2, 44, -10, 46, -36, ('#4AA07C', '#2F7A5E')))), pot(a, 76), s=s)
def trail(a, l, seed):   # a hanging money plant
    r = random.Random(seed); o = ''
    for x, q in ((-16, .8), (-6, 1), (6, .66), (15, .9)):
        n = int(l * q / 13); o += line(f'M{x} 0q{x*.5} {l*q*.4:.0f} {x*.2:.0f} {l*q:.0f}', '#3E9170', 1.4) + ''.join(at(x + x * .5 * math.sin(math.pi * (i / n) ** .7), i * 13 + 4, path('M0 0C-9 -2 -10 -12 0 -17C10 -12 9 -2 0 0Z', r.choice(('#4AA07C', '#2F7A5E', '#7FBF8E', '#3E9170'))), r=(118 if i % 2 else -118) + r.randint(-20, 20)) for i in range(1, n + 1))
    return line('M-20 0L0 -60L20 0', '#F3E3D3', 1.4) + o + path('M-25 -4H25Q24 24 0 26Q-24 24 -25 -4Z', a.lin('#FFF7EC', '#D9C3E8', a=0)) + line('M-23 6q6 6 12 0t12 0t12 0t10 0', '#7757A3', 1.8) + ''.join(at(x, 0, path('M0 0C-9 -2 -10 -12 0 -17C10 -12 9 -2 0 0Z', c), r=q) for x, q, c in ((-14, -40, '#3E9170'), (0, 0, '#4AA07C'), (13, 42, '#2F7A5E'), (-5, -70, '#7FBF8E')))
def cat(c=('#F2B482', '#D98A54')):   # a ginger cat asleep on the ledge, sits on (0,0), 74 wide
    return path('M-37 0C-40 -18 -22 -31 0 -29C24 -28 38 -16 36 0Z', c[0]) + path('M35 -2C44 -4 42 6 30 5H-8Q-14 1 -8 -2C10 -4 26 2 35 -2Z', c[1]) + ''.join(line(f'M{x} {y}q3 6 0 11', c[1], 3) for x, y in ((0, -28), (9, -27), (18, -23))) + path('M-39 -8C-41 -20 -30 -25 -22 -23C-13 -22 -9 -14 -12 -6C-15 1 -37 2 -39 -8Z', c[0]) + path('M-37 -17L-37 -29L-28 -23ZM-22 -23L-14 -29L-12 -16Z', c[0]) + path('M-35.5 -20L-35.5 -25L-31 -22ZM-19 -22.5L-15.5 -25.5L-14.5 -20Z', '#C4623E') + line('M-33 -12q2.4 2 4.8 0M-22 -12q2.4 2 4.8 0', '#5A2E1A', 1.3) + path('M-26.5 -9h3l-1.5 2Z', '#8F3D22')
def bougain(a, n, sx, sy, seed): r = random.Random(seed); b = a.sym(ring(3, 0, path('M0 0Q-5 -5 0 -10Q5 -5 0 0Z', '#E0487F')) + circ(0, 0, 1.4, '#FFF3C4')); b2 = a.sym(ring(3, 0, path('M0 0Q-5 -5 0 -10Q5 -5 0 0Z', '#F47BA5')) + circ(0, 0, 1.4, '#FFF3C4')); return ''.join(at(r.gauss(0, sx), r.gauss(0, sy), leaf(12, 4, '#3E9170', '#1F5F4C') if i % 4 == 0 else (b if i % 2 else b2), r=r.randint(0, 360)) for i in range(n))
# ── the four dates, each a 70 × 70 picture ──
def d_chai(a):
    gl = lambda x: at(x, 60, path('M-11 -32H11L8 0H-8Z', '#fff', o=.35), path('M-10 -25H10L7.6 -1H-7.6Z', a.lin('#D98A4A', '#A5582A')), line('M-11 -32L-8 0H8L11 -32', '#fff', 1.3), line('M-4 -22L-3 -5M4 -22L3 -5', '#F0B07A', 1), line('M-3 -38q-4 -5 0 -9t0 -9M4 -38q-4 -5 0 -9', '#fff', 1.5, o=.8))
    return rect(0, 0, 70, 70, a.lin('#4E6C9A', '#7E8FBE')) + ''.join(line(f'M{x} {y}l-3 9', '#C9D8F0', 1, o=.8) for x, y in ((8, 6), (20, 14), (34, 4), (46, 16), (60, 6), (12, 30), (62, 28), (52, 38), (30, 26), (4, 46), (66, 48))) + line('M35 0V54M0 26H70', '#F3E3D3', 2.6) + rect(0, 54, 70, 16, '#C4623E') + rect(0, 54, 70, 3, '#E08A63') + gl(24) + gl(46)
def d_auto(a):   # a yellow and black autorickshaw at night
    return rect(0, 0, 70, 70, a.lin('#2E2157', '#7A4B93', '#F08A6B')) + circ(56, 13, 6, '#FFE9B5') + ''.join(circ(x, y, .9, '#fff') for x, y in ((10, 9), (24, 15), (38, 7), (47, 20))) + rect(0, 53, 70, 17, '#3A2A55') + line('M4 62h10m8 0h10m8 0h10m8 0h8', '#F3E3D3', 1.4, o=.7) + path('M9 52V25Q9 15 19 15H40Q47 15 51 23L58 38L52 40H30V52Z', '#1F1B26') + path('M14 38V26Q14 21 19 21H27V38Z', '#FFE1A0', o=.85) + path('M31 21H40Q44 21 47 26L52 38H45L43 50H31Z', '#5B4596') + path('M33 36H40Q42 36 42 39V50H33Z', '#C4623E') + path('M47 27L52.5 38H45Z', '#BFD6EA', o=.9) + path('M7 40H28Q31 40 31 44V48H44L46 38H57Q65 44 66 54H7Z', '#F2B632') + rect(7, 45, 24, 3, '#1F1B26') + line('M45 37L41 33', '#1F1B26', 1.6) + circ(62, 45, 2.6, '#FFF6D6') + path('M64 44L70 40V52L64 47Z', '#FFF6D6', o=.5) + ''.join(circ(x, y, r, '#1F1B26') + circ(x, y, r * .4, '#C9C3D6') for x, y, r in ((18, 55, 6), (58, 56, 5)))   # one front wheel: an auto, not a taxi
def d_vinyl(a): return rect(0, 0, 70, 70, a.lin('#F0B49A', '#D97A5E')) + rect(6, 10, 58, 52, '#7A4326', 5) + rect(9, 13, 52, 46, '#F3E3D3', 3) + circ(31, 36, 20, '#1F1B26') + ''.join(circ(31, 36, r, 'none', stroke='#5A5468', sw=.7) for r in (17, 14, 11)) + path('M31 36L20 20A20 20 0 0 1 30 16Z', '#fff', o=.16) + circ(31, 36, 7, '#7757A3') + circ(31, 36, 1.3, '#fff') + line('M55 19V34L45 43', '#8F8AA0', 2.4) + circ(55, 19, 3.6, '#C4623E') + rect(42, 41, 6, 5, '#1F1B26', 1) + circ(55, 53, 2.2, '#7757A3')
def d_sea(a):   # two deck chairs and the moon on the water
    ch = lambda x: at(x, 60, path('M-9 -20L4 -4H9L-4 -22Z', '#E08A63'), path('M-7 -18L4.5 -4L7 -4L-5 -20Z', '#FFF3DF'), line('M-9 -21L6 2M8 -5L-6 2M4 -4H11', '#5A2E1A', 1.6))
    return rect(0, 0, 70, 42, a.lin('#5B4596', '#E592A0')) + circ(35, 20, 9, '#FFF0C9') + rect(0, 38, 70, 16, a.lin('#4B5FA3', '#7FA3C9')) + ''.join(line(f'M{35-w} {y}H{35+w}', '#FFF0C9', 1.5, o=.8) for w, y in ((3, 40), (6, 43), (4, 46), (8, 49))) + path('M0 54Q18 50 35 53T70 52V70H0Z', '#F0D2A4') + ch(24) + ch(48)
def polaroid(a, i):   # hangs from (0,0): the clip is at the top
    p = (d_chai, d_auto, d_vinyl, d_sea)[i](a); sc = ('M-22 92q6 -7 10 0t9 -1t10 1t9 -1', 'M-18 92q5 -6 9 0t9 0t8 0', 'M-24 91q7 -6 11 1t10 -1t9 1t10 -1', 'M-20 92q6 -7 10 0t10 0t9 -1')[i]
    return rect(-41, 5, 82, 98, '#3A1B52', 2, o=.25, t='translate(3 5)') + rect(-41, 5, 82, 98, a.lin('#FFFFFF', '#F6EFE6'), 2) + at(-35, 11, p) + rect(-35, 11, 70, 70, a.lin(('#fff', 0, .2), ('#fff', .5, 0), a=45)) + line(sc, '#7757A3', 1.5) + path('M30 88c-4 -4 -7 1 0 6c7 -5 4 -10 0 -6Z', '#C4623E') + rect(-4, -7, 8, 21, a.lin('#E9BD84', '#B47C42', a=0), 1.5) + rect(-4, 2, 8, 2, '#8C5A2A')
def cups(a):   # two Irani chai cups, on (0,0)
    c = lambda x, s: at(x, 0, ell(0, -1, 21, 4.5, '#FFF7EC'), ell(0, -2, 14, 3, '#D9C3E8'), path('M-14 -20H14Q13 -4 5 -2H-5Q-13 -4 -14 -20Z', a.lin('#FFFFFF', '#E3D3EE', a=0)), ell(0, -20, 14, 3.4, '#B5713C'), ell(0, -20, 14, 3.4, 'none', stroke='#fff', sw=1.3), path(f'M{s*13} -17q{s*10} 0 {s*8} 6t{s*-10} 4', stroke='#F0E6F5', sw=2.6), line('M-13 -12q4 4 8.600 0t8.600 0t8 0', T2, 1.4)); return c(-26, -1) + c(26, 1) + g('steam', line('M-28 -28q-5 -6 0 -12t0 -12M28 -28q-5 -6 0 -12t0 -12M-20 -27q-4 -5 0 -9M22 -27q-4 -5 0 -9', '#fff', 2, o=.75))
def rope_y(x, y0=262, sag=26, w=400): t = x / w; return y0 + sag * 4 * t * (1 - t)
def bulb_string(a, w, y0, sag, n, s=1): return line(f'M0 {y0}Q{w/2} {y0+sag*2} {w} {y0}', '#4A2F68', 1.8) + ''.join(at(w * (i + .5) / n, rope_y(w * (i + .5) / n, y0, sag, w), g('lit bulb', circ(0, 9, 19, a.rad(('#FFE9B5', 0, .85), ('#FFC27A', .5, .3), ('#FFC27A', 1, 0)))), rect(-2, 0, 4, 5, '#4A2F68'), ell(0, 9, 4, 5, '#FFF0C9'), s=s) for i in range(n))

if __name__ == '__main__':
    a = Art(400, 820); a.add(rect(0, 0, 400, 640, a.lin('#6E55A8', '#A58AD2', '#D9A9C9', '#F6BFA0')), circ(286, 486, 120, a.rad(('#FFE3B5', 0, .9), ('#FFC9A0', .4, .4), ('#FFC9A0', 1, 0))), circ(286, 486, 26, '#FFE9C4'))
    a.add(g('kites', ''.join(line(f'M{x-14} {y}q7 -7 14 0q7 -7 14 0', '#4A2F68', 1.6, o=.6) for x, y in ((96, 292), (126, 306), (70, 312)))), city(a, 400, 560, 0, 4), city(a, 400, 640, 1, 11, True), at(116, 640, palm(a, 170, ('#5B4A8C', '#46366F'))))
    a.add(g('lit', rect(0, 0, 400, 640, a.lin(('#2E2157', 0, .5), ('#2E2157', .6, .16), ('#2E2157', 1, 0)))))
    a.add(at(0, 612, jali(a, 400, 138)), rect(0, 598, 400, 16, a.lin(T1, T2)), rect(0, 598, 400, 3, '#F3B08E'), rect(0, 744, 400, 9, T3), at(0, 752, tiles(a, 400, 68)), at(212, 599, cat()))
    a.add(bulb_string(a, 400, 262, 26, 9), at(28, 268, trail(a, 178, 3), s=.92))
    # the bench, the cups behind the photographs, the big plants
    a.add(ell(200, 770, 150, 9, '#2E1A45', o=.35), ''.join(rect(x, 684, 9, 84, a.lin('#6B3A20', '#A5673E', '#6B3A20', a=0), 2) for x in (72, 319)), rect(80, 722, 240, 6, '#7A4326', 2), rect(58, 674, 284, 13, a.lin('#D39A66', '#A5673E'), 4), line('M64 678H336', '#EBC196', 1.2), at(200, 675, cups(a)))
    a.add(at(372, 800, bigplant(a, 1.12)), at(16, 806, pot(a, 74, ('#B79AD9', '#8B6BB4', '#5F4189'))), at(18, 730, bougain(a, 120, 24, 30, 6)))
    X = (56, 152, 248, 344); R0 = (-3, 2.5, -2, 3)
    for i in range(4): a.add(g(f'ph ph{i}', at(X[i], rope_y(X[i]), at(0, 0, polaroid(a, i), r=R0[i])), tap=True))
    a.save(OUT + 'scene.svg')
    # cover: the string close up, bulbs on
    a = Art(400, 480); a.add(rect(0, 0, 400, 480, a.lin('#5F479B', '#9A7FCB', '#D3B5DE', BG)), city(a, 400, 470, 0, 9), g('x', city(a, 400, 520, 1, 14)), rect(0, 0, 400, 480, a.lin((BG, 0, 0), (BG, .7, 0), (BG, 1, 1))))
    a.add(bulb_string(a, 400, 104, 26, 7, 1.35)); 
    for i, x, r_ in ((1, 78, -5), (0, 204, 3), (3, 326, -3)): a.add(at(x, rope_y(x, 104), polaroid(a, i), s=1.5, r=r_))
    a.add(at(18, 60, trail(a, 210, 3), s=.95), at(400, 200, bougain(a, 80, 13, 60, 8)), at(396, 362, bougain(a, 80, 17, 32, 2)), at(12, 372, bougain(a, 60, 18, 24, 5))); a.save(OUT + 'cover.svg')
    a = Art(240, 54); a.add(line('M4 12Q120 34 236 12', '#4A2F68', 1.6), ''.join(at(x, 12 + 22 * (x / 240) * (1 - x / 240) * 2, circ(0, 7, 9, '#FFC27A', o=.35), ell(0, 7, 3.4, 4.4, T2)) for x in (24, 52, 188, 216)))
    for i, x in ((0, 92), (2, 146)): a.add(at(x, 22, polaroid(a, i), s=.3, r=-4 if i else 4))
    a.save(OUT + 'divider.svg')
