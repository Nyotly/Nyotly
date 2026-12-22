"""Annual General Meeting (annual-general-meeting-001): a white notice, a desk embosser, and the seal it leaves."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/annual-general-meeting-001/assets/')
GRN, DK, MID, PALE, PAPER = '#14503B', '#0B3325', '#2C7A5B', '#C9DED3', '#FDFDFB'
def curve(R0, amp, n, ph=0, k=360): return 'M' + 'L'.join('%.1f %.1f' % pt(R0 + amp * math.cos(n * math.radians(i * 360 / k) + ph), i * 360 / k) for i in range(k)) + 'Z'
def rosette(r0, r1, n, c, w=.6, layers=4): m, am = (r0 + r1) / 2, (r1 - r0) / 2; return ''.join(line(curve(m, am, n, j * math.pi / layers * 2 / 1, 300), c, w) for j in range(layers))
def scallop(r, n, d, f, **k): return path(curve(r, d, n, 0, n * 8), f, **k)
def leafs(c, w=0):   # two laurel twigs that meet at the foot
    o = ''
    for s in (-1, 1):
        o += line('M' + 'L'.join('%.1f %.1f' % pt(25, 90 - s * t) for t in range(8, 150, 8)), c, 1.2)
        for t in range(18, 150, 17):
            x, y = pt(25, 90 - s * t)
            for q in (-1, 1): o += at(x, y, path('M0 0C-3 -3 -3 -8 0 -11C3 -8 3 -3 0 0Z', c), r=(180 - s * t) + (-90 if s > 0 else 90) * 1 + q * 34 + 0, s=.86)
    return o
def seal(a, r=80):   # drawn at r = 80: a blind-embossed rope ring in the paper, a green wafer with a raised pattern inside
    rope = ring(48, 71, a.sym(line('M-3.4 -5Q3.4 -2 3.4 5', '#A9B7AE', 2.2) + line('M-4.3 -5.4Q2.5 -2.4 2.5 4.6', '#FFFFFF', 1.8)), 0, 90)
    o = circ(0, 0, 80, a.rad(('#F2F5F1', .72), ('#DCE4DD', .9), ('#F8FAF7', 1))) + circ(.8, 1, 78, 'none', stroke='#A9B7AE', sw=1.4) + circ(-.6, -.8, 78, 'none', stroke='#fff', sw=1.6) + rope
    o += scallop(61, 40, 1.8, '#0A2A1E', o=.28, t='translate(1.2 2.4)') + scallop(61, 40, 1.8, a.lin(MID, GRN, DK, a=60)) + circ(0, 0, 55, 'none', stroke='#0A2E21', sw=1.6) + circ(-.6, -.8, 55, 'none', stroke='#6FB396', sw=.8)
    for dx, dy, c in ((.9, 1.1, '#07241A'), (-.4, -.5, '#8CC9AE')): o += at(dx, dy, a.sym(rosette(37, 53, 24, c, .7, 3) + circ(0, 0, 34.5, 'none', stroke=c, sw=1) + leafs(c) + ring(8, 0, path('M0 -2C-3.4 -6 -3 -11 0 -14C3 -11 3.4 -6 0 -2Z', c)) + circ(0, 0, 16.5, 'none', stroke=c, sw=.9)))
    return f'<g transform="scale({r/80:.3f})">{o}</g>'
def paper(a, x, y, w, h): return rect(x + 3, y + 7, w, h, '#04160F', 2, o=.35) + rect(x + 1, y + 3, w, h, '#DDE3DC', 2) + rect(x, y, w, h, a.lin('#FFFFFF', PAPER, '#F1F3EE', a=70), 2)
def guil(a, vert=False, c=GRN, S=24, H=30):   # a strip of woven security lines, as on old share certificates
    def wave(k, ph, am): return line('M' + 'L'.join('%.1f %.1f' % ((H/2 + am * math.sin(t / S * 2 * math.pi * k + ph), t) if vert else (t, H/2 + am * math.sin(t / S * 2 * math.pi * k + ph))) for t in range(-2, S + 3, 1)), c, .7)
    t = ''.join(wave(1, j * math.pi / 3, 12) for j in range(6)) + wave(2, 0, 4) + wave(2, math.pi, 4)
    return a.tile(H if vert else S, S if vert else H, t)
def press(a):   # the embosser from above: round head, brass ring with a scale that fills while the guest presses, long lever
    brass = a.lin('#F4E3AE', '#B7923F', '#7C5D1F', a=60); lac = a.lin('#2F7D5E', GRN, '#0A2E21', a=0)
    ticks = ''.join(at(*pt(83, -90 + i * 10), g('ag-t', rect(-1.7, -5, 3.4, 10, '#0D3B2B', 1.4), st=f'--i:{i}'), r=i * 10) for i in range(36))
    lever = path('M-27 60L-33 330H33L27 60Z', lac) + path('M-19 70L-24 330H-16L-13 70Z', '#7FBFA3', o=.45) + rect(-31, 112, 62, 13, brass, 3) + rect(-30, 116, 60, 1.6, '#fff', o=.5)
    head = circ(0, 0, 94, a.lin('#3B8D6C', '#0F4431', '#08261B', a=60)) + circ(0, 0, 90, brass) + circ(0, 0, 90, 'none', stroke='#FFF6D8', sw=1, o=.7) + ticks
    head += circ(0, 0, 73, '#08261B') + circ(0, 0, 71, a.lin('#2F7D5E', GRN, DK, a=60)) + circ(0, 0, 54, 'none', stroke='#0A2E21', sw=2) + circ(-.7, -1, 54, 'none', stroke='#6FB396', sw=1)
    head += ring(30, 62, a.sym(rect(-1.2, -5, 2.4, 10, '#0A2E21', 1.2) + rect(-2.2, -5, 1, 10, '#5FA386', .5)))
    head += circ(2, 4, 34, '#061F16', o=.5) + circ(0, 0, 33, brass) + circ(0, 0, 28, a.rad(('#FFF3C9', 0), ('#CDA650', .55), ('#8D6B27', 1), cx=.36, cy=.3, r=.85)) + ell(-9, -12, 9, 5, '#fff', o=.45, t='rotate(-35 -9 -12)')
    return lever + head
def scene(a):
    a.add(rect(0, 0, 400, 820, a.lin('#1B5E46', '#114434', '#0A2E21', a=70)), rect(0, 0, 400, 820, a.tile(9, 9, circ(2, 2, .7, '#062218', o=.5) + circ(6.5, 6.5, .7, '#3B8D6C', o=.25))))
    a.add(at(8, 14, paper(a, 22, 34, 352, 640), r=1.1), at(-3, 6, paper(a, 22, 34, 352, 640), r=-.7), paper(a, 24, 34, 352, 640))
    a.add(rect(38, 48, 324, 612, 'none', 1, stroke=GRN, sw=1.6), rect(42, 52, 316, 604, 'none', 1, stroke=GRN, sw=.6))
    a.add(rect(60, 330, 280, 1.4, GRN))
    for i in range(3):   # the agenda: three numbered, ruled lines
        y = 356 + i * 32; a.add(f'<text x="64" y="{y}" font-family="Georgia,Times New Roman,serif" font-size="15" fill="{GRN}">{i+1}</text>', rect(88, y - 1, 252, .8, '#A9C2B5'))
    a.add(at(200, 546, g('ag-seal', seal(a, 80))))
    a.add(g('ag-sh', at(206, 562, f'<g opacity=".4">' + circ(0, 0, 97, '#04160F') + path('M-32 60L-38 330H40L30 60Z', '#04160F') + '</g>')))
    a.add(g('ag-press', at(200, 546, press(a))))
def border(a, W, H, S=1):   # certificate border: words go in the middle
    b, m = 30, 14; h, v = guil(a, False), guil(a, True); o = rect(0, 0, W, H, PAPER)
    for x, y, w, hh, f, t in ((m, m, W - 2*m, b, h, f'{m} {m}'), (m, H - m - b, W - 2*m, b, h, f'{m} {H-m-b}'), (m, m, b, H - 2*m, v, f'{m} {m}'), (W - m - b, m, b, H - 2*m, v, f'{W-m-b} {m}')):
        o += f'<g transform="translate({t})">' + rect(0, 0, w, hh, '#EDF4EF') + rect(0, 0, w, hh, f) + '</g>'
    for d, w in ((0, 1.8), (b, 1), (b + 5, .6)): o += rect(m + d, m + d, W - 2*(m+d), H - 2*(m+d), 'none', stroke=GRN, sw=w)
    for x in (m + b/2, W - m - b/2):
        for y in (m + b/2, H - m - b/2): o += at(x, y, a.sym(rect(-17, -17, 34, 34, GRN) + rosette(5, 15, 10, '#CFE5DA', .7, 3) + circ(0, 0, 3.4, '#fff')))
    return o
def cover(a, W, H, r):
    a.add(border(a, W, H)); y = H - 14 - r * .84
    a.add(at(W/2 + 1, y + 3, circ(0, 0, r, '#04160F', o=.16)), at(W/2, y, circ(0, 0, r, PAPER) + seal(a, r)))
a = Art(); scene(a); a.save(OUT + 'scene.svg')
for n, w, h, r in (('cover', 400, 820, 46), ('wide', 1440, 900, 74)):
    a = Art(w, h); cover(a, w, h, r); a.save(OUT + n + '.svg'); s = open(OUT + n + '.svg').read(); open(OUT + n + '.svg', 'w').write(s.replace('<svg ', '<svg preserveAspectRatio="none" ', 1))
a = Art(300, 30); a.add(line('M0 15H122M178 15H300', GRN, .9), at(150, 15, rosette(4, 14, 12, GRN, .7, 4))); a.save(OUT + 'divider.svg')
