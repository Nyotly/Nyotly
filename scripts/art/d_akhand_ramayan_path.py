"""Akhand Ramayan Path (akhand-ramayan-path-001): an old hand-written page in red and black; a wheel of 24 hours, 24 flames, and the open Manas on its rehal."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/akhand-ramayan-path-001/assets/')
RED, INK, STRAW, OCH, IND = '#A8261A', '#1E1410', '#EED9A6', '#D98B22', '#22305E'
O = dict(stroke=INK, sw=1.4, join='round')
def vine(a, vertical=False):   # straw creeper on red, a 44-long repeat for the borders
    t = line('M0 15Q11 3 22 15T44 15', STRAW, 1.8) + ''.join(at(x, y, path('M0 0C-5 -2 -6 -9 0 -12C6 -9 5 -2 0 0Z', STRAW), r=r) for x, y, r in ((7, 10, 20), (15, 9, -30), (29, 20, 200), (37, 21, 150))) + at(11, 22, circ(0, 0, 3, OCH) + ring(5, 3.6, circ(0, 0, 1.7, STRAW))) + at(33, 8, circ(0, 0, 3, OCH) + ring(5, 3.6, circ(0, 0, 1.7, STRAW)))
    if not vertical: return a._d(lambda i: f'<pattern id="{i}" width="44" height="30" patternUnits="userSpaceOnUse" x="2" y="14">{t}</pattern>')
    return a._d(lambda i: f'<pattern id="{i}" width="30" height="44" patternUnits="userSpaceOnUse" x="14" y="2">{at(0, 44, t, r=-90)}</pattern>')
def lotus_flat(r=16, c=RED, c2=STRAW): return circ(0, 0, r, c, **O) + ring(8, r * .28, petal(r * .62, r * .2, c2, stroke=INK, sw=.7)) + circ(0, 0, r * .26, OCH, stroke=INK, sw=.8)
def paper(a, H=820):   # the page: straw paper, a wide vine border between ruled lines
    r = a.rng; o = rect(0, 0, 400, H, a.rad('#F6E7BE', '#EED9A6', '#DDBF80', cx=.5, cy=.42, r=.72))
    o += ''.join(line(f'M{r.uniform(0,380):.0f} {r.uniform(0,H):.0f}q{r.uniform(8,26):.0f} {r.uniform(-3,3):.1f} {r.uniform(20,54):.0f} {r.uniform(-2,2):.1f}', '#B08A4A', .7, o=.35) for _ in range(46))
    h, v = vine(a), vine(a, True); o += ''.join(rect(*b, RED) + rect(*b, f) for b, f in (((14, 14, 372, 30), h), ((14, H - 44, 372, 30), h), ((14, 14, 30, H - 28), v), ((356, 14, 30, H - 28), v)))
    for i, c, w in ((12, INK, 2.4), (45, INK, 2.2), (50, RED, 1.2)): o += rect(i, i, 400 - 2 * i, H - 2 * i, 'none', stroke=c, sw=w)
    return o + ''.join(rect(x, y, 32, 32, OCH, **O) + at(x + 16, y + 16, lotus_flat(14)) for x in (13, 355) for y in (13, H - 45))
def sun_face(r=20):   # manuscript sun, plain disc with straight and wavy rays
    return ring(16, r * 1.08, path(f'M{-r*.15} 0L0 {-r*.52}L{r*.15} 0Z', RED, stroke=INK, sw=.7)) + ring(16, r * 1.08, path(f'M{-r*.1} 0L0 {-r*.34}L{r*.1} 0Z', OCH), 11.25) + circ(0, 0, r, '#F2B632', **O) + circ(0, 0, r * .72, 'none', stroke=RED, sw=1.2)
HOURS = ['#17204A', '#17204A', '#1B2553', '#22305E', '#3B3F74', '#7A4B72', '#C9694F', '#E8A14A', '#F2C35E', '#F4D47A', '#F6DF92', '#F8E6A4', '#FBEDB8', '#F8E6A4', '#F6DF92', '#F4D47A', '#F2C35E', '#EDA94C', '#D9743F', '#A84B52', '#5E4170', '#33386C', '#22305E', '#1B2553']
def wheel(a, r0, r1, animated=True):   # 24 cells in the colours of the sky, noon first; a flame at each hour
    o = circ(0, 0, r1 + 3, 'none', stroke=RED, sw=6) + circ(0, 0, r1 + 6, 'none', stroke=INK, sw=1.4)
    for i in range(24):
        a0, a1 = -97.5 + i * 15, -82.5 + i * 15; p = [pt(r1, a0), pt(r1, a1), pt(r0, a1), pt(r0, a0)]
        o += path(f'M{p[0][0]:.1f} {p[0][1]:.1f}A{r1} {r1} 0 0 1 {p[1][0]:.1f} {p[1][1]:.1f}L{p[2][0]:.1f} {p[2][1]:.1f}A{r0} {r0} 0 0 0 {p[3][0]:.1f} {p[3][1]:.1f}Z', HOURS[(i + 12) % 24], stroke=INK, sw=1)
    for i in range(24): x, y = pt((r0 + r1) / 2, -90 + i * 15); o += at(x, y, path('M-7 5Q0 13 7 5L9 2H-9Z', '#8A3D16', stroke=INK, sw=.8) + g('hr', path('M0 3C-5 0 -4 -6 0 -12C4 -6 5 0 0 3Z', '#FFC24A', stroke='#C3391A', sw=1), st=f'--h:{i}'), r=i * 15)
    return o + circ(0, 0, r0, 'none', stroke=INK, sw=2)
def ayodhya(c, c2, y=0):   # temple roofs above a ghat, flat as in the old pictures
    sp = lambda x, h, w: path(f'M{x-w} {y}V{y-h*.4}C{x-w} {y-h*.75} {x-w*.3} {y-h*.9} {x} {y-h}C{x+w*.3} {y-h*.9} {x+w} {y-h*.75} {x+w} {y-h*.4}V{y}Z', c, stroke=INK, sw=1) + line(f'M{x} {y-h}v-9', INK, 1) + path(f'M{x} {y-h-9}l9 3l-9 3Z', RED) + path(f'M{x-w*.35} {y}V{y-h*.25}Q{x} {y-h*.4} {x+w*.35} {y-h*.25}V{y}Z', INK, o=.7)
    return sp(-74, 40, 12) + sp(-46, 54, 13) + sp(74, 42, 12) + sp(48, 58, 14) + sp(-16, 46, 12) + sp(18, 50, 12) + rect(-110, y - 3, 220, 60, c2, stroke=INK, sw=1) + ''.join(line(f'M-110 {y+4+i*6}H110', INK, .7, o=.5) for i in range(4))
def leafpage(a, w, side, head=None, seed=0):   # one page seen from the front, spine at x=0; side -1 left, 1 right
    s = side; P = lambda x, y: f'{s*x*w:.1f} {y*w:.1f}'
    o = path(f'M{P(0,.05)}Q{P(.5,-.06)} {P(1,.02)}V{-.78*w:.1f}Q{P(.5,-.86)} {P(0,-.73)}Z', a.lin('#FBF0CF', '#EBD29A', a=0 if s < 0 else 180), stroke=INK, sw=1.3)
    o += path(f'M{P(.08,.0)}Q{P(.5,-.09)} {P(.93,-.02)}V{-.73*w:.1f}Q{P(.5,-.81)} {P(.08,-.70)}Z', 'none', stroke=RED, sw=2) + path(f'M{P(.115,-.03)}Q{P(.5,-.115)} {P(.895,-.05)}V{-.70*w:.1f}Q{P(.5,-.775)} {P(.115,-.67)}Z', 'none', stroke=INK, sw=.7)
    r = random.Random(seed)
    for i in range(7):   # lines of writing, only suggested: a head stroke with plain uprights (never pretend words)
        y = -.545 + i * .074; c = RED if i in (0, 4) else INK; x = .17
        while x < .82:
            l = min(r.uniform(.07, .17), .84 - x); dy = -.075 * (1 - ((x - .5) / .5) ** 2) * .9; dy2 = -.075 * (1 - ((x + l - .5) / .5) ** 2) * .9
            if l > .03: o += line(f'M{P(x,y+dy)}L{P(x+l,y+dy2)}', c, 1.3) + ''.join(line(f'M{P(x+k*.03+.012,y+dy)}v{w*r.choice((.026,.03,.034)):.1f}', c, 1) for k in range(int(l / .03)))
            x += l + .03
    return o + (f'<text x="{s*w*.5:.1f}" y="{-w*.655:.1f}" font-family="Tiro Devanagari Hindi,Noto Serif Devanagari,Eczar,serif" font-size="{w*.088:.1f}" text-anchor="middle" fill="{RED}">{head}</text>' if head else '')
def rehal(w=190):   # carved folding book stand
    leg = lambda s: path(f'M{-s*w*.5} 0L{-s*w*.4} 0L{s*w*.46} {-w*.42}L{s*w*.36} {-w*.45}Z', '#8A3D16' if s > 0 else '#B5561F', **O) + ''.join(at(-s * w * .5 + s * w * .95 * t, -w * .44 * t, circ(0, 0, 3, STRAW, stroke=INK, sw=.7)) for t in (.14, .3, .7, .86))
    return leg(-1) + leg(1) + circ(0, -w * .205, 5, OCH, **O)
def jyot(h=120, cls='jyot'):   # the unbroken lamp on its stand, flat style
    return ell(0, 0, h * .3, h * .06, '#8A5A12', **O) + path(f'M{-h*.24} 0Q{-h*.06} {-h*.06} {-h*.05} {-h*.16}V{-h*.46}H{h*.05}V{-h*.16}Q{h*.06} {-h*.06} {h*.24} 0Z', OCH, **O) + ell(0, -h * .24, h * .1, h * .035, '#F2B632', **O) + ell(0, -h * .38, h * .085, h * .03, '#F2B632', **O) + path(f'M{-h*.32} {-h*.6}Q0 {-h*.34} {h*.32} {-h*.6}Z', OCH, **O) + ell(0, -h * .6, h * .32, h * .05, '#8A3D16', **O) + g(cls, path(f'M0 {-h*.58}C{-h*.17} {-h*.66} {-h*.13} {-h*.86} 0 {-h*1.08}C{h*.13} {-h*.86} {h*.17} {-h*.66} 0 {-h*.58}Z', '#E8501E', **O) + path(f'M0 {-h*.6}C{-h*.09} {-h*.66} {-h*.07} {-h*.78} 0 {-h*.92}C{h*.07} {-h*.78} {h*.09} {-h*.66} 0 {-h*.6}Z', '#FFD36B'))
def tulsi_plate(w=74): return ell(0, 0, w * .5, w * .13, OCH, **O) + ell(0, -2, w * .42, w * .09, '#F2B632', stroke=INK, sw=.8) + ''.join(at(x, y, path('M0 0C-6 -4 -5 -13 0 -16C5 -13 6 -4 0 0Z', c, stroke=INK, sw=.8) + line('M0 -1V-13', '#1F4A1E', .7), r=r) for x, y, r, c in ((-14, -2, -60, '#3E7A3A'), (-6, -4, -24, '#5C9A48'), (3, -4, 12, '#3E7A3A'), (12, -3, 48, '#5C9A48'), (0, -1, 80, '#2F6A34'))) + at(-22, -4, circ(0, 0, 5, RED, stroke=INK, sw=.7)) + at(22, -3, circ(0, 0, 5, '#F2B632', stroke=INK, sw=.7))
def scene(a):
    a.add(paper(a)); cx, cy = 200, 388
    clip = a.clip(circ(cx, cy, 107, '#000'))
    a.add(g('halo', at(cx, cy, glow(a, 190, '#F6B24A', .7))))
    a.add(f'<g clip-path="{clip}">', rect(80, 270, 240, 240, '#F6DF92'), at(cx, cy - 46, g('suraj', sun_face(22))), g('raat', rect(80, 270, 240, 240, IND), *(circ(x, y, q, STRAW) for x, y, q in ((120, 340, 1.6), (142, 312, 2), (170, 334, 1.4), (188, 300, 1.8), (232, 302, 1.6), (256, 330, 2.2), (282, 352, 1.5), (134, 366, 1.3), (270, 376, 1.6), (212, 350, 1.3), (158, 296, 1.4))), at(224, 330, crescent(20, '#F6E7BE'), r=-24)), at(cx, 452, ayodhya('#E8B06A', '#7FA3A8')), '</g>')
    a.add(at(cx, cy, g('chakra', wheel(a, 107, 141), svg_origin=True)), at(cx, cy - 146, path('M-11 -14H11L0 6Z', INK) + path('M-7 -12H7L0 1Z', OCH)))
    a.add(path('M66 640H334L344 700H56Z', RED, **O) + path('M66 640H334L336 649H64Z', OCH, **O) + ''.join(at(83 + i * 26, 676, lotus_flat(7, OCH)) for i in range(10)) + rect(54, 700, 292, 12, '#8A3D16', **O))
    a.add(at(200, 652, rehal(196)), at(200, 584, path('M-134 -4Q-66 -20 0 14Q66 -20 134 -4V-112H-134Z', '#7A1A12', **O)))
    a.add(at(200, 588, leafpage(a, 126, -1, 'श्रीरामचरितमानस', 3) + leafpage(a, 126, 1, 'उत्तरकाण्ड', 4)))
    for i in range(6): a.add(at(200, 588, g(f'page p{5-i}', a.sym(leafpage(a, 125, 1, None, 11)) + (g('bal', f'<text x="62" y="-82" font-family="Tiro Devanagari Hindi,Noto Serif Devanagari,Eczar,serif" font-size="11" text-anchor="middle" fill="{RED}">बालकाण्ड</text>') if i == 5 else ''), svg_origin=True)))
    a.add(at(200, 588, line('M0 7V-91', INK, 1.6)), at(92, 680, jyot(94)), at(304, 676, tulsi_plate(66)))
def cover(a):
    a.add(paper(a))
    a.add(at(200, 92, sun_face(17)), *(line(f'M{200+s*34} 92H{200+s*118}', INK, 1.2) + line(f'M{200+s*40} 96H{200+s*112}', RED, 1) + at(200 + s * 124, 93, circ(0, 0, 3.4, RED)) for s in (-1, 1)))
    a.add(path('M52 760H348V772H52Z', '#8A3D16', **O), at(200, 762, rehal(108)), at(200, 730, path('M-76 -2Q-38 -12 0 8Q38 -12 76 -2V-64H-76Z', '#7A1A12', **O) + leafpage(a, 72, -1, None, 3) + leafpage(a, 72, 1, None, 4)), at(86, 760, jyot(72)), at(314, 760, jyot(72)))
if __name__ == '__main__':
    a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg'); a = Art(400, 820); cover(a); a.save(OUT + 'cover.svg'); t = open(OUT + 'cover.svg', encoding='utf-8').read(); open(OUT + 'cover.svg', 'w', encoding='utf-8').write(t.replace('<svg ', '<svg preserveAspectRatio="none" ', 1))   # the frame look stretches the border to the screen
    a = Art(240, 40); a.add(line('M8 18H94M146 18H232', INK, 1.6), line('M14 22.5H90M150 22.5H226', RED, 1.4), *(at(x, 20, lotus_flat(8)) for x in (103, 137)), at(120, 33, path('M0 0C-8 -5 -6 -16 0 -27C6 -16 8 -5 0 0Z', '#E8501E', stroke=INK, sw=1) + path('M0 -2C-4 -5 -3 -11 0 -17C3 -11 4 -5 0 -2Z', '#FFD36B'))); a.save(OUT + 'divider.svg')
