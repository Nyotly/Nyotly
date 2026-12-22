"""Employee appreciation (employee-appreciation-001): five last thank-you notes fly from the desk and complete a heart of notes on the wall."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/employee-appreciation-001/assets/')
TEAL, DEEP, INK = '#0E6E70', '#084A4D', '#17403F'
HEART = ('.XX.XX.', 'XXXXXXX', 'XXXXXXX', '.XXXXX.', '..XXX..', '...X...')
CELLS = [(r, c) for r, row in enumerate(HEART) for c, x in enumerate(row) if x == 'X']
HOLES = [(1, 1), (3, 2), (2, 3), (4, 4), (1, 5)]
D = {   # small pen drawings, about 26 wide, centred
 'heart': 'M0 9C-14 0 -11 -10 -5 -10Q0 -10 0 -5Q0 -10 5 -10C11 -10 14 0 0 9Z', 'smile': 'M-10 0A10 10 0 1 1 10 0A10 10 0 1 1 -10 0M-4 -3V-2M4 -3V-2M-5 3Q0 8 5 3',
 'star': 'M' + 'L'.join('%.1f %.1f' % pt(11 if i % 2 == 0 else 4.8, -90 + i * 36) for i in range(10)) + 'Z', 'cup': 'M-9 -4H6V4Q6 9 0 9H-3Q-9 9 -9 4ZM6 -2Q12 -2 11 2Q10 5 6 4M-5 -8Q-7 -10 -5 -12M1 -8Q-1 -10 1 -12',
 'sun': 'M-5 0A5 5 0 1 1 5 0A5 5 0 1 1 -5 0' + ''.join('M%.1f %.1fL%.1f %.1f' % (*pt(8, i * 45), *pt(11, i * 45)) for i in range(8)), 'hand': 'M-9 -1H-5V9H-9ZM-5 0L0 -10Q4 -10 3 -5L2 -2H9Q11 0 9 7Q8 9 5 9H-5',
 'flower': ''.join('M0 -3Q%.1f %.1f %.1f %.1fQ%.1f %.1f 0 -3' % (pt(9, a - 24)[0], pt(9, a - 24)[1] - 3, pt(9, a)[0], pt(9, a)[1] - 3, pt(9, a + 24)[0], pt(9, a + 24)[1] - 3) for a in range(-90, 270, 72)) + 'M0 6V12', 'gift': 'M-9 -2H9V10H-9ZM-11 -6H11V-2H-11ZM0 -6V10M0 -6Q-9 -7 -6 -12Q-2 -14 0 -6Q2 -14 6 -12Q9 -7 0 -6', 'plane': 'M-11 2L11 -8L3 9L-1 3ZM-1 3L11 -8M-1 3L-3 9'}
KIND = ['heart', 'cup', 'smile', 'star', 'hand', 'sun', 'flower', 'plane', 'gift']
YEL = [('#FFE071', '#FFC93A'), ('#FFD34D', '#FBB724'), ('#FFF0B0', '#FFDF7A'), ('#FFFFFF', '#EDF3EF'), ('#FFB07A', '#FF8F55'), ('#C9F0E4', '#9ADBCB')]
def note(a, k, c, w=41, lines=True, pin=None):   # a sticky note with a lifted corner, centred on (0,0)
    h = w / 2; lift = w * .1
    return a.sym(path(f'M{-h+3} {h-2}Q0 {h+4} {h-1} {h+3}L{h} {h-8}H{-h+2}Z', '#052B2C', o=.3) + path(f'M{-h} {-h}H{h}V{h-lift*.2}Q{h*.2} {h+.6} {-h} {h-lift*.6}Z', a.lin(*c)) + rect(-h, -h, w, w * .13, '#fff', o=.22)
        + at(0, -w * .06 if lines else 0, line(D[k], INK, 1.7), s=w / 46) + (line(f'M{-h*.6} {h*.62}H{h*.55}', INK, 1.1, o=.45) if lines else ''))
def pick(r, c): return KIND[(r * 4 + c * 5) % 9], [0, 1, 2, 0, 3, 1, 4, 0, 5, 2][(r * 3 + c * 7) % 10]
def mug(a, h=52, c=('#FF9A62', '#E9682D', '#C24E1B')): return shadow(h * .6, 6, .3) + line(f'M{h*.4} {-h*.75}Q{h*.8} {-h*.8} {h*.72} {-h*.42}Q{h*.64} {-h*.16} {h*.36} {-h*.2}', c[1], 6) + path(f'M{-h*.42} {-h}V{-h*.14}Q{-h*.42} 0 {-h*.24} 0H{h*.24}Q{h*.42} 0 {h*.42} {-h*.14}V{-h}Z', a.lin(c[1], c[0], c[2], a=0)) + ell(0, -h, h * .42, h * .09, '#FFE1CC') + ell(0, -h, h * .35, h * .065, '#6B3A1E') + at(0, -h * .48, path(D['heart'], '#FFF6DC'), s=h / 46)
def plant(a, h=130):
    o = ''.join(at(x, -44, leaf(l, 13, '#6FC08B', '#2F8A63'), r=r) for x, l, r in ((-3, 78, -46), (3, 78, 48), (-2, 92, -20), (3, 88, 24), (0, 100, 2)))
    return shadow(30, 6, .3) + o + path('M-24 -50H24L17 0H-17Z', a.lin('#FFFFFF', '#C6D8D3', a=0)) + rect(-27, -56, 54, 10, '#F2F7F4', 3)
def pens(a): return shadow(22, 5, .3) + ''.join(at(x, -34, rect(-3, -44, 6, 44, c, 2) + path('M-3 -44L0 -52L3 -44Z', '#F6DEB8'), r=r) for x, r, c in ((-7, -12, '#FFC93A'), (2, 3, '#FF8F55'), (8, 14, '#F2F7F4'))) + rect(-17, -40, 34, 40, a.lin('#0B5557', '#2FA39D', '#0B5557', a=0), 4) + ell(0, -40, 17, 3.6, '#06393B')
def scene():
    a = Art(400, 820); S, X0, Y0 = 47, 200 - 3 * 47, 262
    a.add(rect(0, 0, 400, 620, a.lin('#0B5B5E', '#128083', '#0E6E70')), at(200, 390, glow(a, 270, '#7FE3D2', .34)))
    a.add(*(line(f'M{x} 0V600', '#fff', 1, o=.05) for x in range(20, 400, 40)))
    a.add(bulbs(a, -10, -4, 200, 2, 7, 7), bulbs(a, 200, 2, 410, -4, 7, 7), g('lights', *(at(-10 + 210 * i / 7 if i < 8 else 200 + 210 * (i - 7) / 7, 5 + 28 * (t := (i % 7) / 7) * (1 - t), glow(a, 26, '#FFE08A', .8)) for i in range(15))))
    a.add(g('aura', at(200, 380, glow(a, 230, '#FFE9A0', .6))))
    pos = lambda r, c: (X0 + c * S, Y0 + r * S)
    holes = ''.join(at(*pos(r, c), rect(-19, -19, 38, 38, '#063F41', 2, o=.55) + rect(-19, -19, 38, 38, 'none', 2, stroke='#BFF0E4', sw=1.4, dash='4 4')) for r, c in HOLES)
    wall = ''.join(at(*pos(r, c), note(a, pick(r, c)[0], YEL[pick(r, c)[1]]), r=((r * 7 + c * 5) % 7 - 3) * 1.1) for r, c in CELLS if (r, c) not in HOLES)
    desk = rect(0, 588, 400, 232, a.lin('#F2C88F', '#D99A5B', '#B87440')) + rect(0, 588, 400, 5, '#FFE0B3') + ''.join(line(f'M0 {y}Q140 {y+6} 400 {y-3}', '#B87440', 1.2, o=.5) for y in (628, 672, 708, 752, 790))
    a.add(desk, at(48, 612, pens(a)), at(104, 616, mug(a, 46)), at(328, 612, plant(a), s=.92))
    looks = [('heart', 0), ('star', 4), ('smile', 1), ('hand', 5), ('cup', 3)]; loose = ''
    for i, ((r, c), (k, q)) in enumerate(zip(HOLES, looks)):
        x, y = pos(r, c); sx, sy = 52 + i * 74, 660 + (0, 9, -4, 8, 1)[i]
        loose += g(f'nt n{i}', circ(x, y, 34, '#fff', fo=0), at(x, y, note(a, k, YEL[q], 43)), tap=True, st=f'--x:{sx-x:.1f}px;--y:{sy-y:.1f}px;--t:{(-9, 7, -4, 10, -8)[i]}deg')
    a.add(g('heart', holes, wall, loose, svg_origin=True)); a.save(OUT + 'scene.svg')
def cover():   # the finished heart, seen from above on a yellow table
    a = Art(400, 480); a.add(rect(0, 0, 400, 480, '#FFD34D'), at(200, 220, glow(a, 198, '#FFEFB0', .9)))
    C = [('#FFFFFF', '#E6F1ED'), ('#19898A', '#0E6E70'), ('#FFA36C', '#F47E40'), ('#C9F0E4', '#93D8C8'), ('#FFFFFF', '#E6F1ED'), ('#0E6E70', '#084A4D')]
    def n2(k, c):
        w = 48; h = 24; ink = '#FFFFFF' if c in (C[1], C[5]) else INK
        return a.sym(path(f'M{-h+4} {h-2}Q0 {h+7} {h+1} {h+5}L{h+2} {h-12}H{-h+2}Z', '#A86E00', o=.35) + path(f'M{-h} {-h}H{h}V{h-1}Q{h*.2} {h+1} {-h} {h-4}Z', a.lin(*c)) + rect(-h, -h, w, 7, '#fff', o=.16) + at(0, -3, line(D[k], ink, 1.8), s=1.12) + line(f'M-15 17H13', ink, 1.3, o=.5))
    for r, c in CELLS: a.add(at(200 + (c - 3) * 53, 78 + r * 53, n2(KIND[(r * 5 + c * 4) % 9], C[(r * 5 + c * 3 + (r * c) % 2) % 6]), r=((r * 5 + c * 11) % 9 - 4) * 1.3))
    a.add(at(48, 366, circ(4, 7, 37, '#A86E00', o=.3) + line('M26 24Q50 34 46 48', '#E9682D', 9) + circ(0, 0, 36, '#F47E40') + circ(0, 0, 30, '#FFE1CC') + circ(0, 0, 27, '#7A4420') + path('M0 13C-16 2 -13 -11 -6 -11Q0 -11 0 -5Q0 -11 6 -11C13 -11 16 2 0 13Z', '#E8B98A')))
    a.add(at(330, 372, rect(-48, -1, 100, 11, '#A86E00', 5, o=.3) + rect(-52, -8, 84, 12, a.lin('#19898A', '#084A4D'), 4) + path('M32 -8L50 -2L32 4Z', '#F2E3C4') + path('M44 -4L50 -2L44 0Z', INK) + rect(-52, -8, 14, 12, '#F47E40', 4), r=-38))
    a.save(OUT + 'cover.svg')
def divider():
    a = Art(240, 40)
    for i, (k, c) in enumerate((('smile', 5), ('star', 0), ('heart', 4), ('cup', 3), ('flower', 5))): a.add(at(56 + i * 32, 19, note(a, k, YEL[c], 27, False), r=(-6, 4, 0, -5, 6)[i]))
    a.save(OUT + 'divider.svg')
scene(); cover(); divider()
