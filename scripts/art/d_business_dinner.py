"""Business Dinner (business-dinner-001): a brass table lamp in a bottle-green dining room; the linen napkin unfolds, panel by panel, into the menu."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/business-dinner-001/assets/')
IV, BR, BR2, GR, GD = '#F7F2E4', '#C99A45', '#7C5718', '#1B4B39', '#0B2A20'
def brass(a, ang=0): return a.lin('#6E4A12', '#E9C77A', '#FFF0C0', '#B98632', '#6E4A12', a=ang)
def lamp(a, h=300):   # brass column lamp with a pleated linen shade; stands on (0,0)
    b = brass(a); w = h * .27; y0, y1 = -h, -h * .66; n = 22
    o = ell(0, 0, h * .15, h * .035, '#0a1a14', o=.3) + ell(0, -h * .014, h * .135, h * .034, b) + ell(0, -h * .03, h * .1, h * .022, '#F6DD9C', o=.55) + path(f'M{-h*.09} {-h*.03}Q{-h*.02} {-h*.05} {-h*.018} {-h*.11}H{h*.018}Q{h*.02} {-h*.05} {h*.09} {-h*.03}Z', b) + rect(-h * .013, -h * .68, h * .026, h * .58, b)
    for y, r in ((.12, .036), (.2, .024), (.42, .02), (.62, .03)): o += ell(0, -h * y, h * r, h * .013, b)
    o += path(f'M{-w*.62} {y0}L{-w} {y1}Q0 {y1+h*.05} {w} {y1}L{w*.62} {y0}Q0 {y0+h*.026} {-w*.62} {y0}Z', a.lin('#8E9B7C', '#D8D3B0', '#EFE6C6', '#D2CBA5', '#7F8C70', a=0))
    s = g('bd-on', path(f'M{-w*.62} {y0}L{-w} {y1}Q0 {y1+h*.05} {w} {y1}L{w*.62} {y0}Q0 {y0+h*.026} {-w*.62} {y0}Z', a.rad(('#FFFBE2', 0), ('#FFE39A', .5), ('#EFB453', 1), cy=.7, r=.75)), ell(0, y1 + h * .02, w * .86, h * .02, '#FFF9DC', o=.9))
    pl = ''.join(line(f'M{w*.62*x:.1f} {y0+h*.012*(1-x*x):.1f}L{w*x:.1f} {y1+h*.024*(1-x*x):.1f}', '#7A6330', .8, o=.34) for x in (math.sin(math.radians(-88 + 176 * i / n)) for i in range(n + 1)))
    trim = line(f'M{-w*.62} {y0}Q0 {y0+h*.026} {w*.62} {y0}', GR, 3.4) + line(f'M{-w} {y1}Q0 {y1+h*.05} {w} {y1}', GR, 4.2) + circ(0, y0 - h * .02, h * .014, b) + rect(-1.4, y0 - h * .012, 2.8, h * .02, b)
    return o + s + pl + trim
def goblet(a, h=120, fill='#DDEBE4'):   # crystal water goblet
    w = h * .23; f = a.lin(('#FFFFFF', 0, .7), ('#CFE0D8', .3, .25), ('#FFFFFF', .7, .18), ('#FFFFFF', 1, .65), a=0)
    return ell(0, 0, h * .2, h * .035, '#0a1a14', o=.18) + ell(0, -h * .01, h * .18, h * .03, f, stroke='#fff', sw=.8) + path(f'M{-h*.012} {-h*.02}L{-h*.02} {-h*.4}H{h*.02}L{h*.012} {-h*.02}Z', f) + path(f'M{-w*.93} {-h*.78}C{-w*1.05} {-h*.52} {-w*.5} {-h*.4} 0 {-h*.39}C{w*.5} {-h*.4} {w*1.05} {-h*.52} {w*.93} {-h*.78}Z', fill, o=.5) + ell(0, -h * .78, w * .93, h * .025, '#fff', o=.5) + path(f'M{-w*.8} {-h}C{-w*1.3} {-h*.56} {-w*.55} {-h*.4} 0 {-h*.39}C{w*.55} {-h*.4} {w*1.3} {-h*.56} {w*.8} {-h}Z', f, stroke='#fff', sw=.9, so=.7) + ell(0, -h, w * .8, h * .026, 'none', stroke='#fff', sw=1.2) + line(f'M{-w*.72} {-h*.9}Q{-w*.98} {-h*.62} {-w*.55} {-h*.5}', '#fff', 2.4, o=.7)
def fork(a, m): return path('M-2.6 0V-58Q-2.6 -70 -9 -76Q-12 -80 -12 -88V-116h3.2v26h3.8v-26h3.2v26h3.6v-26h3.2v26h3.8v-26H12V-88Q12 -80 9 -76Q2.6 -70 2.6 -58V0Q2.6 6 0 6T-2.6 0Z', m)
def knife(a, m): return path('M-3.4 0V-50H-2V-54Q-7 -100 1 -118Q4.6 -118 4.6 -112V-50H3.4V0Q3.4 6 0 6T-3.4 0Z', m)
def course(k, c):   # four small engraved marks: soup, salad leaf, cloche, dessert coupe
    return line({0: 'M-11 -4H11Q10 6 0 6T-11 -4M-5 -9q-2 -3 0 -5t0 -5M3 -9q-2 -3 0 -5t0 -5', 1: 'M-9 7Q-10 -10 10 -12Q11 6 -6 5M-9 7Q-2 -4 6 -8', 2: 'M-12 5H12M-10 2A10 10 0 0 1 10 2M0 -8V-11', 3: 'M-9 -7H9Q8 1 0 1T-9 -7M0 1V7M-5 7H5M-6 -8Q0 -17 6 -8'}[k], c, 1.5)
def linen(a):
    return a.tile(5, 5, path('M0 0H5M0 0V5', stroke='#B9AE8C', sw=.5, so=.28))
def cloth(a, y, h): return path(f'M-10 {y+18}Q200 {y-22} 410 {y+18}V{y+h}H-10Z', a.lin('#FDFAEF', '#EFE7D0'))
def room(a, H, tables=True):
    a.add(rect(0, 0, 400, H, a.lin('#10392B', '#1B5340', '#174636')))
    p = lambda x, y, w, h: rect(x, y, w, h, a.lin('#1E5743', '#174737'), 2, stroke='#0D3024', sw=2) + line(f'M{x+3} {y+h-3}V{y+3}H{x+w-3}', '#3A7A61', 1.1, o=.7) + rect(x + 11, y + 11, w - 22, h - 22, 'none', 1, stroke='#0F3528', sw=1.4)
    for x in (-34, 76, 232, 342): a.add(p(x, -20, 92 if x != 76 and x != 232 else 92, 378))
    a.add(rect(0, 372, 400, 12, a.lin('#2A6B53', '#123B2D')), rect(0, 384, 400, 140, '#113A2C'), rect(0, 372, 400, 2, BR, o=.55))
def scene(a):
    room(a, 820); b = brass(a)
    # wall lights and far tables, each with its own little lamp
    for x in (40, 360):
        a.add(at(x, 262, g('bd-far', glow(a, 88, '#FFD98A', .5)) + path('M0 34Q-14 26 -10 8H10Q14 26 0 34Z', b) + rect(-2, 0, 4, 12, b) + path('M-11 2L-17 -32H17L11 2Z', '#CFC59B') + g('bd-far', path('M-11 2L-17 -32H17L11 2Z', '#FFE9AC'))))
    for i, (x, y, s) in enumerate(((52, 470, 1), (146, 452, .72), (260, 452, .72), (350, 470, 1))):
        a.add(at(x, y, ell(0, 6, 62, 11, '#EDE5CE') + path('M-62 6Q-66 40 -56 74H56Q66 40 62 6Q0 28 -62 6Z', a.lin('#DCD3B8', '#8FA08C')) + ''.join(line(f'M{q} {17-abs(q)*.1}Q{q*1.04} 40 {q*.96} 70', '#7f8f7b', 1, o=.4) for q in (-44, -24, -4, 18, 40))
              + rect(-1.4, -30, 2.8, 36, b) + ell(0, 5, 9, 2.6, b) + path('M-9 -50H9L15 -28H-15Z', '#CFC59B') + g(f'bd-far bd-f{i}', at(0, -34, glow(a, 52, '#FFD98A', .8)), path('M-9 -50H9L15 -28H-15Z', '#FFF0BC')) + at(-32, 5, goblet(a, 30)) + at(32, 5, goblet(a, 30)) + path('M-52 60V20Q-52 8 -40 8M52 60V20Q52 8 40 8', 'none', stroke='#0B2A20', sw=5), s=s))
    a.add(g('bd-light', at(200, 250, glow(a, 300, '#FFDf94', .62))))
    a.add(cloth(a, 520, 320), path('M-10 538Q200 498 410 538', 'none', stroke='#fff', sw=2, so=.8), g('bd-light', at(200, 610, f'<g transform="scale(1 .42)">{glow(a, 270, "#FFE9A6", .85)}</g>')))
    a.add(''.join(line(f'M{x} {y}q{dx} 60 {dx*1.6} 190', '#CFC4A3', 1.4, o=.5) for x, y, dx in ((40, 640, -14), (110, 690, -8), (296, 690, 9), (364, 640, 15))))
    a.add(at(200, 532, lamp(a, 356)))
    # plate, cutlery, crystal
    m = a.lin('#8D9594', '#FFFFFF', '#A9B2B0', '#E9EEEC', a=0)
    for x, art, r in ((34, fork(a, m), 7), (60, fork(a, m), 5), (344, knife(a, m), -5), (368, knife(a, m), -7)): a.add(at(x + 2, 690, f'<g transform="scale(1 .62)">{at(0, 0, art, r=r)}</g>', s=1.05))
    a.add(at(200, 652, ell(0, 9, 142, 40, '#5b5334', o=.25) + ell(0, 0, 138, 39, a.lin('#F4E2B0', BR, '#8A6220')) + ell(0, -2, 130, 35, a.lin('#D9B263', '#F7E6B6')) + ell(0, -3, 112, 29, '#FFFEFA') + ell(0, -3, 108, 27, 'none', stroke=GR, sw=1.6) + ell(0, -3, 80, 19, a.lin('#EFEADB', '#FFFFFF'))))
    a.add(at(70, 588, goblet(a, 122)), at(334, 588, goblet(a, 122)), at(306, 602, goblet(a, 92, '#E8C36A')))
    # the napkin: a standing pyramid that opens into three linen panels
    W, F, B = 256, 118, 654; tx = linen(a); x0 = 200 - W / 2
    def panel(i):
        y = B - F * (i + 1); f = a.lin('#FFFDF4', '#F3ECD8') if i % 2 else a.lin('#F1E9D3', '#FFFDF5')
        o = rect(x0, y, W, F + .6, f) + rect(x0, y, W, F, tx) + line(f'M{x0+9} {y + (9 if i == 2 else 0)}V{B-9 if i == 0 else y+F}M{x0+W-9} {y + (9 if i == 2 else 0)}V{B-9 if i == 0 else y+F}', GR, 1.3)
        if i == 2: o += line(f'M{x0+9} {y+9}H{x0+W-9}', GR, 1.3) + line(f'M{x0+14} {y+22}V{y+14}H{x0+22}M{x0+W-14} {y+22}V{y+14}H{x0+W-22}', BR, 1.4)
        if i == 0: o += line(f'M{x0+9} {B-9}H{x0+W-9}', GR, 1.3) + ''.join(at(200 + (k - 1.5) * 50, B - 50, course(k, GR)) for k in range(4)) + line(f'M{x0+34} {B-84}H188M212 {B-84}H{x0+W-34}M{x0+34} {B-26}H{x0+W-34}', BR, 1.1) + at(200, B - 84, rect(-3.4, -3.4, 6.8, 6.8, BR, t='rotate(45)'))
        if i: o += rect(x0, y + F - 5, W, 5, a.lin(('#A99C74', 0, 0), ('#A99C74', 1, .42)))
        return g(f'bd-p bd-p{i}', o)
    a.add(g('bd-sh', at(200, 655, ell(0, 0, 134, 9, '#4d4526', o=.28))), panel(2), panel(1), panel(0))
    py = path('M-104 0Q-52 8 0 9L0 -168Q-34 -86 -104 0Z', a.lin('#FFFEF8', '#E9E0C6', a=20)) + path('M104 0Q52 8 0 9L0 -168Q34 -86 104 0Z', a.lin('#D9CFB1', '#F4EDDA', a=0)) + path('M-104 0Q-52 8 0 9L0 -168Q-34 -86 -104 0Z', tx) + path('M0 9L0 -168Q-22 -80 -46 6Z', '#fff', o=.55) + path('M0 9L0 -168Q24 -76 52 6Z', '#B9AE8A', o=.3) + line('M-92 -5Q-46 3 0 4Q46 3 92 -5', GR, 1.5) + line('M-3 -146Q-34 -78 -90 -10M3 -146Q34 -78 90 -10', GR, 1.3, o=.8)
    a.add(at(200, 648, g('bd-pyr', ell(0, 6, 106, 10, '#4d4526', o=.3), py)))
    a.add(g('bd-dim', rect(0, 0, 400, 820, a.rad(('#04140E', 0, 0), ('#04140E', .45, .36), ('#04140E', 1, .74), cy=.72, r=.7))))
def cover(a):   # the table a moment later, closer: lamp lit, napkin laid across the plate, cloche waiting
    room(a, 480); b = brass(a)
    for x in (-6, 292, 384): a.add(at(x, 300, glow(a, 60, '#FFD98A', .7) + path('M-11 -14H11L18 14H-18Z', '#FFF0BC') + rect(-1.5, 14, 3, 40, b)))
    a.add(rect(0, 344, 400, 60, '#0E3326'), at(116, 170, glow(a, 270, '#FFDF94', .75)))
    a.add(path('M-10 356Q200 326 410 356V480H-10Z', a.lin('#FFFDF5', IV, IV)), path('M-10 356Q200 326 410 356', 'none', stroke='#fff', sw=2), at(120, 392, f'<g transform="scale(1 .3)">{glow(a, 230, "#FFE59A", .9)}</g>'))
    a.add(at(116, 388, lamp(a, 316)))
    for x, y, h in ((226, 372, 118), (370, 376, 128)): a.add(at(x, y, goblet(a, h, '#E8C36A' if x < 300 else '#DDEBE4')))
    s = a.lin('#7F8A87', '#F9FBFA', '#C2CBC8', '#FFFFFF', '#7C8784', a=0)
    a.add(at(286, 408, ell(0, 8, 118, 21, '#5b5334', o=.24) + ell(0, 0, 112, 20, a.lin('#F4E2B0', BR, '#8A6220')) + ell(0, -2, 100, 16, '#FFFEFA') + path('M-80 -6A80 78 0 0 1 80 -6Q0 12 -80 -6Z', s) + path('M-58 -22A60 60 0 0 1 -12 -72', 'none', stroke='#fff', sw=6, so=.8, cap='round') + path('M36 -8Q62 -20 58 -46', 'none', stroke='#FFDF94', sw=5, so=.6, cap='round') + rect(-4, -92, 8, 10, b) + circ(0, -96, 7.5, b) + path('M-82 -6Q0 12 82 -6', 'none', stroke=GR, sw=2.4)))
    a.add(at(64, 428, path('M-50 0L46 -14L62 4L-30 20Z', '#8d8259', o=.25) + path('M-52 -6L44 -20L58 -2L-34 14Z', a.lin('#FFFFFF', '#E9E0C6')) + path('M-52 -6L44 -20L50 -12L-44 3Z', '#fff') + line('M-44 -4L42 -16.5M-34 9L52 -5', GR, 1.3) + path('M-6 -15L8 -17L20 3L6 6Z', b)))
for f, H, d in ((scene, 820, 'scene'), (cover, 480, 'cover')): a = Art(400, H); f(a); a.save(OUT + d + '.svg')
a = Art(240, 34); a.add(line('M4 17H60M180 17H236', BR, 1.2), *(at(84 + 24 * k, 19, course(k, '#8A6220'), s=.9) for k in range(4))); a.save(OUT + 'divider.svg')
