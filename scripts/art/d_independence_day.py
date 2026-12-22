"""Independence Day (independence-day-001): the guest pulls the string and a paper kite climbs over the rooftops, as on every 15 August; doves lift off.
Print-poster style, flat inks. No National Flag, chakra or emblem is drawn anywhere; the pole in the courtyard is empty and dressed with a garland."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/independence-day-001/assets/')
GRN, NAV, PAPER = '#1F7A4A', '#0A0A7A', '#FBF8F1'
def dots(a, c, s=8, r=1.7): return a.tile(s, s, circ(s / 4, s / 4, r, c) + circ(s * .75, s * .75, r, c))
def block(a, x, y, w, h, c, lt, cols=4, rows=6):   # apartment house with balconies
    o = rect(x, y, w, h, c) + rect(x - 4, y - 6, w + 8, 7, c) + rect(x + w * .3, y - 24, w * .2, 20, c) + ell(x + w * .7, y - 14, w * .09, 9, c); cw, rh = w / cols, h / rows
    for i in range(cols):
        for j in range(rows): xx, yy = x + i * cw + cw * .18, y + j * rh + rh * .2; o += rect(xx, yy, cw * .64, rh * .42, lt, o=1 if (i * 3 + j * 5) % 4 else .55) + (rect(xx - 3, yy + rh * .42, cw * .64 + 6, rh * .17, lt) + ''.join(rect(xx - 1 + k * (cw * .64 + 2) / 5, yy + rh * .46, 1.4, rh * .11, c) for k in range(1, 5)) if (i + j) % 3 == 0 else '')
    return o
def peepal(a, h, c, dk): return path(f'M{-h*.045} 0Q{-h*.02} {-h*.3} {-h*.05} {-h*.5}H{h*.04}Q{h*.02} {-h*.3} {h*.05} 0Z', '#5A3A28') + ''.join(circ(x * h, y * h, q * h, c) for x, y, q in ((0, -.62, .27), (-.24, -.56, .19), (.24, -.55, .2), (-.12, -.8, .2), (.15, -.8, .19))) + ''.join(circ(x * h, y * h, q * h, dots(a, dk)) for x, y, q in ((.08, -.52, .24), (.26, -.5, .17)))
def patang(a, s, c, c2, r=0): return at(0, 0, path(f'M0 {-s}L{s*.86} 0L0 {s}L{-s*.86} 0Z', c) + path(f'M0 {-s}L{s*.86} 0H{-s*.86}Z', c2) + line(f'M0 {-s}V{s}M{-s*.86} 0Q0 {-s*.8} {s*.86} 0', NAV, 1.1) + path(f'M0 {s}L{-s*.2} {s*1.34}H{s*.2}Z', c2), r=r)
def chair(a): return a.sym(path('M-13 0L-11-22H11L13 0H9L8-9H-8L-9 0Z', '#1C2A9C') + path('M-12-22L-10-48Q0-52 10-48L12-22Z', '#2B3BC2') + ''.join(line(f'M{x}-26L{x*.86}-45', '#1C2A9C', 1.8) for x in (-6, 0, 6)))
def pot(a, w=30): return path(f'M{-w*.5} {-w*.7}H{w*.5}L{w*.36} 0H{-w*.36}Z', '#D8551C') + rect(-w * .56, -w * .82, w * 1.12, w * .2, '#EE6A2A', 2) + ''.join(at(x * w, -w * .8, leaf(w * .7, w * .13, '#2C8F56', GRN), r=d) for x, d in ((-.2, -40), (.2, 40), (0, -12), (.05, 16))) + ''.join(at(x * w, y * w, marigold(a, w * .19)) for x, y in ((-.36, -1.24), (.34, -1.26), (0, -1.5), (-.08, -1.08), (.22, -1)))
def horn(a): return line('M0 0V-92M0-30L-18 0M0-30L18 0', NAV, 4) + path('M-6-104L-40-122Q-46-100-40-78L-6-94Z', '#8C96C8') + ell(-41, -100, 6, 23, '#C7CEE8', stroke=NAV, sw=2) + rect(-8, -106, 20, 14, NAV, 3)
def mala(a, y=0, sag=16):   # marigold and jasmine string
    return line(f'M-4 {y}Q200 {y+sag*2} 404 {y}', '#5A7A3A', 1.6) + garland(a, 0, y, 400, y, sag, 34, lambda i: marigold(a, 8) if i % 3 == 0 else at(0, 0, jasmine(a, 7), r=i * 31)) + ''.join(at(x, y + sag * 4 * (x / 400) * (1 - x / 400) + 6, string_of(a, 26, 9, jasmine(a, 5)) + at(0, 36, marigold(a, 7))) for x in (47, 118, 200, 282, 353))
def bigkite(a, s=92):   # tissue-paper kite: navy, saffron and rose, bamboo spars, paper tail
    w = s * .88
    return path(f'M0 {-s}L{w} 0L0 {s}L{-w} 0Z', '#1C2A9C') + path(f'M0 {-s}L{w} 0L{w*.5} {s*.5}Z', '#FF8A3D') + path(f'M0 {-s}L{-w} 0L{-w*.5} {s*.5}Z', '#FFB56B') + path(f'M0 {-s*.62}L{w*.42} 0L0 {s*.62}L{-w*.42} 0Z', '#F7F1E4') + circ(0, 0, w * .25, '#E84A6F') + path(f'M0 0L{w} 0L0 {s}Z', dots(a, '#0B1450', 8, 1.2), o=.35) + line(f'M0 {-s}V{s}M{-w} 0Q0 {-s*.84} {w} 0', '#4A3A2A', 2.2) + path(f'M0 {s*.9}L{-s*.2} {s*1.3}H{s*.2}Z', '#E84A6F') + ''.join(line(f'M{x} {s*1.3}q{x*.3-2} 12 0 24', c, 3) for x, c in ((-10, '#FF8A3D'), (0, '#1C2A9C'), (10, '#E84A6F')))
def dove(a, w=40): return a.sym(path(f'M{-w*.5} {w*.1}Q{-w*.2} {-w*.02} 0 {-w*.02}Q{w*.2} {-w*.06} {w*.34} {-w*.12}A{w*.09} {w*.09} 0 0 1 {w*.48} {-w*.06}L{w*.56} {-w*.01}L{w*.46} {w*.03}Q{w*.3} {w*.2} 0 {w*.17}Q{-w*.2} {w*.16} {-w*.54} {w*.24}Z', '#FFFFFF', stroke=NAV, sw=1.3) + path(f'M{w*.16} 0Q{-w*.02} {-w*.5} {-w*.3} {-w*.56}Q{-w*.32} {-w*.2} {-w*.1} {w*.04}Z', '#FFFFFF', stroke=NAV, sw=1.3) + path(f'M{w*.2} {-w*.02}Q{w*.2} {-w*.44} {w*.02} {-w*.6}Q{-w*.08} {-w*.24} {w*.04} {w*.04}Z', '#E3E8F6', stroke=NAV, sw=1.3) + circ(w * .42, -w * .07, w * .022, NAV) + line(f'M{w*.54} 0l{w*.1} {w*.05}', '#3D9A63', 1.6))
def firki(a): return line('M-36 0H36', '#7A4A24', 7) + rect(-19, -17, 38, 34, '#E84A6F', 3) + ''.join(line(f'M{x}-16V16', '#FF9BB2', 1.5) for x in range(-15, 18, 5)) + ''.join(ell(x, 0, 6, 23, '#FFC24A', stroke='#A8661A', sw=2) for x in (-21, 21))
def laddus(a, w=92): return shadow(w * .5) + path(f'M{-w*.44} {-w*.22}L{-w*.38} {-w*.62}H{w*.38}L{w*.44} {-w*.22}Z', '#F7F1E4', stroke='#C9BFA8', sw=1) + ''.join(at(x * w, y * w, circ(0, 0, w * .1, '#F39A1E') + circ(-w * .025, -w * .03, w * .055, '#FFC24A') + circ(w * .03, w * .02, w * .012, '#A85A08')) for x, y in ((-.3, -.3), (-.1, -.3), (.1, -.3), (.3, -.3), (-.2, -.42), (0, -.42), (.2, -.42))) + rect(-w * .46, -w * .26, w * .92, w * .26, '#1C2A9C', 3) + ''.join(at(x * w, -w * .13, a.sym(ring(6, 0, petal(w * .075, w * .026, '#FFB56B')))) for x in (-.33, -.11, .11, .33))
def plinth(a, x, y): return at(x, y, rect(-62, -14, 124, 16, '#C9CFDF') + rect(-46, -30, 92, 17, '#E6E9F2') + rect(-30, -46, 60, 17, '#fff') + rect(-62, -14, 124, 4, '#fff') + rect(-46, -30, 92, 4, '#fff') + rect(8, -42, 22, 13, dots(a, '#9AA5C8', 5, 1)))
def pole(a, x, top, base): return rect(x - 4, top, 8, base - top, a.lin('#7F8AB3', '#FFFFFF', '#5B679A', a=0)) + circ(x, top - 5, 8, '#E9A63A') + circ(x - 2, top - 7, 2.6, '#FFF0C0')
def backdrop(a, W=400, H=820, g0=664, sx=250, sy=330, sr=128):
    a.add(rect(0, 0, W, H, PAPER), circ(sx, sy, sr, '#FFD9BF'), circ(sx + 5, sy + 5, sr, dots(a, '#FFB88C', 10, 1.5)))
def bare(a, x, top, base): return pole(a, x, top, base) + ''.join(at(x + (4 if i % 2 else -4), top + 34 + i * 9, marigold(a, 6) if i % 3 == 0 else jasmine(a, 5.5)) for i in range(int((base - top - 44) / 9)))
SM = ((52, 262, 15, '#3D9A63', '#8FC7A6', -14), (356, 246, 14, '#E84A6F', '#FFB2C2', 18), (348, 440, 12, '#5C6BD0', '#C7CEE8', 24))
def scene(a):
    backdrop(a, sx=232, sy=352, sr=136); g0 = 664; a.add(mala(a, -4, 12))
    a.add(g('id-kites', *(line(f'M{x} {y+s}Q{x+(-20 if x>200 else 20)} {y+120} {x+(-14 if x>200 else 30)} {y+260}', '#9AA5C8', .8) + at(x, y, patang(a, s, c, c2, r)) for x, y, s, c, c2, r in SM)))
    a.add(block(a, 206, 488, 128, 180, '#7C89C9', '#E8ECFA', 4, 6), block(a, 318, 530, 100, 138, '#4A59B0', '#DDE3F8', 3, 5), block(a, -26, 548, 78, 120, '#7C89C9', '#E8ECFA', 3, 4), block(a, 96, 566, 96, 102, '#A6B0DC', '#F2F4FC', 4, 4))
    a.add(at(376, 674, peepal(a, 128, '#3D9A63', GRN)), at(14, 676, peepal(a, 104, '#3D9A63', GRN)))
    a.add(rect(0, g0, 400, 160, '#E9D9C2'), rect(0, g0, 400, 160, dots(a, '#D8C2A2', 9, 1.4)), ''.join(line(f'M{200+(x-200)*.8} {g0}L{200+(x-200)*1.8} 820', '#CDB693', 1.6) for x in range(-160, 600, 60)), line('M0 694H400M0 742H400', '#CDB693', 1.6))
    a.add(at(68, 704, plinth(a, 0, 0), s=.8), bare(a, 68, 388, 668), at(24, 728, pot(a, 32)), at(112, 728, pot(a, 32)))
    a.add(*(at(x, 706, chair(a), s=.72) for x in range(262, 400, 27)), at(158, 688, horn(a), s=.55), at(338, 742, laddus(a, 88)))
    kx, ky, fx, fy = 226, 352, 204, 706
    a.add(g('id-kite', at(kx, ky, bigkite(a), r=9)), g('id-str', line(f'M{fx} {fy}Q{fx+26} {(fy+ky)/2} {kx} {ky}', NAV, 1.8), svg_origin=True), at(fx, fy + 6, shadow(40, 7) + at(0, -10, firki(a))))
    a.add(*(g(f'id-dove d{i}', at(x, y, dove(a, w), sx=k)) for i, (x, y, w, k) in enumerate(((94, 330, 42, -1), (62, 384, 32, -1), (330, 372, 40, 1), (318, 300, 28, 1)))))
def cover(a):
    backdrop(a, 400, 480, sx=214, sy=184, sr=146); a.add(mala(a, -4, 10))
    for x, y, s, c, c2, r in ((52, 128, 18, '#3D9A63', '#8FC7A6', -16), (356, 296, 18, '#5C6BD0', '#C7CEE8', 22), (346, 104, 14, '#E84A6F', '#FFB2C2', 12)): a.add(line(f'M{x} {y+s}Q{x+(-24 if x>200 else 20)} {y+90} {x+(-40 if x>200 else 34)} {y+230}', '#9AA5C8', .9), at(x, y, patang(a, s, c, c2, r)))
    a.add(line('M214 196Q250 330 210 440', NAV, 1.8), at(214, 190, bigkite(a, 104), r=9))
    a.add(block(a, 228, 350, 104, 110, '#7C89C9', '#E8ECFA', 4, 4), block(a, 316, 376, 100, 90, '#4A59B0', '#DDE3F8', 3, 3), block(a, -20, 366, 90, 90, '#7C89C9', '#E8ECFA', 3, 3), block(a, 84, 392, 100, 70, '#A6B0DC', '#F2F4FC', 4, 3), at(376, 462, peepal(a, 98, '#3D9A63', GRN)), at(76, 460, peepal(a, 76, '#3D9A63', GRN)))
    a.add(rect(0, 448, 400, 32, '#E9D9C2'), rect(0, 448, 400, 32, dots(a, '#D8C2A2', 9, 1.4)), at(156, 474, pot(a, 30)), at(268, 476, laddus(a, 78)), at(28, 476, pot(a, 34)), at(84, 286, at(0, 0, dove(a, 44), sx=-1)), at(112, 344, at(0, 0, dove(a, 30), sx=-1)), at(318, 214, dove(a, 40)))
if __name__ == '__main__':
    a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg')
    a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
    a = Art(200, 40); a.add(line('M4 32H196', NAV, 2), at(22, 32, pot(a, 17)), at(58, 16, patang(a, 10, '#FF8A4A', '#1C2A9C', 14)), line('M58 28Q74 38 96 32', '#9AA5C8', 1), at(96, 16, dove(a, 24))); a.save(OUT + 'divider.svg')
