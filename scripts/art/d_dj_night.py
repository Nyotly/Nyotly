"""DJ night (dj-night-001): the DJ's own view from a rooftop booth; a turntable in front, a city made of equaliser bars behind."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/dj-night-001/assets/')
CY, MG, NIGHT = '#2BE4FF', '#FF3DBB', '#060A1C'
def uv(a, y0, y1, *cs): return a._d(lambda i: f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="0" y1="{y0}" x2="0" y2="{y1}">{a._stops(cs)}</linearGradient>')
def tank(x, y, c): return rect(x-8, y-19, 16, 14, c, 3) + rect(x-5, y-22, 10, 4, c, 2) + line(f'M{x-6} {y}V{y-6}M{x+6} {y}V{y-6}', c, 1.6)   # rooftop water tank
def skyline_back(y, c, seed, w=400, lo=70, hi=170, win='#5A4BB0'):
    q = random.Random(seed); o = ''; x = -10
    while x < w + 10:
        ww = q.randrange(24, 46); h = q.randrange(lo, hi); o += rect(x, y-h, ww, h + 2, c); k = q.random()
        if k < .34: o += tank(x + ww*.5, y-h, c)
        elif k < .5: o += line(f'M{x+ww*.5:.0f} {y-h}v-24M{x+ww*.5-6:.0f} {y-h-15}h12M{x+ww*.5-4:.0f} {y-h-20}h8', c, 1.5)
        elif k < .66: o += rect(x+5, y-h-10, ww*.4, 12, c)
        for _ in range(4): o += rect(x + 4 + q.randrange(0, max(1, ww-12)), y - h + 10 + q.randrange(0, max(1, h-30)), 4, 5, win, o=.8)
        x += ww + q.choice((0, 0, 3))
    return o
def bars(a, y, hs, x0, bw, gap, top, cls='dj-bar', flip=False):   # buildings that are level meters: lit floors, cyan at the street, magenta at the roof
    f = uv(a, y, y + top if flip else y - top, (CY, 0), ('#5C8BFF', .45), (MG, .8), ('#FFB3E6', 1)); p = a.tile(400, 9.5, rect(0, 6.6, 400, 2.9, NIGHT)); o = ''
    for i, h in enumerate(hs):
        x = x0 + i*(bw+gap); yy = y if flip else y - h
        o += g(cls, rect(x, yy, bw, h, f, 1.5), rect(x, yy, bw, h, p), rect(x + bw*.46, yy, bw*.08, h, NIGHT), st=f'--i:{i}')
    return o
def vinyl(a, r, label=(MG, '#8A1470'), mark=True):   # record seen flat
    o = circ(0, 0, r, a.rad(('#1C2348', 0), ('#0B0F26', .7), ('#161C40', 1))) + ''.join(circ(0, 0, r*k, 'none', stroke='#3A4685' if i % 3 == 0 else '#222B5C', sw=1.1) for i, k in enumerate((.95, .9, .85, .8, .75, .7, .65, .6, .55, .5)))
    o += circ(0, 0, r*.36, a.lin(*label)) + circ(0, 0, r*.33, 'none', stroke='#FFD1F0', sw=.8)
    if mark: o += path(f'M0 {-r*.27}A{r*.27} {r*.27} 0 0 1 0 {r*.27}Z', NIGHT, o=.85) + circ(-r*.16, 0, r*.05, '#FFD1F0') + rect(r*.66, -r*.03, r*.24, r*.06, CY, 2)
    return o + circ(0, 0, r*.045, '#E9F6FF')
# ── scene ──
a = Art(400, 820); q = a.rng
a.add(rect(0, 0, 400, 820, a.lin((NIGHT, 0), ('#0D1238', .26), ('#3A1470', .42), ('#B3217F', .535), (NIGHT, .54))), stars(a, 46, 400, 230, '#CFE6FF', 'dj-stars'))
a.add(g('dj-sky', at(200, 440, ell(0, 0, 330, 170, a.rad((MG, 0, .75), (MG, .5, .25), (MG, 1, 0))))))
a.add(skyline_back(446, '#1A1550', 5, lo=80, hi=200, win='#6B57C8'))
hs = (86, 128, 70, 168, 112, 196, 140, 96, 208, 150, 118, 180, 92, 134, 76)
a.add(g('dj-dim', bars(a, 446, hs, 2, 21, 5.6, 214, 'dj-off')), g('dj-city', bars(a, 446, hs, 2, 21, 5.6, 214)))
a.add(rect(0, 440, 400, 12, '#0A0E28'), line('M0 440H400', CY, 1.6, o=.8), *(line(f'M{x} 440V424', '#0A0E28', 4) for x in range(10, 400, 38)), line('M0 424H400', '#0A0E28', 4))
top = 'M34 470H366L420 742H-20Z'
a.add(rect(0, 452, 400, 368, '#04060F'), path(top, a.lin('#1B2250', '#0E1330', '#141A40')), path(top, stroke=a.lin(CY, '#4B4FD0', MG, a=0), sw=2.4), path('M-20 742H420V800H-20Z', a.lin('#0B0F26', '#050714')), line('M-20 742H420', MG, 2.4))
C = (188, 566)
a.add(ell(C[0]+6, C[1]+26, 158, 80, '#02030A', o=.7), ell(C[0], C[1]+16, 154, 78, '#0A0E22'), ell(C[0], C[1]+16, 154, 78, 'none', stroke='#6D78C9', sw=1), rect(C[0]-154, C[1], 308, 16, '#0A0E22'), ell(C[0], C[1], 154, 78, a.lin('#C9D3F2', '#5B669B', '#DCE4FF', a=20)))
pl = lambda n, r, sz, c: ring(n, r, rect(-sz/2, -2.4, sz, 4.8, c, 2))
a.add(f'<g transform="translate({C[0]} {C[1]}) scale(1 .506)">' + g('dj-spin', pl(56, 149, 7, '#1A2150'), vinyl(a, 141)) + '</g>')
a.add(f'<g transform="translate({C[0]} {C[1]}) scale(1 .506)">' + ''.join(path('M0 0L%.1f %.1fA138 138 0 0 1 %.1f %.1fZ' % (*pt(138, d-w), *pt(138, d+w)), '#BFE9FF', o=o) for d, w, o in ((-62, 9, .16), (-50, 3, .22), (118, 9, .13), (131, 3, .18))) + '</g>')
a.add(f'<g transform="translate({C[0]} {C[1]}) scale(1 .506)">' + g('dj-rim', circ(0, 0, 156, 'none', stroke=CY, sw=4), circ(0, 0, 164, 'none', stroke=CY, sw=9, o=.28)) + '</g>', ell(C[0], C[1]-2, 5, 3.4, '#fff'), rect(C[0]-2, C[1]-11, 4, 10, '#E9F6FF', 2))
arm = line('M0 0C6 44 -4 76 -42 104', '#02030A', 8, o=.5, t='translate(4 9)') + line('M0 0C6 44 -4 76 -42 104', '#8C98C9', 6.5) + line('M0 0C6 44 -4 76 -42 104', '#F2F6FF', 2.4) + at(-46, 107, rect(-13, -7, 24, 14, a.lin(MG, '#8A1470'), 3) + line('M-9 7v5', '#fff', 2), r=-36) + line('M0 0L-2 -20', '#8C98C9', 9)
a.add(ell(346, 508, 27, 15, '#02030A', o=.6), ell(346, 503, 27, 15, '#2A3370'), ell(346, 501, 18, 10, '#8C98C9'), at(346, 498, g('dj-arm', arm)))
for x, y, k in ((58, 494, 0), (86, 486, 1)): a.add(ell(x, y+4, 11, 6, '#02030A'), ell(x, y, 11, 6, '#39448A'), line(f'M{x} {y}l{5-10*k} -4', CY if k else MG, 2.4))
# mixer strip: three channel faders and pads
a.add(rect(26, 664, 348, 64, '#080C20', 9), rect(26, 664, 348, 64, 'none', 9, stroke='#39448A', sw=1.2))
for i, x in enumerate((56, 98, 140)): a.add(rect(x-2.5, 671, 5, 50, '#000', 2), *(line(f'M{x-13} {676+j*8}h5M{x+8} {676+j*8}h5', '#5B66A8', 1) for j in range(6)), g(f'dj-fad', rect(x-13, 705, 26, 13, '#000', 3, o=.6), rect(x-13, 702, 26, 13, a.lin('#F2F6FF', '#8C98C9'), 3), rect(x-13, 707.4, 26, 2.4, (CY, '#8C7BFF', MG)[i]), st=f'--i:{i}'))
for i in range(8):
    x, y, c = 176 + (i % 4)*49, 671 + (i//4)*27, (CY, '#5C8BFF', '#A95CFF', MG)[i % 4]
    a.add(rect(x, y, 42, 22, '#1C2350', 5), g('dj-pad', rect(x-4, y-4, 50, 30, c, 8, o=.3), rect(x, y, 42, 22, c, 5), rect(x+4, y+3, 34, 5, '#fff', 2.5, o=.55), st=f'--i:{i}'))
a.save(OUT + 'scene.svg')
# ── cover: the record rises like a moon over the bay ──
a = Art(400, 480, 11); H = 330
a.add(rect(0, 0, 400, 480, a.lin((NIGHT, 0), ('#141048', .3), ('#5A1682', .55), ('#E02F9A', .685), (NIGHT, .69), (NIGHT, 1))), stars(a, 40, 400, 170, '#CFE6FF'))
a.add(at(200, 184, glow(a, 230, MG, .75)), at(200, 184, circ(0, 0, 141, MG, o=.35)), at(200, 184, vinyl(a, 134, mark=False)), *(at(200, 184, path('M0 0L%.1f %.1fA131 131 0 0 1 %.1f %.1fZ' % (*pt(131, d-w), *pt(131, d+w)), '#BFE9FF', o=o)) for d, w, o in ((-48, 10, .17), (-34, 3, .25), (132, 10, .12))), at(200, 184, circ(0, 0, 134, 'none', stroke='#FF9BDC', sw=2.4)))
a.add(skyline_back(H, '#1A1250', 9, lo=30, hi=96, win='#8A6BE0'))
hs = (58, 92, 44, 120, 80, 138, 66, 104, 150, 88, 60, 126, 74, 108, 52)
a.add(bars(a, H, hs, 2, 21, 5.6, 154), g('r', bars(a, H + 5, tuple(h*.72 for h in hs), 2, 21, 5.6, 154*.72, flip=True), o=.34), rect(0, H, 400, 150, a.lin((NIGHT, 0, .1), (NIGHT, .75, 1))), line(f'M0 {H+1}H400', '#BFF6FF', 2.4))
a.add(*(line(f'M{x:.0f} {y:.0f}h{w:.0f}', '#FF9BDC', 1.6, o=round(.7 - (y-H)/150, 2)) for x, y, w in ((200 + q.uniform(-1, 1)*(30 + (y-H)*.8) - 20, y, q.uniform(14, 52)) for y in range(H+10, H+84, 6))))
a.save(OUT + 'cover.svg')
a = Art(260, 44); hh = (8, 14, 10, 22, 30, 18, 38, 26, 42, 30, 36, 20, 28, 14, 20, 10, 6); f = uv(a, 44, 2, CY, '#7C7BFF', MG)
a.add(*(rect(45 + i*10, 44-h, 6, h, f, 1) for i, h in enumerate(hh)), rect(0, 0, 260, 44, a.tile(260, 5, rect(0, 3.6, 260, 1.4, NIGHT)))); a.save(OUT + 'divider.svg')
