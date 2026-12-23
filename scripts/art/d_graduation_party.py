"""Graduation party (graduation-party-001): the cap waits on the books at a party table at home. Pull it up, it flies, and three polaroids of the road here pop up; the cap lands on the last one."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/graduation-party-001/assets/')
CO, C2, C3, NV, ND, NL, BU, CR, MT = '#DD4A35', '#E65C44', '#C53C29', '#1B2A52', '#101A38', '#3A4F86', '#FFC857', '#FFF6EA', '#7CC6B8'
def rays(a, W, H, cx, cy, n=18, R=1100):
    o = rect(0, 0, W, H, CO)
    for i in range(n): p, q = pt(R, i * 360 / n), pt(R, (i + .5) * 360 / n); o += path(f'M{cx} {cy}L{cx+p[0]:.0f} {cy+p[1]:.0f}L{cx+q[0]:.0f} {cy+q[1]:.0f}Z', C2)
    return o + at(cx, cy, glow(a, 320, '#FFB36B', .7))
def cap(a, w=150):   # tilted a little to the guest; its soft crown sits on (0,0)
    o = path(f'M{-w*.27} {-w*.2}C{-w*.3} {-w*.06} {-w*.27} {-w*.02} {-w*.25} 0Q0 {w*.12} {w*.25} 0C{w*.27} {-w*.02} {w*.3} {-w*.06} {w*.27} {-w*.2}Z', a.lin(ND, NL, NV, ND, a=0)) + line(f'M{-w*.255} {-w*.03}Q0 {w*.09} {w*.255} {-w*.03}', BU, w * .02)
    o += path(f'M0 {-w*.42}L{w*.56} {-w*.24}V{-w*.215}L0 {-w*.02}L{-w*.56} {-w*.215}V{-w*.24}Z', ND) + path(f'M0 {-w*.44}L{w*.56} {-w*.24}L0 {-w*.045}L{-w*.56} {-w*.24}Z', a.lin('#4B63A4', NV, '#18254A', a=60)) + path(f'M0 {-w*.41}L{w*.48} {-w*.24}L0 {-w*.075}L{-w*.48} {-w*.24}Z', 'none', stroke='#6F86C2', sw=1, dash='3 3', so=.7)
    return o + line(f'M0 {-w*.245}Q{w*.2} {-w*.27} {w*.4} {-w*.2}Q{w*.43} {-w*.1} {w*.41} {w*.03}', '#E0A02A', w * .024) + line(f'M0 {-w*.25}Q{w*.2} {-w*.275} {w*.4} {-w*.205}Q{w*.43} {-w*.1} {w*.41} {w*.03}', '#FFE08F', w * .01) + ell(0, -w * .25, w * .035, w * .02, BU) + rect(w * .385, w * .02, w * .05, w * .045, '#E0A02A', 2) + path(f'M{w*.385} {w*.06}L{w*.36} {w*.24}Q{w*.41} {w*.27} {w*.46} {w*.24}L{w*.435} {w*.06}Z', BU) + ''.join(line(f'M{w*(.395+.011*i)} {w*.07}L{w*(.375+.02*i)} {w*.24}', '#D6962A', .8) for i in range(4))
def polaroid(a, w, art, bg):   # centred on (0,0); picture area w-16 square
    s = w - 16; return rect(-w / 2 + 3, -w * .56 + 6, w, w * 1.2, '#4A120A', 3, o=.3) + rect(-w / 2, -w * .56, w, w * 1.2, a.lin('#FFFFFF', '#F7EDE0', a=70), 3) + rect(-s / 2, -w * .56 + 8, s, s, bg) + at(0, -w * .56 + 8 + s, art) + path(f'M{-s/2} {-w*.56+8}H{s*.1}L{-s*.3} {-w*.56+8+s}H{-s/2}Z', '#fff', o=.13)
def p_bag(a, k=1):   # first day: a school bag, bottle and shoes by the door; bottom centre (0,0), 90 square
    return at(0, 0, rect(-45, -16, 90, 16, '#B98A5A') + rect(18, -78, 22, 62, '#2F7F86') + circ(35, -46, 1.8, BU) + path('M-16 -62Q-16 -74 -6 -74Q4 -74 4 -62', 'none', stroke=ND, sw=3) + path('M-30 -12V-46Q-30 -64 -6 -64Q18 -64 18 -46V-12Q18 -6 12 -6H-24Q-30 -6 -30 -12Z', a.lin('#F07A4A', '#C9462B')) + rect(-24, -34, 36, 24, '#E0603A', 5, stroke='#8E2A1A', sw=1) + rect(-9, -37, 6, 9, BU, 1.5) + line('M-24 -44H12', '#8E2A1A', 1.4) + rect(24, -30, 11, 22, MT, 3) + rect(26, -35, 7, 6, NV, 2), s=k)
def p_night(a, k=1):   # the exam nights: lamp, books, chai, moon in the window
    return at(0, 0, rect(-38, -80, 32, 38, '#2A3E74', 2, stroke='#8FA3D6', sw=2) + at(-20, -62, crescent2(7)) + rect(-45, -14, 90, 14, '#7A4A2C') + path('M12 -56L-14 -14H36Z', '#FFE39A', o=.35) + line('M34 -14V-46L16 -62', '#F2B632', 3) + path('M4 -56L22 -70L28 -58L12 -48Z', '#F0623F') + rect(24, -17, 20, 4, '#F2B632', 2) + rect(-38, -20, 34, 6, '#E4572E', 1) + rect(-35, -26, 30, 6, MT, 1) + rect(-37, -32, 32, 6, CR, 1) + path('M0 -26H14L12 -14H2Z', CR) + line('M14 -23q5 1 -1 6', CR, 1.8) + line('M5 -29q-3 -5 0 -8t0 -7', '#fff', 1.3, o=.7), s=k)
def crescent2(r): return path(f'M{r*.5} {-r*.866}A{r} {r} 0 1 0 {r*.5} {r*.866}A{r} {r} 0 0 1 {r*.5} {-r*.866}Z', '#FFF1C4')
def p_hill(a, k=1):   # the last day: two friends' cycles leaning on a gulmohar
    def cyc(x, c): return at(x, -9, ''.join(circ(q, 0, 8, 'none', stroke=ND, sw=1.8) + circ(q, 0, 1.4, ND) for q in (-12, 12)) + line('M-12 0L-5 -13H8L-1 0L-12 0M-5 -13L-1 0M8 -13L12 0M8 -13L7 -18H12M-6 -16H-1', c, 2))
    return at(0, 0, circ(26, -66, 9, '#FFF1C4') + path('M-45 -26Q-10 -40 45 -24V0H-45Z', '#5FA58C') + path('M-45 -12Q0 -20 45 -12V0H-45Z', '#3F7F6E') + path('M-22 -14Q-18 -34 -26 -50L-20 -50L-15 -38L-6 -50H0L-12 -30L-13 -14Z', '#6B4423') + ''.join(ell(x, y, rx, ry, c) for x, y, rx, ry, c in ((-30, -58, 16, 10, '#C9341F'), (-6, -60, 18, 11, '#D9402A'), (-18, -68, 20, 11, '#F0623F'), (-34, -62, 7, 4, '#FF8E5E'), (-8, -70, 8, 4, '#FF8E5E'), (4, -56, 6, 4, '#FFB05E'))) + cyc(-14, '#F2B632') + cyc(20, '#F6EBDD'), s=k)
def books(a):   # a stack of three, top at y -66, stands on (0,0)
    o = ell(0, 0, 100, 10, '#080E22', o=.5)
    for x, y, w, h, c, d in ((0, -24, 176, 24, MT, '#4E9A8C'), (8, -46, 156, 22, CR, '#DCCBB2'), (-6, -66, 164, 20, BU, '#D99A22')): o += rect(x - w / 2, y, w, h, c, 3) + rect(x + w / 2 - 12, y + 3, 14, h - 6, '#FFFDF6') + line(f'M{x+w/2-11} {y+h/2}H{x+w/2+2}', '#C9BBA4', 1) + rect(x - w / 2, y + h - 4, w - 12, 4, d, 2) + rect(x - w / 2 + 14, y, 6, h, d) + rect(x - w / 2 + 24, y, 2.4, h, d)
    return o
def samosa(a, s=1): return at(0, 0, path('M-22 0Q-20 -10 -3 -32Q0 -36 4 -31L23 -3Q24 3 18 4Q-4 9 -18 5Q-23 4 -22 0Z', a.lin('#F2BE63', '#D78A2E', '#A9601A', a=60)) + path('M1 -33Q6 -14 18 3', 'none', stroke='#9A5516', sw=1.3, so=.7) + ''.join(circ(x, y, 1.3, '#A5611D', o=.7) for x, y in ((-10, -8), (-3, -18), (-2, -3), (7, -6))) + line('M-17 1q3 3 6 1t6 2t6 0t6 1', '#8E4E14', 1.2), s=s)
def plate(a): return ell(0, 4, 68, 15, '#080E22', o=.5) + ell(0, 0, 66, 15, '#fff') + ell(0, -1.5, 56, 11, '#E9DFD0') + at(-28, -4, samosa(a)) + at(26, -5, samosa(a), sx=-1) + at(0, 1, samosa(a, 1.05)) + at(-1, -26, samosa(a, .9), r=-6)
def drink(a, c, d, h=92, sc=CO):   # tall glass with straw, stands on (0,0)
    w = h * .22; return ell(2, 0, w * 1.4, 6, '#080E22', o=.45) + line(f'M{w*.2} {-h*.2}L{w*.8} {-h*1.3}L{w*1.5} {-h*1.38}', sc, 5) + line(f'M{w*.2} {-h*.2}L{w*.8} {-h*1.3}L{w*1.5} {-h*1.38}', '#fff', 5, dash='5 9') + path(f'M{-w} {-h*.8}H{w}L{w*.8} 0H{-w*.8}Z', a.lin(c, d)) + ell(0, -h * .8, w, w * .22, '#fff', o=.55) + ''.join(rect(x * w, -h * y, w * .55, w * .55, '#fff', 3, o=.35, t=f'rotate(12 {x*w:.0f} {-h*y:.0f})') for x, y in ((-.5, .68), (.1, .5), (-.35, .34))) + path(f'M{-w*1.05} {-h}H{w*1.05}L{w*.82} 2H{-w*.82}Z', '#fff', o=.17) + line(f'M{-w*.75} {-h*.9}L{-w*.6} {-h*.12}', '#fff', 3, o=.7) + at(-w, -h, circ(0, 0, w * .62, '#8FC64A') + circ(0, 0, w * .5, '#E6F2B0') + ring(6, 0, path(f'M0 0L{-w*.13} {-w*.42}H{w*.13}Z', '#A9D160')))
def popper(a): return path('M-15 -46L0 6L15 -46Z', a.lin(BU, '#FFE39A', '#E0A02A', a=0)) + ''.join(path(f'M{-15+i*4.2} {-46+i*14}L{15-i*3} {-40+i*14}L{14-i*3.2} {-33+i*13}L{-13+i*4} {-39+i*14}Z', NV) for i in range(3)) + ell(0, -46, 15, 5, '#7A2A1C')
def streams(c): return ''.join(line(d, q, 4.2) for d, q in zip(('M0 0C-20 -40 24 -60 0 -96C-20 -126 20 -140 4 -176', 'M2 0C10 -34 44 -40 38 -76C34 -104 66 -110 58 -146', 'M-2 0C-14 -26 -40 -34 -34 -64C-30 -88 -52 -92 -46 -118'), c)) + ''.join(circ(x, y, 3.4, q) for x, y, q in ((20, -120, BU), (30, -170, CR), (-22, -150, MT), (74, -120, CR), (-60, -90, BU), (62, -60, MT)))
def cloth(a, y, W, H):
    t = a.tile(48, 48, rect(0, 0, 48, 48, NV) + path('M24 14L27 21L34 24L27 27L24 34L21 27L14 24L21 21Z', NL, o=.75) + circ(0, 0, 2.4, NL) + circ(48, 0, 2.4, NL) + circ(0, 48, 2.4, NL) + circ(48, 48, 2.4, NL)); return rect(0, y, W, H - y, t) + rect(0, y, W, H - y, a.lin((ND, 0, 0), (ND, 1, .75))) + rect(0, y, W, 5, BU) + rect(0, y + 5, W, 3, ND, o=.5)
def scene(a):
    a.add(rays(a, 400, 820, 200, 430), g('gpGlow', at(200, 400, glow(a, 260, '#FFE2A8', .9))), bulbs(a, -8, -4, 408, -4, 14, 11, ('#FFF6D8', '#FFC857')))
    P = ((94, 404, 116, -13, p_bag, '#BFE3DC'), (306, 404, 116, 13, p_night, NV), (200, 392, 132, 2, p_hill, '#FFD9A0'))
    for i, (x, y, w, r, f, bg) in enumerate(P): a.add(g(f'gpP gpP{i}', at(x, y, polaroid(a, w, f(a, (w - 16) / 90), bg), r=r)))
    for sx, x, i in ((1, 30, 0), (-1, 370, 1)): a.add(g(f'gpS gpS{i}', at(x, 542, at(8, -2, streams((BU, CR, NV)), r=14), sx=sx)))
    a.add(cloth(a, 572, 400, 820))
    for sx, x in ((1, 22), (-1, 378)): a.add(at(x, 588, popper(a), r=14 * sx))
    a.add(at(200, 602, books(a)))
    a.add(at(74, 662, plate(a), s=.95), at(306, 668, drink(a, '#FFE9A6', '#F2B23C')), at(352, 654, drink(a, '#FFB9A6', '#E4573E', 80, MT)))
    a.add(at(196, 672, rect(-30, -12, 60, 14, CR, 7) + rect(-30, -12, 60, 14, 'none', 7, stroke='#D9C6A8', sw=1) + ell(-30, -5, 3.5, 7, '#E9DAC0') + rect(-8, -13, 13, 16, CO, 2), r=-9))
    a.add(g('gpCSh', at(196, 537, ell(0, 0, 46, 5, '#6B4A12', o=.45))), g('gpHand', *(line(f'M{x} 408L{x} 394L{x-7} 402M{x} 394L{x+7} 402', CR, 4) for x in (140, 200, 260))), g('gpCap', at(198, 532, cap(a, 172))))
def cover(a):
    a.add(rays(a, 400, 480, 200, 210), bulbs(a, -8, 4, 408, 4, 16, 11, ('#FFF6D8', '#FFC857')))
    for sx, x in ((1, 10), (-1, 390)): a.add(at(x, 408, at(14, -46, streams((BU, CR, NV)), r=10, s=1.25) + at(0, 0, popper(a), s=1.3, r=14), sx=sx))
    a.add(cloth(a, 398, 400, 480))
    for x, y, w, r, f, bg in ((104, 250, 150, -12, p_bag, '#BFE3DC'), (298, 252, 150, 12, p_night, NV), (202, 262, 172, -2, p_hill, '#FFD9A0')): a.add(at(x, y, polaroid(a, w, f(a, (w - 16) / 90), bg), r=r))
    a.add(at(214, 178, cap(a, 176), r=-9), confetti(a, 46, 400, 380, (BU, CR, NV, MT), 'c'), at(52, 432, plate(a), s=.8), at(352, 440, drink(a, '#FFE9A6', '#F2B23C'), s=.85))
a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg')
a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
a = Art(240, 44); a.add(*(line(d, c, 3) for d, c in (('M6 24q12 -16 24 0t24 0t24 0', BU), ('M162 24q12 -16 24 0t24 0t24 0', CO))), at(120, 32, cap(a, 54))); a.save(OUT + 'divider.svg')
