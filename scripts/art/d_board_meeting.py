"""Board Meeting (board-meeting-001): a walnut table from above; chairs slide in, folders and water take their places."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/board-meeting-001/assets/')
INK, CHAR, SMOKE, STONE, IVORY, WAL, RUST = '#17181A', '#26282B', '#3A3D41', '#A9A69F', '#F3EFE8', '#6B4129', '#D98A4E'
def grain(a, x, y, w, h, seed=3, vert=True, n=22):   # walnut: long, slightly wandering lines with a cathedral figure in the middle
    import random; r = random.Random(seed); o = rect(x, y, w, h, a.lin('#7F5235', '#6A4029', '#84573A', '#5E3823', a=0 if vert else 90)); L, B = (h, w) if vert else (w, h)
    for i in range(n):
        p = (i + .5) / n * B; d = r.uniform(-3, 3); e = r.uniform(-3, 3); q = (p + d, p + e, p + r.uniform(-1.5, 1.5)); c = r.choice(('#4A2A19', '#532F1D', '#9A6B49')); s = 0
        P = lambda u, v: f'{x+v:.1f} {y+u:.1f}' if vert else f'{x+u:.1f} {y+v:.1f}'
        o += path(f'M{P(0, p)}C{P(L*.3, q[0])} {P(L*.6, q[1])} {P(L, q[2])}', 'none', stroke=c, sw=round(r.uniform(.5, 1.7), 1), o=round(r.uniform(.18, .5), 2))
    for i in range(7):
        k = 1 - i * .13; P = lambda u, v: f'{x+v:.1f} {y+u:.1f}' if vert else f'{x+u:.1f} {y+v:.1f}'; m = B * .56; t = L * (.16 + i * .055)
        o += path(f'M{P(L, m-B*.2*k)}C{P(L*.6, m-B*.17*k)} {P(t+L*.05, m-B*.13*k)} {P(t, m)}C{P(t+L*.05, m+B*.13*k)} {P(L*.6, m+B*.17*k)} {P(L, m+B*.2*k)}', 'none', stroke='#472716', sw=1.1, o=.38)
    return o
def chair(a):   # seen from above, facing right: castor star, seat, arms, curved back on the left
    lea = a.lin('#62676E', '#3B3E43', a=0)
    o = ''.join(at(0, 0, rect(0, -1.6, 27, 3.2, '#0E0F10', 1.6) + ell(26, 0, 3.4, 2.4, '#0E0F10'), r=36 + i * 72) for i in range(5))
    o += rect(-20, -21, 42, 42, lea, 10) + rect(-15, -16, 34, 32, '#7A8088', 8, o=.35) + line('M-8 -15V15M4 -16V16', '#1D1F22', 1, o=.6)
    o += rect(-14, -27, 30, 7, '#1B1D1F', 3.5) + rect(-14, 20, 30, 7, '#1B1D1F', 3.5) + rect(-12, -26, 26, 2, '#6E737A', 1) + rect(-12, 21, 26, 2, '#6E737A', 1)
    return a.sym(o + path('M-17 -25Q-33 0 -17 25Q-24 29 -29 23Q-41 0 -29 -23Q-24 -29 -17 -25Z', a.lin('#7A8088', '#363A3F', a=0)) + path('M-28 -20Q-37 0 -28 20', 'none', stroke='#8B9098', sw=1.1, o=.7))
def shade(rx, ry): return ell(4, 6, rx, ry, '#050506', o=.34)
def folder(a, w=36, h=48): return rect(-w/2 + 2, -h/2 + 3, w, h, '#2A150A', 2, o=.45) + rect(-w/2, -h/2, w, h, a.lin('#34373B', '#1C1D20', a=60), 2) + rect(-w/2 + 3, -h/2, 1.2, h, '#5A5E64', o=.8) + rect(-w/2 + 9, -h/2 + 9, w - 16, 9, IVORY, 1) + rect(-w/2 + 12, -h/2 + 13, w - 24, 1, '#9A8E80') + rect(w/2 - 4, -h/2 + 10, 2, h - 20, RUST, 1)
def pen(l=34): return rect(-1.4, -l/2 + 1.5, 4, l, '#2A150A', 2, o=.4) + rect(-1.9, -l/2, 3.8, l, '#111214', 1.9) + rect(-1.9, -l/2 + l*.42, 3.8, 1.8, RUST) + rect(-.9, -l/2 + 2, 1, l * .3, '#777D85', .5)
def water(a, r=8): return ell(3, 4, r, r, '#2A150A', o=.4) + circ(0, 0, r, a.rad(('#DDE8EA', 0, .75), ('#9FB4B8', .7, .55), ('#F6FBFB', 1, .95), cx=.4, cy=.35)) + circ(0, 0, r, 'none', stroke='#F6FBFB', sw=1.1) + circ(0, 0, r * .68, 'none', stroke='#fff', sw=.6, o=.7) + path(f'M{-r*.5} {-r*.3}A{r*.6} {r*.6} 0 0 1 {-r*.05} {-r*.62}', 'none', stroke='#fff', sw=1.3)
def carpet(a, w, h): return rect(0, 0, w, h, a.lin('#33363A', '#26282B', '#1C1D20', a=65)) + rect(0, 0, w, h, a.tile(14, 14, rect(0, 0, 7, 7, '#fff', o=.018) + rect(7, 7, 7, 7, '#fff', o=.018) + line('M0 7H14M7 0V14', '#111214', .5, o=.35)))
def scene(a):
    a.add(carpet(a, 400, 820)); X, Y, W, H = 130, 294, 140, 402
    a.add(rect(X + 9, Y + 14, W, H, '#050506', 26, o=.5))
    ys = [Y + 50 + i * 75.5 for i in range(5)]
    for i, y in enumerate(ys):
        for s in (-1, 1): a.add(at(200 + s * 93, y, g(f'bm-c bm-{"l" if s < 0 else "r"}', shade(38, 31) + f'<g transform="scale({-s} 1)">{chair(a)}</g>', st=f'--i:{i if s < 0 else i + .5}')))
    a.add(at(200, Y - 17, g('bm-c bm-h', shade(33, 36) + f'<g transform="rotate(90)">{chair(a)}</g>', st='--i:5')))
    cl = a.clip(rect(X, Y, W, H, '#000', 24))
    a.add(f'<g clip-path="{cl}">' + grain(a, X, Y, W, H) + rect(196, Y, 8, H, '#1B1D1F') + rect(195, Y, 1, H, '#A87850', o=.7) + '</g>', rect(X + .8, Y + .8, W - 1.6, H - 1.6, 'none', 23, stroke='#A87850', sw=1.4, o=.75), rect(X + 5, Y + 5, W - 10, H - 10, 'none', 19, stroke='#3B2013', sw=.8, o=.6))
    for i, y in enumerate(ys):
        for s in (-1, 1): a.add(at(200 + s * 40, y, g('bm-t', f'<g transform="rotate({-90*s})">' + folder(a, 32, 38) + at(23, 0, pen(28)) + '</g>' + at(s * 16, -27, water(a, 6.4)), st=f'--i:{i if s < 0 else i + .5}')))
    a.add(at(200, Y + 24, g('bm-t', at(0, 0, folder(a, 32, 26)) + at(24, 0, pen(26)), st='--i:5')))
    a.add(*(at(200, Y + 88 + i * 113, circ(1, 2, 9, '#0B0B0C', o=.6) + circ(0, 0, 8, SMOKE) + circ(0, 0, 5.4, '#121315') + circ(0, 0, 2, RUST)) for i in range(3)))   # table microphones
    a.add(g('bm-lamp', at(200, 470, f'<g transform="scale(.62 1)">{glow(a, 300, "#FFDDB0", .42)}</g>')))
def nib(a, l=250): 
    b = a.lin('#3B3E43', '#0D0E0F', '#2A2C30', a=0)
    return rect(-8, -l/2 + 8, 20, l, '#1E0E06', 10, o=.4) + rect(-10, -l/2, 20, l, b, 10) + rect(-10, -l*.02, 20, 7, RUST) + rect(-10, l*.02, 20, 2, '#F1C39C') + rect(-6, -l*.46, 3, l*.4, '#8B9098', 1.5, o=.7) + rect(5, -l*.42, 5, l*.32, a.lin('#F1C39C', RUST, a=0), 2.5)
def cover(a, W=400, H=480):   # one place at the table, close: folder, pen, water, a name card that is still blank
    a.add(grain(a, 0, 0, W, H, 5, False, 34), rect(0, 0, W, H, a.lin(('#1A0C05', 0, .55), ('#1A0C05', .4, 0), ('#1A0C05', 1, .3), a=25)))
    f = rect(-86, -124, 190, 264, '#1E0E06', 6, o=.45) + rect(-95, -132, 190, 264, a.lin('#3D4045', '#222427', '#18191B', a=60), 5) + rect(-88, -132, 2, 264, '#5A5E64') + rect(-80, -132, 1, 264, '#0D0E0F')
    f += rect(-95, -132, 190, 264, 'none', 5, stroke='#5A5E64', sw=1) + rect(-64, -92, 128, 54, IVORY, 2) + rect(-60, -88, 120, 46, 'none', 1, stroke='#C9BCA9', sw=1) + ''.join(rect(-44, -76 + i * 11, w, 1.6, '#9A8E80') for i, w in enumerate((88, 60, 74)))
    f += rect(83, -98, 8, 196, RUST, 1.5) + rect(83, -98, 2, 196, '#F1C39C', o=.6)
    a.add(at(176, 236, f, r=-7), at(306, 262, nib(a, 230), r=14))
    a.add(at(338, 96, circ(8, 13, 48, '#1E0E06', o=.42) + circ(0, 0, 50, SMOKE) + circ(0, 0, 46, '#2A2C30') + circ(0, 0, 38, a.rad(('#EDF4F4', 0, .5), ('#A9C0C3', .75, .55), ('#F6FBFB', 1, 1), cx=.42, cy=.36)) + circ(0, 0, 38, 'none', stroke='#F6FBFB', sw=2.4) + circ(0, 0, 29, 'none', stroke='#fff', sw=1.4, o=.75) + line('M-24 -12A27 27 0 0 1 -6 -26', '#fff', 4, o=.9)))
    a.add(at(112, 416, path('M-104 30L-88 -22H96L112 30Z', '#1E0E06', o=.4) + path('M-104 22L-90 -30H90L104 22Z', '#FFFDF8') + path('M-104 22H104V30H-104Z', '#CFC4B4') + rect(-58, -8, 116, 1.6, '#B9AB98') + rect(-34, 3, 68, 1.6, '#D3C7B6'), r=3))
a = Art(); scene(a); a.save(OUT + 'scene.svg')
a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
a = Art(160, 40); a.add(rect(48, 12, 64, 16, WAL, 6), *(rect(54 + i * 19, y, 14, 6, CHAR, 3) for i in range(3) for y in (3, 31)), rect(38, 14, 5, 12, CHAR, 2.5), rect(117, 14, 5, 12, RUST, 2.5)); a.save(OUT + 'divider.svg')
s = open(OUT + 'divider.svg').read(); open(OUT + 'divider-light.svg', 'w').write(s.replace(CHAR, '#7C8187'))   # for the dark page
