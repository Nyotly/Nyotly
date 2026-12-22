"""Dussehra (dussehra-001): the ten-headed paper effigy against the setting sun; the guest draws the bow."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/dussehra-001/assets/')
K, K2, OR, YE, RED, MAG = '#1A0A10', '#3A101C', '#F0641E', '#FFC24A', '#C4211F', '#A81E54'
def zig(x1, x2, y, n, h, c): w = (x2 - x1) / n; return path(f'M{x1} {y}' + ''.join(f'l{w/2:.2f} {h}l{w/2:.2f} {-h}' for _ in range(n)) + 'Z', c)
def head(a, main=False):   # paper head of the effigy, chin on (0,0), about 58 high to the brow plus the crown
    f = a.lin('#5A1826', '#2A0B14') if main else a.lin('#461320', '#1F0810')
    o = path('M-25 -40C-27 -14 -16 0 0 0C16 0 27 -14 25 -40Q24 -58 0 -58Q-24 -58 -25 -40Z', f) + ''.join(ell(s * 26, -30, 4, 8, K2) + circ(s * 27, -18, 4.4, 'none', stroke=YE, sw=2.2) for s in (-1, 1))
    o += ''.join(path(f'M{s*3} -34Q{s*10} -44 {s*20} -37Q{s*12} -28 {s*3} -34Z', '#FFF3DC') + circ(s * 11, -35.500, 3.6, RED) + circ(s * 11, -35.500, 1.6, K) + path(f'M{s*1.5} -39Q{s*10} -51 {s*23} -46Q{s*12} -45 {s*3} -36Z', YE) for s in (-1, 1))
    o += path('M-3 -34Q-5 -22 0 -21Q5 -22 3 -34Z', '#7A2430') + path('M-10 -13Q0 -9 10 -13Q6 -4 0 -4Q-6 -4 -10 -13Z', RED) + path('M-7 -12.500L-4 -8L-1 -11.500ZM7 -12.500L4 -8L1 -11.500Z', '#FFF3DC')
    o += ''.join(path(f'M0 -19C{s*8} -22 {s*15} -10 {s*23} -14C{s*28} -17 {s*25} -24 {s*21} -21C{s*28} -28 {s*34} -14 {s*25} -9C{s*15} -5 {s*8} -13 0 -16Z', K, stroke=YE, sw=1) for s in (-1, 1))
    o += path('M-1.500 -56H1.500L2.500 -44Q0 -41 -2.500 -44Z', OR)
    c = a.lin('#A81E54', '#E4431C', '#A81E54', a=0)   # crown: gold paper bands and points
    o += path('M-27 -50Q0 -60 27 -50L23 -64Q12 -82 4 -88L0 -104L-4 -88Q-12 -82 -23 -64Z', c) + path('M-28 -49Q0 -60 28 -49L27 -57Q0 -67 -27 -57Z', YE) + ''.join(circ(x, -57.5 + abs(x) * .16, 2, RED) for x in (-20, -10, 0, 10, 20)) + line('M-20 -68Q0 -77 20 -68M-12 -79Q0 -86 12 -79', YE, 2.4) + circ(0, -105, 3.6, YE) + circ(0, -74, 4, '#FFF3DC') + circ(0, -74, 2.2, OR)
    return o
def ravana(a):   # stands on (0,0), about 350 high; ten heads: one large, four on one side and five on the other, as effigy makers do
    o = ''.join(line(f'M{x} 0L{x*.7} -120', '#4A2A14', 5) for x in (-34, 34)) + rect(-60, -8, 120, 10, '#4A2A14', 3)
    for s in (-1, 1): o += path(f'M{s*6} -120L{s*46} -120L{s*40} -14L{s*12} -14Z', a.lin('#5A1826', K)) + ''.join(rect(min(s * 11, s * 42), -34 - 26 * i, 31, 8, (YE, OR, MAG)[i]) for i in range(3)) + path(f'M{s*8} -16H{s*44}Q{s*60} -14 {s*62} -4Q{s*66} -14 {s*70} -10Q{s*68} 3 {s*54} 3H{s*8}Z', '#C4211F') + rect(min(s * 8, s * 44), -20, 36, 6, YE)
    o += path('M-46 -196L-66 -104Q0 -86 66 -104L46 -196Z', a.lin('#7A1C30', '#2A0B14')) + path('M-64 -112Q0 -94 64 -112L66 -104Q0 -84 -66 -104Z', YE) + ''.join(path(f'M{x-5.500} {-99+abs(x)*-.13+4}h11l-5.500 14Z', (OR, MAG)[i % 2]) for i, x in enumerate(range(-55, 56, 11)))
    o += path('M-59 -134Q0 -116 59 -134L61 -126Q0 -107 -61 -126Z', OR) + ''.join(circ(x, -150 + 10 - abs(x) * .1, 4, '#FFF3DC') + circ(x, -140 - abs(x) * .1, 2, RED) for x in (-44, -22, 0, 22, 44))
    # arms: shield and sword
    o += path('M46 -236C82 -240 96 -216 98 -190L80 -180C74 -204 66 -206 44 -204Z', a.lin('#7A1C30', '#2A0B14')) + path('M-46 -236C-82 -240 -96 -216 -98 -190L-80 -180C-74 -204 -66 -206 -44 -204Z', a.lin('#7A1C30', '#2A0B14'))
    o += line('M79 -186L99 -196', YE, 6) + line('M-79 -186L-99 -196', YE, 6) + circ(92, -180, 9, '#5A1826') + circ(-92, -180, 9, '#5A1826')
    o += path('M88 -184C92 -140 112 -104 142 -92C128 -112 112 -146 102 -186Z', a.lin('#FFF3DC', '#E8A24A')) + rect(80, -190, 30, 6, YE, 3)
    o += at(-98, -160, circ(0, 0, 30, RED) + circ(0, 0, 30, 'none', stroke=YE, sw=4) + ring(10, 22, circ(0, 0, 2.4, YE)) + ring(8, 0, petal(16, 5, OR)) + circ(0, 0, 5, YE))
    o += path('M-46 -196H46L52 -238Q0 -254 -52 -238Z', a.lin('#8E2036', '#4A1220')) + path('M-52 -238Q0 -254 52 -238L50 -228Q0 -243 -50 -228Z', YE) + rect(-47, -202, 94, 12, YE, 2) + ''.join(rect(-42 + i * 14.4, -199, 8, 6, (RED, MAG)[i % 2]) for i in range(6))
    o += line('M-34 -240Q0 -196 34 -240', OR, 4) + line('M-24 -242Q0 -214 24 -242', '#FFF3DC', 3, dash='.1 6') + circ(0, -217, 7, YE) + circ(0, -217, 3.6, RED)
    sm = a.sym(head(a)); hs = [(5, 146, .5), (4, 124, .58), (-4, -124, .58), (3, 99, .68), (-3, -99, .68), (2, 70, .78), (-2, -70, .78), (1, 38, .88), (-1, -38, .88)]
    for k, x, s in hs: o += at(x, -243 - 3 * abs(k), sm, s=s)
    return o + at(0, -240, head(a, True), s=1.12)
def small_effigy(a, c):   # Kumbhakarna and Meghnad, further back
    return ''.join(rect(s * 13 - 7, -46, 14, 46, K2) + rect(s * 13 - 7, -16, 14, 5, YE) for s in (-1, 1)) + path('M-20 -92L-32 -40Q0 -32 32 -40L20 -92Z', a.lin(c, K)) + line('M-31 -44Q0 -36 31 -44', YE, 3.6) + line('M-27 -62Q0 -54 27 -62', OR, 3) + line('M-20 -88L-38 -66M20 -88L38 -66', c, 9) + at(0, -88, head(a), s=.62)
def folk(a, x0, x1, y, s, c, rim, seed=1):   # a crowd seen from behind: heads, turbans, a child on shoulders, raised hands
    r = random.Random(seed); o = ''; x = x0; k = 0
    while x < x1:
        h = r.uniform(-6, 5) * s; o += path(f'M{x-15*s:.1f} {y+40*s}V{y+h+17*s:.1f}Q{x-13*s:.1f} {y+h+8*s:.1f} {x:.1f} {y+h+8*s:.1f}Q{x+13*s:.1f} {y+h+8*s:.1f} {x+15*s:.1f} {y+h+17*s:.1f}V{y+40*s}Z', c) + circ(x, y + h, 7.4 * s, c) + line(f'M{x-6.6*s:.1f} {y+h-3.4*s:.1f}A{7.4*s:.1f} {7.4*s:.1f} 0 0 1 {x+6.6*s:.1f} {y+h-3.4*s:.1f}', rim, 1.5 * s, o=.85)
        if k % 5 == 1: o += circ(x + 6 * s, y + h - 5 * s, 3.6 * s, c)
        if k % 5 == 3: o += path(f'M{x-9*s:.1f} {y+h-1*s:.1f}Q{x:.1f} {y+h-17*s:.1f} {x+9*s:.1f} {y+h-1*s:.1f}Z', c)
        if k % 7 == 4: o += circ(x, y + h - 21 * s, 5.4 * s, c) + path(f'M{x-8*s:.1f} {y+h-2*s:.1f}Q{x-8*s:.1f} {y+h-15*s:.1f} {x:.1f} {y+h-15*s:.1f}Q{x+8*s:.1f} {y+h-15*s:.1f} {x+8*s:.1f} {y+h-2*s:.1f}Z', c) + line(f'M{x+5*s:.1f} {y+h-12*s:.1f}l{8*s} {-12*s}', c, 3 * s) + line(f'M{x-5*s:.1f} {y+h-23*s:.1f}A{5.4*s:.1f} {5.4*s:.1f} 0 0 1 {x+5*s:.1f} {y+h-23*s:.1f}', rim, 1.3 * s)
        x += r.uniform(21, 27) * s; k += 1
    return o
def wheel(a, r, c): return ring(12, 0, line(f'M0 0V{-r}', c, 1.4)) + circ(0, 0, r, 'none', stroke=c, sw=3) + circ(0, 0, r * .8, 'none', stroke=c, sw=1.2) + ''.join(at(*pt(r, i * 30), path('M-6 0H6L4 9H-4Z', c)) for i in range(12)) + line(f'M0 0L{-r*.55} {r*1.32}M0 0L{r*.55} {r*1.32}', c, 4) + circ(0, 0, 6, c)
def firework(a, r, c1, c2): return ring(18, r * .3, line(f'M0 0V{-r*.44}', c1, 2.2)) + ring(18, r * .84, circ(0, 0, 2.7, c2)) + ring(18, r, circ(0, 0, 1.8, c1), 10) + ring(9, r * .12, line(f'M0 0V{-r*.12}', '#fff', 2)) + ring(12, r * .56, circ(0, 0, 1.6, '#fff'), 5)
def arrow(a, l=160): m = a.lin('#B8791F', '#FFE79A', '#C98B22', a=0); return rect(-2.6, -l + 16, 5.2, l - 16, a.lin('#6B3A14', '#D98B45', '#6B3A14', a=0)) + path(f'M0 {-l-8}L10 {-l+18}L0 {-l+12}L-10 {-l+18}Z', m) + rect(-4, -l + 14, 8, 6, RED) + ''.join(path(f'M0 {-34+i*9}L{s*11} {-24+i*9}V{-16+i*9}L0 {-26+i*9}Z', (OR, YE, OR)[i]) for i in range(3) for s in (-1, 1)) + rect(-3.6, -4, 7.2, 6, YE, 1)
def bow(a, w=150):   # held level, opening downwards: tips on (±w,0), grip at the top
    d = f'M{-w} 0C{-w*.94} {-w*.2} {-w*.72} {-w*.2} {-w*.56} {-w*.34}C{-w*.36} {-w*.52} {-w*.16} {-w*.46} 0 {-w*.4}C{w*.16} {-w*.46} {w*.36} {-w*.52} {w*.56} {-w*.34}C{w*.72} {-w*.2} {w*.94} {-w*.2} {w} 0'
    o = line(d, '#5B2508', 14) + line(d, a.lin('#8A5A12', '#FFE79A', '#D9942B', '#FFE79A', '#8A5A12', a=0), 10) + line(d, RED, 3, dash='1 11')
    for s in (-1, 1): o += circ(s * w, 0, 7, YE) + circ(s * w, 0, 3.2, RED) + at(s * w * .56, -w * .34, ell(0, 0, 8, 11, RED, stroke=YE, sw=2), r=s * 40)
    return o + rect(-17, -w * .4 - 9, 34, 18, a.lin('#E4431C', '#8E1B2E'), 6) + line(f'M-10 {-w*.4-8}V{-w*.4+8}M10 {-w*.4-8}V{-w*.4+8}', YE, 2.4)
SKY = (('#2A0A1E', 0), ('#6A1720', .2), ('#C23A17', .44), ('#F57F22', .6), ('#FFC25A', .74))
def scene(a):
    a.add(rect(0, 0, 400, 820, a.lin(*SKY)), at(200, 392, g('sun', glow(a, 260, '#FFD98A', .85), circ(0, 0, 152, a.rad('#FFF3C4', ('#FFDD80', .7), '#FFC04A')))))
    for x, y, w, o_ in ((62, 232, 110, .32), (350, 262, 120, .3), (24, 372, 90, .28), (384, 402, 80, .28)): a.add(at(x, y, f'<g transform="scale(1 .42)">{cloud(w, "#7A1C18", o_)}</g>'))
    a.add(at(366, 484, wheel(a, 44, '#8E2A14')), at(20, 548, tree(a, 84, ('#7A2414', '#6A1C12'), '#6A1C12')), at(52, 552, tree(a, 60, ('#8E2A14', '#7A2414'), '#6A1C12')))
    a.add(at(66, 566, small_effigy(a, '#3E1A50'), s=1.02), at(336, 566, small_effigy(a, '#1F4A3E'), s=1.02))
    a.add(at(192, 568, g('rav', ravana(a))))
    fl = lambda cls, *p: g(cls, *(at(x, y, g(f'fl l{i%3}', flame(h, ('#E8401A', '#FF9A2B', '#FFF1B8')))) for i, (x, y, h) in enumerate(p)))
    a.add(at(200, 470, g('blaze', glow(a, 230, '#FFB02E', .9))), fl('burn', (150, 568, 130), (244, 568, 150), (196, 570, 210), (112, 568, 84), (284, 568, 96), (170, 480, 120), (222, 470, 130), (196, 390, 130)))
    a.add(fl('pyre', (120, 570, 70), (278, 570, 78), (152, 572, 110), (244, 572, 118), (198, 574, 150)))
    a.add(*(at(x, y, g(f'fw w{i}', glow(a, r * 1.1, c1, .35), firework(a, r, c1, c2))) for i, (x, y, r, c1, c2) in enumerate(((104, 316, 70, '#FFE08A', '#FF7A5C'), (296, 296, 78, '#FFB8D2', '#FFE08A'), (200, 372, 60, '#BDF3E4', '#FFE9A8')))))
    a.add(path('M-10 566Q100 554 200 562T410 562V830H-10Z', K), folk(a, -4, 410, 574, .74, '#2A0D12', '#FF9A3C', 5), folk(a, -8, 420, 604, 1.02, K, '#F0641E', 9), rect(0, 632, 400, 200, a.lin(K, '#12060A')))
    a.add(at(200, 652, g('bowg', bow(a, 158)) + g('str', path('M-158 0L0 74L158 0', stroke='#FFE9B0', sw=2.4, st='vector-effect:non-scaling-stroke')) + g('arr', at(0, 0, arrow(a, 172)))))
    a.add(at(192, 446, g('hit', glow(a, 90, '#FFF3C4', 1), star5(26, '#FFF6D8'), ring(12, 34, line('M0 0V-22', YE, 3)))))
def cover(a):   # the moment after: first stars, fireworks over the fair, and the garlanded bow at rest
    BG = '#FFE8D0'
    a.add(rect(0, 0, 400, 480, a.lin(('#2A0A1E', 0), ('#7A1C20', .24), ('#DE5019', .52), ('#FFA94A', .76), (BG, 1))), stars(a, 26, 400, 130), at(200, 330, glow(a, 230, '#FFF0C0', .9)))
    a.add(at(86, 118, firework(a, 62, '#FFE08A', '#FF9A7C')), at(306, 96, firework(a, 74, '#FFC0D6', '#FFE08A')), at(202, 62, firework(a, 36, '#BDF3E4', '#FFE9A8')))
    f = a.lin('#A83210', '#F08A3C')
    a.add(at(330, 300, wheel(a, 74, '#A83210'), s=1), *(at(x, 416, path(f'M{-w} 0V-34Q{-w*.4} -44 0 {-h}Q{w*.4} -44 {w} -34V0Z', c) + ''.join(path(f'M{-w+i*w/2} -34Q{-w*.4+i*w*.2} -44 0 {-h}Q{-w*.4+(i+1)*w*.2} -44 {-w+(i+1)*w/2} -34Z', '#FFD08A', o=.35) for i in (0, 2)) + line(f'M0 {-h}v-16', c, 2) + path(f'M0 {-h-16}l16 5l-16 5Z', '#8E1B2E')) for x, w, h, c in ((52, 50, 86, '#B53C14'), (150, 38, 66, '#C44A1A'), (236, 34, 58, '#B53C14'))))
    a.add(path('M0 412Q120 400 220 409T400 404V480H0Z', a.lin(('#C9501C', 0), ('#F09A5C', .4), (BG, .9))))
    mar = lambda i: marigold(a, 11 if i % 2 else 9.500, ('#FFC83A', '#F08A14', '#C9560C') if i % 3 else ('#FF8A3C', '#E4431C', '#A8260C'))
    a.add(at(200, 336, at(0, 0, bow(a, 164)) + line('M-164 0L164 0', '#7A3A14', 2.4) + at(0, 52, arrow(a, 210))), garland(a, 44, 330, 200, 272, 30, 15, mar), garland(a, 200, 272, 356, 330, 30, 15, mar))
    a.add(*(at(200 + x, 276, string_of(a, l, 15, marigold(a, 8))) for x, l in ((-18, 60), (18, 60))), *(at(200 + x, 276, a.sym(leaf(-30, 8)), r=-x * 1.4) for x in (-34, 34)))
a = Art(400, 820, 4); scene(a); a.save(OUT + 'scene.svg')
a = Art(400, 480, 9); cover(a); a.save(OUT + 'cover.svg')
a = Art(240, 44); a.add(at(120, 34, bow(a, 60).replace('stroke-width="14"', 'stroke-width="7"').replace('stroke-width="10"', 'stroke-width="5"')), at(120, 34, line('M-70 0H70', '#7A3A14', 1.4)), *(circ(120 + s * x, 34, r, c) for s in (-1, 1) for x, r, c in ((84, 4, OR), (96, 3, RED)))); a.save(OUT + 'divider.svg')
