"""Raksha Bandhan (raksha-bandhan-001): the guest draws the rakhi down to a brother's wrist; its two threads swing round, tie, and the bead mandala turns."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/raksha-bandhan-001/assets/')
CORAL, TURQ, NAVY, SUN, PINK = '#FF7F62', '#16A5A3', '#17265A', '#FFC93C', '#F2447A'
def bead(a, r, c, hi='#fff'): return a.sym(circ(0, 0, r, c) + circ(-r * .3, -r * .35, r * .32, hi, o=.75))
def rakhi(a, r=66, k='rk'):
    o = circ(4, 7, r * 1.04, '#0B4A5A', o=.2) + g(k + '-out', ring(28, r * .7, a.sym(petal(r * .36, r * .1, PINK))), ring(28, r * .7, a.sym(petal(r * .28, r * .06, SUN)), 6.43), circ(0, 0, r * .78, TURQ), ring(20, r * .7, bead(a, r * .075, '#FFF8E8')), circ(0, 0, r * .61, NAVY), ring(16, r * .36, a.sym(petal(r * .24, r * .075, '#7FE3DA') + circ(0, -r * .1, r * .022, NAVY))))
    return o + g(k + '-in', circ(0, 0, r * .37, SUN), ring(12, r * .3, bead(a, r * .062, PINK)), circ(0, 0, r * .23, '#FFF8E8'), ring(8, 0, a.sym(petal(r * .21, r * .07, CORAL))), bead(a, r * .075, NAVY))
def cord(a, l=130, dip=26):   # from (0,0) to the right, with beads and a tassel
    d = f'M0 0C{l*.35} {dip} {l*.6} {dip*1.1} {l} {dip*.2}'; o = line(d, '#0B4A5A', 9, o=.12, t='translate(2 6)') + line(d, PINK, 7) + line(d, SUN, 7, dash='.1 9') + line(d, '#fff', 1.6, dash='4 5', so=.8)
    for t, c, r in ((.3, TURQ, 7.5), (.42, '#FFF8E8', 5.4), (.72, NAVY, 7)):
        x = 3*(1-t)**2*t*l*.35 + 3*(1-t)*t*t*l*.6 + t**3*l; y = 3*(1-t)**2*t*dip + 3*(1-t)*t*t*dip*1.1 + t**3*dip*.2; o += at(x, y, bead(a, r, c))
    return o + at(l, dip * .2, bead(a, 6, TURQ) + ''.join(line(f'M4 {y*.5}Q18 {y} 34 {y*1.7}', PINK if i % 2 else SUN, 2.6) for i, y in enumerate((-7, -4, -1, 2, 5, 8))) + rect(4, -5, 6, 10, NAVY, 2), r=-14)
def arm(a):   # a brother's right forearm, back of the hand up; wrist centre at (0,0), hand to the right
    s = a.lin('#D59A6E', '#BE7F55', '#9A5F3B'); fing = a.lin('#CF9367', '#A66A44')
    o = ''.join(path(f'M150 {y-13}H262V{y+13}H150Q138 {y} 150 {y-13}Z', fing) + line(f'M172 {y+13}H262', '#7F4A2C', 1.6, o=.55) for y in (-36, -11, 14, 38))
    o += path('M84-36C104-62 128-86 156-92C172-94 178-80 166-70C150-58 140-44 134-30Z', s) + path('M160-91Q174-92 171-80Q164-76 154-82Z', '#F0C6A4')
    o += path('M-80-41C-20-38 40-37 72-40C104-44 130-52 160-49Q176-46 172-30L172 40Q172 53 150 52C120 53 96 44 66 41C30 38-20 42-80 45Z', s)
    o += ''.join(line(f'M146 {y}q12 3 14 9', '#8E5535', 1.6, o=.6) for y in (-38, -13, 12, 33)) + line('M66-22Q74-6 66 14', '#8E5535', 1.4, o=.35)
    c = a.lin('#FFFFFF', '#F4F2EA', '#CFD6DA')
    o += path('M-240-58Q-150-62-62-56Q-54 0-62 60Q-150 66-240 62Z', c) + ''.join(line(f'M-240 {y}Q-160 {y+k} -90 {y*.9}', '#B9C4CC', 1.6, o=.8) for y, k in ((-30, 6), (8, -8), (36, 8)))
    o += path('M-92-58L-62-56Q-54 0-62 60L-92 61Q-84 0-92-58Z', TURQ) + ''.join(at(-73.5 - abs(y) * .03, y, a.sym(ring(6, 0, petal(8, 3, '#FFF8E8')) + circ(0, 0, 2, SUN))) for y in range(-44, 60, 18)) + line('M-97-58Q-89 0-97 61', NAVY, 2.4)
    return o
def band(a): return ''.join(at(x, 0, line('M0-39Q5 0 0 42', c, 7) + line('M0-39Q5 0 0 42', SUN, 7, dash='.1 9')) for x, c in ((-5, PINK), (5, TURQ))) + at(0, 40, bead(a, 6.5, SUN) + at(-3, 4, cord(a, 34, 4), r=112, s=.8) + at(3, 4, cord(a, 34, -4), r=68, s=.8))
def burst(a, r, c1, c2, n=24): return ring(n, r * .35, petal(r * .65, r * .075, c1)) + circ(0, 0, r * .62, c2) + ring(n, r * .3, petal(r * .28, r * .035, c1), 7.5)
def katli(a): return a.sym(path('M0-9L20 0L0 9L-20 0Z', '#FBF3E2') + path('M-20 0L0 9V15L-20 6Z', '#D9C9AA') + path('M20 0L0 9V15L20 6Z', '#C7B48F') + path('M-6-3L4-5L9 1L-2 4Z', '#fff', o=.9))   # kaju katli with silver leaf
def sweets(a, w=130):   # open box of kaju katli
    o = shadow(w * .5) + path(f'M{-w*.5} {-w*.3}L{-w*.4} {-w*.62}H{w*.4}L{w*.5} {-w*.3}Z', '#C92F62') + path(f'M{-w*.44} {-w*.32}L{-w*.36} {-w*.57}H{w*.36}L{w*.44} {-w*.32}Z', '#8E1E45')
    for j, y in enumerate((-.52, -.43, -.34)): o += ''.join(at((i - 1.5 + (j % 2) * .5 - .25) * w * .2, w * y, katli(a), s=w / 130 * .84) for i in range(4))
    return o + rect(-w * .5, -w * .3, w, w * .3, PINK, 4) + ''.join(at(x * w, -w * .15, a.sym(ring(8, 0, petal(w * .085, w * .025, SUN)) + circ(0, 0, w * .02, '#fff'))) for x in (-.36, -.12, .12, .36))
def plate(a, w=128):   # roli, rice, diya
    return shadow(w * .5) + ell(0, -w * .06, w * .5, w * .14, '#E8AE22') + ell(0, -w * .08, w * .47, w * .12, SUN) + ell(0, -w * .08, w * .39, w * .09, '#F2B21E') + at(-w * .24, -w * .08, ell(0, 0, w * .1, w * .045, '#fff') + path(f'M{-w*.08} 0Q0 {-w*.13} {w*.08} 0Z', '#C3122F')) + at(w * .27, -w * .08, ell(0, 0, w * .1, w * .045, NAVY) + path(f'M{-w*.08} 0Q0 {-w*.1} {w*.08} 0Z', '#FFFDF4')) + at(0, -w * .02, diya(a, w * .3, cls='rk-fl'))
def scene(a):
    a.add(rect(0, 0, 400, 820, a.lin('#FF9A78', CORAL, a=70)), at(182, 420, g('rk-sun', burst(a, 330, '#FFB08F', '#FF8D6E', 28))), at(182, 420, circ(0, 0, 168, '#FFD9C4', o=.5)))
    a.add(path('M0 0H400V26' + ''.join(f'a20 20 0 0 1-40 0' for _ in range(10)) + 'Z', TURQ), *(at(20 + i * 40, 26, circ(0, 6, 4.4, SUN)) for i in range(10)))
    a.add(path('M0 536Q200 506 400 536V820H0Z', a.lin('#17A9A6', '#0C7D80')), *(at(x, y, a.sym(ring(8, 0, petal(11, 3.4, '#6FD6CC')) + circ(0, 0, 2, SUN)), s=.9) for y, k in ((590, 25), (640, 0), (690, 25), (740, 0), (790, 25)) for x in range(k, 420, 50)))
    a.add(at(200, 516, ell(0, 32, 186, 20, '#064C50', o=.5) + rect(-170, -44, 340, 74, a.lin('#2B4AA0', NAVY), 37) + ''.join(ell(s * 160, -7, 11, 36, SUN) + ell(s * 160, -7, 6, 24, '#E8A21C') for s in (-1, 1)) + line('M-140-26H140', '#5C7BD6', 3, dash='1 10')))
    a.add(at(182, 446, arm(a)), g('rk-band', at(182, 446, band(a))))
    a.add(g('rk-all', g('rk-tl', at(182, 446, at(0, 0, cord(a), sx=-1)), svg_origin=True), g('rk-tr', at(182, 446, cord(a)), svg_origin=True), g('rk-med', at(182, 446, rakhi(a, 60)), svg_origin=True)))
    a.add(at(86, 700, plate(a, 132)), at(206, 676, shadow(36) + gift(a, 66, ('#FFD257', '#F0A91E'), PINK)), at(314, 704, sweets(a, 122)))
def cover(a):
    W, H = 400, 480; a.add(rect(0, 0, W, H, a.lin('#FF9A78', CORAL, a=70)), at(200, 226, burst(a, 330, '#FFB08F', '#FF8D6E', 28)), at(200, 226, circ(0, 0, 160, '#FFD9C4', o=.55)))
    a.add(path('M0 0H400V26' + ''.join(f'a20 20 0 0 1-40 0' for _ in range(10)) + 'Z', TURQ), *(at(20 + i * 40, 26, circ(0, 6, 4.4, SUN)) for i in range(10)))
    a.add(path('M0 398Q200 372 400 398V480H0Z', '#12999A'))
    a.add(at(120, 236, at(0, 0, cord(a, 150, 40), sx=-1)), at(280, 236, cord(a, 150, 40)), at(200, 226, rakhi(a, 112, 'x')))
    a.add(at(70, 422, plate(a, 120)), at(330, 424, sweets(a, 116)))
a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg')
a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
a = Art(220, 44); a.add(at(28, 22, at(0, 0, cord(a, 62, 8), sx=-1), s=.01), line('M6 24Q50 34 92 24', PINK, 4), line('M6 24Q50 34 92 24', SUN, 4, dash='.1 6'), at(110, 22, rakhi(a, 19, 'x')), line('M128 24Q170 14 214 24', PINK, 4), line('M128 24Q170 14 214 24', SUN, 4, dash='.1 6'), at(66, 28, bead(a, 5, TURQ)), at(154, 19, bead(a, 5, TURQ))); a.save(OUT + 'divider.svg')
a = Art(140, 140); a.add(at(70, 70, rakhi(a, 64, 'x'))); a.save(OUT + 'seal.svg')
