"""Company Annual Day (annual-function-001): a stage whose LED wall flips over tile by tile in a wave."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/annual-function-001/assets/')
NIGHT, DEEP, VIO, LIL, TEAL, MINT, WHITE = '#160A33', '#2C1460', '#6A34D9', '#CDB4FF', '#0FB3A3', '#B4F5E8', '#FFFFFF'
S = 30
def face(a, c, r):   # what a tile shows after the flip: a flat colour and one dot, together a dotted wave
    x, y = (c + .5) / 12, r + .5
    w1 = 8.6 + 1.5 * math.sin(x * 5.2 + .4); w2 = 11.4 + 1.3 * math.sin(x * 4.6 + 2.5); w3 = 13.6 + .9 * math.sin(x * 6 + 4.2)
    if y < w1: d = w1 - y; bg, fg, k = DEEP, VIO, max(.09, .42 - d * .085)
    elif y < w2: bg, fg, k = TEAL, MINT, .14 + .30 * (y - w1) / (w2 - w1)
    elif y < w3: bg, fg, k = LIL, VIO, .12 + .32 * (y - w2) / max(.8, w3 - w2)
    else: bg, fg, k = VIO, WHITE, .1 + .1 * (y - w3)
    return a.sym(rect(-14.4, -14.4, 28.8, 28.8, bg, 1.5) + circ(0, 0, round(S * min(k, .44), 0), fg))
def back(a, c, r): return a.sym(rect(-14.4, -14.4, 28.8, 28.8, '#241150' if (c + r) % 2 else '#2A155C', 1.5) + circ(0, 0, 2, '#4B2E93'))
def truss(y, w=400):
    return rect(0, y, w, 3, '#5B4696') + rect(0, y + 17, w, 3, '#46347A') + ''.join(line(f'M{x} {y+18}L{x+12} {y+2}L{x+24} {y+18}', '#46347A', 1.8) for x in range(0, w, 24))
def lamp(c): return rect(-2, 0, 4, 8, '#46347A') + path('M-8 8H8L10 26H-10Z', '#0E0624') + ell(0, 26, 10, 3.4, c)
def lectern(a): return path('M-24 0H24V-5H-24Z', '#0E0624') + path('M-15 -5L-19 -66H19L15 -5Z', '#F3EDFF') + path('M0 -5V-66H19L15 -5Z', '#D9CBF8') + path('M-27 -66L-23 -76H25L27 -66Z', WHITE) + circ(0, -40, 9, TEAL) + line('M8 -76Q8 -94 -2 -98', '#0E0624', 2) + ell(-4, -99, 5, 3, '#0E0624')
def award(h, c): return path(f'M-9 0H9V-6H-9Z', '#0E0624') + path(f'M-7 -6L-9 {-h}L5 {-h-8}L8 -6Z', c) + path(f'M1 -6L-1 {-h-4}L5 {-h-8}L8 -6Z', WHITE, o=.45)
def crowd(y, n, r, c, off=0):   # heads and shoulders of the audience, seen from behind
    o = ''
    for i in range(n):
        x = off + i * 400 / (n - 1); k = r * (1 + .1 * math.sin(i * 2.3)); dy = 5 * math.sin(i * 1.7)
        o += at(x, y + dy, path(f'M{-k*2.05} {k*4.6}Q{-k*2} {k*1.75} {-k*.62} {k*1.42}V{k*.7}H{k*.62}V{k*1.42}Q{k*2} {k*1.75} {k*2.05} {k*4.6}Z', c) + ell(0, 0, k * .86, k * 1.08, c) + (ell(0, k * .1, k * 1.02, k * 1.18, c) + path(f'M{-k} 0V{k*1.5}Q0 {k*1.9} {k} {k*1.5}V0Z', c) if i % 3 == 1 else circ(0, -k * 1.05, k * .42, c) if i % 5 == 3 else ''))
    return o
def scene(a):
    a.add(rect(0, 0, 400, 820, NIGHT), truss(44), *(at(x, 60, lamp(LIL if i % 2 else MINT)) for i, x in enumerate((46, 108, 170, 230, 292, 354))))
    a.add(rect(13, 91, 374, 464, '#0E0624', 4), rect(16, 94, 368, 458, '#3E2A80', 3), rect(19, 97, 362, 452, '#0E0624'))
    for r in range(15):
        for c in range(12):
            d = round(c * 46 + r * 26 + 60 * math.sin(r * .7)) + 60
            a.add(at(35 + c * S, 113 + r * S, g('af-b', back(a, c, r), st=f'--d:{d}ms') + g('af-f', face(a, c, r), st=f'--d:{d}ms')))
    a.add(g('af-hint', *(at(35 + c * S, 113 + r * S, face(a, c, r)) for c, r in ((5, 8), (6, 8), (5, 9), (6, 9)))))   # four tiles already awake
    a.add(path('M0 556H400V648H0Z', '#3A1F7C'), path('M46 556H354L400 640H0Z', '#4A2A99'))
    a.add(g('af-lit', path('M70 556H330L382 640H18Z', '#1A8F92'), path('M118 556H282L312 640H88Z', '#5CD6C6', o=.55)))
    a.add(rect(0, 640, 400, 6, LIL), rect(0, 646, 400, 174, '#22104D'), *(rect(8 + i * 33, 654, 22, 3, '#4B2E93') for i in range(12)))
    a.add(at(78, 626, ell(0, 1, 34, 5, NIGHT, o=.45) + lectern(a)))
    a.add(at(312, 626, ell(0, 1, 52, 5, NIGHT, o=.45) + path('M-44 0V-34H44V0Z', '#F3EDFF') + path('M-44 0V-34H-30L-34 0ZM10 0L12 -34H30L30 0Z', '#D9CBF8') + rect(-48, -38, 96, 5, WHITE) + ''.join(at(x, -38, award(h, c)) for x, h, c in ((-32, 24, TEAL), (-10, 32, VIO), (12, 38, TEAL), (34, 26, VIO)))))
    a.add(crowd(694, 9, 13, '#2F1A66', 6), crowd(735, 7, 19, '#0E0624', -4))
def icon(k):
    if k == 'mic': return rect(-14, -40, 28, 50, WHITE, 14) + line('M-24 -10V-4A24 24 0 0 0 24 -4V-10M0 20V38M-16 38H16', WHITE, 6) + line('M-6 -28H6M-6 -18H6', TEAL, 4)
    if k == 'cup': return path('M-24 -38H24V-14A24 24 0 0 1 -24 -14Z', WHITE) + line('M-24 -30H-38Q-38 -8 -20 -6M24 -30H38Q38 -8 20 -6', WHITE, 5) + rect(-4, 8, 8, 18, WHITE) + rect(-20, 26, 40, 11, WHITE, 2) + star5(12, VIO).replace('<path', '<path transform="translate(0 -18)"')
    if k == 'note': return ell(-18, 26, 14, 11, DEEP) + ell(24, 18, 14, 11, DEEP) + path('M-9 26V-34L38 -44V18H31V-22L-2 -15V26Z', DEEP)
    if k == 'spot': return path('M-16 -40H16L22 -18H-22Z', DEEP) + path('M-22 -12H22L44 44H-44Z', WHITE)
    if k == 'plate': return circ(0, 0, 26, WHITE) + circ(0, 0, 17, 'none', stroke=TEAL, sw=3.4) + line('M-39 -30V32M-44 -30V-18Q-39 -11 -34 -18V-30M39 -30V32M39 -30Q46 -18 39 0', WHITE, 4)
    if k == 'clap': return ''.join(line(f'M{math.cos(t)*18:.1f} {math.sin(t)*18:.1f}L{math.cos(t)*40:.1f} {math.sin(t)*40:.1f}', VIO, 7) for t in (i * math.pi / 4 for i in range(8))) + circ(0, 0, 9, DEEP)
    if k == 'bars': return ''.join(rect(-40 + i * 17, 36 - h, 12, h, MINT if i % 2 else WHITE, 2) for i, h in enumerate((28, 54, 74, 46, 62)))
def dots(a, bg, fg, up=True): return rect(-50, -50, 100, 100, bg) + ''.join(circ(-40 + i * 20, -40 + j * 20, 1.5 + (j if up else 4 - j) * 1.9, fg) for i in range(5) for j in range(5))
def cover(a):   # the tiles come close: what the evening holds
    P = [[('d', DEEP, VIO, 1), ('spot', TEAL), ('d', VIO, LIL, 0), ('mic', DEEP)],
         [('note', LIL), ('d', VIO, WHITE, 1), ('cup', VIO), ('d', TEAL, MINT, 1)],
         [('d', TEAL, MINT, 0), ('clap', MINT), ('d', DEEP, TEAL, 1), ('note2', LIL)],
         [('bars', VIO), ('d', LIL, VIO, 1), ('plate', TEAL), ('d', DEEP, LIL, 0)],
         [('d', DEEP, VIO, 1), ('note', LIL), ('d', VIO, LIL, 1), ('d', TEAL, MINT, 1)]]
    a.add(rect(0, 0, 400, 480, NIGHT))
    for j, row in enumerate(P):
        for i, t in enumerate(row):
            if t[0] == 'd': s = dots(a, *t[1:])
            elif t[0] == 'note2': s = rect(-50, -50, 100, 100, LIL) + ''.join(at(x, y, award(h, c), s=1.15) for x, y, h, c in ((-26, 34, 28, VIO), (1, 34, 42, DEEP), (27, 34, 32, VIO)))
            else: s = rect(-50, -50, 100, 100, t[1]) + icon(t[0])
            a.add(at(50 + i * 100, 50 + j * 100, s, s=.97))
a = Art(); scene(a); a.save(OUT + 'scene.svg')
a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
a = Art(240, 24); a.add(*(rect(i * 24 + 2, 2, 20, 20, (VIO, TEAL, LIL, VIO, DEEP)[i % 5], 2) + circ(i * 24 + 12, 12, 2 + abs(4.5 - i) * 1.1, (WHITE, MINT, VIO, LIL, TEAL)[i % 5]) for i in range(10))); a.save(OUT + 'divider.svg')
