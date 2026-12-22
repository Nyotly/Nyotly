"""Picnic (picnic-gathering-001): a tartan blanket folded on the grass; the corner is pulled down and the picnic lands on it."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/picnic-gathering-001/assets/')
CX, CY, HW, HH = 200, 468, 187, 216
def tartan(a, s=46): return a.tile(s, s, rect(0, 0, s, s, '#C8281F') + rect(0, 0, s * .46, s, '#FFF4DC', o=.78) + rect(0, 0, s, s * .46, '#FFF4DC', o=.78) + rect(s * .7, 0, 2.6, s, '#1E2F5C') + rect(0, s * .7, s, 2.6, '#1E2F5C') + rect(s * .2, 0, 1.6, s, '#E9A11F') + rect(0, s * .2, s, 1.6, '#E9A11F'))
def daisy(a, r=7): return a.sym(ring(9, 0, petal(r, r * .3, '#FFFFFF')) + circ(0, 0, r * .3, '#FFC928'))
def tuft(a, c='#5DAE4C'): return a.sym(line('M0 0Q-2 -8 -7 -12M0 0V-15M0 0Q2 -8 7 -12', c, 1.8))
def clover(a): return a.sym(ring(3, 0, path('M0 0C-6 -3 -6 -10 0 -8C6 -10 6 -3 0 0Z', '#66B552')) + line('M0 0q1 4 -1 7', '#66B552', 1.2))
def meadow(a, W, H, n):
    q = a.rng; a.add(rect(0, 0, W, H, a.lin('#2F8A47', '#38954A', '#2A7C43')))
    a.add(*(ell(q.uniform(0, W), q.uniform(0, H), q.uniform(30, 90), q.uniform(16, 50), ('#4BA653', '#1F6B3B')[i % 2], o=.22) for i in range(n // 6)))
    for i in range(n):
        x, y = q.uniform(0, W), q.uniform(0, H)
        if i % 5 == 3 and 50 < y < 240 and 40 < x < 360: continue   # keep the name's grass quiet
        a.add(at(x, y, (tuft(a), clover(a), tuft(a, '#1F6B3B'), daisy(a, 6), tuft(a))[i % 5], s=round(q.uniform(.7, 1.2), 2), ))
def mango(a, w=26): return ell(3, 5, w * .92, w * .74, '#2a0d08', o=.28) + path(f'M{-w} {w*.1}C{-w} {-w*.7} {-w*.1} {-w*.86} {w*.5} {-w*.6}C{w*1.1} {-w*.3} {w*1.12} {w*.3} {w*.5} {w*.6}C{0} {w*.9} {-w} {w*.8} {-w} {w*.1}Z', a.rad('#FFE16B', '#FFB01F', ('#EE6A24', 1), cx=.62, cy=.62, r=.8)) + ell(-w * .3, -w * .32, w * .3, w * .12, '#fff', o=.45, t='rotate(-22)') + line(f'M{w*.86} {-w*.34}l{w*.26} {-w*.22}', '#6B4423', 2.6)
def cheek(a, w=30):   # a mango half cut in cubes
    o = ell(3, 5, w, w * .72, '#2a0d08', o=.28) + ell(0, 0, w, w * .72, '#E8842A') + ell(0, 0, w * .9, w * .62, '#C96A14')
    for i in range(-3, 4):
        for j in range(-2, 3):
            x, y = i * w * .25, j * w * .24
            if (x / (w * .84)) ** 2 + (y / (w * .56)) ** 2 < 1: o += rect(x - w * .105, y - w * .1, w * .21, w * .2, '#FFC22E', 2) + rect(x - w * .08, y - w * .08, w * .12, w * .06, '#FFE58C', 1)
    return o
def plate(a, r, art, c='#FFFFFF'): return ell(4, 7, r, r, '#2a0d08', o=.3) + circ(0, 0, r, c) + circ(0, 0, r * .9, a.rad('#FFFFFF', '#DDE7EA')) + circ(0, 0, r * .72, '#F7FBFB', stroke='#9FC3CB', sw=1.4) + art
def sandwich(): return path('M-15 11L0 -14L15 11Z', '#D9A05B', join='round', stroke='#D9A05B', sw=4) + path('M-15 7L0 -18L15 7Z', '#FFF1D2', stroke='#E8C48E', sw=2, join='round') + line('M-12 13H12', '#3E8E41', 3) + line('M-9 15.5H9', '#E5383B', 2)
def tiffin(a, r=33): m = a.lin('#8E9AA0', '#F7FAFA', '#A9B5BA', '#EDF2F3', a=35); return ell(4, 8, r, r, '#2a0d08', o=.32) + circ(0, 0, r, m) + circ(0, 0, r * .8, a.lin('#EDF2F3', '#9AA7AD', a=35)) + circ(0, 0, r * .6, m) + rect(-r * 1.12, -4, r * 2.24, 8, m, 4, stroke='#7C898F', sw=.8) + circ(0, 0, r * .17, '#7C898F') + circ(-1, -1, r * .1, '#fff')
def weave(a, c=('#C98B4A', '#A4662A', '#E3B277')): return a.tile(16, 12, rect(0, 0, 16, 12, c[1]) + rect(0, .8, 7.4, 4.6, c[0], 2) + rect(8, 6.8, 7.4, 4.6, c[0], 2) + rect(1, 1.4, 5, 1.2, c[2], .6) + rect(9, 7.4, 5, 1.2, c[2], .6) + rect(8.4, 0, 3, 6, '#8A5222') + rect(.4, 6, 3, 6, '#8A5222'))
def basket_top(a): return rect(-56, -34, 118, 84, '#2a0d08', 20, o=.32) + rect(-60, -42, 120, 84, weave(a), 20) + rect(-60, -42, 120, 84, 'none', 20, stroke='#8A5222', sw=3) + rect(-49, -32, 98, 64, '#5B3214', 13) + rect(-46, -29, 60, 58, '#FFF4DC', 8) + path('M-46 -29L14 29M-46 0L-16 29M-16 -29L14 0', stroke='#2F8A47', sw=5, so=.7) + at(30, -10, mango(a, 15), r=70) + at(31, 14, mango(a, 14), r=100) + at(-24, -6, rect(-22, -9, 44, 18, a.lin('#E8B269', '#B87430'), 9) + line('M-12 -5l5 10M-2 -5l5 10M8 -5l5 10', '#FFE5B8', 2), r=-24) + path('M-6 -46Q0 0 -6 46H6Q12 0 6 -46Z', a.lin('#8A5222', '#E3B277', '#8A5222', a=0))
def jar(a): return ell(4, 8, 26, 26, '#2a0d08', o=.3) + circ(0, 0, 26, '#EAF6F1') + circ(0, 0, 22, a.rad('#FFF7B0', '#F1DD62')) + circ(-5, 3, 11, '#FFFBE0', stroke='#E5B81F', sw=2.6) + ring(6, 0, line('M0 -2V-8', '#E5C84A', 1), 0, 0).replace('<g', '<g', 1) + at(8, -8, leaf(14, 4), r=40) + at(8, -8, leaf(12, 4), r=100) + rect(4, -34, 5, 40, '#E5383B', 2.5)
def cards(a):
    def c(col, s): return rect(-13, -19, 26, 38, '#FFFFFF', 4, stroke='#B9B4A6', sw=.8) + (path('M0 8C-14 -2 -8 -10 0 -4C8 -10 14 -2 0 8Z', col) if s else path('M0 -10L8 0L0 10L-8 0Z', col))
    return at(-17, 4, c('#C8281F', 0), r=-24) + at(0, 0, c('#C8281F', 1), r=-4) + at(17, 5, c('#1E2F5C', 0), r=18)
def racket(a, l=170, c='#1E6FB8'):
    r = l * .19; net = a.tile(7, 7, line('M0 0H7M0 0V7', '#F4F7F2', 1)); return at(0, 0, ell(5, -l * .5 + 6, r, r * 1.25, '#0d3a1c', o=.25) + ell(0, -l * .5 - r * .2, r, r * 1.25, net) + ell(0, -l * .5 - r * .2, r, r * 1.25, 'none', stroke=c, sw=5) + ell(-1, -l * .5 - r * .2, r, r * 1.25, 'none', stroke='#fff', sw=1, so=.5) + rect(-2.2, -l * .5 + r * .9, 4.4, l * .43, '#DDE3E8', 2) + rect(-5, l * .08, 10, l * .32, '#1E2F5C', 4) + ''.join(line(f'M-5 {l*.1+i*8:.0f}l10 5', '#5E76B5', 1.3) for i in range(6)))
def shuttle(a, s=1): return at(0, 0, ''.join(path(f'M{x*.35} 0L{x} -30Q{x+3.5} -35 {x+6} -29L{x*.35+3} 0Z', '#FFFFFF', stroke='#AFC3B4', sw=.8) for x in (-19, -11, -3, 5, 13)) + line('M-11 -14Q0 -9 14 -14M-15 -22Q0 -17 18 -22', '#AFC3B4', 1) + path('M-8 0H11Q12 13 1.5 14Q-9 13 -8 0Z', '#F3E6CB', stroke='#CDB88D', sw=.8) + rect(-8.4, -2, 20, 4, '#C8281F', 1), s=s)
def sandal(a, c): return at(4, 5, path('M-13 -26C-13 -40 13 -40 13 -22C13 -8 9 0 11 16C12 34 -12 34 -11 16C-9 0 -13 -8 -13 -26Z', '#0d3a1c', o=.35)) + path('M-13 -26C-13 -40 13 -40 13 -22C13 -8 9 0 11 16C12 34 -12 34 -11 16C-9 0 -13 -8 -13 -26Z', '#D9A05B', stroke='#A4662A', sw=1.4) + path('M-14 -10Q-8 -24 0 -26Q8 -24 13.6 -8', 'none', stroke=c, sw=6, cap='round') + circ(0, -26, 3, c)
def mbranch(a):   # mango leaves reaching in from the corner at (0,0)
    o = line('M-10 -10Q50 14 118 26M30 6Q48 40 60 62', '#6B4423', 5); return o + ''.join(at(x, y, leaf(54, 10, '#3FA04C', '#1F6B3B'), r=r) for x, y, r in ((30, 6, 150), (56, 14, 60), (56, 14, 165), (84, 20, 75), (84, 20, 150), (116, 26, 100), (116, 26, 135), (60, 62, 160), (60, 62, 205), (48, 38, 120), (16, 0, 190)))
T1 = f'M{CX-HW} {CY}L{CX} {CY-HH}L{CX+HW} {CY}Z'; T2 = f'M{CX-HW} {CY}L{CX} {CY+HH}L{CX+HW} {CY}Z'
def fringe(sgn):   # tassels along the two edges of one half
    o = ''
    for s in (-1, 1): o += ''.join(line(f'M{CX+s*HW*(1-t):.1f} {CY+sgn*HH*t:.1f}l{s*5} {sgn*5}', '#FFF4DC', 2.2) for t in [i / 24 for i in range(1, 25)])
    return o
a = Art(400, 820); meadow(a, 400, 820, 150); f = tartan(a)
rot = lambda d, extra='': f'<g clip-path="{a.clip(path(d, "#000"))}"><g transform="rotate(49 {CX} {CY})">{rect(CX-330, CY-330, 660, 660, f)}</g>{extra}</g>'
a.add(at(0, 9, path(T1, '#0d3a1c', o=.35)), fringe(-1), rot(T1), path(f'M{CX-HW+14} {CY-2}L{CX} {CY-HH+16}L{CX+HW-14} {CY-2}', 'none', stroke='#8E1712', sw=2, dash='6 5', so=.8))
a.add(g('pgFace', at(4, 10, path(T2, '#0d3a1c', o=.35)), fringe(1), rot(T2), path(f'M{CX-HW+14} {CY+2}L{CX} {CY+HH-16}L{CX+HW-14} {CY+2}', 'none', stroke='#8E1712', sw=2, dash='6 5', so=.8), svg_origin=True))
a.add(g('pgUnder', at(0, 6, path(T1, '#3b0a06', o=.35)), path(T1, a.lin('#F7C04A', '#E79C22')), path(f'M{CX-HW+14} {CY-6}L{CX} {CY-HH+17}L{CX+HW-14} {CY-6}', 'none', stroke='#A8620C', sw=2, dash='6 5'), *(at(CX + x, y, ring(5, 0, petal(8, 3.4, '#C8281F')) + circ(0, 0, 2, '#FFF4DC')) for x, y in ((0, 330), (-54, 392), (54, 392), (0, 400), (-108, 436), (108, 436), (0, 442), (-54, 440), (54, 440))),
    path(f'M{CX-34} {CY-HH+40}L{CX} {CY-HH}L{CX+34} {CY-HH+40}Q{CX} {CY-HH+26} {CX-34} {CY-HH+40}Z', '#C8281F'), at(CX, CY - HH - 2, ring(7, 0, line('M0 0V-13', '#FFF4DC', 2.6), 60, 90)) + circ(CX, CY - HH, 5.5, '#FFF4DC', stroke='#C8281F', sw=2), svg_origin=True))
a.add(line(f'M{CX-HW} {CY}H{CX+HW}', '#5d0e0a', 1.6, o=.45))
IT = [((200, 372), basket_top(a), 1.05), ((108, 456), plate(a, 40, at(-6, -10, cheek(a, 22), r=-14) + at(6, 14, cheek(a, 22), r=8), '#2A7C9E'), 1), ((286, 440), mango(a, 22), 1), ((262, 474), mango(a, 21), 1), ((316, 474), mango(a, 19), 1), ((196, 500), cards(a), 1), ((268, 540), jar(a), 1), ((138, 546), tiffin(a, 31), 1), ((202, 604), plate(a, 41, at(-15, 6, sandwich(), s=.9, r=-12) + at(14, 9, sandwich(), s=.9, r=14) + at(0, -13, sandwich(), s=.9), '#2F8A47'), 1)]
a.add(at(66, 632, racket(a, 160), r=-42), at(108, 706, shuttle(a, .9), r=30), at(324, 650, sandal(a, '#C8281F'), r=24), at(360, 632, sandal(a, '#C8281F'), r=34))
a.add(*(g(f'pgIt i{i}', at(*p, art, s=s)) for i, (p, art, s) in enumerate(IT)))
a.add(at(0, 0, mbranch(a)), at(400, 0, mbranch(a), sx=-1), g('pgFly', at(300, 262, ''.join(at(0, 0, path('M1 0C4 -20 26 -24 25 -10C24 0 10 3 1 0Z', '#FFB52E', stroke='#8A3D16', sw=1.4) + path('M1 1C10 1 20 8 15 16C10 21 3 12 1 1Z', '#FFD84D', stroke='#8A3D16', sw=1.4) + circ(18, -12, 2.4, '#8A3D16'), sx=k) for k in (-1, 1)) + ell(0, 1, 1.8, 9, '#3A1C0C'), r=24)))
a.save(OUT + 'scene.svg')

# cover: the same picnic at eye level, under the mango tree by the sea
def basket(a, w=170): return shadow(w * .56, 12, .35, '#0d3a1c') + path(f'M{-w*.42} {-w*.44}C{-w*.4} {-w*1.12} {w*.4} {-w*1.12} {w*.42} {-w*.44}', 'none', stroke='#8A5222', sw=13) + path(f'M{-w*.42} {-w*.44}C{-w*.4} {-w*1.12} {w*.4} {-w*1.12} {w*.42} {-w*.44}', 'none', stroke='#D79C5A', sw=6, dash='10 5') + ''.join(at(x * w, y * w, mango(a, w * .15), r=r) for x, y, r in ((-.3, -.5, -20), (.02, -.55, 14), (.3, -.5, 40))) + path(f'M{-w*.5} {-w*.46}H{w*.5}L{w*.42} {-w*.04}Q{w*.41} 0 {w*.36} 0H{-w*.36}Q{-w*.41} 0 {-w*.42} {-w*.04}Z', weave(a)) + rect(-w * .53, -w * .5, w * 1.06, w * .09, a.lin('#E3B277', '#A4662A'), 7)
def hangmango(a, l=34): return line(f'M0 0Q3 {l*.5} 0 {l}', '#6B4423', 2) + at(0, l + 20, mango(a, 21), r=-80)
a = Art(400, 480); a.add(rect(0, 0, 400, 330, a.lin('#BDEBF0', '#EAF8EC', '#FFF4CF')), at(300, 120, sun(a, 24, ('#FFF7D0', '#FFD84D'))), rect(0, 238, 400, 40, a.lin('#3FA9BF', '#8AD6D6')), line('M20 252H90M150 260H240M280 248H352', '#fff', 2, o=.6))
a.add(at(28, 262, palm(a, 130)), at(76, 262, palm(a, 96)), at(374, 262, palm(a, 118)), rect(0, 256, 400, 18, '#F3DDA6'), path('M0 272Q100 254 220 266T400 262V480H0Z', a.lin('#57B150', '#2F8A47')))
a.add(*(at(x, y, z, s=s) for x, y, z, s in ((30, 312, tuft(a, '#7CCB5C'), 1.4), (372, 300, tuft(a, '#7CCB5C'), 1.4), (60, 292, daisy(a), 1), (346, 318, daisy(a), 1.1), (16, 350, daisy(a), 1.2), (386, 352, daisy(a), 1), (310, 286, daisy(a), .8), (120, 286, tuft(a, '#7CCB5C'), 1))))
bd = 'M58 318L342 318L436 440H-36Z'; a.add(path('M58 324L342 324L442 452H-42Z', '#0d3a1c', o=.3), f'<g clip-path="{a.clip(path(bd, "#000"))}"><g transform="translate(200 318) scale(1 .62)">' + ''.join(path(f'M{x*24} 0h12L{(x*24+12)*1.68:.1f} 200H{x*24*1.68:.1f}Z', '#C8281F' if 1 else '') for x in range(-8, 9)) + '</g></g>')
a.body.insert(-1, path(bd, '#FFF4DC')); a.add(f'<g clip-path="{a.clip(path(bd, "#000"))}">' + ''.join(rect(-40, y, 480, h, '#C8281F', o=.62) for y, h in ((322, 8), (339, 10), (360, 12), (384, 14), (412, 17))) + ''.join(rect(-40, y, 480, 1.6, '#1E2F5C') for y in (334, 354, 378, 405, 435)) + '</g>')
a.add(at(292, 366, racket(a, 190, '#1E6FB8'), r=24), at(190, 384, basket(a, 168)), at(320, 400, shuttle(a, 1), r=-118))
a.add(at(66, 398, shadow(26, 6, .3) + rect(-21, -78, 42, 78, a.lin('#8E9AA0', '#F7FAFA', '#A9B5BA', a=0), 6) + ''.join(rect(-23, y, 46, 4, '#7C898F', 2) for y in (-54, -29)) + path('M-25 -8V-84Q0 -104 25 -84V-8', 'none', stroke='#7C898F', sw=4)))
a.add(rect(0, 430, 400, 50, a.lin(('#25733A', 0, 0), ('#25733A', .6, 1), ('#25733A', 1, 1))))
a.add(at(0, 0, mbranch(a), s=1.15), at(400, 0, mbranch(a), s=1.15, sx=-1), at(134, 28, hangmango(a, 24)), at(270, 26, hangmango(a, 34)), at(176, 6, leaf(60, 11, '#3FA04C', '#1F6B3B'), r=170), at(210, -6, leaf(60, 11, '#3FA04C', '#1F6B3B'), r=192), at(200, -8, leaf(60, 11, '#4BB05A', '#1F6B3B'), r=140), at(236, -4, leaf(58, 11, '#4BB05A', '#1F6B3B'), r=215))
a.save(OUT + 'cover.svg')
a = Art(240, 60); a.add(path('M58 44Q124 -8 186 30', 'none', stroke='#1F5B33', sw=2, dash='2 7', cap='round'), at(30, 48, racket(a, 66), r=48), at(200, 36, shuttle(a, .55), r=-60)); a.save(OUT + 'divider.svg')
