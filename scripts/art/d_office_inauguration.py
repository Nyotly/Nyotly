"""Office Inauguration (office-inauguration-001): a glass tower at blue hour; the guest pushes the scissors through a cobalt ribbon and the floors light up."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/office-inauguration-001/assets/')
RIB = ('#1E4BD8', '#6E9BFF', '#2F64F2')
def desk(a, k):   # tiny office life, silhouettes against the light, stands on (0,0)
    c = '#5A4A3C'
    return a.sym((rect(-9, -9, 18, 1.8, c) + rect(-8, -8, 1.4, 8, c) + rect(6.6, -8, 1.4, 8, c) + rect(-5, -17, 10, 6.5, c, 1) + rect(-.7, -11, 1.4, 2, c)) if k == 0 else (rect(-2.5, -5, 5, 5, c) + ''.join(at(0, -5, petal(12, 2.6, '#4F6B4A'), r=r) for r in (-38, -14, 12, 36))) if k == 1 else (rect(-8, -18, 16, 18, c, 1) + ''.join(rect(-6.500, -16 + i * 5.4, 13, 3.8, '#A98A66') for i in range(3))) if k == 2 else (line('M0 -26V-19', c, .8) + path('M-5 -15L-2 -20H2L5 -15Z', c)))
def tower(a, x, w, y, h, n, side, lob, light=True):   # front face at (x,y) w×h above a lobby of height lob; side face recedes to the right
    base = y + h + lob; fh = h / n; far = lambda v: base - (base - v) * .87; X2 = x + w; nb = 8; bw = w / nb; o = ''
    o += path(f'M{X2} {y}L{X2+side} {far(y):.1f}V{base-2}L{X2} {base}Z', a.lin('#1A2438', '#22345C', '#141B2B')) + rect(x, y, w, h + lob, a.lin('#2A3D66', '#3E63AE', '#24365C', a=60))
    for k, q in ((.12, .3), (.52, .16)): o += path(f'M{x+w*k} {y}H{x+w*(k+q)}L{x+w*(k+q-.12)} {y+h}H{x+w*(k-.12)}Z', '#A9C6FF', o=.1)
    for f in range(n):
        yy = y + f * fh; L = rect(x + 1, yy + 4, w - 2, fh - 4, a.lin('#FFF3D2', '#FFD58A')) + rect(x + 1, yy + fh - 5, w - 2, 5, '#C98E4A', o=.6)
        for b in range(nb): L += at(x + bw * (b + .5), yy + fh - (3 if (b + f * 3) % 4 != 3 else -0), desk(a, [0, 1, 0, 3, 2, 0, 3, 1][(b * 3 + f * 5) % 8])) if (b + f) % 5 != 4 else ''
        L += path(f'M{X2} {yy+4}L{X2+side} {far(yy+4):.1f}V{far(yy+fh):.1f}L{X2} {yy+fh}Z', a.lin('#F2BE72', '#A8763E', a=0))
        if light: o += g(f'fl fl{f}', L)
    # slabs, fins
    for f in range(n + 1): yy = y + f * fh; o += rect(x - 2, yy - 1, w + 2, 4.4, a.lin('#8FA2C4', '#4C5F86')) + path(f'M{X2} {yy-1}L{X2+side} {far(yy-1):.1f}V{far(yy+3.4):.1f}L{X2} {yy+3.4}Z', '#31415F')
    for b in range(nb + 1): o += rect(x + b * bw - 1, y, 2, h, '#7F95BE' if b % 4 == 0 else '#566A93', o=.9)
    for b in (1, 2, 3): sx = X2 + side * b / 4; o += line(f'M{sx} {base-(base-y)*(1-.0325*b)}V{y+h}', '#31415F', 1.4)
    return o
def lobby(a, x, w, y, h):
    o = rect(x, y, w, h, '#1B2740') + g('lob', rect(x, y, w, h, a.lin('#FFF4D8', '#FFD28A')), *(at(x + w * k, y, line('M0 0V16', '#6b4a2c', 1) + circ(0, 21, 5, '#fff') + glow(a, 26, '#FFF1C4', .9)) for k in (.13, .31, .69, .87)), rect(x + w * .08, y + h * .6, w * .22, h * .4, '#8A5C38', 2), rect(x + w * .07, y + h * .56, w * .24, 5, '#5E3C22', 1), at(x + w * .84, y + h, rect(-9, -18, 18, 18, '#3A4560', 2) + ''.join(at(0, -18, petal(38, 8, '#4F7A54' if i % 2 else '#6B9A66'), r=r) for i, r in enumerate((-50, -26, 0, 26, 50)))))
    o += ''.join(rect(x + w * k - 1.5, y, 3, h, '#8FA2C4') for k in (0, .2, .36, .5, .64, .8, 1)) + rect(x, y + h * .26, w, 2.4, '#8FA2C4') + ''.join(rect(x + w * .5 + s * 6 - 1.2, y + h * .46, 2.4, h * .32, '#E6EDF9', 1) for s in (-1, 1))
    return o + rect(x - 10, y - 9, w + 26, 10, a.lin('#C3D0E8', '#5B6E95'), 1)
def scissors(a, px, py, L=1.0):   # ceremonial scissors, tips up, pivot at (px,py); blades close on --p
    steel = a.lin('#8E9AAE', '#FFFFFF', '#A9B4C6', a=0); gold = a.lin('#8A5A12', '#F6D98A', '#B8893A', a=20); o = ''
    for s, c in ((-1, 'blA'), (1, 'blB')):
        o += g(c, at(px, py, path('M-1.500 -78Q-9 -40 -8.5 6H6.5Q5 -40 -1.500 -78Z', steel, stroke='#6F7C92', sw=.7) + line('M-1.8 -70Q-3 -30 -2 0', '#fff', 1.2, o=.9) + path('M-6 2C-9 26 -30 26 -31 56C-31 80 -3 82 -3 58C-3 36 5 22 6 4Z', gold, stroke='#7A4C0E', sw=.7) + ell(-17, 57, 8, 13, '#1A2338'), s=L, sx=-s), svg_origin=True)
    return o + circ(px, py, 5.5 * L, gold, stroke='#7A4C0E', sw=.8) + line(f'M{px-3} {py-3}L{px+3} {py+3}', '#7A4C0E', 1.4)
def rosette(a, r=20): return ''.join(at(0, 0, path(f'M0 0C{-r*.5} {-r*.5} {-r*.44} {-r*1.1} 0 {-r*1.02}C{r*.44} {-r*1.1} {r*.5} {-r*.5} 0 0Z', a.lin(RIB[1], RIB[0]), stroke='#173CB0', sw=.6), r=i * 45) for i in range(8)) + ''.join(at(0, 0, path(f'M0 0C{-r*.3} {-r*.3} {-r*.28} {-r*.68} 0 {-r*.62}C{r*.28} {-r*.68} {r*.3} {-r*.3} 0 0Z', a.lin('#9FBEFF', RIB[2])), r=22 + i * 60) for i in range(6)) + circ(0, 0, r * .18, '#DCE8FF')
def post(a): m = a.lin('#6F7C92', '#F4F7FC', '#8592A8', a=0); return shadow(24, 5, .5) + ell(0, -3, 20, 5, '#8592A8') + ell(0, -5, 18, 4, '#DDE4EF') + rect(-3.5, -122, 7, 118, m) + circ(0, -126, 7, a.rad('#fff', '#8592A8', cx=.35, cy=.3))
def shrub(a, w=60): r = a.rng; return rect(-w / 2, -w * .34, w, w * .34, a.lin('#4A5876', '#26314A'), 2) + ''.join(circ(r.uniform(-.44, .44) * w, -w * r.uniform(.36, .66), w * r.uniform(.09, .15), ('#2F5B4B', '#3F7560', '#244A3E')[i % 3]) for i in range(22))
def scene():
    a = Art(400, 820); G = 648
    a.add(rect(0, 0, 400, 660, a.lin('#0F1626', '#1B2C55', ('#3F63AE', .78), ('#93A9D6', 1))), stars(a, 34, 400, 210, '#DCE7FF', 'st'))
    a.add(g('far', at(0, 0, skyline(a, 400, G, '#1D2A48', '#8FB0F0', hmax=170), s=1)))
    a.add(g('aura', at(192, 430, glow(a, 290, '#FFDFA0', .5))))
    a.add(tower(a, 86, 208, 226, 314, 9, 58, G - 540)); a.add(rect(98, 216, 184, 10, '#31415F'), rect(150, 204, 60, 13, '#26334E'), line('M262 216V198', '#5B6E95', 2), g('beacon', circ(262, 197, 3, '#FF6A5C')))
    a.add(lobby(a, 80, 218, 548, G - 548))
    a.add(rect(0, G, 400, 172, a.lin('#3A4866', '#1B2438')), *(line(f'M{200+k*26} {G}L{200+k*92} 820', '#55688F', 1, o=.5) for k in range(-8, 9)), *(line(f'M0 {y}H400', '#55688F', 1, o=.4) for y in (660, 680, 710, 755)))
    a.add(g('lob', path(f'M96 {G}H290L350 800H40Z', a.lin(('#FFD995', 0, .55), ('#FFD995', 1, 0)))), at(36, 662, shrub(a, 78)), at(368, 662, shrub(a, 78)))
    a.add(at(72, 700, lamp_samai(a, 100)), at(72, 704, ''.join(at(x, abs(x) * -.05, marigold(a, 6)) for x in range(-24, 25, 12))))
    for x in (30, 370): a.add(at(x, 708, post(a)))
    f = a.lin(*RIB[:2], RIB[2], RIB[0])
    for s, c, x in ((1, 'rbL', 30), (-1, 'rbR', 370)):
        a.add(g(c, at(x, 588, path('M0 -9Q44 -3 86 -7T170.6 -8V10Q130 14 86 11T0 9Z', f) + path('M0 -5Q44 1 86 -3T170 -4', stroke='#BFD4FF', sw=1.4, so=.8) + path('M0 6Q44 12 86 8T170 7', stroke='#173CB0', sw=1.2, so=.7), sx=s), svg_origin=True), at(x, 588, path('M-3 0L-13 52L-4 46L2 54L6 2Z', RIB[0]) + path('M2 0L4 58L10 50L18 55L9 -2Z', RIB[2]) + rosette(a, 20)))
    a.add(g('sciss', at(0, 0, scissors(a, 200, 616))))
    a.save(OUT + 'scene.svg')
def cover():   # the reception on the first morning: ribbon and scissors on the tray
    a = Art(400, 480); BG = '#F4F6FA'
    a.add(rect(0, 0, 400, 480, a.lin('#2A3346', '#3A465F')))
    # window wall with city
    a.add(rect(168, 0, 232, 330, a.lin('#BBD3F6', '#EAF1FC', '#FFEBCB')), circ(330, 210, 34, '#FFF6DE'), at(168, 0, f'<g clip-path="{a.clip(rect(0, 0, 232, 330, "#000"))}">' + skyline(a, 240, 330, '#A9BCDD', '#F2F6FF', hmax=150) + at(-20, 0, skyline(a, 260, 330, '#7E96C4', '#FFF1CF', hmax=88)) + '</g>'))
    a.add(*(rect(x, 0, 5, 330, '#1E2738') for x in (168, 244, 320)), rect(168, 96, 232, 4, '#1E2738'))
    # panelled wall with an unwritten sign plate
    a.add(*(rect(x, 0, 1.5, 330, '#1E2738', o=.6) for x in range(24, 168, 24)), rect(30, 118, 112, 46, a.lin('#4A75F5', '#1E4BD8'), 4), rect(30, 118, 112, 46, 'none', 4, stroke='#9FBEFF', sw=1), circ(54, 141, 11, '#fff'), path('M54 130A11 11 0 0 1 54 152Z', '#8FB0F0'), rect(74, 134, 54, 5, '#fff', 2), rect(74, 144, 36, 4, '#BFD4FF', 2), at(86, 176, glow(a, 90, '#7FA2FF', .35)))
    for x, l in ((70, 58), (112, 84), (290, 66)): a.add(line(f'M{x} 0V{l}', '#0F1626', 1.6), at(x, l + 14, glow(a, 60, '#FFE1A0', .7) + path('M-18 6C-18 -16 18 -16 18 6Z', '#F2B04A') + ell(0, 6, 18, 4, '#FFF4D4')))
    a.add(rect(0, 330, 400, 150, a.lin('#C9D2E2', BG)))
    a.add(at(352, 360, ell(0, 2, 34, 7, '#26314A', o=.3) + path('M-20 -44H20L15 0H-15Z', a.lin('#E9EDF5', '#AEB9CC', a=0)) + ''.join(at(0, -44, leaf(l, 17, *c), r=r) for l, r, c in ((96, -48, ('#4F8A64', '#2F6246')), (96, 46, ('#4F8A64', '#2F6246')), (122, -22, ('#64A077', '#3A7353')), (124, 20, ('#64A077', '#3A7353')), (138, -2, ('#7BB58B', '#3F7D5B'))))))
    # reception desk
    a.add(rect(0, 306, 262, 12, a.lin('#FFFFFF', '#C6D0E0'), 2), rect(0, 318, 250, 92, a.lin('#D8A56C', '#9C6A3A', a=70)), *(rect(x, 318, 1.6, 92, '#7E5229', o=.5) for x in range(10, 250, 12)), rect(0, 402, 250, 8, '#26314A'))
    a.add(at(30, 306, rect(-22, -44, 46, 31, '#1A2338', 3) + rect(-19, -41, 40, 25, a.lin('#5B8BFF', '#1E4BD8'), 1) + rect(-3, -14, 8, 10, '#8592A8') + rect(-12, -4, 26, 4, '#8592A8', 1)))
    a.add(at(100, 306, ''.join(at(x, 0, line(f'M0 -22Q{q*4} -36 {q*7} -56', '#4F8A64', 2) + at(q * 7, -58, marigold(a, 8.5, ('#FFFFFF', '#E5ECFA', '#9FBEFF')))) for x, q in ((-4, -2.4), (0, 0), (4, 2.2), (-2, -1), (3, 1))) + path('M-13 -26H13L10 0H-10Z', a.lin('#4A75F5', '#1E4BD8', a=0))))
    a.add(at(186, 306, ell(0, -1, 58, 7, a.lin('#F4F7FC', '#8592A8')) + ell(0, -3, 52, 5, '#1F2E57') + at(-2, -8, f'<g transform="scale(1 .42)">{at(0, 0, scissors(a, 0, 0, .66), r=78)}</g>') + path('M-46 -6C-34 -28 -20 -22 -22 -8C-14 -20 0 -18 -8 -5Z', a.lin(RIB[1], RIB[0])) + path('M18 -5Q36 -26 44 -8T70 6Q74 26 64 44L56 38Q64 22 58 12T36 -2Z', a.lin(RIB[1], RIB[2], RIB[0]))))
    a.add(rect(0, 410, 400, 70, a.lin((BG, 0, 0), (BG, .8, 1))))
    a.save(OUT + 'cover.svg')
scene(); cover()
a = Art(240, 40); a.add(*(rect(i * 14 + 2, 34 - h, 10, h, '#2356E6' if i in (3, 4, 5) else '#B9C4D8') for i, h in enumerate((12, 20, 15, 26, 32, 22, 14, 18, 10)))); a.save(OUT + 'divider.svg')
