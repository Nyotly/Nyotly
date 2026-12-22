"""Gender reveal after the birth (gender-reveal-001): lift the lid of a two-colour box; balloons in both colours float out and the answer stays secret."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/gender-reveal-001/assets/')
Y, M, INK = ('#FFE169', '#F5B400'), ('#A9EBCB', '#35B58A'), '#17403D'
def qmark(s, c, w=None): return line(f'M{-s*.42} {-s*.42}C{-s*.42} {-s*1.05} {s*.5} {-s*1.05} {s*.46} {-s*.45}C{s*.44} {-s*.08} 0 {-s*.06} 0 {s*.3}', c, w or s * .26) + circ(0, s * .74, s * .16, c)
def bootee(c, d, sole='#FFFDF4'):   # one knitted bootee, toe to the right, sole on y = 0
    rib = ''.join(line(f'M{-20+i*5.4:.1f} -45V-31', d, 1.4, o=.6) for i in range(7))
    return path('M-24 -30C-26 -14 -26 -4 -20 -3H34C44 -4 43 -20 30 -25C20 -29 13 -26 11 -32Z', c) + rect(-26, -47, 39, 18, c, 6) + rib + line('M-22 -3H36', sole, 6) + line('M-16 -14q5 5 10 0t10 0t10 0t10 0', d, 1.6, o=.7) + line('M-25 -28H12', sole, 2.6) + path('M10 -28C18 -42 30 -36 12 -27C28 -20 18 -12 10 -27Z', sole)
def rattle(c, d): return rect(-3.4, 14, 6.8, 38, '#FFFDF4', 3.4) + circ(0, 56, 9, 'none', stroke=d, sw=5) + circ(0, 0, 21, c) + path('M-21 0A21 21 0 0 1 21 0Z', d, o=.55) + line('M-21 0H21', '#FFFDF4', 3.4) + ''.join(circ(x, -9, 2.4, '#FFFDF4') for x in (-9, 0, 9)) + ell(-8, -13, 3, 5, '#fff', o=.5, t='rotate(35 -8 -13)')
def sunface(r): return ring(12, r * 1.13, path(f'M{-r*.15} 0Q0 {-r*.52} {r*.15} 0Z', '#F5B400')) + circ(0, 0, r, '#FFD84A') + face(r)
def face(r): return ''.join(line(f'M{x*r-r*.12} {r*.02}q{r*.12} {r*.13} {r*.24} 0', INK, r * .06) + circ(x * r * 1.5, r * .26, r * .11, '#FF9E7A', o=.7) for x in (-.36, .36)) + line(f'M{-r*.16} {r*.28}q{r*.16} {r*.16} {r*.32} 0', INK, r * .06)
def moonface(r): return circ(0, 0, r, '#FFFDF4') + circ(-r * .5, -r * .56, r * .13, '#D7F1E4') + circ(r * .42, -r * .5, r * .18, '#D7F1E4') + circ(r * .6, r * .5, r * .1, '#D7F1E4') + face(r)
def backdrop(a, H, split, floor):   # left half sunshine, right half mint; soft shapes in each
    a.add(rect(0, 0, 400, H, '#FFE88C'), path(f'M{split+26} 0H400V{H}H{split-26}Z', '#BDEFD7'))
    a.add(ell(40, floor + 6, 150, 74, '#FFDB5E'), ell(150, floor + 16, 110, 52, '#FFD13B'), path(f'M{split-3} {floor+30}V{floor-28}Q300 {floor-60} 400 {floor-26}V{floor+30}Z', '#93DEBD'), path(f'M{split-3} {floor+30}V{floor-6}Q330 {floor-30} 400 {floor-2}V{floor+30}Z', '#76CFA9'))
    a.add(rect(0, floor, split, H - floor, '#F9BE1F'), rect(split, floor, 400 - split, H - floor, '#45B88F'), rect(0, floor, 400, 3, '#fff', o=.45))
def balloons(a, spots):
    for i, (x, y, r, c, q) in enumerate(spots): yield g(f'bl l{i}', at(x, y, balloon(a, r, c, 92) + (qmark(r * .42, '#FFFDF4') if q else ''))) 
def scene():
    a = Art(); backdrop(a, 820, 200, 560); a.add(at(64, 258, g('idle', sunface(27))), at(338, 262, g('idle i2', moonface(27))))
    for x, y, s in ((120, 330, .7), (290, 352, .8), (28, 392, .7), (376, 420, .7)): a.add(at(x, y, cloud(92, '#fff', .82), s=s))
    # line of tiny clothes? kept low and small: bunting of both colours behind the box
    a.add(line('M0 452Q100 486 200 470T400 446', '#17403D', 1.4), *(at(x, y, path('M-11 0H11L0 21Z', c)) for x, y, c in ((24, 460, '#FFFDF4'), (60, 469, '#F5823A'), (100, 475, '#FFFDF4'), (300, 459, '#FFFDF4'), (340, 456, '#7B5BB5'), (378, 450, '#FFFDF4'))))
    a.add(at(200, 700, ell(0, 0, 150, 24, '#17403D', o=.22)))
    # inside of the box
    a.add(path('M82 520H318V560H82Z', '#0F2F2D'), g('beam', path('M100 540L20 150H380L300 540Z', a.lin(('#FFFFFF', 0, 0), ('#FFFBE0', .55, .5), ('#FFFFFF', 1, .95)))))
    P = ('#FFB26B', '#F0762B'); V = ('#C6A8F0', '#7B5BB5'); W = ('#FFFFFF', '#E9E3CF')
    S = [(118, 400, 40, Y, 1), (282, 396, 40, M, 1), (200, 372, 46, W, 0), (66, 330, 30, M, 0), (334, 326, 30, Y, 0), (158, 300, 27, P, 0), (246, 296, 27, V, 0), (200, 452, 32, P, 0), (150, 472, 26, M, 0), (250, 474, 26, Y, 0)]
    a.add(*balloons(a, S))
    # box: one side sunshine, one side mint, joined down the middle by the ribbon
    dots = lambda c: a.tile(26, 26, circ(6, 6, 2.6, c, o=.85) + circ(19, 19, 2.6, c, o=.85))
    a.add(rect(78, 540, 122, 160, a.lin('#FFD23F', '#F2AC0C', a=20)), rect(200, 540, 122, 160, a.lin('#5CCBA3', '#2F9F79', a=160)), rect(78, 540, 122, 160, dots('#FFF0AE')), rect(200, 540, 122, 160, dots('#B8F0D8')), rect(78, 540, 244, 12, '#17403D', o=.16))
    a.add(rect(186, 540, 28, 160, '#F0762B'), rect(190, 540, 3, 160, '#FFD0A6', o=.8), at(134, 628, circ(0, 0, 33, '#FFFDF4') + qmark(20, '#F0762B')), at(266, 628, circ(0, 0, 33, '#FFFDF4') + qmark(20, '#7B5BB5')))
    # lid
    bow = ''.join(path(f'M0 0C{s*18} -52 {s*74} -50 {s*62} -16Q{s*40} 6 0 0Z', '#F0762B') + path(f'M{s*12} -8C{s*26} -34 {s*54} -36 {s*52} -18Q{s*36} -4 {s*12} -8Z', '#B94A10') + path(f'M0 0Q{s*20} 10 {s*40} 30L{s*24} 30L{s*18} 38Q{s*4} 14 0 0Z', '#F0762B') for s in (-1, 1)) + ell(0, -4, 13, 11, '#FF9A50')
    a.add(g('lid', rect(66, 502, 134, 44, '#FFDD5C', 6), rect(200, 502, 134, 44, '#6FD6B0', 6), rect(66, 536, 268, 10, '#17403D', 4, o=.14), rect(66, 502, 268, 9, '#fff', 5, o=.4), rect(184, 502, 32, 44, '#F0762B'), at(200, 502, bow)))
    a.add(at(54, 716, bootee('#FFFDF4', '#F0762B', '#FFE88C'), s=.86), at(100, 734, bootee('#FFFDF4', '#F0762B', '#FFE88C'), s=.86), at(338, 690, rattle('#C6A8F0', '#7B5BB5'), r=52, s=.95))
    a.save(OUT + 'scene.svg')
def cover():   # the balloons are out; the box is open and still will not tell
    a = Art(400, 480, 5); backdrop(a, 480, 200, 372)
    a.add(at(52, 64, sunface(25)), at(350, 66, moonface(25)), at(112, 120, cloud(92, '#fff', .8), s=.7), at(300, 138, cloud(92, '#fff', .8), s=.7))
    for x, y, r, c, q in ((200, 74, 30, ('#FFFFFF', '#E9E3CF'), 0), (132, 128, 34, M, 1), (268, 124, 34, Y, 1), (70, 190, 26, ('#FFB26B', '#F0762B'), 0), (332, 194, 26, ('#C6A8F0', '#7B5BB5'), 0), (200, 176, 38, ('#FFB26B', '#F0762B'), 0), (142, 226, 26, Y, 0), (258, 226, 26, M, 0)): a.add(at(x, y, balloon(a, r, c, 80) + (qmark(r * .42, '#FFFDF4') if q else '')))
    a.add(ell(200, 398, 118, 15, INK, o=.2), path('M122 296H278V318H122Z', '#0F2F2D'), rect(118, 304, 82, 92, a.lin('#FFD23F', '#F2AC0C', a=20)), rect(200, 304, 82, 92, a.lin('#5CCBA3', '#2F9F79', a=160)), rect(190, 304, 20, 92, '#F0762B'), at(156, 354, circ(0, 0, 22, '#FFFDF4') + qmark(13.5, '#F0762B')), at(244, 354, circ(0, 0, 22, '#FFFDF4') + qmark(13.5, '#7B5BB5')))
    a.add(at(338, 384, rect(-46, -13, 92, 15, '#6FD6B0', 3) + rect(-46, -13, 46, 15, '#FFDD5C', 3) + rect(-7, -13, 14, 15, '#F0762B'), r=-13), at(40, 402, bootee('#FFFDF4', '#F0762B', '#FFE88C'), s=.72), at(82, 408, bootee('#FFFDF4', '#F0762B', '#FFE88C'), s=.72), confetti(a, 34, 400, 300, ('#F0762B', '#7B5BB5', '#FFFDF4')))
    a.save(OUT + 'cover.svg')
scene(); cover()
a = Art(200, 44); a.add(line('M8 30H62M138 30H192', INK, 2, dash='.1 7'), at(84, 36, bootee('#FFD23F', '#B97A00', '#17403D'), s=.62, sx=-1), at(118, 36, bootee('#5CCBA3', '#1E7A5B', '#17403D'), s=.62)); a.save(OUT + 'divider.svg')
