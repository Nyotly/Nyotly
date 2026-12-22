"""Mahavir Jayanti (mahavir-jayanti-001): the silver rath of the Janma Kalyanak procession rolls past a white marble Jain temple in a pink Jaipur street."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/mahavir-jayanti-001/assets/')
RED, YEL, WHT, GRN, BLU = '#CC3333', '#F5B325', '#FFFFFF', '#2B8A4C', '#1F3A73'; FL = (RED, YEL, WHT, GRN, BLU); SL = '#7C8E9E'
def jain_swastik(s, c, w): return line(f'M0 {-s}V{s}M{-s} 0H{s}M0 {-s}H{s}M{s} 0V{s}M0 {s}H{-s}M{-s} 0V{-s}', c, w)
def mark(s, c='#D9541E'):   # siddhashila, three jewels, swastik
    return at(0, s * .42, jain_swastik(s * .5, c, s * .15)) + ''.join(circ(x * s * .3, -s * .42, s * .085, c) for x in (-1, 0, 1)) + path(f'M{-s*.4} {-s*.84}Q0 {-s*.48} {s*.4} {-s*.84}Q0 {-s*.24} {-s*.4} {-s*.84}Z', c) + circ(0, -s * .84, s * .08, c)
def banner(a, w=54, h=150):   # a hanging Jain flag: red, yellow, white, green, dark blue; from (0,0) down
    o = rect(-w / 2 - 4, -4, w + 8, 5, '#B8791F', 2.5) + circ(-w / 2 - 5, -1.5, 3.6, '#F2C14E') + circ(w / 2 + 5, -1.5, 3.6, '#F2C14E'); y = 0
    for c, k in zip(FL, (1, 1, 2, 1, 1)): o += rect(-w / 2, y, w, h * k / 6 + .6, c); y += h * k / 6
    return o + at(0, h * .515, mark(w * .37)) + path(f'M{-w/2} 0H{w/2}V{h}H{-w/2}Z', a.lin(('#0b1a33', 0, .18), ('#fff', .28, .14), ('#0b1a33', .55, .1), ('#fff', .8, .1), ('#0b1a33', 1, .2), a=0)) + ''.join(path(f'M{-w/2+i*w/6} {h}h{w/6}l{-w/12} 8Z', '#F2C14E') for i in range(6))
def flag(a, w=180, h=112, amp=9):   # a flying Jain flag from the pole at (0,0) to the right
    def edge(y, rev=False):
        p = [(x := w * i / 24, y + math.sin(i / 24 * 7.4) * amp * (i / 24) ** .6 + i / 24 * 7) for i in range(25)]; return 'L'.join(f'{x:.1f} {q:.1f}' for x, q in (p[::-1] if rev else p))
    o = ''; y = 0
    for c, k in zip(FL, (1, 1, 2, 1, 1)): b = y + h * k / 6; o += path(f'M{edge(y)}L{edge(b, True)}Z', c, stroke=c, sw=.5); y = b
    sh = a.lin(('#0b1a33', 0, .22), ('#0b1a33', .1, 0), ('#0b1a33', .3, .16), ('#fff', .46, .2), ('#0b1a33', .72, .18), ('#fff', .9, .15), a=0)
    return o + at(w * .5, h * .5 - 4, mark(h * .155), r=-3) + path(f'M{edge(0)}L{edge(h, True)}Z', sh)
def spire(a, w, h, c=('#C9D2DB', '#FFFFFF', '#B5C1CD'), ln='#8FA0B0', gold=True):   # a curved marble tower standing on (0,0), width w
    f = a.lin(c[0], c[1], '#F3F6F9', c[2], a=0); X = lambda t: (1 - t ** 2.1) * .5 * w * .8 + w * .1   # half width at height t (0…1)
    H = h * .82; o = ''; L = [(-X(i / 14), -H * i / 14) for i in range(15)]; out = 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in L) + 'L' + 'L'.join(f'{-x:.1f} {y:.1f}' for x, y in L[::-1]) + 'Z'
    o += path(out, f, stroke=ln, sw=.7)
    for k in (-.62, -.24, .24, .62): o += path('M' + 'L'.join(f'{-x*k:.1f} {y:.1f}' for x, y in L), 'none', stroke=ln, sw=.8, so=.75)
    n = max(6, int(H / 11))
    for i in range(1, n): t = i / n; x = X(t); y = -H * t; o += line(f'M{-x:.1f} {y:.1f}q{x*.38:.1f} 2.6 {x*.76:.1f} 0q{x*.24:.1f} 2.6 {x*.48:.1f} 0q{x*.38:.1f} 2.6 {x*.76:.1f} 0', ln, .7, o=.6)
    r = w * .19; o += rect(-w * .09, -H - h * .02, w * .18, h * .03, f) + ell(0, -H - h * .038, r, h * .026, f, stroke=ln, sw=.7) + ''.join(line(f'M{r*q:.1f} {-H-h*.06:.1f}Q{r*q*1.25:.1f} {-H-h*.038:.1f} {r*q:.1f} {-H-h*.016:.1f}', ln, .6) for q in (-.6, -.3, 0, .3, .6))
    m = a.lin('#B8791F', '#FFE59A', '#C98B22', a=0) if gold else f
    return o + ell(0, -H - h * .068, w * .075, h * .014, m) + circ(0, -H - h * .09, w * .06, m) + path(f'M{-w*.035} {-H-h*.105}L0 {-h}L{w*.035} {-H-h*.105}Z', m)
def temple(a, w=300, h=330):   # clustered spires over a pillared hall
    m = a.lin('#FFFFFF', '#D5DDE5'); ln = '#93A3B2'; b = -h * .34; o = ''
    big, mid, sm = a.sym(spire(a, w * .46, h * .66)), a.sym(spire(a, w * .3, h * .43)), a.sym(spire(a, w * .2, h * .27))
    o += at(0, b, big) + ''.join(at(s * w * .235, b, mid) + at(s * w * .12, b, sm) + at(s * w * .4, b, sm) for s in (-1, 1)) + at(0, b, a.sym(spire(a, w * .24, h * .3)))
    o += rect(-w * .5, b - 4, w, 12, m, 1, stroke=ln, sw=.7) + ''.join(at(-w * .48 + i * w * .04, b + 8, path('M-4.500 0Q0 9 4.500 0Z'.replace('.500', '.5'), '#E6ECF1', stroke=ln, sw=.6)) for i in range(25)) + rect(-w * .47, b + 8, w * .94, -b - 8, a.lin('#DDE5EC', '#F7F9FB'))
    for i, x in enumerate((-.38, -.215, .215, .38)): o += at(x * w, 0, path(cusped(w * .13, -b * .8, 7), a.lin('#8FA3B8', '#5F7690'), stroke=ln, sw=1))
    o += at(0, 0, path(cusped(w * .24, -b * .9, 7), a.rad(('#FFF0C2', 0), ('#F2C46B', .5), ('#A66B2C', 1), cy=.8, r=.8), stroke=ln, sw=1.2)) + ''.join(rect(x * w - 4, b + 8, 8, -b - 8, m, 0, stroke=ln, sw=.6) + rect(x * w - 6.5, b + 8, 13, 6, m, 1, stroke=ln, sw=.6) + rect(x * w - 6.5, -8, 13, 8, m, 1, stroke=ln, sw=.6) for x in (-.465, -.3, -.135, .135, .3, .465))
    return o + ''.join(rect(-w * (.5 + .035 * i), i * 6, w * (1 + .07 * i), 6.4, a.lin('#FFFFFF', '#C3CFD9')) for i in range(4))
def haveli(a, w, h, flip=1):   # a pink Jaipur house front with a jharokha, from (0,0) up and to the right
    c = a.lin('#EFA58A', '#D97F68'); wl = '#FFF1E2'; dk = '#7B3B38'; o = rect(0, -h, w, h, c) + rect(-3, -h - 5, w + 6, 7, wl) + ''.join(path(f'M{i*w/7:.1f} {-h-5}v-6q{w/14:.1f}-9 {w/7:.1f} 0v6Z', '#E3937B', stroke=wl, sw=.9) for i in range(7))
    for fl in range(3):
        y = -h + 34 + fl * h * .3
        for x in (.2, .5, .8): o += at(x * w, y + h * .16, path(cusped(w * .19, h * .15, 5), dk, stroke=wl, sw=1.6)) + rect(x * w - w * .12, y + h * .165, w * .24, 3, wl)
        o += line(f'M0 {y+h*.2}H{w}', wl, 1.6, o=.9) + line(f'M4 {y+h*.215}H{w-4}', wl, 1.2, dash='1 5', o=.9)
    jx, jy = w * .5, -h * .46; o += path(f'M{jx-w*.26} {jy}H{jx+w*.26}L{jx+w*.12} {jy+22}H{jx-w*.12}Z', '#C76A55', stroke=wl, sw=1) + rect(jx - w * .24, jy - 46, w * .48, 46, '#E8967D', 0, stroke=wl, sw=1.2) + ''.join(at(jx + q * w * .145, jy - 14, path(cusped(w * .115, 26, 5), dk, stroke=wl, sw=1)) for q in (-1, 0, 1)) + path(f'M{jx-w*.3} {jy-46}Q{jx} {jy-82} {jx+w*.3} {jy-46}Z', '#D97F68', stroke=wl, sw=1.2) + line(f'M{jx} {jy-63}v-9', '#F2C14E', 2.2)
    return o
def wheel(a, r):   # chariot wheel with twenty-four spokes
    m = a.lin('#8A5A12', '#FFE59A', '#B8791F', a=60); s = a.lin('#F9FCFF', '#A9B8C6')
    return circ(0, 0, r, m) + circ(0, 0, r * .87, '#5B2A1C') + ''.join(at(0, 0, path(f'M-1.300 {-r*.16}L-2.400 {-r*.6}L0 {-r*.88}L2.400 {-r*.6}L1.300 {-r*.16}Z'.replace('.300', '.3').replace('.400', '.4'), s), r=i * 15) for i in range(24)) + circ(0, 0, r * .87, 'none', stroke='#FFE59A', sw=1.2) + ''.join(circ(*pt(r * .935, i * 15), r * .035, '#8A2B22') for i in range(24)) + circ(0, 0, r * .24, m) + ring(8, 0, petal(r * .2, r * .07, '#8A2B22')) + circ(0, 0, r * .07, '#FFE59A')
def swag(a, x0, x1, y, sag, n, r=5): return garland(a, x0, y, x1, y, sag, n, lambda i: at(0, 0, marigold(a, r) if i % 3 else marigold(a, r, ('#FFFFFF', '#F1EEDD', '#D8D2B4'))))
def rath(a):   # stands on (0,0); about 230 wide and 325 high; front to the right
    sv = a.lin('#8798A8', '#FFFFFF', '#D3DEE7', '#7F91A2', a=0); sh = a.lin('#FFFFFF', '#AEBDCA'); gd = a.lin('#B8791F', '#FFE59A', '#C98B22'); cr = a.lin('#D43B3B', '#8E1F2A'); o = ell(4, 0, 122, 9, '#3a2418', o=.28)
    # inside: lotus seat, the emblem, three parasols
    o += rect(-80, -226, 160, 122, a.lin('#7E1E2C', '#B4323A', '#E8A24A')) + at(0, -160, glow(a, 74, '#FFE9A8', .95))
    o += path('M-34-108H34L28-122H-28Z', gd) + at(0, -118, lotus(a, 58, ('#FFFFFF', '#F7D9E0', '#D98DA4'))) + at(0, -152, circ(0, 0, 25, '#FFFDF4', stroke='#C98B22', sw=2.2) + ring(24, 25, circ(0, 0, 1.6, '#C98B22')) + at(0, 1, mark(15, '#C4392E')))
    for i, (w, y) in enumerate(((38, -186), (27, -197), (17, -207))): o += path(f'M{-w/2} {y}Q{-w/2} {y-11} 0 {y-12}Q{w/2} {y-11} {w/2} {y}Q0 {y+4} {-w/2} {y}Z', sh, stroke='#C98B22', sw=1) + ''.join(circ(-w / 2 + w * k / 6, y + 3, 1.2, '#F5B325') for k in range(7))
    o += line('M0-219V-226', '#C98B22', 2)
    # curtains tied at the pillars
    for s in (-1, 1): o += path(f'M{s*78}-224H{s*34}Q{s*44}-186 {s*66}-166Q{s*60}-136 {s*64}-106H{s*78}Z', a.lin('#F7C245', '#E08A1C'), stroke='#B8681A', sw=.8) + ''.join(line(f'M{s*(72-9*k)}-222Q{s*(70-6*k)}-190 {s*(70-1.500*k)}-168'.replace('.500', '.5'), '#B8681A', .8, o=.6) for k in range(4)) + rect(s * 72 - 8, -170, 16, 5, '#8E1F2A', 2.5)
    # pillars
    for x in (-80, 80): o += rect(x - 6, -226, 12, 122, sv, 2) + ''.join(rect(x - 8, y, 16, 5, gd, 2) for y in (-226, -196, -166, -136, -110))
    # roof
    o += path('M-104-226H104L94-242H-94Z', sh, stroke=SL, sw=.8) + ''.join(at(-98 + i * 14, -226, path('M-6 0Q0 13 6 0Z', gd)) for i in range(15)) + path('M-78-242C-84-262-48-282-14-296H14C48-282 84-262 78-242Z', sv, stroke=SL, sw=.8) + ''.join(path(f'M{x}-242Q{x*1.02}-272 {x*.18}-296', 'none', stroke=SL, sw=1, so=.7) for x in (-58, -36, -14, 14, 36, 58)) + rect(-82, -246, 164, 5, gd, 2)
    o += ell(0, -298, 18, 5, gd) + circ(0, -308, 9, gd) + ell(0, -318, 6, 2.4, gd) + path('M-4-319L0-338L4-319Z', gd)
    for s in (-1, 1): o += at(s * 90, -242, path('M-13 0C-15-12-6-18 0-25C6-18 15-12 13 0Z', sv, stroke=SL, sw=.7) + rect(-14, -3, 28, 4, gd, 2) + line('M0-24V-34', '#C98B22', 2.2))
    # body
    o += path('M-112-104H108Q128-106 134-128Q144-112 132-92Q124-74 104-62H-104Q-116-80-112-104Z', cr, stroke='#6B1520', sw=1) + rect(-116, -110, 228, 8, gd, 3) + rect(-106, -66, 214, 7, gd, 3) + circ(134, -130, 5, gd) + path('M112-100Q126-104 131-118Q134-104 126-92Q118-80 106-72Z', gd, o=.85)
    o += ''.join(at(-88 + i * 35.2, -84, circ(0, 0, 12.5, 'none', stroke='#F2C14E', sw=1.2) + ring(8, 0, petal(11.5, 4, '#FFFFFF' if i % 2 else '#FFD98A')) + circ(0, 0, 2.6, '#8A2B22')) for i in range(6))
    o += swag(a, -78, 0, -218, 9, 10, 4.4) + swag(a, 0, 78, -218, 9, 10, 4.4) + ''.join(swag(a, -112 + i * 56, -56 + i * 56, -104, 5, 8, 4) for i in range(4))
    return o + g('mj-wheel', at(-60, -36, wheel(a, 36))) + g('mj-wheel', at(62, -36, wheel(a, 36)))
def rope(l=205):
    d = f'M126-74Q160-46 {l}-30'; return line(d, '#7A4E22', 7.5) + line(d, '#E3B878', 5) + line(d, '#A9773B', 5, dash='1.4 5') + at(l, -30, path('M0 0C6-20 40-22 46-2C48 18 12 22 0 0Z', 'none', stroke='#7A4E22', sw=8) + path('M0 0C6-20 40-22 46-2C48 18 12 22 0 0Z', 'none', stroke='#E8C084', sw=5.4) + rect(-7, -7, 13, 14, RED, 4) + rect(-3, -7, 4, 14, YEL) + line('M44 8q5 9 0 20M40 11q0 9-6 18', RED, 2.4))
def gahuli(a, r=32):   # rice laid out as a welcome: swastik, three heaps and the siddhashila
    return f'<g transform="scale(1 .42)">' + circ(0, 0, r * 1.36, '#8A3B3A', o=.22) + circ(0, 0, r * 1.26, 'none', stroke='#fff', sw=3, dash='.2 5.6') + jain_swastik(r * .5, '#FFFFFF', 6.5) + ''.join(circ(x * r * .4, -r * .8, 4.6, YEL) for x in (-1, 0, 1)) + path(f'M{-r*.4} {-r*1.1}Q0 {-r*.9} {r*.4} {-r*1.1}', 'none', stroke='#fff', sw=4, cap='round') + '</g>'
def sky(a, h): return rect(0, 0, 400, h, a.lin('#8CC7E6', '#BFE1F0', '#FDF3E1'))
def scene(a):
    a.add(sky(a, 620), at(322, 96, cloud(110, '#fff', .55)), at(60, 210, cloud(90, '#fff', .5)), at(200, 380, glow(a, 230, '#FFFBEA', .9)))
    a.add(at(200, 612, g('mj-far', temple(a, 262, 366))))
    a.add(at(-16, 634, haveli(a, 92, 322)), at(324, 634, haveli(a, 92, 322)), rect(74, 312, 6, 322, a.lin(('#5B2A2A', 0, .28), ('#5B2A2A', 1, 0), a=0)))
    for y, sg, x0, x1 in ((318, 22, 76, 324), (352, 16, 76, 324)): a.add(line(f'M{x0} {y}Q200 {y+sg*2} {x1} {y}', '#8A5A3A', 1), *(at(x0 + (x1 - x0) * (i + .5) / 20, y + sg * 4 * ((i + .5) / 20) * (1 - (i + .5) / 20), path('M-5 0H5L0 12Z', FL[(i + (y > 330) * 2) % 5], stroke='#93A3B2' if FL[(i + (y > 330) * 2) % 5] == WHT else None, sw=.6)) for i in range(20)))
    a.add(rect(0, 632, 400, 190, a.lin('#F0CDA6', '#D9A27C', '#B87A60')), rect(0, 630, 400, 7, '#FFF1E2'), *(line(f'M{200+(x-200)*.52:.0f} 637L{200+(x-200)*1.5:.0f} 820', '#B47C5F', 1, o=.45) for x in range(-40, 460, 50)), *(line(f'M0 {y}H400', '#B47C5F', 1, o=.45) for y in (654, 682, 722, 776)))
    for x, s in ((48, 1), (352, 1)): a.add(at(x, 652, shadow(18, o=.25) + rect(-2.5, -332, 5, 332, a.lin('#B8791F', '#FFE59A', '#A8701A', a=0), 2) + circ(0, -336, 6, '#F2C14E')), at(x, 336, g('mj-ban', banner(a, 58, 188))))
    a.add(g('mj-rath', at(196, 706, rope() + rath(a))))
    for x in (66, 334): a.add(at(x, 752, gahuli(a, 30)))
    a.add(*(at(a.rng.uniform(10, 390), a.rng.uniform(716, 812), petal(7, 3, a.rng.choice((YEL, '#F08A14', '#fff', '#E86A8A'))), r=a.rng.randint(0, 360)) for _ in range(34)))
def cover(a):
    a.add(rect(0, 0, 400, 480, a.lin(('#7FBFE2', 0), ('#BCE0F0', .55), ('#F6FAFC', .92), ('#FFFFFF', 1))), at(90, 88, cloud(130, '#fff', .75)), at(330, 296, cloud(120, '#fff', .7)))
    a.add(at(150, 300, glow(a, 210, '#FFFFFF', .85)))
    for x, y, w, h in ((34, 520, 118, 210), (262, 520, 118, 210), (350, 540, 100, 170), (-30, 540, 100, 170)): a.add(at(x, y, spire(a, w, h)))
    a.add(at(148, 560, spire(a, 210, 392)), at(148, 540, spire(a, 100, 182)), at(88, 540, spire(a, 78, 140)), at(208, 540, spire(a, 78, 140)))
    a.add(rect(146.4, 64, 4.4, 150, a.lin('#B8791F', '#FFE59A', '#A8701A', a=0), 2), circ(148.6, 62, 6, '#F2C14E'), at(151, 72, flag(a, 214, 132, 11)))
    r = a.rng; a.add(*(at(r.uniform(10, 390), r.uniform(20, 430), petal(9, 4, r.choice((YEL, '#F08A14', RED, '#fff'))), r=r.randint(0, 360)) for _ in range(26)))
    a.add(rect(0, 400, 400, 80, a.lin(('#fff', 0, 0), ('#fff', 1, .9))))
for n, h, f in (('scene', 820, scene), ('cover', 480, cover)): a = Art(400, h, 9); f(a); a.save(OUT + n + '.svg')
a = Art(400, 34); a.add(*(rect(0, 9 + i * 3.4, 158, 3.4, c) + rect(242, 9 + i * 3.4, 158, 3.4, c) for i, c in enumerate((RED, YEL, '#F4F4F4', GRN, BLU))), at(200, 17.5, wheel(a, 16))); a.save(OUT + 'divider.svg')
