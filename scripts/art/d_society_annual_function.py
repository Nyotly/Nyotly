"""Society annual function (society-annual-function-001): an apartment block at night; each balcony lights up, then the stage in the courtyard."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/society-annual-function-001/assets/')
Y1, Y2 = '#FFF0A6', '#FFC21F'
def pot(c='#E4603A', s=1): return at(0, 0, path('M-7 -12H7L5 0H-5Z', c) + ''.join(at(0, -11, leaf(l, 3.6, '#5BBE72', '#2E8B57'), r=q) for q, l in ((-50, 13), (-25, 18), (0, 21), (25, 17), (52, 13))), s=s)
def cycle(): return ''.join(circ(x, -9, 8.5, 'none', stroke='#0E2350', sw=1.8) + circ(x, -9, 1.6, '#0E2350') for x in (-13, 13)) + line('M-13 -9L-5 -22H8L0 -9ZM8 -22L13 -9M-5 -22L0 -9M7 -27H12M8 -22L7 -27', '#E4405F', 2) + line('M-9 -24H-1', '#0E2350', 2.6)
def washing(): return line('M-34 -44Q0 -39 34 -44', '#0E2350', 1) + path('M-26 -43h14l4 5l-4 3v15h-14v-15l-4 -3Z', '#2FA7A0') + path('M-4 -41.5H12V-16H-4Z', '#fff') + path('M-4 -34H12M-4 -28H12', stroke='#E4405F', sw=2) + path('M17 -42H31L32 -18H26L24 -34L22 -18H16Z', '#7A5BD0')
def kandil(a, r=11): return line(f'M0 {-r*1.9}V{-r}', '#0E2350', 1) + path(f'M0 {-r}L{r} 0L0 {r}L{-r} 0Z', a.lin('#FF7A59', '#E4405F')) + path(f'M0 {-r*.55}L{r*.55} 0L0 {r*.55}L{-r*.55} 0Z', '#FFE27A') + ''.join(line(f'M{x} {r*.8-abs(x)*.5}v{r*1.1}', c, 1.8) for x, c in ((-5, '#2FA7A0'), (0, '#FFC21F'), (5, '#7A5BD0')))
def guitar(): return at(0, 0, circ(0, -9, 9, '#C9702A') + circ(0, -21, 6.5, '#C9702A') + circ(0, -13, 3, '#3a1c0a') + rect(-1.6, -48, 3.2, 34, '#5A3418') + rect(-3, -53, 6, 7, '#3a1c0a', 1), r=14)
def bay(a, w, h, item='', k=None, lit=False, tap=False):   # one balcony, top-left (0,0)
    wall = rect(0, 0, w, h, a.lin('#3E72C4', '#2C579F')) + rect(0, 0, w, 5, '#5C90DE')
    room = rect(8, 12, w - 16, h - 22, '#122B5C', 2); on = rect(8, 12, w - 16, h - 22, a.lin(Y1, Y2), 2) + path(f'M8 12H{w*.3:.0f}Q{w*.26:.0f} {h*.5:.0f} 8 {h*.62:.0f}ZM{w-8} 12H{w*.7:.0f}Q{w*.74:.0f} {h*.5:.0f} {w-8} {h*.62:.0f}Z', '#fff', o=.6)
    frame = line(f'M{w/2} 12V{h-10}', '#1B3C78', 2.4) + rect(8, 12, w - 16, h - 22, 'none', 2, stroke='#1B3C78', sw=2.4)
    top = h - 32; rail = rect(0, h - 10, w, 10, '#E8F0FF') + rect(0, h - 10, w, 3, '#fff') + rect(2, top, w - 4, 4, '#E8F0FF', 2) + ''.join(rect(6 + i * (w - 15) / 11, top + 3, 2.2, 21, '#C9DAF8') for i in range(12))
    glowp = path(f'M0 {h}H{w}V{h+16}H0Z', a.lin((Y2, 0, .5), (Y2, 1, 0)))
    if k is None: return wall + room + (on if lit else g('sf-rest', on)) + frame + at(w / 2, h - 10, item) + rail
    return g(f'sf-bal b{k}', wall, room, g('sf-hint', rect(8, 12, w - 16, h - 22, a.lin((Y2, 0, .55), (Y2, 1, .1)), 2)), g('sf-on', on, glowp), frame, at(w / 2, h - 10, item), rail, tap=True)
def tank(a): return rect(-20, -34, 40, 30, a.lin('#0E2350', '#33589A', '#0E2350', a=0), 4) + ell(0, -34, 20, 5, '#3E72C4') + rect(-5, -41, 10, 6, '#0E2350', 2) + line('M-16 0V-6M16 0V-6M0 0V-6', '#0E2350', 3)
def chair(c='#FFC21F', d='#D99A00', s=1): return at(0, 0, rect(-15, -34, 30, 25, c, 6) + ''.join(rect(x, -29, 3.4, 15, d, 1.5) for x in (-9, -1.7, 5.6)) + rect(-17, -10, 34, 7, d, 3) + line('M-13 -4V10M13 -4V10', d, 3.4), s=s)
def stage(a, w=250, h=112, cls=True):   # stands on (0,0): platform, painted backdrop, curtains, speakers
    hw = w / 2; bk = path(f'M{-hw+14} {-20}V{-h}Q0 {-h-34} {hw-14} {-h}V-20Z', a.lin('#1C3F8F', '#2F66C9'))
    sunr = a.clip(f'<path d="M{-hw+14} -20V{-h}Q0 {-h-34} {hw-14} {-h}V-20Z"/>')
    rays = f'<g clip-path="{sunr}">' + ''.join(at(0, -20, path(f'M0 0L{-w*.055:.1f} {-w*.8:.0f}H{w*.055:.1f}Z', '#FFC21F', o=.9), r=-90 + i * 18) for i in range(11)) + circ(0, -20, w * .2, '#FFF0A6') + circ(0, -20, w * .15, '#FF7A59') + '</g>'
    o = bk + rays + line(f'M{-hw+14} {-h}Q0 {-h-34} {hw-14} {-h}', '#FFF0A6', 5) + ''.join(circ(-hw + 14 + (w - 28) * t, -h - 68 * t * (1 - t), 3, '#fff') for t in [i / 14 for i in range(15)])
    for s in (-1, 1): o += path(f'M{s*(hw-10)} {-h-4}C{s*(hw-30)} {-h*.8} {s*(hw-24)} {-h*.45} {s*(hw-40)} {-h*.36}Q{s*(hw-22)} {-h*.32} {s*(hw-22)} -20H{s*(hw-4)}V{-h-4}Z', a.lin('#E4405F', '#A81F45')) + line(f'M{s*(hw-14)} {-h}C{s*(hw-26)} {-h*.7} {s*(hw-18)} {-h*.45} {s*(hw-12)} -22', '#7A1233', 2, o=.5)
    o += path(f'M{-hw} -22H{hw}L{hw+12} -8H{-hw-12}Z', '#F2B45A') + rect(-hw - 12, -9, w + 24, 24, a.lin('#16306B', '#0E2350')) + ''.join(path(f'M{-hw-12+i*(w+24)/12:.1f} -9h{(w+24)/12:.1f}q{-(w+24)/24:.1f} 20 {-(w+24)/12:.1f} 0Z', '#FFC21F' if i % 2 else '#fff') for i in range(12))
    return o
def speaker(): return rect(-14, -58, 28, 58, '#0B1C40', 3, stroke='#5C90DE', sw=1) + circ(0, -20, 10, '#22407E') + circ(0, -20, 4.5, '#0B1C40') + circ(0, -44, 6.5, '#22407E') + circ(0, -44, 2.6, '#0B1C40')
def sky(a, w, h): return rect(0, 0, w, h, a.lin(('#081A45', 0), ('#123A86', .5), ('#2F66C9', .85)))
def scene():
    a = Art(); a.add(sky(a, 400, 820), stars(a, 50, 400, 250, '#FFF6D0', 'x'), at(52, 268, crescent(17, '#FFF0A6')))
    for x, w, h in ((-10, 62, 210), (352, 66, 240)): a.add(rect(x, 620 - h, w, h, '#0F2B66'), *(rect(x + 9 + i * 13, 632 - h + j * 20, 6, 9, '#FFC21F', o=.55 if (i * 3 + j * 5) % 4 else .12) for i in range(4) for j in range(9)))
    W, H, x0, y0 = 98, 86, 53, 262
    a.add(rect(47, y0 - 14, 306, 372, '#1F4688'), rect(41, y0 - 20, 318, 10, '#E8F0FF', 2), rect(47, y0 - 10, 306, 4, '#16306B'), at(118, y0 - 20, tank(a)), at(292, y0 - 20, rect(-26, -30, 52, 30, '#2C579F') + rect(-30, -34, 60, 6, '#E8F0FF', 1) + rect(-7, -20, 14, 20, '#122B5C', 1)), at(200, y0 - 20, line('M0 0V-24M-10 -20L10 -28M-7 -16L7 -22', '#C9DAF8', 1.6)))
    ply = {(0, 0): (0, at(-24, 0, pot()) + at(24, 0, pot('#7A5BD0', .85))), (2, 0): (1, at(-22, -46, kandil(a)) + at(24, 0, pot())), (1, 1): (2, cycle()), (0, 2): (3, washing()), (2, 2): (4, at(-18, 0, guitar()) + at(24, 0, pot('#2FA7A0', .8)))}
    rest = {(1, 0): at(0, 0, pot('#2FA7A0')), (0, 1): at(20, -44, kandil(a, 9)), (2, 1): at(-22, 0, pot()) + at(0, 0, pot('#FFC21F', .8)), (1, 2): at(24, 0, pot()), (0, 3): '', (1, 3): '', (2, 3): ''}
    for j in range(4):
        for i in range(3):
            if (i, j) in ply: a.add(at(x0 + i * W, y0 + j * H, bay(a, W, H, ply[i, j][1], ply[i, j][0])))
            else: a.add(at(x0 + i * W, y0 + j * H, bay(a, W, H, rest[i, j])))
    a.add(*(rect(x, y0 - 10, 5, 366, '#E8F0FF') for x in (48, 149, 247, 347)), at(22, 640, tree(a, 118, ('#1E6B5C', '#144A4A'), '#0B1C40')), at(384, 640, tree(a, 130, ('#1E6B5C', '#144A4A'), '#0B1C40')))
    a.add(rect(0, 626, 400, 200, a.lin('#1C3F8F', '#0B1C40')), *(line(f'M{200+k*30} 626L{200+k*96} 820', '#5C90DE', 1, o=.3) for k in range(-9, 10)), *(line(f'M0 {y}H400', '#5C90DE', 1, o=.3) for y in (650, 684, 728, 784)))
    a.add(ell(200, 692, 158, 15, '#050E28', o=.5), at(200, 676, stage(a, 236, 106)), g('sf-dark', path('M96 656V570Q200 536 304 570V656Z', '#081A45', o=.62)))
    a.add(at(54, 690, speaker()), at(346, 690, speaker()), at(200, 660, mic(a, 62)), at(142, 660, dhol(a, 34)), at(262, 660, guitar()))
    for i, (x, q) in enumerate(((66, -28), (334, 28))): a.add(g(f'sf-spot s{i}', at(x, 540, spotlight(a, 150, 34, '#FFF6D0', .75), r=q * 1.7)))
    a.add(g('sf-bulbs', bulbs(a, 0, 520, 200, 548, 14, 9), bulbs(a, 200, 548, 400, 520, 14, 9)))
    a.add(*(at(x, 752 + (i % 2) * 0, chair('#FFC21F' if i % 2 else '#FF7A59', '#D99A00' if i % 2 else '#C24A2C')) for i, x in enumerate(range(40, 381, 64))), *(at(x, 806, chair('#5C90DE' if i % 2 else '#FFC21F', '#33589A' if i % 2 else '#D99A00', 1.2)) for i, x in enumerate(range(6, 420, 78))))
    a.save(OUT + 'scene.svg')
def cover():
    a = Art(400, 480, 3); a.add(sky(a, 400, 480), stars(a, 40, 400, 150, '#FFF6D0', 'x'))
    for x in (-20, 72, 262, 354):
        for j in range(4): a.add(at(x, 86 + j * 74 + (0 if x in (-20, 354) else 46), bay(a, 88 if x != 72 else 74, 74, (pot(), at(-18, -40, kandil(a, 9)) + at(18, 0, pot('#7A5BD0')), washing(), cycle())[(j + x) % 4], lit=True) if x != 262 else at(0, 0, bay(a, 92, 74, (cycle(), pot('#2FA7A0'), at(20, 0, guitar()), at(0, -38, kandil(a, 9)))[j], lit=True))))
    a.add(rect(-6, 78, 100 - 26, 9, '#E8F0FF', 2), rect(66, 124, 84, 9, '#E8F0FF', 2), rect(258, 124, 100, 9, '#E8F0FF', 2), rect(350, 78, 60, 9, '#E8F0FF', 2))
    a.add(bulbs(a, 0, 96, 200, 150, 16, 10), bulbs(a, 200, 150, 400, 96, 16, 10), rect(0, 372, 400, 110, a.lin('#2F66C9', '#C9DDFF')), ell(200, 408, 190, 15, '#0B1C40', o=.35))
    a.add(at(200, 392, stage(a, 300, 176)), at(200, 230, circ(0, 90, 150, a.rad((Y1, 0, .55), (Y1, 1, 0)))), at(200, 374, mic(a, 104)), at(128, 370, dhol(a, 58)), at(270, 376, guitar(), s=1.75), at(24, 404, speaker(), s=1.5), at(376, 404, speaker(), s=1.5), confetti(a, 40, 400, 250, ('#FFC21F', '#FF7A59', '#fff', '#2FA7A0')))
    a.add(*(at(x, 462, chair(c, d, 1.25)) for x, c, d in ((40, '#FFC21F', '#D99A00'), (120, '#FF7A59', '#C24A2C'), (200, '#FFC21F', '#D99A00'), (280, '#5C90DE', '#33589A'), (360, '#FFC21F', '#D99A00'))))
    a.save(OUT + 'cover.svg')
scene(); cover()
a = Art(240, 48); a.add(bulbs(a, 6, 6, 234, 6, 9, 10, ('#FFD64A', '#F2A700')), at(120, 44, chair('#FFC21F', '#D99A00', .58)), at(92, 44, chair('#FF7A59', '#C24A2C', .58)), at(148, 44, chair('#5C90DE', '#33589A', .58))); a.save(OUT + 'divider.svg')
