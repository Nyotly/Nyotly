"""Training workshop (workshop-001): a marker is pulled across a whiteboard and draws a three-step framework."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/workshop-001/assets/')
G, GD, GL, INK, MID = '#0C8A55', '#075E3A', '#BFE8CF', '#2A3134', '#7C888B'
def wave(x0, x1, y, A, p1=1.0): return 'M' + 'L'.join(f'{x0+(x1-x0)*i/60*p1:.1f} {y-A*math.sin(3*math.pi*i/60*p1):.1f}' for i in range(61))
def pen(d, c=INK, w=3.4): return line(d, c, w)
def ask(): return circ(0, 0, 25, '#fff', stroke=INK, sw=3.4) + pen('M18 18L31 31', G, 6) + pen('M-10 -6Q-8 -14 1 -14Q11 -13 9 -4Q7 1 0 4V8', G) + circ(0, 14, 2.4, G)          # question under a lens
def sketch(): return pen('M-26 -22H26V22H-26Z') + pen('M-17 -11H6M-17 -1H0M-17 9H-5', MID, 2.6) + at(5, 15, path('M0 0L3 -10L23 -34L31 -27L10 -4Z', GL, stroke=G, sw=3, join='round') + pen('M3 -10L10 -4', G, 2.4))   # a plan on paper
def test(): return pen('M-9 -27H9M-6 -27V-9L-25 20Q-27 26 -20 26H20Q27 26 25 20L6 -9V-27') + path('M-15 8Q-6 3 0 8T15 8L22 21Q22 23 19 23H-19Q-22 23 -22 21Z', GL) + pen('M-15 8Q-6 3 0 8T15 8', G, 3) + circ(-5, 16, 2.4, G) + circ(6, 14, 3, G)
def tick(): return circ(0, 0, 17, G) + pen('M-7 0L-2 6L8 -6', '#fff', 4)
def note(c, d, w=46, kind=0):
    lines = {0: 'M-14 -9H12M-14 0H14M-14 9H4', 1: 'M-12 8V-2M-2 8V-10M8 8V-5', 2: 'M-12 0H8M2 -7L10 0L2 7', 3: 'M-10 -6Q0 -14 10 -6Q14 2 4 6L-2 12L-3 6Q-14 4 -10 -6Z'}[kind]
    h = w / 2; return path(f'M{-h+2} {h+3}L{h-2} {h+4}L{h+1} {h-8}H{-h}Z', '#1b2a22', o=.16) + path(f'M{-h} {-h}H{h}V{h-7}Q{h-4} {h} {h-10} {h}H{-h}Z', c) + path(f'M{h} {h-7}Q{h-8} {h-9} {h-10} {h}Q{h-4} {h} {h} {h-7}Z', d) + line(lines, INK, 2.2)
def marker(a, s=1):   # tip at (0,0), leaning right
    b = a.lin(GD, '#17A86A', G, GD, a=0); w = a.lin('#D9DEDD', '#FFFFFF', '#C2C9C8', a=0)
    m = path('M-2 0L2 0L4 -11H-4Z', GD) + path('M-4 -10H4L8 -22H-8Z', '#30383B') + rect(-9, -84, 18, 63, w, 2) + rect(-9, -72, 18, 34, b) + rect(-9, -132, 18, 50, b, 4) + rect(-9.5, -86, 19, 5, GD, 1.5) + rect(4, -128, 3, 40, '#0A4E32', 1.5, o=.5) + rect(-6, -68, 3, 26, '#fff', 1, o=.35)
    return at(0, 0, m, r=28, s=s)
def framework(x0, x1, y, A, k=1, w=5):
    L = x1 - x0; X = lambda p: x0 + L * p
    return (pen(wave(x0, x1, y, A), G, w)), [(X(1/6) + k, y - A + 50 * k, at(0, 0, ask(), s=.8 * k)), (X(.5), y + A - 46 * k, at(0, 0, sketch(), s=.76 * k)), (X(5/6), y - A + 50 * k, at(0, 0, test(), s=.8 * k))], X(1)
def board(a, x, y, w, h):
    al = a.lin('#F4F6F6', '#B9C1C2', '#8F999B'); return (rect(x - 3, y + 10, w + 8, h + 6, '#26382f', 6, o=.13) + rect(x - 9, y - 9, w + 18, h + 18, al, 6) + rect(x - 2, y - 2, w + 4, h + 4, '#8c9798', 3) + rect(x, y, w, h, '#FDFEFD', 2)
        + ''.join(rect(cx, cy, 15, 15, '#5b6769', 3) for cx in (x - 11, x + w - 4) for cy in (y - 11, y + h - 4)))
def mug(a): return line('M20 -30Q38 -30 36 -18Q34 -7 19 -8', G, 6) + path('M-23 -40V-6Q-22 2 0 2Q22 2 23 -6V-40Z', a.lin(GD, '#19A56A', G, a=0)) + ell(0, -40, 23, 6.5, '#E6F5EC') + ell(0, -39.4, 19, 4.8, '#5B3A22')
def pencup(a):
    s = ''.join(at(x, -36, art, r=r) for x, r, art in ((-9, -13, pencil(a, 70, ('#F3B21A', '#D18E0C'))), (10, 12, rect(-4, -56, 8, 56, G, 2) + rect(-4, -56, 8, 20, GD, 2)), (0, 1, rect(-3.5, -64, 7, 64, a.lin('#59656a', '#2A3134', a=0), 2)), (5, 22, rect(-5, -52, 10, 52, '#E8EDEB', 1) + ''.join(line(f'M-5 {-48+i*7}h{5 if i%2 else 3}', MID, 1) for i in range(6)))))
    return ell(2, 1, 34, 6, '#1d2a24', o=.2) + s.replace('scale(1)', '') + path('M-22 -44L-19 0Q0 6 19 0L22 -44Q0 -38 -22 -44Z', a.lin('#3A4448', '#6B787C', '#2A3134', a=0)) + path('M-22 -44Q0 -38 22 -44', stroke='#8b989b', sw=1.6)
def toolbox(a, w=132):   # the kit: a green case, lid up, tools standing in it
    h = w * .4; f = a.lin('#13995F', '#0A7046'); t = ''
    for x, r, art in ((-42, -6, rect(-9, -78, 18, 78, '#F3C63A', 2) + ''.join(line(f'M9 {-74+i*6}h{-8 if i%4==0 else -5}', '#7A5A08', 1.2) for i in range(12))), (-16, 4, rect(-5, -52, 10, 52, '#D7DDDC') + rect(-9, -84, 18, 36, '#30383B', 5) + rect(-9, -72, 18, 4, '#17A86A')), (12, -5, rect(-4, -56, 8, 56, a.lin('#9aa5a7', '#EEF2F1', '#9aa5a7', a=0)) + path('M-13 -56V-74Q-13 -84 -4 -86V-70H4V-86Q13 -84 13 -74V-56Q0 -48 -13 -56Z', a.lin('#8c989a', '#E9EEED', '#8c989a', a=0))), (40, 8, line('M-7 -4L8 -66M7 -4L-8 -66', '#A6B0B2', 5) + circ(-9, -72, 9, 'none', stroke=G, sw=5) + circ(9, -72, 9, 'none', stroke=G, sw=5))): t += at(x, -h * .55, art, r=r)
    return ell(4, 2, w * .58, 9, '#1d2a24', o=.22) + path(f'M{-w*.5} {-h}L{-w*.44} {-h-12}H{w*.44}L{w*.5} {-h}Z', '#064A2E') + t + rect(-w / 2, -h, w, h, f, 7) + rect(-w / 2, -h, w, 9, '#1BB372', 4) + rect(-w * .13, -h * .74, w * .26, h * .36, '#E9EFEC', 3) + rect(-w * .05, -h * .66, w * .1, h * .2, '#8c989a', 2) + ''.join(rect(x, -h * .92, 8, h * .84, '#085335', 2, o=.55) for x in (-w * .42, w * .42 - 8))
def book(a):   # spiral notebook lying on the table
    return path('M-62 10L-40 -26H58L70 10Z', '#1d2a24', o=.18) + path('M-66 5L-44 -31H54L66 5Z', '#30383B') + path('M-62 2L-42 -31H52L62 2Z', '#fff') + ''.join(line(f'M{-50+i*4.6} {-5-i*6.4}H{46-i*1.6}', '#BFD3C8', 1.2) for i in range(4)) + line('M-40 -11Q-30 -20 -22 -11T-6 -11T8 -12', G, 2.4) + ''.join(line(f'M{-38+i*9.6} -28v-7', '#8c989a', 2) for i in range(10)) + at(40, -6, rect(-2.6, -46, 5.2, 46, '#F3B21A', 1) + path('M-2.6 0L0 7L2.6 0Z', '#E9C99C'), r=62)
def scene():
    a = Art(400, 820)
    a.add(rect(0, 0, 400, 620, a.lin('#DDE7E2', '#EEF4F1', '#E1EAE5', a=60)))
    a.add(g('day', path('M-20 -20H250L60 640H-60Z', '#fff', o=.45), path('M190 -10H290L130 600H40Z', '#fff', o=.22)))
    a.add(line('M0 585H400', '#C5D2CB', 2), rect(0, 586, 400, 34, '#CFDAD4'))
    # board
    x, y, w, h = 30, 252, 340, 286; a.add(board(a, x, y, w, h))
    ln, nodes, xe = framework(66, 334, 392, 66); cp = a.clip(rect(x, y, w, h, 2))
    cover = g('wipe', rect(66, 300, 420, 184, '#FDFEFD'), svg_origin=True)
    a.add(f'<g clip-path="{cp}">{ln}{cover}</g>', circ(66, 392, 7, '#fff', stroke=G, sw=4))
    a.add(g('grid', *(circ(x + 17 + i * 18, y + 17 + j * 18, .9, '#C9D6D0') for i in range(18) for j in range(15))))
    a.add(*(g(f'nd n{i}', at(nx, ny, art + circ(0, 0, 30, '#fff', fo=0))) for i, (nx, ny, art) in enumerate(nodes)), g('nd n3', at(xe + 4, 392, tick())))
    for i, (nx, ny, c, d, r, k) in enumerate(((66, 292, '#C7EBD5', '#8FCFAB', -5, 0), (200, 288, '#FBE58A', '#E2C04A', 4, 3), (110, 498, '#FBE58A', '#E2C04A', 3, 1), (292, 498, '#C7EBD5', '#8FCFAB', -4, 2))): a.add(g(f'stk k{i}', at(nx, ny, note(c, d, 44, k), r=r)))
    a.add(rect(52, 545, 296, 9, a.lin('#EEF1F1', '#98A3A5'), 3), rect(52, 553, 296, 4, '#7f8b8d', 2), at(300, 545, rect(-24, -15, 48, 11, '#30383B', 3) + rect(-24, -6, 48, 6, '#BFD3C8', 1)), *(rect(62, 538, 40, 7, c, 3) + rect(62, 538, 13, 7, d, 3) for c, d in (('#E8EDEB', '#C98B12'),)))
    # table
    a.add(rect(0, 612, 400, 208, a.lin('#FBFCFB', '#DCE5E0')), rect(0, 612, 400, 3, '#fff'), path('M0 640L400 622V612H0Z', '#1d2a24', o=.05))
    a.add(at(64, 648, pencup(a)), at(304, 672, toolbox(a)), at(176, 676, mug(a)), at(110, 742, book(a), s=1.05), at(262, 736, g('pads', note('#FBE58A', '#E2C04A', 52, 0) + at(48, 10, note('#C7EBD5', '#8FCFAB', 46, 2), r=9)), s=1), )
    a.add(g('marker', at(66, 392, marker(a, 1.12)), svg_origin=True))
    a.save(OUT + 'scene.svg')
def cover():
    a = Art(400, 480); a.add(rect(0, 0, 400, 480, '#fff'), rect(0, 0, 400, 480, a.tile(20, 20, circ(10, 10, 1, '#CBD9D2'))))
    a.add(rect(0, 0, 400, 22, a.lin('#EDF1F0', '#A9B3B4')), rect(0, 21, 400, 3, '#7f8b8d'), rect(0, 24, 400, 26, a.lin(('#26382f', 0, .12), ('#26382f', 1, 0))))
    ln, nodes, xe = framework(32, 352, 224, 86, 1.24, 6); a.add(ln, circ(32, 224, 8, '#fff', stroke=G, sw=5), *(at(nx, ny, art) for i, (nx, ny, art) in enumerate(nodes)), at(xe + 6, 224, tick(), s=1.3))
    for nx, ny, c, d, r, k, w in ((52, 80, '#C7EBD5', '#8FCFAB', -6, 0, 60), (196, 88, '#FBE58A', '#E2C04A', 4, 3, 64), (344, 92, '#C7EBD5', '#8FCFAB', 5, 1, 54), (82, 362, '#FBE58A', '#E2C04A', 4, 2, 62), (346, 344, '#FBE58A', '#E2C04A', -5, 0, 56)): a.add(at(nx, ny, note(c, d, w, k), r=r))
    a.add(at(212, 390, line('M-66 0Q-20 -9 60 -3', GL, 12)), at(262, 398, path('M-6 6Q50 -20 96 -60L104 -48Q60 0 0 12Z', '#1d2a24', o=.08) + marker(a, 1.25)))
    a.save(OUT + 'cover.svg')
def divider():
    a = Art(240, 40); a.add(line(wave(20, 196, 20, 11), G, 3.4), circ(20, 20, 5, '#fff', stroke=G, sw=3), at(208, 20, tick(), s=.62)); a.save(OUT + 'divider.svg')
scene(); cover(); divider()
