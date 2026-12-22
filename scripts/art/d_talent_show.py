"""Talent show (talent-show-001): we sit at the judges' desk. Each of three buzzers lights one lamp and one part of the great star over the stage."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/talent-show-001/assets/')
MAG, DM, HOT, YEL, CY, PUR, WH = '#B5106F', '#7E0A54', '#F0308F', '#FFD21F', '#1FD0DC', '#3E1570', '#FFFFFF'
def spts(r, k=.52): return [pt(r if i % 2 == 0 else r * k, -90 + i * 36) for i in range(10)]
def rstar(r, f, k=.52, w=0, **kw):   # star with soft corners
    d = 'M' + 'L'.join('%.1f %.1f' % p for p in spts(r - w / 2, k)) + 'Z'; return path(d, f, stroke=f if 'stroke' not in kw else None, sw=w, join='round', **kw)
def rays(cx, cy, n, r, c, o): return ''.join(path(f'M{cx} {cy}L' + ' '.join('%.0f %.0f' % (cx + pt(r, i * 360 / n + d)[0], cy + pt(r, i * 360 / n + d)[1]) for d in (0, 180 / n)) + 'Z', c, o=o) for i in range(n))
def edge(r, k, per): # bulbs along the star's outline
    P = spts(r, k); out = []
    for i in range(10):
        a, b = P[i], P[(i + 1) % 10]; out += [(a[0] + (b[0] - a[0]) * t / per, a[1] + (b[1] - a[1]) * t / per) for t in range(per)]
    return out
def buzzer(a, c, dk, li, r=42):   # dome on a chrome base, seen a little from above; base centre at (0,0)
    return ell(0, 16, r * 1.24, r * .42, '#12052a', o=.45) + path(f'M{-r*1.16} 0V11A{r*1.16} {r*.44} 0 0 0 {r*1.16} 11V0Z', a.lin('#8C94B8', '#F4F6FF', '#7C84AA', a=0)) + ell(0, 0, r * 1.16, r * .44, a.lin('#FFFFFF', '#C6CCE6')) + ell(0, -1, r * .98, r * .36, '#2A0D50') + \
        g('tb-dome', path(f'M{-r*.92} -2V-14C{-r*.92} {-r*1.02} {r*.92} {-r*1.02} {r*.92} -14V-2A{r*.92} {r*.33} 0 0 1 {-r*.92} -2Z', a.rad((li, 0), (c, .45), (dk, 1), cx=.36, cy=.2, r=.9)) + ell(-r * .34, -r * .62, r * .26, r * .11, '#fff', o=.75, t=f'rotate(-18 {-r*.34:.1f} {-r*.62:.1f})'))
def lamp_(a, i, c, li):   # the judge's lamp, a disc on a short post; disc centre (0,0)
    return rect(-6, 34, 12, 34, a.lin('#8C94B8', '#F4F6FF', '#7C84AA', a=0)) + circ(0, 0, 37, a.lin('#FFFFFF', '#AEB6D8')) + circ(0, 0, 31, '#4B1B6E') + rstar(18, '#6B3590', .5, 3) + g(f'tb-l tb-l{i}', circ(0, 0, 31, a.rad((li, 0), (c, 1), cx=.45, cy=.4, r=.65)) + rstar(20, '#fff', .5, 4))
def guitar(a, h=120):   # body at the bottom, stands on (0,0)
    w = h * .36; return rect(-h * .035, -h * .95, h * .07, h * .55, '#8A4A22', 1) + rect(-h * .055, -h * 1.03, h * .11, h * .13, '#5E2E12', 3) + ''.join(circ(x * h * .07, -h * y, h * .014, '#fff') for x in (-1, 1) for y in (.93, .97, 1.01)) + path(f'M0 0C{-w*.75} 0 {-w*.72} {-h*.22} {-w*.38} {-h*.27}C{-w*.62} {-h*.34} {-w*.46} {-h*.5} 0 {-h*.47}C{w*.46} {-h*.5} {w*.62} {-h*.34} {w*.38} {-h*.27}C{w*.72} {-h*.22} {w*.75} 0 0 0Z', a.rad('#FFB03B', '#EE6F1F', cx=.4, cy=.4, r=.7), stroke='#fff', sw=2.4) + circ(0, -h * .32, h * .062, '#5E2E12') + rect(-h * .07, -h * .15, h * .14, h * .025, '#5E2E12', 1) + ''.join(line(f'M{x*h*.016} {-h*.14}V{-h*.93}', '#FFF3D0', .7) for x in (-1.2, -.4, .4, 1.2))
def tabla(a, w=90):
    one = lambda x, r, hh, c, d: path(f'M{x-r} {-hh}C{x-r*1.16} {-hh*.5} {x-r*.9} 0 {x-r*.62} 0H{x+r*.62}C{x+r*.9} 0 {x+r*1.16} {-hh*.5} {x+r} {-hh}Z', a.lin(d, c, d, a=0), stroke='#fff', sw=2.2) + ''.join(line(f'M{x-r+r*2*i/6:.1f} {-hh+4}L{x-r*.7+r*1.4*(i+.5)/6:.1f} -5L{x-r+r*2*(i+1)/6:.1f} {-hh+4}', '#FFE9C8', 1.2) for i in range(6)) + ell(x, -hh, r * 1.04, r * .34, '#B9773F', stroke='#fff', sw=1.6) + ell(x, -hh, r * .86, r * .26, '#FFF3DC') + ell(x + r * .06, -hh, r * .38, r * .12, '#22112e')
    return one(-w * .25, w * .27, w * .5, CY, '#1187A0') + one(w * .28, w * .19, w * .6, '#F28A3A', '#B4501A')
def hat(a, w=84):   # magician's hat and wand, brim centre (0,0)
    f = a.lin('#2B1450', '#5B34A0', '#22103F', a=0); return path(f'M{-w*.3} -2L{-w*.36} {-w*.62}Q0 {-w*.74} {w*.36} {-w*.62}L{w*.3} -2Z', f, stroke='#fff', sw=2.2) + path(f'M{-w*.312} {-w*.13}L{-w*.327} {-w*.27}Q0 {-w*.2} {w*.327} {-w*.27}L{w*.312} {-w*.13}Q0 {-w*.05} {-w*.312} {-w*.13}Z', YEL) + ell(0, 0, w * .5, w * .115, f, stroke='#fff', sw=2.2) + at(w * .42, -w * .1, rect(-2.4, -w * .62, 4.8, w * .62, '#1b0c33', 2, stroke='#fff', sw=1) + rect(-2.4, -w * .62, 4.8, w * .12, '#fff', 2) + at(0, -w * .72, star5(w * .12, YEL)), r=6)
def balls(): return ''.join(circ(x, y, 9, c, stroke='#fff', sw=2) + path(f'M{x-9} {y}A9 9 0 0 1 {x+9} {y}Z', '#fff', o=.35) for x, y, c in ((-34, 6, YEL), (-14, -16, CY), (14, -16, '#FF8A3D'), (34, 6, '#8AE36B')))
def standmic(a, h=170):   # mic on a stand, base at (0,0)
    m = a.lin('#7A82A8', '#FFFFFF', '#7A82A8', a=0); return ell(0, 0, h * .2, h * .035, '#4a5078') + ell(0, -3, h * .2, h * .035, m) + rect(-3, -h * .72, 6, h * .7, m) + at(0, -h * .7, rect(-6, -h * .1, 12, h * .13, '#2B1450', 4) + path(f'M-8 {-h*.12}L-11 {-h*.2}H11L8 {-h*.12}Z', '#2B1450') + circ(0, -h * .235, h * .085, a.rad('#FFFFFF', '#8D95BC', cx=.35, cy=.3, r=.8)) + f'<g opacity=".5">' + ''.join(line(f'M{-h*.07} {-h*.235+k}H{h*.07}M{k} {-h*.3}V{-h*.17}', '#4a5078', 1) for k in (-7, 0, 7)) + '</g>' + rect(-h * .09, -h * .19, h * .18, 5, YEL, 2.5))
def bigstar(a, R0, lit=False, per=3):
    o = rstar(R0 + 12, '#fff', .54, 16, o=.95) + rstar(R0 + 4, '#5E0A44', .54, 12) + rstar(R0 - 22, '#8E1163', .52, 10)
    glowf = a.rad(('#FFF6B8', 0), ('#FFD21F', .6), ('#FF9E1B', 1)); o += (rstar(R0 - 22, glowf, .52, 10) if lit else g('tb-face', rstar(R0 - 22, glowf, .52, 10)))
    B = edge(R0 - 5, .535, per); o += ''.join(circ(x, y, 5.4, '#A64B8A') for x, y in B)
    one = lambda x, y: at(x, y, a.sym(circ(0, 0, 10, a.rad(('#FFE97A', 0, .9), ('#FFE97A', 1, 0))) + circ(0, 0, 5.4, '#FFF7C9')))
    n = len(B); return o + ''.join(('%s' if lit else '<g class="tb-s tb-s%d">%%s</g>' % k) % ''.join(one(x, y) for i, (x, y) in enumerate(B) if (i * 3 // n) == k) for k in range(3))
def scene(a):
    a.add(rect(0, 0, 400, 820, a.lin('#8E0C5E', '#C2147A', '#E8308F')), rays(200, 350, 18, 620, '#FF5FB0', .16))
    a.add(g('tb-spin', at(200, 350, circ(0, 0, 640, '#fff', fo=0) + rays(0, 0, 14, 640, '#FFB3DC', .2))))
    # lighting bar at the very top
    a.add(rect(0, 14, 400, 6, '#4B0B38'), rect(0, 28, 400, 4, '#4B0B38'), line('M0 30' + 'l14 -13l14 13' * 15, '#4B0B38', 2.4))
    # stage
    a.add(path('M0 500L46 470H354L400 500V620H0Z', a.lin('#6A1BA8', '#4B1690')), path('M0 500L46 470H354L400 500V506H0Z', '#9A4BE0'), ''.join(line(f'M{200+(x-200)*.8:.0f} 471L{x} 506', '#7B2FC4', 1.2) for x in range(-40, 460, 40)), ell(200, 488, 108, 13, '#2A0D50', o=.4))
    a.add(g('tb-beams', at(200, 350, glow(a, 230, '#FFF3A0', .9))))
    for i, x in enumerate((78, 200, 322)): a.add(g(f'tb-bm tb-bm{i}', path(f'M{x-22} 562L{200+(x-200)*.12-46:.0f} 330H{200+(x-200)*.12+46:.0f}L{x+22} 562Z', a.lin(('#FFF6B8', 0, 0), ('#FFF6B8', 1, .6)))))
    a.add(at(200, 352, bigstar(a, 112)), g('tb-mic', at(200, 488, standmic(a, 172))))
    for i, x, y, art in ((0, 56, 500, at(0, 0, guitar(a, 132), r=-11)), (1, 338, 497, hat(a, 78)), (2, 332, 262, balls())): a.add(at(x, y, g('tb-act', art, st=f'--i:{i}')))
    # judges' desk
    for i, (x, c, li) in enumerate(((78, '#FFC21F', '#FFEE9A'), (200, '#12B8C6', '#9DF4F8'), (322, '#FF7A2B', '#FFD0A0'))): a.add(at(x, 556, lamp_(a, i, c, li)))
    a.add(rect(0, 610, 400, 210, a.lin('#5A21A0', '#3E1570', '#2E0F58')), rect(0, 606, 400, 8, '#B07BF0'), rect(0, 614, 400, 8, '#1C0838', o=.35))
    for x in (78, 200, 322): a.add(rect(x - 55, 632, 110, 92, '#2E0F58', 14, o=.55), rect(x - 55, 632, 110, 92, 'none', 14, stroke='#8A55D6', sw=1.6))
    a.add(''.join(at(x, y, star5(r, '#8A55D6', .55)) for x, y, r in ((30, 760, 8), (70, 790, 5), (352, 764, 7), (376, 798, 9), (320, 796, 5), (24, 806, 4))))
    for i, (x, c, d, li) in enumerate(((78, YEL, '#D98A00', '#FFF3B0'), (200, CY, '#0B7F96', '#C6FBFF'), (322, '#FF7A2B', '#C2410C', '#FFD9B8'))): a.add(g(f'tb-b tb-b{i}', at(x, 690, circ(0, -12, 50, '#fff', fo=0) + buzzer(a, c, d, li)), tap=True))
def cover(a):   # the show is on: star lit, props on stage
    a.add(rect(0, 0, 400, 480, a.lin('#C2147A', '#F0308F')), rays(200, 190, 16, 560, '#FFD21F', .34), at(200, 190, glow(a, 250, '#FFF3A0', .8)))
    a.add(confetti(a, 46, 400, 300, (YEL, CY, WH, '#FF8A3D', '#8AE36B')), at(200, 190, bigstar(a, 128, True)))
    a.add(path('M0 372L46 338H354L400 372V480H0Z', a.lin('#7B2FC4', '#4B1690')), path('M0 372L46 338H354L400 372V379H0Z', '#B07BF0'), ell(200, 356, 150, 15, '#2A0D50', o=.35))
    a.add(at(200, 356, standmic(a, 196)), at(64, 366, guitar(a, 158), r=-10), at(338, 360, hat(a, 88)), at(272, 372, tabla(a, 84)), at(132, 354, balls(), s=.8).replace('<g ', '<g ', 1))
    a.add(''.join(circ(x, 412 + 6 * math.cos(x / 60), 6, '#FFF7C9') + circ(x, 412 + 6 * math.cos(x / 60), 11, '#FFE97A', o=.35) for x in range(14, 400, 31)))
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg'); a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
    a = Art(220, 44); a.add(line('M8 24H60M160 24H212', MAG, 2.6), *(at(x, 23, circ(0, 0, r + 4, PUR) + circ(0, 0, r, c) + rstar(r * .66, '#fff', .5, 1.4)) for x, r, c in ((82, 11, '#FFC21F'), (110, 15, '#12B8C6'), (138, 11, '#FF7A2B')))); a.save(OUT + 'divider.svg')
