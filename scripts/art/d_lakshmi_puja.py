"""Lakshmi Puja (lakshmi-puja-001): alpona footprints on lotus leaves lead from the doorstep over a night pond to a great lotus that opens with light."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/lakshmi-puja-001/assets/')
ROSE = ('#FFE9EF', '#F28BAE', '#C2306A', '#7E1645')
def foot(s=1, c='#FFF9EC'):   # one alpona foot, toes up (she walks away from us, into the house)
    return at(0, 0, path('M-1 16C-7 15 -7 6 -3.4 0C-7.6 -5 -8 -13 0 -14C8 -14.6 8.6 -6 4 0C2.4 5 6 14 -1 16Z', c) + ''.join(circ(x, y, r, c) for x, y, r in ((-6.6, -17, 2.5), (-1.8, -19.4, 2.1), (2.6, -19.2, 1.9), (6.4, -17.2, 1.7), (9.4, -13.8, 1.5))), s=s)
def feet(s=1, c='#FFF9EC'): return at(-9.5 * s, 3 * s, at(0, 0, foot(s, c), sx=-1), r=-5) + at(9.5 * s, -5 * s, foot(s, c), r=5)
def pad(a, w, lit=False):   # a lotus leaf seen a little from above, notch at the back
    f = a.rad('#8FCB84', '#3E8F62', '#1C5B46', cy=.45, r=.62) if lit else a.rad('#2F7A60', '#1D5648', '#0F3A34', cy=.45, r=.62); v = '#D6F0B8' if lit else '#4C9A7C'
    o = path(f'M{w*.1} {-w*.4}C{w*.7} {-w*.42} {w} {-w*.2} {w} 0C{w} {w*.26} {w*.5} {w*.42} 0 {w*.42}C{-w*.5} {w*.42} {-w} {w*.26} {-w} 0C{-w} {-w*.22} {-w*.7} {-w*.4} {-w*.12} {-w*.41}L0 {-w*.25}Z', f, stroke='#0B2C2A', sw=1)
    o += ''.join(line(f'M0 0Q{x*w*.5} {y*w*.2} {x*w*.9} {y*w*.37}', v, .9, o=.55) for x, y in ((-1, .05), (1, .05), (-.8, .66), (.8, .66), (-.3, .98), (.3, .98), (-.78, -.6), (.78, -.6), (.42, -.9), (-.42, -.9)))
    return o + line(f'M{-w*.93} {w*.07}Q{-w*.72} {w*.37} 0 {w*.4}', v, 1.3, o=.8)
def big_lotus(a, w):   # petals are groups pK that lean in when closed and fall open; stands on (0,0)
    f = [a.lin(*c) for c in ((ROSE[0], ROSE[1], ROSE[2], ROSE[3]), ('#FFF6F8', '#F9B4CB', '#D9507F', '#9A2154'), ('#FFFFFF', '#FFD9E5', '#EE7FA6'))]
    def P(l, wd, fi, rot, k): return g(f'pt q{k}', at(0, 0, path(f'M0 0C{-wd} {-l*.28} {-wd*.98} {-l*.72} 0 {-l}C{wd*.98} {-l*.72} {wd} {-l*.28} 0 0Z', f[fi], stroke='#8E1F52', sw=.8, so=.6) + ''.join(line(f'M{x*wd*.2} {-l*.14}Q{x*wd*.5} {-l*.5} {x*wd*.14} {-l*.86}', '#C2306A', .7, o=.35) for x in (-1.1, -.5, 0, .5, 1.1)) + path(f'M0 {-l}C{-wd*.3} {-l*.92} {-wd*.55} {-l*.8} {-wd*.68} {-l*.62}C{-wd*.4} {-l*.78} {-wd*.2} {-l*.88} 0 {-l}Z', '#fff', o=.45), r=rot), svg_origin=True, st=f'--d:{rot}')
    back = ''.join(P(w * l, w * .13, fi, r, k) for l, fi, r, k in ((.56, 0, -84, 0), (.56, 0, 84, 1), (.58, 0, -64, 2), (.58, 0, 64, 3), (.6, 0, -42, 4), (.6, 0, 42, 5), (.62, 1, -20, 6), (.62, 1, 20, 7), (.63, 1, 0, 8)))
    front = ''.join(P(w * l, w * .125, fi, r, k) for l, fi, r, k in ((.42, 1, -70, 9), (.42, 1, 70, 10), (.4, 1, -46, 11), (.4, 1, 46, 12), (.36, 2, -24, 13), (.36, 2, 24, 14), (.31, 2, 0, 15)))
    return back, front
def ghot(a, h=70):   # the brass pot that stands for the goddess at a home Lakshmi Puja: mango leaves, coconut, sindoor mark
    return kalash(a, h, mark='none') + at(0, -h * .28, circ(0, 0, h * .045, '#C3272B') + ring(8, h * .085, circ(0, 0, h * .016, '#C3272B')))
def dhan(a, h=150, flip=1):   # ripe paddy ears bending over
    o = ''
    for i, (x, b, l) in enumerate(((0, 34, 1), (5, 58, .9), (-5, 16, .94), (9, 78, .72), (-9, -14, .8))):
        o += line(f'M{x*.4} 0Q{x} {-h*l*.62} {b*.75} {-h*l*.92}', '#8E9A3A' if i % 2 else '#B8A03C', 1.7)
        for j in range(13): t = j / 12; px, py = b * (.42 + .62 * t), -h * l * (.68 + .25 * math.sin(min(1, t * 1.25) * 1.75)); o += at(px + (2.6 if j % 2 else -2.6), py + 3, a.sym(ell(0, 0, 2.5, 5.2, '#EBC257') + line('M0 -5V4', '#A87918', .7)), r=(28 if j % 2 else -28) + 50 * t)
    return at(0, 0, o + path(f'M-6 0Q0 {-h*.26} 6 0Z', '#7C8C34'), sx=flip)
def coin(a, r=9): return a.sym(circ(0, 0, r, a.lin('#FCE28A', '#C98B22')) + circ(0, 0, r * .78, 'none', stroke='#8A5A12', sw=.8) + at(0, r * .5, lotus(a, r * 1.05, ('#A8701A', '#A8701A', '#8A5A12'))))
def alpona(w, c='#FFF9EC', n=8):   # a creeper border in rice paste
    o = line(f'M0 0' + ''.join(f'q{w/2/n} {-12 if i%2 else 12} {w/n} 0' for i in range(n)), c, 2)
    u = w / n * 8
    for i in range(n): x, d = w * (i + .5) / n, -1 if i % 2 else 1; o += line(f'M{x} {d*6}c{u*.03} {-d*2} {u*.034} {-d*13} {u*.008} {-d*12}c{-u*.012} 0 {-u*.012} {d*6} {-u*.002} {d*6}', c, 1.7) + ''.join(circ(x - u * .02 + k * u * .02, d * (12.5 - abs(k - 1) * 2), 1.7, c) for k in range(3))
    return o
def reeds(a, flip=1): return at(0, 0, ''.join(line(f'M{x} 0Q{x+b*.3} {-h*.6} {x+b} {-h}', c, w) for x, b, h, c, w in ((0, 22, 150, '#0C3B38', 4), (8, 40, 120, '#114A43', 4), (-6, 6, 176, '#0A322F', 4.4), (16, 52, 84, '#175A4E', 3.4))) + at(3, -178, path('M-4 0Q0 -30 4 0Q0 6 -4 0Z', '#3B2A24')), sx=flip)
def bud(a, h=60, r=0): return at(0, 0, line(f'M0 0Q-3 {-h*.4} 0 {-h*.7}', '#2F7A60', 2.6) + at(0, -h * .62, ''.join(at(0, 0, petal(h * .44, h * .11, a.lin(ROSE[1], ROSE[2], a=90)), r=d) for d in (-18, 18, 0))), r=r)
def water(a, y0, y1, c):
    r = a.rng; return ''.join(line(f'M{x:.0f} {y:.0f}h{l:.0f}', c, 1.4, o=round(o, 2)) for x, y, l, o in ((r.uniform(-20, 380), y0 + (y1 - y0) * (k / 34) ** 1.4, 14 + 60 * k / 34, r.uniform(.12, .4)) for k in range(35)))
def scene(a, cover=False):
    if cover:
        a.add(rect(0, 0, 400, 820, a.lin(('#072A2B', 0), ('#0B3B3A', .56), ('#0E4A45', 1))), stars(a, 46, 400, 190, '#FFE9D0'))
        a.add(at(200, 640, glow(a, 300, '#F9C6A0', .5)), rect(0, 642, 400, 180, a.lin('#0F4F4A', '#072A2B')), water(a, 650, 800, '#F6B7C6'))
        a.add(at(4, 700, reeds(a), s=1.3), at(396, 700, reeds(a, -1), s=1.3), at(70, 662, bud(a, 74, -8)), at(338, 664, bud(a, 62, 8)))
        a.add(at(200, 716, pad(a, 150, True)), at(200, 700, glow(a, 150, '#FFE0A8', .8)))
        b, f = big_lotus(a, 250); a.add(at(200, 716, b), at(200, 690, ghot(a, 112)), at(200, 722, f))
        a.add(*(at(x, y, coin(a, r)) for x, y, r in ((106, 756, 9), (124, 762, 9), (290, 758, 9), (306, 752, 8))), at(36, 800, dhan(a, 150)), at(364, 800, dhan(a, 150, -1)))
        return
    a.add(rect(0, 0, 400, 820, a.lin(('#04191E', 0), ('#0A3535', .5), ('#0D4742', 1))), stars(a, 70, 400, 230, '#FFE9D0'))
    a.add(at(200, 372, g('halo', glow(a, 210, '#FFD9A0', .85) + glow(a, 120, '#FFF1D0', .7))), at(200, 372, glow(a, 190, '#F28BAE', .35)))
    a.add(path('M0 330Q40 300 84 322Q120 304 160 326H240Q290 300 326 320Q370 300 400 326V400H0Z', '#062326'), rect(0, 372, 400, 450, a.lin('#0E4B47', '#0A3A39', '#062A2C')), g('sheen', ell(200, 420, 170, 260, a.rad(('#FFD9A0', 0, .62), ('#F9A8B8', .5, .22), ('#F9A8B8', 1, 0)), cp=a.clip(rect(0, 372, 400, 400, '#000')))), water(a, 384, 690, '#F6B7C6'))
    for x, y, w in ((40, 432, 34), (356, 424, 30), (30, 560, 44), (374, 566, 46), (330, 480, 26), (74, 482, 24)): a.add(at(x, y, pad(a, w)))
    a.add(at(48, 432, bud(a, 60, -6)), at(352, 424, bud(a, 54, 8)), at(376, 560, bud(a, 74, 5)), at(22, 556, bud(a, 80, -4)), at(8, 512, reeds(a), s=.9), at(392, 512, reeds(a, -1), s=.9))
    a.add(at(200, 404, pad(a, 104))); b, f = big_lotus(a, 190); a.add(at(200, 400, b), g('ghot', at(200, 388, ghot(a, 74))), at(200, 404, f))
    for i, (x, y, w) in enumerate(((172, 640, 74), (240, 566, 62), (168, 503, 53), (226, 450, 45))):   # nearest first: the way the guest walks
        a.add(at(x, y, ell(0, w * .1, w * 1.02, w * .44, '#031a1c', o=.45) + pad(a, w)), g(f'step t{i}', g('lit', at(x, y, ell(0, 0, w * 1.5, w * .8, a.rad(('#FFE3A8', 0, .75), ('#F9B08A', .5, .3), ('#F9B08A', 1, 0))) + pad(a, w, True))), g('ft', at(x, y + w * .03, feet(w / 74))), at(x, y, ell(0, 0, max(w, 34), max(w * .44, 27), '#fff', fo=0)), tap=True))
    a.add(path('M0 700Q200 680 400 700V820H0Z', a.lin('#93304C', '#5A1630')), path('M0 700Q200 680 400 700V708Q200 688 0 708Z', '#E08AA2'), at(8, 742, alpona(384)), at(140, 713, feet(.78)))
    a.add(at(20, 712, dhan(a, 138)), at(380, 712, dhan(a, 138, -1)), at(276, 710, conch(a, 46)), *(at(x, y, coin(a, 6.5)) for x, y in ((233, 712), (244, 716))))
if __name__ == '__main__':
    for n, c in (('scene', False), ('cover', True)): a = Art(400, 820); scene(a, c); a.save(OUT + n + '.svg')
    a = Art(240, 44); a.add(at(12, 26, alpona(84, '#F4A9BF', 2)), at(146, 26, alpona(84, '#F4A9BF', 2)), at(120, 25, feet(.8, '#FFF1E0'))); a.save(OUT + 'divider.svg')
