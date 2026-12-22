"""Shop Opening (shop-opening-001): a bazaar shopfront with a hand-painted board; the guest rolls up the painted shutter and the first coconut is broken."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/shop-opening-001/assets/')
RED, BLUE, YEL, MINT, INK = '#C62A1E', '#14506B', '#FFCF3A', '#7CC5AE', '#3A1A12'
FILL = {'almond': ('#B26A35', '#7E431B'), 'cashew': ('#F3DFB4', '#D3B27A'), 'raisin': ('#8A5A2A', '#5B3517'), 'pista': ('#A9BE6A', '#74893C'), 'chilli': ('#D8361F', '#97190F'), 'haldi': ('#F6B21B', '#CC8208'), 'tea': ('#4A2B1C', '#2B160D'), 'elaichi': ('#8FB56B', '#5F8443'), 'fig': ('#C79A62', '#93683A')}
def jar(a, k, w=30, h=42):   # glass jar with painted lid, stands on (0,0)
    c = FILL[k]; r = a.rng; f = rect(-w / 2 + 2, -h * .74, w - 4, h * .74 - 2, a.lin(c[0], c[1]), 4)
    f += ''.join(ell(r.uniform(-.38, .38) * w, -h * r.uniform(.08, .7), w * .09, w * .06, c[i % 2], t=None, o=.9) for i in range(20))
    return a.sym(f + rect(-w / 2, -h * .86, w, h * .86, '#E9F7F7', 5, fo=.22, stroke='#fff', sw=1.2, so=.8) + line(f'M{-w*.36} {-h*.76}V{-h*.14}', '#fff', 2, o=.65) + rect(-w * .42, -h, w * .84, h * .16, a.lin('#E5483A', '#A81E14', a=0), 3) + rect(-w * .3, -h * .5, w * .6, h * .2, '#FFF6DC', 2) + line(f'M{-w*.2} {-h*.43}H{w*.2}M{-w*.2} {-h*.36}H{w*.1}', BLUE, 1.2))
def tin(a, c, w=30, h=40, m=0): return a.sym(rect(-w / 2, -h, w, h, a.lin(c[0], c[1], c[0], a=0), 2) + rect(-w / 2, -h, w, 5, '#F7E7B6') + rect(-w / 2, -5, w, 5, '#F7E7B6') + circ(0, -h * .5, w * .3, '#FFF6DC') + (at(0, -h * .5, ring(6, 0, petal(w * .24, w * .08, c[1]))) if m == 0 else at(0, -h * .38, path(f'M0 0C{-w*.2} {-w*.1} {-w*.14} {-w*.36} 0 {-w*.42}C{w*.14} {-w*.36} {w*.2} {-w*.1} 0 0Z', '#3E8E41'))))
def packs(a, c, n=3): return a.sym(''.join(rect(-14, -12 * (i + 1), 28, 11, c[i % len(c)], 1.5) + rect(-14, -12 * (i + 1) + 4, 28, 3, '#FFF6DC', o=.85) for i in range(n)))
def shelves(a, x, y, w, rows, gap=62):
    o = rect(x, y, w, rows * gap + 20, a.lin('#2F8F86', '#1F6E6B')); items = ['almond', 'T0', 'cashew', 'haldi', 'P', 'pista', 'chilli', 'T1', 'raisin', 'tea', 'P2', 'fig', 'elaichi', 'T0', 'cashew', 'almond', 'P', 'chilli']; k = 0
    for q in range(rows):
        yy = y + 14 + (q + 1) * gap - 12; n = int(w / 36); o += rect(x, yy + 7, w, 8, '#0D4144', o=.35)
        for i in range(n):
            t = items[k % len(items)]; k += 1; xx = x + w * (i + .5) / n
            o += at(xx, yy, tin(a, ('#E5483A', '#A81E14')) if t == 'T0' else tin(a, ('#F0B02A', '#C67F0E'), m=1) if t == 'T1' else packs(a, ('#E5483A', '#F0B02A', '#3E8E41')) if t == 'P' else packs(a, ('#E77BA0', '#14506B'), 3) if t == 'P2' else jar(a, t))
        o += rect(x, yy, w, 8, a.lin('#D79A56', '#94602C')); 
        if q == rows - 1: k += 1
    return o
def balance(a, h=96):   # brass beam scale
    m = a.lin('#F6D98A', '#A8701A'); o = rect(-26, -6, 52, 6, m, 2) + rect(-3, -h, 6, h - 4, a.lin('#8A5A12', '#F6D36B', '#8A5A12', a=0)) + circ(0, -h, 6, m) + g('beam', line(f'M-46 {-h+6}Q0 {-h-8} 46 {-h+6}', '#D8A33A', 4), *(line(f'M{s*46} {-h+6}L{s*46-17} {-h*.42}M{s*46} {-h+6}L{s*46+17} {-h*.42}', '#B98A34', 1.1) + path(f'M{s*46-20} {-h*.42}H{s*46+20}Q{s*46} {-h*.22} {s*46-20} {-h*.42}Z', m) for s in (-1, 1)))
    return o
def bahi(a, w=84):   # red cloth account book tied with thread, closed, seen from the front edge
    return shadow(w * .52, 5, .3) + rect(-w / 2, -13, w, 13, '#FBF1D8', 2) + ''.join(line(f'M{-w/2+2} {-3-i*3}H{w/2-2}', '#CDB88A', .7) for i in range(4)) + path(f'M{-w/2-3} -13L{-w/2+8} -28H{w/2-8}L{w/2+3} -13Z', a.lin('#D8382A', '#A81E14')) + path(f'M{-w/2+4} -15L{-w/2+12} -26H{w/2-12}L{w/2-4} -15Z', 'none', stroke='#FFF1D0', sw=1, dash='3 3') + line(f'M-8 -28L-10 -13V0M10 -28L12 -13V0', '#FFF1D0', 1.8)
def nut(a, r=17):
    shell = a.rad('#8E5B31', '#4E2A12', cx=.4, cy=.35, r=.8)
    half = lambda s: at(0, 0, path(f'M0 {-r}A{r} {r} 0 0 0 0 {r}Q{r*.5} 0 0 {-r}Z', shell) + ell(0, 0, r * .42, r, '#FFFEF8', stroke='#6B3F1C', sw=2.2) + ell(0, 0, r * .24, r * .72, '#DDE9E4'), sx=s)
    return g('nut0', coconut(a, r)) + g('nutL', half(1)) + g('nutR', half(-1)) + g('drops', *(at(0, 0, path(f'M{x} {y}q-3 5 0 7q3 -2 0 -7Z', '#EAF7F7')) for x, y in ((-20, -24), (-8, -34), (6, -36), (18, -26), (28, -16), (-30, -14))))
def nuts_open(a, r=20):   # the broken coconut, open faces to us
    return ''.join(at(x, 0, circ(0, 0, r, a.rad('#8E5B31', '#4E2A12', cx=.4, cy=.3, r=.8)) + ell(1, -2, r * .84, r * .78, '#FFFEF8') + ell(1, -1, r * .6, r * .54, a.rad('#C9DBD6', '#F3FAF8')), r=q) for x, q in ((-r * .95, -14), (r * .95, 12)))
def sack(a, k, w=70):
    c = FILL[k]; return shadow(w * .55, 6, .3) + path(f'M{-w*.42} {-w*.62}C{-w*.62} {-w*.4} {-w*.56} 0 {-w*.4} 0H{w*.4}C{w*.56} 0 {w*.62} {-w*.4} {w*.42} {-w*.62}Z', a.lin('#C9A570', '#EAD2A2', '#B48C55', a=0)) + a_heap(a, c, w) + path(f'M{-w*.48} {-w*.6}Q0 {-w*.44} {w*.48} {-w*.6}Q{w*.5} {-w*.72} {w*.4} {-w*.68}Q0 {-w*.54} {-w*.4} {-w*.68}Q{-w*.5} {-w*.72} {-w*.48} {-w*.6}Z', '#F3E0B8', stroke='#A8844E', sw=.8) + ''.join(line(f'M{x*w} {-w*.44}Q{x*w*1.1} {-w*.2} {x*w*.9} {-w*.04}', '#A8844E', .8, o=.6) for x in (-.36, -.14, .1, .32))
def a_heap(a, c, w): r = a.rng; return path(f'M{-w*.42} {-w*.62}Q{-w*.1} {-w*1.12} {w*.06} {-w*1.04}Q{w*.24} {-w*.98} {w*.42} {-w*.62}Q0 {-w*.48} {-w*.42} {-w*.62}Z', a.lin(c[0], c[1])) + ''.join((lambda t, q: ell((t - .5) * w * .7, -w * (.62 + q * .34 * (1 - abs(t - .5) * 2)), w * .035, w * .022, '#fff', o=.28))(r.random(), r.random()) for _ in range(26))
def flower(a, r, c1, c2): return ring(8, 0, petal(r, r * .3, c1, stroke=c2, sw=1.2)) + circ(0, 0, r * .3, c2) + circ(0, 0, r * .16, YEL)
def corner(a):   # brush flourish of a sign painter
    return path('M0 0C34 -4 54 8 58 26C48 16 34 14 24 18C36 26 34 40 24 44C26 32 18 24 4 24Z', RED) + path('M6 6C26 4 40 10 48 18C36 12 24 14 10 18Z', '#FF8A5C') + at(14, 14, flower(a, 11, '#fff', '#E77BA0'))
def board(a, x, y, w, h):
    o = rect(x - 4, y - 2, w + 8, h + 12, '#0d2b35', 6, o=.3) + rect(x - 6, y - 6, w + 12, h + 12, a.lin('#A9693A', '#6F3E1B'), 5) + rect(x, y, w, h, a.lin('#1D6C8C', BLUE), 3) + rect(x + 7, y + 7, w - 14, h - 14, a.lin('#FFF0A8', '#FFDC55'), 12) + rect(x + 12, y + 12, w - 24, h - 24, 'none', 9, stroke=RED, sw=2.2)
    for sx, sy in ((1, 1), (-1, 1), (1, -1), (-1, -1)): o += f'<g transform="translate({x+(9 if sx>0 else w-9)} {y+(9 if sy>0 else h-9)}) scale({sx*.72} {sy*.72})">{corner(a)}</g>'
    return o
def shutter(a, x, y, w, h):
    s = 15; slat = a.tile(w, s, rect(0, 0, w, s, a.lin('#D3E3E6', '#8FABB3', '#6B8992')) + rect(0, s - 2.4, w, 2.4, '#47636C')); o = f'<g transform="translate({x} {y})">' + rect(0, 0, w, h, slat)
    o += at(w / 2, h * .46, g('paint', flower(a, 78, RED, '#8E1811') + ring(16, 84, petal(26, 9, YEL)) + ring(8, 0, petal(46, 14, '#fff')) + circ(0, 0, 18, BLUE) + circ(0, 0, 10, YEL), *(at(s_ * 118, 0, flower(a, 24, '#E77BA0', '#fff') + leaf(-44, 12) + leaf(44, 12)) for s_ in (-1, 1)), o=.86)) + rect(0, 0, w, h, a.tile(w, s, rect(0, s - 3, w, 3, '#2F4850', o=.45) + rect(0, 1, w, 1.6, '#fff', o=.4)))
    return o + rect(0, h - 22, w, 22, a.lin('#2B7E9E', BLUE)) + rect(w / 2 - 40, h - 15, 80, 7, YEL, 3.5) + ''.join(circ(w / 2 + s_ * 74, h - 11, 6, '#D9A441', stroke='#6F3E1B', sw=1.4) for s_ in (-1, 1)) + '</g>'
def scene():
    a = Art(400, 820); X, Y, W, H = 46, 242, 308, 372
    a.add(rect(0, 0, 400, 640, a.lin('#93D2BD', '#6FBAA3')), rect(0, 0, 400, 640, a.tile(80, 60, line('M10 14q14 -4 26 0M48 44q10 -3 20 0', '#fff', 1.2, o=.22))), rect(0, 470, 400, 150, a.lin('#E77BA0', '#C9537E')), rect(0, 464, 400, 7, '#FFF1D0'))
    a.add(rect(0, 0, 400, 40, a.lin('#5C3A22', '#8A5A33')), *(rect(i * 28 + 4, 0, 4, 40, '#3f2412', o=.5) for i in range(15)), rect(0, 40, 400, 16, '#1F5B4C', o=.25))
    a.add(rect(X, Y, W, H, '#1F6E6B'), f'<g clip-path="{a.clip(rect(X, Y, W, H, "#000"))}">' + shelves(a, X, Y + 6, W, 4, 60)
          + ''.join(line(f'M{x} {Y}V{Y+l}', '#0D2B30', 1.4) + rect(x - 3, Y + l, 6, 6, '#0D2B30') + circ(x, Y + l + 12, 7, '#FFE9A8') for x, l in ((118, 32), (282, 32), (200, 22)))
          + g('dim', rect(X, Y, W, H, '#0B2A30', o=.5)) + g('bulbs', *(at(x, Y + l + 12, glow(a, 92, '#FFE08A', .85) + circ(0, 0, 7, '#FFFBE0')) for x, l in ((118, 32), (282, 32), (200, 22))))
          + rect(X, 520, W, 12, a.lin('#EBB06A', '#B5763A')) + rect(X, 532, W, 90, a.lin('#B3221B', '#7F130D')) + ''.join(at(X + 38 + i * 58, 576, rect(-24, -34, 48, 66, 'none', 4, stroke=YEL, sw=1.6) + at(0, 0, flower(a, 15, YEL, '#fff'))) for i in range(5))
          + at(104, 520, balance(a, 92)) + at(302, 520, bahi(a, 74)) + at(200, 520, ell(0, -2, 48, 7, a.lin('#F6D98A', '#A8701A')) + ell(0, -4, 42, 5, '#8A5A12') + ''.join(at(x, -7, marigold(a, 6.5)) for x in (-38, 38, -28, 28)) + at(0, -21, nut(a, 17)))
          + g('roll', shutter(a, X, Y, W, H)) + '</g>')
    # pillars, roller box, toran
    for x in (X - 22, X + W): a.add(rect(x, Y - 12, 22, H + 12, a.lin('#FFE38A', '#F0B02A', '#C67F0E', a=0)), rect(x, Y - 12, 22, H + 12, a.tile(22, 44, path('M0 0L22 22V34L0 12Z', RED) + path('M0 18L22 40V44L0 22Z', '#fff', o=.7))))
    a.add(rect(X - 26, Y - 16, W + 52, 20, a.lin('#2B7E9E', '#0E3B50'), 4), at(X - 8, 0, toran(a, W + 16, Y + 4, 11, 9)))
    a.add(board(a, 22, 66, 356, 146))
    # step, street, sacks
    a.add(rect(0, 614, 400, 206, a.lin('#C9B79C', '#A08B70')), rect(14, 612, 372, 16, a.lin('#F3E8D2', '#D3C3A5')), rect(14, 628, 372, 30, a.lin('#D8CBB0', '#A8977A')), *(line(f'M{x} 628V658', '#8F7F63', 1, o=.6) for x in range(60, 386, 52)), *(ell(x, y, 26, 4, '#7d6a50', o=.25) for x, y in ((90, 780), (240, 800), (330, 740), (160, 730))))
    a.add(at(200, 646, f'<g transform="scale(1 .26)">{mandala(a, 66, (RED, YEL, "#1F6E6B", "#fff"))}</g>'))
    a.add(at(44, 676, sack(a, 'chilli', 78)), at(112, 700, sack(a, 'haldi', 70)), at(356, 676, sack(a, 'elaichi', 78)), at(290, 700, sack(a, 'almond', 70)))
    a.save(OUT + 'scene.svg')
def cover():
    a = Art(400, 480); BG = '#E4F4ED'
    a.add(shelves(a, 0, 62, 400, 4, 70), rect(0, 62, 400, 300, a.lin(('#0B2A30', 0, .25), ('#0B2A30', 1, 0))), *(at(x, 104, line('M0 -50V-10', '#0D2B30', 1.4) + glow(a, 90, '#FFE08A', .8) + circ(0, 0, 9, '#FFFBE0')) for x in (90, 310)))
    n = 10; a.add(*(path(f'M{i*40} 0H{i*40+40}V62Q{i*40+20} 88 {i*40} 62Z', a.lin(*((('#E5483A', '#B3221B') if i % 2 else ('#FFF9E8', '#EAD9B4'))))) for i in range(n)), rect(0, 0, 400, 14, '#7F130D', o=.35), rect(0, 86, 400, 10, '#0B2A30', o=.0))
    a.add(at(0, 0, toran(a, 400, 78, 12, 8)))
    a.add(rect(0, 360, 400, 14, a.lin('#F3BD79', '#B5763A')), rect(0, 374, 400, 106, a.lin('#B3221B', '#8E1811')), *(at(34 + i * 66, 418, rect(-27, -34, 54, 68, 'none', 4, stroke=YEL, sw=1.8) + flower(a, 18, YEL, '#fff')) for i in range(6)))
    a.add(at(92, 362, balance(a, 148)), at(92 - 46, 300, a_heap(a, FILL['almond'], 34)), at(312, 362, bahi(a, 124)), at(312, 336, line('M-34 0L30 -8', '#14506B', 5) + path('M30 -10L44 -10L31 -5Z', YEL)))
    a.add(at(206, 362, ell(0, -2, 62, 9, a.lin('#F6D98A', '#A8701A')) + ell(0, -5, 55, 7, '#8A5A12') + at(0, -24, nuts_open(a, 23)) + ''.join(at(x, -9 - abs(x) * -.05, marigold(a, 9)) for x in (-52, 52, -36, 36, -18, 18, 0))))
    a.add(rect(0, 400, 400, 80, a.lin((BG, 0, 0), (BG, .85, 1))))
    a.save(OUT + 'cover.svg')
scene(); cover()
a = Art(240, 40); a.add(line('M8 20H92M148 20H232', RED, 3), line('M22 27H92M148 27H218', BLUE, 1.6), *(at(x, 20, leaf(18, 5, BLUE, BLUE), r=r) for x, r in ((100, -80), (140, 80))), at(120, 20, flower(a, 18, RED, '#fff'))); a.save(OUT + 'divider.svg')
