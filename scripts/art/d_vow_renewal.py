"""Vow renewal (vow-renewal-001): a shore from above. The tide carries in a second letter; it settles beside the first and two half hearts meet."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/vow-renewal-001/assets/')
_at = at
def at(x, y, *art, **k): return _at(x, y, ''.join(art), **k)
BG = '#DCEDE7'
def sand(a, w, h, n=420):
    r = random.Random(3); o = rect(0, 0, w, h, a.lin('#D9C4A0', '#EADBBE', '#F0E4CC', a=75))
    o += ''.join(path(f'M-10 {y}' + ''.join(f'q{w/10:.0f} {-7 if i%2 else 6} {w/5:.0f} {r.randint(-3,3)}' for i in range(6)), stroke='#CDB48B' if k % 2 else '#FBF3E2', sw=2.4, so=.4) for k, y in enumerate(range(230, h, 34)))
    for c, z in (('#B3946A', .8), ('#8C6E48', .7), ('#FFFAEE', 1)): o += path(''.join(f'M{r.uniform(0,w):.0f} {r.uniform(0,h):.0f}h.1' for _ in range(n)), stroke=c, sw=z * 1.7, cap='round', so=.75)
    return o
def edge(w, y, amp, seed, n=9):   # the wandering line of a wave, left to right
    r = random.Random(seed); u = w / n; q = [(i * u, y + r.uniform(-amp, amp)) for i in range(n + 1)]; d = f'M-20 {q[0][1]:.0f}L0 {q[0][1]:.0f}'
    for (x0, y0), (x1, y1) in zip(q, q[1:]): d += f'C{x0+u*.5:.0f} {y0:.0f} {x1-u*.5:.0f} {y1:.0f} {x1:.0f} {y1:.0f}'
    return d + f'L{w+20} {q[-1][1]:.0f}'
def foam(w, y, seed, amp=11, dens=1):   # lace of foam along the edge of the water
    r = random.Random(seed); e = edge(w, y, amp, seed); o = path(e, stroke='#fff', sw=9, so=.95, cap='round') + path(edge(w, y - 15, amp, seed), stroke='#fff', sw=2.2, so=.8) + path(edge(w, y - 30, amp * 1.2, seed + 1), stroke='#fff', sw=1.6, so=.55) + path(edge(w, y - 52, amp * 1.4, seed + 2), stroke='#fff', sw=1.2, so=.4)
    for _ in range(int(40 * dens)): x, yy = r.uniform(0, w), y - r.uniform(6, 44); q = r.uniform(4, 12); o += at(x, yy, ell(0, 0, q, q * r.uniform(.4, .6), 'none', stroke='#fff', sw=1.3, so=round(r.uniform(.3, .75), 2)), r=r.randint(-18, 18))
    return o + ''.join(circ(r.uniform(0, w), y + r.uniform(-9, 8), r.uniform(1.4, 4.4), '#fff', o=.9) for _ in range(int(60 * dens)))
def water(a, w, y, top=-700, seed=5):   # from top down to the edge at y
    r = random.Random(seed); e = edge(w, y, 11, seed); o = path(edge(w, y + 20, 13, seed) + f'L{w+20} {top}L-20 {top}Z', '#A98B60', o=.32) + path(edge(w, y + 9, 12, seed) + f'L{w+20} {top}L-20 {top}Z', '#8A7350', o=.28)
    H = y - top; o += path(e + f'L{w+20} {top}L-20 {top}Z', a.lin(('#123F49', 0), ('#17545C', .6), ('#1F6A6E', .8), ('#57A79D', .9), ('#C3E5DB', 1)) if H > 600 else a.lin(('#17545C', 0), ('#57A79D', .6), ('#C3E5DB', 1)))
    c = ''.join(f'M{x:.0f} {yy:.0f}q{l*.25:.0f} {-l*.12:.0f} {l*.5:.0f} 0t{l*.5:.0f} 0' for _ in range(80) for x, yy, l in [(r.uniform(-20, w), r.uniform(top, y - 60), r.uniform(18, 60))])
    return o + path(c, stroke='#BFE6DD', sw=1.3, so=.28, cap='round') + foam(w, y, seed)
def script(x, y, w, seed, amp=5.4):   # a line that looks written by hand: slanted loops of changing height (no real words)
    r = random.Random(seed); d = ''; cx = 0
    while cx < w - 8:
        n = r.randint(3, 8); q = []; k = cx
        for j in range(n):
            t = r.random(); hh = amp * (r.uniform(2.1, 2.7) if t > .8 else -1.5 if t < .1 else r.uniform(.85, 1.15)); c = r.uniform(4.2, 6); b = c * r.choice((.1, .45, .75)) if hh < 2 * amp else c * .5
            for i in range(6): f = i / 6 * 2 * math.pi; yy = -hh * (1 - math.cos(f)) / 2; q.append((k + c * i / 6 + b * math.sin(f) * .6 - yy * .38, yy))
            k += c
        q.append((k + 3, -1.5))
        if k > w: break
        d += f'M{x+q[0][0]:.1f} {y+q[0][1]:.1f}' + ''.join(f'Q{x+q[i][0]:.1f} {y+q[i][1]:.1f} {x+(q[i][0]+q[i+1][0])/2:.1f} {y+(q[i][1]+q[i+1][1])/2:.1f}' for i in range(1, len(q) - 1)); cx = k + 8
    return d or f'M{x} {y}h20'
def letter(a, w, h, seed, tint, ink, side):   # side: +1 the half heart is on the right edge, -1 on the left; top left at (0,0)
    r = random.Random(seed); e = 'M0 0' + ''.join(f'L{w*i/12:.1f} {r.uniform(-1,1):.1f}' for i in range(1, 12)) + f'L{w} 0' + (''.join(f'L{w+r.uniform(-1,1):.1f} {h*i/14:.1f}' for i in range(1, 14)) if side < 0 else '') + f'L{w} {h}' + ''.join(f'L{w-w*i/12:.1f} {h+r.uniform(-1,1.4):.1f}' for i in range(1, 12)) + f'L0 {h}' + (''.join(f'L{r.uniform(-1,1):.1f} {h-h*i/14:.1f}' for i in range(1, 14)) if side > 0 else '') + 'Z'
    f = a.lin(*tint, a=20); o = path(e, '#5A4526', o=.3, t='translate(3 6)') + path(e, f) + ''.join(rect(0, h * k, w, 10, a.lin(('#7A6238', 0, .16), ('#fff', .5, .5), ('#7A6238', 1, 0))) for k in (.33, .66)) + rect(w * .5 - 4, 0, 8, h, a.lin(('#7A6238', 0, 0), ('#7A6238', .5, .12), ('#fff', 1, .3), a=0))
    x0, x1 = (18, w - 22) if side > 0 else (24, w - 18); L = []
    for i in range(9):
        y = 34 + i * 21; hh = 98 <= y <= 186; ww = (x1 - x0) * (.42 if i == 0 else .55 if i == 8 else r.uniform(.88, 1)) - (44 if hh else 0); xx = x0 + (44 if hh and side < 0 else 0)
        L.append(path(script(xx, y, max(30, ww), seed * 10 + i), stroke=ink, sw=1.25, cap='round', join='round', so=.85))
    hx = w if side > 0 else 0; m = -side; H = f'M{hx} {178}C{hx+m*18} {166} {hx+m*46} {146} {hx+m*44} {124}C{hx+m*42} {104} {hx+m*10} {102} {hx} {122}'
    return o + g('ln', *[g('l', q, st=f'--i:{i}') for i, q in enumerate(L)]) + path(H, stroke='#B0483E', sw=3.4, cap='round') + path(f'M{hx+m*33} 118Q{hx+m*37} 126 {hx+m*33} 134', stroke='#B0483E', sw=1.4, cap='round', so=.7) + path(f'M{hx+m*4} 169C{hx+m*16} 160 {hx+m*32} 148 {hx+m*36} 134', stroke='#B0483E', sw=1.1, so=.6)
def scallop(a, r, c=('#FFF4EA', '#F1BFA8', '#C97F6B')):   # a scallop shell, hinge at the bottom (0,0)
    f = a.rad((c[0], 0), (c[1], .72), (c[2], 1), cx=.5, cy=1, r=1); n = 9; o = path(f'M{-r*.34} {-r*.02}L{-r*.4} {-r*.2}L0 {-r*.3}L{r*.4} {-r*.2}L{r*.34} {-r*.02}Z', c[1]); d = f'M0 0L{pt(r*1.5,-90-62)[0]*.62:.1f} {pt(r*1.5,-90-62)[1]*.62-r*.1:.1f}'
    P = [pt(r * (1.42 - .3 * abs(i / n - .5) ** 1.6 * 2), -152 + 124 * i / n) for i in range(n + 1)]; d = f'M0 0L{P[0][0]:.1f} {P[0][1]:.1f}' + ''.join(f'Q{(x0+x1)/2*1.11:.1f} {(y0+y1)/2*1.11:.1f} {x1:.1f} {y1:.1f}' for (x0, y0), (x1, y1) in zip(P, P[1:])) + 'Z'
    return path(d, '#5A4526', o=.32, t='translate(3 5)') + o + path(d, f) + ''.join(line(f'M0 {-r*.06:.1f}L{x*.98:.1f} {y*.98:.1f}', c[2], 1.1, o=.7) for x, y in P[1:-1]) + ''.join(path(''.join(f'{"M" if i==0 else "L"}{x*k:.1f} {y*k:.1f}' for i, (x, y) in enumerate(P)), stroke='#fff', sw=1, so=.5) for k in (.55, .78))
def star(a, r, c=('#F2B28C', '#CF7A55')):   # a starfish
    d = 'M' + 'L'.join('%.1f %.1f' % pt(r if i % 2 == 0 else r * .4, -90 + i * 36) for i in range(10)) + 'Z'; q = path(d, a.rad(*c), stroke=a.rad(*c), sw=r * .24, join='round')
    return path(d, '#5A4526', stroke='#5A4526', sw=r * .24, join='round', o=.3, t='translate(3 5)') + q + ''.join(circ(*pt(r * k, -90 + i * 72), r * .045, '#FFE6D2') for i in range(5) for k in (.2, .36, .52, .68, .84)) + circ(0, 0, r * .06, '#FFE6D2')
def pebble(a, r, c, seed):   # frosted sea glass
    q = random.Random(seed); P = [pt(r * q.uniform(.74, 1.08), i * 60 + q.uniform(-12, 12)) for i in range(6)]; m = [((P[i][0] + P[i - 1][0]) / 2, (P[i][1] + P[i - 1][1]) / 2) for i in range(6)]; d = f'M{m[0][0]:.1f} {m[0][1]:.1f}' + ''.join(f'Q{P[i][0]:.1f} {P[i][1]:.1f} {m[(i+1)%6][0]:.1f} {m[(i+1)%6][1]:.1f}' for i in range(6)) + 'Z'
    return path(d, '#5A4526', o=.28, t='translate(2 4)') + path(d, a.lin('#F4FFFB', c, a=60), stroke='#fff', sw=1, so=.7) + path(d, a.rad((c, .3, 0), (c, 1, .8)), t='scale(.94)') + ell(-r * .25, -r * .3, r * .3, r * .15, '#fff', o=.6, t=f'rotate(-25 {-r*.25:.1f} {-r*.3:.1f})')
def plumeria(a, r):   # frangipani, chafa in Konkani
    p = a.sym(path(f'M0 0C{-r*.5} {-r*.2} {-r*.62} {-r*.86} {-r*.1} {-r}C{r*.42} {-r*1.02} {r*.46} {-r*.4} 0 0Z', a.lin(('#FFFFFF', 0), ('#FFF9EA', .5), ('#F9C64A', 1)), stroke='#DCCFB0', sw=.7)); return at(3, 5, circ(0, 0, r * .74, '#5A4526', o=.26)) + ring(5, 0, p) + circ(0, 0, r * .1, '#E79A2A')
def bottle(a, l=176):   # an open bottle lying on the sand, mouth to the right, centred
    h = l * .3; d = f'M{-l*.5} {-h*.32}Q{-l*.5} {-h*.5} {-l*.42} {-h*.5}H{l*.12}C{l*.24} {-h*.5} {l*.25} {-h*.2} {l*.33} {-h*.19}H{l*.46}V{h*.19}H{l*.33}C{l*.25} {h*.2} {l*.24} {h*.5} {l*.12} {h*.5}H{-l*.42}Q{-l*.5} {h*.5} {-l*.5} {h*.32}Z'
    return path(d, '#4A6A58', o=.34, t='translate(4 9)') + path(d, a.lin(('#EAFBF5', 0, .85), ('#8CCBBB', .3, .55), ('#5BA598', .72, .6), ('#CBEFE4', 1, .85)), stroke='#3F8A80', sw=1.4) + rect(l * .43, -h * .24, l * .05, h * .48, '#7CC0B0', 3, stroke='#3F8A80', sw=1) + path(f'M{-l*.44} {-h*.34}H{l*.1}Q{l*.18} {-h*.34} {l*.2} {-h*.24}', stroke='#fff', sw=4, cap='round', so=.85) + path(f'M{-l*.4} {h*.36}H{l*.08}', stroke='#fff', sw=2, cap='round', so=.5) + ell(-l * .43, 0, l * .03, h * .34, '#2F7A72', o=.35)
def cork(a): return rect(-11, -8, 22, 16, '#5A4526', 3, o=.3, t='translate(2 4)') + rect(-11, -8, 22, 16, a.lin('#E2B987', '#B9854F'), 3) + ''.join(circ(x, y, 1, '#8C5F33') for x, y in ((-6, -2), (1, 3), (5, -4), (-2, -5), (7, 3)))
def rings(a): 
    m = a.lin('#FFF0C0', '#CF9B3C', '#8F6420', a=50); return ell(3, 6, 20, 12, '#5A4526', o=.25) + circ(-7, 0, 13, 'none', stroke=m, sw=4) + circ(9, 3, 11, 'none', stroke=m, sw=3.4) + path('M-17 -8A13 13 0 0 1 -4 -12.6', stroke='#FFF9E4', sw=1.3, cap='round')
def seal(a, r=30):   # a wax seal in sea-glass green with a shell pressed into it
    q = random.Random(8); P = [pt(r * q.uniform(.96, 1.14), i * 30) for i in range(12)]; m = [((P[i][0] + P[i - 1][0]) / 2, (P[i][1] + P[i - 1][1]) / 2) for i in range(12)]; d = f'M{m[0][0]:.1f} {m[0][1]:.1f}' + ''.join(f'Q{P[i][0]:.1f} {P[i][1]:.1f} {m[(i+1)%12][0]:.1f} {m[(i+1)%12][1]:.1f}' for i in range(12)) + 'Z'
    s = path('M0 13L-16 -4Q-14 -16 0 -18Q14 -16 16 -4ZM0 12L-9 -11M0 12L-3 -15M0 12L3 -15M0 12L9 -11M-5 13H5', stroke='#0F4B4E', sw=1.8, join='round', cap='round')
    return path(d, '#3A2A12', o=.35, t='translate(2 5)') + path(d, a.rad('#6FC0B2', '#2A7F80', '#17545C', cx=.36, cy=.3, r=.85)) + circ(0, 0, r * .78, 'none', stroke='#0F4B4E', sw=1.4, so=.6) + circ(-.6, -.8, r * .78, 'none', stroke='#BFEDE1', sw=1, so=.8) + s + at(-.8, -1, s.replace('#0F4B4E', '#C9F2E8'), s=1)
def props(a): return at(334, 716, star(a, 27), r=18) + at(376, 640, pebble(a, 13, '#5DB3A3', 2)) + at(28, 652, pebble(a, 11, '#3C7FA0', 4)) + at(20, 322, pebble(a, 12, '#8CCB9E', 5)) + at(384, 322, scallop(a, 15), r=24)
OLD, NEW = ('#EBD3A4', '#F3E2BE', '#E3C78F'), ('#FFFFFF', '#FBF8EF', '#F1ECDD')

if __name__ == '__main__':
    a = Art(400, 820); a.add(sand(a, 400, 820), props(a))
    a.add(at(116, 720, at(0, 0, bottle(a, 186)), r=-9), at(238, 702, cork(a), r=24))
    a.add(g('l1', at(33, 318, letter(a, 167, 262, 21, OLD, '#6B4A2C', 1)), at(60, 352, circ(0, 0, 0, '#fff'))), g('l2', at(200, 318, letter(a, 167, 262, 34, NEW, '#1F4F63', -1))))
    a.add(g('seal', at(200, 580, seal(a, 31))), g('bloom', at(52, 598, leaf(40, 11, '#5B9A78', '#2F6B55'), r=-120), at(66, 592, plumeria(a, 27), r=20), at(34, 566, plumeria(a, 21), r=-30)), at(350, 600, rings(a), s=1.15))
    a.add(at(262, 778, scallop(a, 25), r=-14), at(306, 800, pebble(a, 14, '#5DB3A3', 9)), at(30, 800, scallop(a, 19, ('#FFFFFF', '#DCE8E2', '#8FB0A6')), r=30), at(386, 806, pebble(a, 17, '#8CCB9E', 12)))
    a.add(g('tide', water(a, 400, 268))); a.save(OUT + 'scene.svg')
    # cover: the joined letters close up, the shore now below them
    a = Art(400, 480); a.add(sand(a, 400, 480, 260)); a.add(at(28, 60, pebble(a, 14, '#5DB3A3', 2)), at(372, 52, star(a, 24), r=14), at(24, 330, scallop(a, 21), r=-20), at(378, 340, scallop(a, 16, ('#FFFFFF', '#DCE8E2', '#8FB0A6')), r=24))
    a.add(at(200, 196, at(-180, -141, letter(a, 180, 282, 21, OLD, '#6B4A2C', 1)), at(0, -141, letter(a, 180, 282, 34, NEW, '#1F4F63', -1)), at(0, 141, seal(a, 34)), s=.92, r=-2))
    a.add(at(52, 306, leaf(48, 13, '#5B9A78', '#2F6B55'), r=-110), at(62, 72, leaf(0.1, 0.1)), at(70, 312, plumeria(a, 33), r=16), at(32, 282, plumeria(a, 24), r=-30), at(100, 346, plumeria(a, 20), r=60), at(334, 322, rings(a), s=1.4))
    t = water(a, 400, 236, -260, 5); a.add(f'<g transform="translate(0 640) scale(1 -1)">{t}</g>', rect(0, 392, 400, 88, a.lin((BG, 0, 0), (BG, .8, 1), BG))); a.save(OUT + 'cover.svg')
    a = Art(240, 44); a.add(path('M6 26q14 -12 28 0t28 0t28 0', stroke='#2A7F80', sw=1.8, cap='round'), path('M150 26q14 -12 28 0t28 0t28 0', stroke='#2A7F80', sw=1.8, cap='round'), at(120, 40, scallop(a, 21))); a.save(OUT + 'divider.svg')
