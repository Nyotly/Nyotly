"""Vishwakarma Puja (vishwakarma-puja-001): a decorated workshop; pulling the lever turns a real meshing gear train and sends the kites up."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/vishwakarma-puja-001/assets/')
NAVY = '#12304A'
def gear(a, n, m=8, c=('#DDE8F0', '#8FA9BC', '#4E6A80'), rim='#35526A', arms=6, flower=None):   # n teeth, pitch radius n*m/2; tooth 0 points right
    r = n * m / 2; ro, ri = r + m * .92, r - m * 1.1; pts = []; st = 360 / n
    for i in range(n): pts += [pt(R_, i * st + d * st) for R_, d in ((ri, -.31), (r, -.245), (ro, -.12), (ro, .12), (r, .245), (ri, .31))]
    d = 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + 'Z'; hub = max(13, r * .24); ring_in = ri - max(9, r * .13); hole = ''
    for i in range(arms):   # windows between the arms
        a0, a1 = i * 360 / arms + 360 / arms * .16, (i + 1) * 360 / arms - 360 / arms * .16; b0, b1 = a0 + 8, a1 - 8; p = [pt(ring_in, a0), pt(ring_in, a1), pt(hub + 7, b1), pt(hub + 7, b0)]
        hole += f'M{p[0][0]:.1f} {p[0][1]:.1f}A{ring_in:.1f} {ring_in:.1f} 0 0 1 {p[1][0]:.1f} {p[1][1]:.1f}L{p[2][0]:.1f} {p[2][1]:.1f}A{hub+7:.1f} {hub+7:.1f} 0 0 0 {p[3][0]:.1f} {p[3][1]:.1f}Z'
    o = path(d + hole, a.lin(*c, a=50), stroke=rim, sw=1.6, rule='evenodd', join='round') + circ(0, 0, (ri + ring_in) / 2 + 1, 'none', stroke=c[0], sw=1.4, so=.8) + circ(0, 0, hub + 3, a.lin(c[2], c[0], a=50), stroke=rim, sw=1.4)
    return o + (at(0, 0, flower) if flower else circ(0, 0, hub * .55, rim) + circ(0, 0, hub * .28, c[0]))
def spanner(a, l=110): f = a.lin('#EEF4F8', '#A9BECE', '#6E8798', a=0); return path(f'M{-l*.05} {-l*.2}V{-l*.78}C{-l*.16} {-l*.82} {-l*.17} {-l*.97} {-l*.075} {-l}V{-l*.89}L0 {-l*.85}L{l*.075} {-l*.89}V{-l}C{l*.17} {-l*.97} {l*.16} {-l*.82} {l*.05} {-l*.78}V{-l*.2}C{l*.15} {-l*.17} {l*.15} 0 0 0C{-l*.15} 0 {-l*.15} {-l*.17} {-l*.05} {-l*.2}Z' + 'M' + 'L'.join('%.1f %.1f' % (lambda q: (q[0], q[1] - l * .095))(pt(l * .055, i * 60)) for i in range(6)) + 'Z', f, stroke='#4E6A80', sw=1.2, rule='evenodd')
def hammer(a, l=110): return rect(-l * .035, -l * .86, l * .07, l * .86, a.lin('#D99A56', '#A8622A', '#7A4218', a=0), 4) + path(f'M{-l*.24} {-l*.97}H{l*.1}C{l*.2} {-l*.98} {l*.26} {-l*.9} {l*.3} {-l*.8}C{l*.2} {-l*.84} {l*.14} {-l*.82} {l*.08} {-l*.81}H{-l*.24}Z', a.lin('#C6D6E2', '#6E8798', '#3E586C'), stroke='#35526A', sw=1.2) + rect(-l * .29, -l * .985, l * .07, l * .19, '#8FA9BC', 2, stroke='#35526A', sw=1)
def caliper(a, l=100): f = a.lin('#EEF4F8', '#9DB4C5', a=0); return rect(-l * .04, -l, l * .1, l, f, 1, stroke='#4E6A80', sw=1) + ''.join(line(f'M{l*.06} {-l*(.05+.04*i)}h{-l*(.05 if i%5 else .08)}', '#35526A', .8) for i in range(22)) + path(f'M{-l*.04} {-l}V{-l*.9}L{-l*.4} {-l*.94}Q{-l*.3} {-l} {-l*.04} {-l}Z', f, stroke='#4E6A80', sw=1) + path(f'M{-l*.06} {-l*.72}H{l*.09}V{-l*.52}H{-l*.06}L{-l*.4} {-l*.7}Q{-l*.3} {-l*.74} {-l*.06} {-l*.72}Z', '#8FA9BC', stroke='#4E6A80', sw=1)
def tilak(s=1): return at(0, 0, circ(0, 0, 3, '#D92B1E') + ''.join(circ(x, 0, 1.7, '#FFF1D0') for x in (-7, 7)) + circ(0, 7, 1.6, '#FFF1D0') + circ(0, -7, 1.6, '#FFF1D0'), s=s)
def mala(a, x1, y1, x2, y2, sag, n, r=8): return garland(a, x1, y1, x2, y2, sag, n, lambda i: marigold(a, r + (i % 3 == 1), ('#FFC83A', '#F08A14', '#C9560C') if i % 2 else ('#FFE27A', '#FFC021', '#D98B12')))
def patang(a, w=40, c=('#F2682A', '#FFD36B'), tail=True):   # Bengal's fighter kite: a plain diamond with a small triangle of a tail
    return path(f'M0 {-w*.56}L{w*.56} 0L0 {w*.56}L{-w*.56} 0Z', c[0]) + path(f'M0 {-w*.56}L{w*.56} 0L0 0Z', c[1]) + path(f'M0 {w*.56}L{-w*.56} 0L0 0Z', c[1]) + line(f'M0 {-w*.56}V{w*.56}M{-w*.56} 0Q0 {-w*.42} {w*.56} 0', '#3E2A20', 1.1) + path(f'M0 {w*.5}L{-w*.13} {w*.74}H{w*.13}Z', c[0])
def lathe(a, w=250):   # headstock, chuck, bed, tailstock; stands on (0,0)
    f, d = a.lin('#4F8FB8', '#2C6489', '#1C4564'), a.lin('#D5E2EB', '#7F9AAD', '#4E6A80'); w2 = w / 2
    o = shadow(w * .52, 9, .3) + ''.join(path(f'M{x-26} 0L{x-20} -52H{x+20}L{x+26} 0Z', f, stroke='#163A55', sw=1.2) for x in (-w2 + 34, w2 - 34)) + rect(-w2, -68, w, 18, d, 2, stroke='#35526A', sw=1.2) + line(f'M{-w2+6} -61H{w2-6}', '#35526A', 1, o=.6)
    o += path(f'M{-w2} -68V-128Q{-w2} -136 {-w2+8} -136H{-w2+70}Q{-w2+80} -136 {-w2+80} -126V-68Z', f, stroke='#163A55', sw=1.2) + ''.join(circ(-w2 + x, -122, 4.5, c, stroke='#163A55', sw=1) for x, c in ((14, '#FFC83A'), (28, '#E8501E'), (42, '#7CC58A'))) + rect(-w2 + 12, -84, 40, 4, '#163A55', 2) + rect(-w2 + 12, -92, 40, 4, '#163A55', 2)
    o += rect(-w2 + 80, -116, 16, 34, d, 2, stroke='#35526A', sw=1.2) + rect(-w2 + 96, -110, 8, 8, '#4E6A80') + rect(-w2 + 96, -96, 8, 8, '#4E6A80') + g('job', rect(-w2 + 100, -104, 74, 11, a.lin('#FFF1D0', '#D9A046', '#9A6A1C'), 1))
    o += path(f'M{-w2+128} -68V-80H{-w2+140}V-90H{-w2+158}V-80H{-w2+170}V-68Z', '#8FA9BC', stroke='#35526A', sw=1.2) + path(f'M{w2-66} -68V-112Q{w2-66} -118 {w2-60} -118H{w2-22}V-68Z', f, stroke='#163A55', sw=1.2) + path(f'M{w2-66} -106L{w2-78} -99L{w2-66} -92Z', '#D5E2EB', stroke='#35526A', sw=1) + circ(w2 - 12, -98, 15, 'none', stroke='#4E6A80', sw=4) + line(f'M{w2-27} -98H{w2+3}M{w2-12} -113V-83', '#4E6A80', 3)
    return o + at(-w2 + 40, -106, tilak(1))
def sky(a, y): return a.lin('#BFE3F2', '#E6F3F4', '#FFE9C9')
def shed(a, y0, y1):   # the saw-tooth roof and tall windows of an old engineering works, open to the sky
    o = ''
    for i in range(4): o += path(f'M{i*100} {y0}L{i*100+86} {y0-46}H{i*100+100}V{y0+6}H{i*100}Z', '#1F4A68') + line(f'M{i*100} {y0}L{i*100+86} {y0-46}', '#7FA9C4', 2)
    return o + rect(0, y0, 400, 14, '#163A55') + line(f'M0 {y0+14}H400', '#7FA9C4', 1.4)
def factory(a, y, c='#9FC3D3'): return ''.join(path(f'M{x} {y}V{y-h}H{x+w}V{y}Z', c) for x, w, h in ((14, 60, 40), (300, 78, 34), (120, 40, 26))) + ''.join(path(f'M{x} {y}L{x+3} {y-h}H{x+11}L{x+14} {y}Z', c) for x, h in ((84, 88), (106, 70), (282, 80))) + ''.join(path(f'M{170+i*22} {y-22}l18 -14v14Z', c) for i in range(5)) + rect(170, y - 22, 110, 22, c)
def scene(a, cover=False):
    H = 480 if cover else 820; wall = a.lin('#2F6A8E', '#1D4C6C', '#143850')
    if cover:   # evening: gears dressed, tools at rest before the puja lamps
        a.add(rect(0, 0, 400, 480, a.lin('#8FD0EA', '#DDF1F4', '#FFF0D6')), at(300, 74, cloud(110, '#fff', .9)), at(70, 126, cloud(84, '#fff', .8)))
        for x, y, w, c, r in ((92, 66, 54, ('#F2682A', '#FFD36B'), 14), (202, 42, 40, ('#D92B6A', '#FFF1D0'), -12), (322, 106, 60, ('#1D6FA3', '#FFC83A'), 18), (180, 132, 34, ('#2E8B57', '#FFF1D0'), 8), (30, 150, 30, ('#D92B1E', '#FFE27A'), -16)): a.add(line(f'M{x} {y}Q{x+20} {y+120} {200} 330', '#7a8b95', .7, o=.7), at(x, y, patang(a, w, c), r=r))
        a.add(factory(a, 262), rect(0, 262, 400, 220, a.lin('#2F6A8E', '#1D4C6C')))
        a.add(at(66, 262, gear(a, 26, 8, arms=6, flower=marigold(a, 20))), at(*[66 + 176 * math.cos(math.radians(-8)), 262 + 176 * math.sin(math.radians(-8))], gear(a, 18, 8, ('#FFD9A0', '#EE8A35', '#B4501A'), '#7A3414', 6, marigold(a, 15)), r=180 + 10 - 8 - 26 / 18 * 8), at(346, 322, gear(a, 14, 8, arms=5, flower=marigold(a, 11)), r=4))
        a.add(mala(a, -6, 356, 200, 356, 24, 20, 9), mala(a, 200, 356, 406, 356, 24, 20, 9))
        a.add(rect(0, 408, 400, 72, a.lin('#B5713A', '#7A4218')), rect(0, 404, 400, 8, '#E0A468'), at(126, 412, spanner(a, 92), r=-62), at(214, 414, hammer(a, 88), r=58))
        a.add(at(92, 412, kalash(a, 92)), at(330, 408, lamp_samai(a, 128)), at(286, 414, diya(a, 38)), at(172, 406, marigold(a, 9)), at(190, 409, marigold(a, 7)))
        return
    a.add(rect(0, 0, 400, 300, a.lin('#8FD0EA', '#D8EFF4', '#FFEFD4')), at(330, 100, cloud(90, '#fff', .75)), at(64, 210, cloud(80, '#fff', .8)), factory(a, 290))
    kites = ((52, 236, 42, ('#F2682A', '#FFD36B'), 14), (348, 232, 46, ('#D92B6A', '#FFF1D0'), -14), (246, 252, 28, ('#2E8B57', '#FFF1D0'), 10), (132, 250, 26, ('#1D6FA3', '#FFC83A'), -12), (38, 52, 30, ('#D92B1E', '#FFE27A'), -10), (362, 62, 32, ('#1D6FA3', '#FFF1D0'), 16))
    for i, (x, y, w, c, r) in enumerate(kites): a.add(g(f'kite k{i}', line(f'M{x} {y}Q{x+(200-x)*(.2 if i < 4 else -.1):.0f} {y+90} {x+(200-x)*(.5 if i < 4 else .02):.0f} 330', '#6d8592', .8), at(x, y, patang(a, w, c), r=r)))
    a.add(shed(a, 300, 0), rect(0, 314, 400, 340, wall), *(rect(x, 314, 9, 340, '#143850') + line(f'M{x+9} 314V654', '#4B86A8', 1) for x in (0, 391)), *(line(f'M9 {y}H391', '#3F7A9E', 1, o=.45) for y in range(350, 654, 26)))
    a.add(at(182, 452, glow(a, 200, '#FFD79A', .5)))
    # gear train: 24, 16 and 12 teeth, module 7 → centres 140 and 98 apart; phases worked out so the teeth mesh
    A, m, (cx, cy) = (24, 16, 12), 7, (122, 476); an1, an2 = -24, 38
    bx, by = cx + 140 * math.cos(math.radians(an1)), cy + 140 * math.sin(math.radians(an1)); dx, dy = bx + 98 * math.cos(math.radians(an2)), by + 98 * math.sin(math.radians(an2))
    ph = lambda ang, n1, p1, n2: ang + 180 + 180 / n2 - (n1 / n2) * (p1 - ang)   # a gap faces the driving tooth
    p2 = ph(an1, 24, 0, 16); p3 = ph(an2, 16, p2, 12); a.p = (p2, p3)
    sh = lambda x, y, r: circ(x + 5, y + 8, r, '#0B2233', o=.32)
    a.add(sh(cx, cy, 84), sh(bx, by, 56), sh(dx, dy, 42), path(f'M{bx-2} {by}L{bx-13} 330M{bx+13} 330L{bx+2} {by}', stroke='#3B2A24', sw=5))
    a.add(rect(bx - 42, 322, 84, 13, a.lin('#D5E2EB', '#7F9AAD', '#4E6A80'), 3), rect(20, 325, 360, 6, '#8FA9BC', 3), *(rect(x, 318, 12, 20, '#4E6A80', 2) for x in (40, 348)))
    a.add(at(cx, cy, g('gear g1', gear(a, 24, m, arms=6, flower=marigold(a, 17)), svg_origin=True)))
    a.add(at(bx, by, g('gear g2', at(0, 0, gear(a, 16, m, ('#FFD9A0', '#EE8A35', '#B4501A'), '#7A3414', 4, marigold(a, 11)), r=p2), svg_origin=True)))
    a.add(at(dx, dy, g('gear g3', at(0, 0, gear(a, 12, m, ('#FFF1C4', '#E3B23C', '#9A6A1C'), '#6B430C', 3, circ(0, 0, 7, '#6B430C') + circ(0, 0, 3, '#FFF1C4')), r=p3), svg_origin=True)))
    a.add(mala(a, 0, 330, 134, 330, 26, 13), mala(a, 134, 330, 266, 330, 22, 13), mala(a, 266, 330, 400, 330, 26, 13), *(at(x, 336, string_of(a, 40, 13, marigold(a, 7))) for x in (134, 266)))
    a.add(rect(0, 652, 400, 170, a.lin('#5F7482', '#33475A', '#1E2F40')), line('M0 652H400', '#9DB4C5', 2), *(path(f'M{200+(x-200)*.55:.0f} 652L{x} 820', stroke='#22364A', sw=1, so=.7) for x in range(-300, 701, 100)), line('M0 694H400M0 756H400', '#22364A', 1, o=.6))
    a.add(at(126, 690, lathe(a, 236)), mala(a, 12, 560, 92, 562, 16, 8, 6))
    a.add(at(282, 702, shadow(46, 8, .35) + path('M-40 0L-32 -66H34L42 0Z', a.lin('#D9803F', '#A8501C', '#6E2E0C'), stroke='#5B2508', sw=1.2) + rect(-38, -74, 78, 11, '#F2A75E', 2, stroke='#5B2508', sw=1) + at(0, -34, tilak(1.3))), at(268, 628, spanner(a, 62), r=80), at(288, 628, kalash(a, 54)))
    # lever: a slotted quadrant on a cast stand; the arm swings from upright-left to down-right
    a.add(at(350, 700, shadow(34, 7, .4) + path('M-26 0L-14 -92H14L26 0Z', a.lin('#4F8FB8', '#1C4564', a=0), stroke='#12304A', sw=1.4) + rect(-32, -9, 64, 11, '#163A55', 3)), at(350, 606, rect(-13, -58, 26, 116, '#8FA9BC', 13, stroke='#35526A', sw=1.2) + rect(-5, -50, 10, 100, '#12304A', 5)))
    a.add(at(350, 606, g('lever', path('M-5 0L-4 -128H4L5 0Z', a.lin('#F4F8FB', '#9DB4C5', '#5D778A', a=0), stroke='#35526A', sw=1.2), svg_origin=True) + circ(0, 0, 15, a.lin('#D5E2EB', '#5D778A', a=50), stroke='#35526A', sw=1.4) + circ(0, 0, 5, '#35526A') + g('grip', rect(-27, -140, 54, 20, a.lin('#FF9A52', '#E8501E', '#A8300C'), 10, stroke='#7A2408', sw=1.2) + rect(-19, -136, 34, 4, '#FFD0A8', 2, o=.85))))
    a.add(at(40, 716, g('lamps', diya(a, 40))), at(212, 722, g('lamps', diya(a, 40))), at(130, 719, g('lamps', diya(a, 34))), *(at(x, y, marigold(a, r)) for x, y, r in ((82, 722, 7), (96, 726, 6), (172, 722, 7), (260, 722, 6))))
if __name__ == '__main__':
    for n, c in (('scene', False), ('cover', True)): a = Art(400, 480 if c else 820); scene(a, c); a.save(OUT + n + '.svg')
    a = Art(240, 44); a.add(line('M6 22H84M156 22H234', '#1D4C6C', 2), *(at(x, 22, marigold(a, 7)) for x in (30, 210)), *(path('M' + 'L'.join('%.1f %.1f' % (lambda q: (q[0] + x, q[1] + 22))(pt(6, i * 60)) for i in range(6)) + 'Z', '#F08A14') for x in (60, 180)), at(102, 22, gear(a, 12, 2.7, arms=3)), at(134.4, 22, gear(a, 12, 2.7, ('#FFD9A0', '#EE8A35', '#B4501A'), '#7A3414', 3), r=15)); a.save(OUT + 'divider.svg')
