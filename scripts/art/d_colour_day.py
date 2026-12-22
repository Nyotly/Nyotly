"""Colour day (colour-day-001, demo: Yellow Day): the guest spins a flat, Swiss-style colour wheel; it stops on yellow and yellow floods the page."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/colour-day-001/assets/')
Y, Y2, Y3, AM, INK, W = '#FFD91F', '#FFE866', '#FFF6C2', '#FFAE00', '#1D1B4C', '#FFFFFF'
WHEEL = [('#FFD91F', 'sun'), ('#FF8A1F', 'orange'), ('#EF3340', 'apple'), ('#FF6FB5', 'flower'), ('#7B4BD6', 'grapes'), ('#1F6FEB', 'drop'), ('#10A6A6', 'fish'), ('#2EA84A', 'leaf')]
def half(r, f, rot=0): return at(0, 0, path(f'M{-r} 0A{r} {r} 0 0 1 {r} 0Z', f), r=rot)
def quarter(s, f, rot=0): return at(0, 0, path(f'M{-s/2} {s/2}V{-s/2}A{s} {s} 0 0 1 {s/2} {s/2}Z', f), r=rot)
def ray_sun(r, f, n=12): return ring(n, r * 1.24, rect(-r * .09, -r * .34, r * .18, r * .42, f, r * .09)) + circ(0, 0, r, f)
def icon(k, c=W):   # one flat sign for each colour, about 40 wide
    if k == 'sun': return ray_sun(12, INK, 10)
    if k == 'orange': return circ(0, 0, 19, c) + circ(0, 0, 15.4, '#FF8A1F') + ''.join(at(0, 0, path('M0 -2.4L-4.6 -11.4Q0 -15 4.6 -11.4Z', c), r=i * 51.4) for i in range(7))
    if k == 'apple': return path('M0 -9C-6 -14 -18 -12 -18 1C-18 12 -9 20 -4 19Q0 17 4 19C9 20 18 12 18 1C18 -12 6 -14 0 -9Z', c) + path('M1 -11C1 -19 7 -23 13 -22C13 -15 8 -11 1 -11Z', c)
    if k == 'flower': return ring(6, 0, ell(0, -12, 7, 9.4, c)) + circ(0, 0, 5.4, '#FFD91F')
    if k == 'grapes': return ''.join(circ(x, y, 6, c) for x, y in ((-12, -6), (0, -6), (12, -6), (-6, 4), (6, 4), (0, 14))) + path('M0 -12C0 -20 8 -23 14 -20C12 -13 6 -11 0 -12Z', c)
    if k == 'drop': return path('M-20 2A20 20 0 0 1 20 2Q14 -3 10 2Q5 -3 0 2Q-5 -3 -10 2Q-14 -3 -20 2Z', c) + line('M0 0V14Q0 20 6 19Q9 18 9 14', c, 3) + line('M0 -18V-22', c, 3)
    if k == 'fish': return path('M-20 0C-12 -14 6 -14 13 0C6 14 -12 14 -20 0Z', c) + path('M10 0L23 -11V11Z', c) + circ(-10, -2, 2.4, '#10A6A6') + line('M-3 -8Q2 0 -3 8', '#10A6A6', 2)
    return path('M-16 16C-20 -8 -4 -20 18 -18C20 4 8 20 -16 16Z', c) + line('M-18 20L8 -8', '#2EA84A', 2.4)
def sector(r, a0, a1, f): p, q = pt(r, a0), pt(r, a1); return path(f'M0 0L{p[0]:.1f} {p[1]:.1f}A{r} {r} 0 0 1 {q[0]:.1f} {q[1]:.1f}Z', f)
def wheel(r=158): return ''.join(sector(r, -112.5 + i * 45, -67.5 + i * 45, c) for i, (c, _) in enumerate(WHEEL)) + ''.join(line('M0 0L%.1f %.1f' % pt(r, -112.5 + i * 45), W, 4) for i in range(8)) + ''.join(at(*pt(r * .69, -90 + i * 45), icon(k), s=1.12, r=i * 45) for i, (_, k) in enumerate(WHEEL)) + circ(0, 0, r, 'none', stroke=INK, sw=9) + ''.join(circ(*pt(r, -112.5 + i * 45), 4.2, W) for i in range(8)) + circ(0, 0, 25, INK) + circ(0, 0, 10, W)
# ── yellow things, flat, about 86 wide, middle at (0,0) ──
def banana(): return path('M-34 -26C-30 14 0 36 36 26C40 24 40 18 35 17C12 16 -10 2 -20 -28C-22 -36 -34 -36 -34 -26Z', Y) + path('M-34 -26C-30 14 0 36 36 26C38 25 39 23 38.6 21C6 28 -22 8 -30 -32C-32 -31 -34 -30 -34 -26Z', AM) + path('M-33 -30L-31 -42L-22 -41L-21 -30Z', INK) + circ(37.4, 21.6, 4, INK)
def mango(): return path('M-30 14C-38 -14 -14 -36 10 -32C36 -28 44 2 28 22C14 40 -22 40 -30 14Z', AM) + path('M-30 14C-38 -14 -14 -36 10 -32C30 -14 18 26 -14 34C-22 30 -28 24 -30 14Z', Y) + line('M10 -32L12 -42', INK, 4) + path('M12 -38C20 -50 36 -50 44 -42C36 -30 22 -30 12 -38Z', '#2EA84A')
def duck(): return path('M-40 6C-34 12 -24 8 -20 0C-24 -30 14 -40 22 -18C24 -8 20 -2 18 2C40 0 44 30 18 34H-14C-34 34 -44 22 -40 6Z', Y) + path('M-4 10C6 4 20 8 22 16C16 26 0 26 -4 10Z', AM) + path('M20 -20L40 -16Q42 -10 34 -8L21 -9Z', '#FF6A1F') + circ(9, -19, 3.8, INK)
def umbrella(): return path('M-42 4A42 42 0 0 1 42 4Q34 -6 28 4Q14 -8 0 4Q-14 -8 -28 4Q-34 -6 -42 4Z', Y) + path('M-28 4C-26 -18 -16 -32 0 -38C16 -32 26 -18 28 4Q14 -8 0 4Q-14 -8 -28 4Z', AM) + path('M-11 -1C-10 -20 -5 -32 0 -38C5 -32 10 -20 11 -1Q5 -2 0 4Q-5 -2 -11 -1Z', Y) + line('M0 2V32Q0 42 9 41Q15 40 15 33M0 -38V-45', '#FF6A1F', 4.4)
def sunflower(st=True): return (line('M0 0V60', '#2EA84A', 6) + path('M0 40C10 22 26 22 32 26C28 42 14 46 0 40Z', '#2EA84A') if st else '') + ring(14, 0, ell(0, -26, 7.4, 15, AM)) + ring(14, 0, ell(0, -24, 6.4, 14, Y), 12.8) + circ(0, 0, 17, INK) + ''.join(circ(*pt(3.1 * math.sqrt(i) * 1.02, i * 137.5), 1.3, AM) for i in range(1, 22))
def bus(): return rect(-44, -26, 88, 48, Y, 9) + rect(-44, 4, 88, 6, INK) + ''.join(rect(x, -17, 17, 15, INK, 3) for x in (-37, -16, 5)) + path('M27 -17H38Q41 -17 41 -13V-2H27Z', INK) + ''.join(circ(x, 22, 10.5, INK) + circ(x, 22, 4, W) for x in (-24, 24)) + rect(38, 12, 8, 5, '#FF6A1F', 2) + rect(-30, -31, 60, 5, AM, 2)
def pencil_(): return at(0, 0, rect(-9, -30, 6, 50, Y2) + rect(-3, -30, 6, 50, Y) + rect(3, -30, 6, 50, AM) + rect(-9, -38, 18, 8, '#B9BFD0') + path('M-9 -38V-42Q0 -50 9 -42V-38Z', '#FF6FB5') + path('M-9 20L0 42L9 20Z', '#FFE9C4') + path('M-3.4 34L0 42L3.4 34Z', INK), r=38, s=1.05)
def cheese(): return path('M-40 12L22 -26C34 -20 40 -8 40 4L-40 14Z', Y2) + path('M-40 13L40 3V28L-40 34Z', AM) + ''.join(ell(x, y, r, r * .8, '#E58900') for x, y, r in ((-18, 23, 6), (8, 18, 5), (26, 21, 4))) + ell(14, -8, 7, 4.4, AM)
def tile(s, bg, art): return rect(-s / 2, -s / 2, s, s, bg) + art
def strip(a, y, s, cols, seed=0):   # a band of simple shapes along the bottom of the closed scene
    fs = [lambda c, d: quarter(s, c), lambda c, d: circ(0, 0, s * .32, c), lambda c, d: half(s / 2, c, 180) + half(s / 2, d), lambda c, d: quarter(s, c, 180), lambda c, d: path(f'M{-s/2} {s/2}L0 {-s/2}L{s/2} {s/2}Z', c), lambda c, d: quarter(s, c, 90) + circ(s * .22, -s * .22, s * .13, d)]
    return ''.join(at(i * s + s / 2, y + s / 2, rect(-s / 2, -s / 2, s + .5, s + .5, cols[(i + seed) % len(cols)][0]) + fs[(i * 5 + seed) % 6](*cols[(i + seed) % len(cols)][1:])) for i in range(math.ceil(400 / s)))
def scene(a):
    cols = [('#1F6FEB', W, '#FF6FB5'), ('#FF6FB5', '#EF3340', W), ('#2EA84A', '#FFD91F', INK), ('#FF8A1F', W, '#7B4BD6'), ('#7B4BD6', '#FF6FB5', W), ('#10A6A6', '#FFD91F', INK)]
    a.add(rect(0, 0, 400, 820, '#F4F6FB'), rect(0, 0, 400, 57, '#F4F6FB'), at(0, 236, circ(0, 0, 74, '#BFE3FF')), at(400, 300, circ(0, 0, 96, '#FFD3E6')), at(14, 610, circ(0, 0, 90, '#D3F1D9')), at(392, 640, circ(0, 0, 70, '#FFE1C2')))
    a.add(strip(a, 687, 66.7, cols), strip(a, 753.7, 66.7, cols, 3))
    a.add(path('M150 687L176 470H224L250 687Z', INK), rect(120, 676, 160, 12, INK), ell(204, 464, 166, 166, INK, o=.12), g('cd-w', at(200, 452, wheel())), g('cd-pin', at(200, 282, path('M-17 -22H17V-6L0 26L-17 -6Z', INK, stroke=W, sw=4, join='round') + circ(0, -9, 5, Y))))
    a.add(g('cd-flood', at(200, 330, circ(0, 0, 40, Y))))
    t = [(Y2, banana()), (INK, duck()), (W, ''), (W, sunflower(False)), (AM, ''), (INK, umbrella()), (AM, ''), (W, bus()), (Y2, ''), (INK, mango()), (Y3, ''), (W, pencil_())]; geo = {2: quarter(117, AM, 90) + circ(20, -20, 17, INK), 4: ray_sun(30, Y3), 6: half(58.5, Y3, 180) + half(58.5, W), 8: quarter(117, AM, 180) + quarter(60, W, 0).join(('<g transform="translate(-28.5 28.5)">', '</g>')), 10: ''.join(circ(-36 + i * 24, -36 + j * 24, 7, AM if (i + j) % 3 else INK) for i in range(4) for j in range(4))}
    for i, (bg, art) in enumerate(t): a.add(g('cd-t', at(83 + (i % 3) * 117, 318 + (i // 3) * 117, tile(117, bg, at(0, 0, art, s=1.06) if art else geo[i])), st=f'--i:{i%3+i//3}'))
def cover(a):
    a.add(rect(0, 0, 400, 820, Y), circ(200, 760, 236, '#FFCB0F'), circ(200, 760, 182, AM), circ(200, 760, 128, Y3))
    for x, y, s in ((52, 652, 1.02), (122, 700, .74), (352, 640, 1.08), (288, 706, .7)): a.add(line(f'M{x} {y}V820', '#2EA84A', 6 * s), at(x, y + 60 * s, path('M0 0C10 -18 26 -18 32 -14C28 2 14 6 0 0Z', '#2EA84A'), s=s), at(x, y + 74 * s, path('M0 0C10 -18 26 -18 32 -14C28 2 14 6 0 0Z', '#2EA84A'), s=s, sx=-1), at(x, y, sunflower(False), s=s))
    a.add(path('M0 762H400V820H0Z', INK), *(rect(8 + i * 52, 788, 30, 5, Y) for i in range(8)), at(196, 674, duck(), s=.72), at(200, 742, bus(), s=1.5))
def wide(a):
    a.add(rect(0, 0, 1440, 900, Y), circ(400, 560, 420, '#FFCB0F'), circ(400, 560, 318, AM), circ(400, 560, 214, Y3))
    for x, y, s in ((92, 500, 2.0), (214, 640, 1.4), (664, 520, 1.8), (590, 650, 1.3)): a.add(line(f'M{x} {y}V900', '#2EA84A', 6 * s), at(x, y + 74 * s, path('M0 0C10 -18 26 -18 32 -14C28 2 14 6 0 0Z', '#2EA84A'), s=s), at(x, y + 92 * s, path('M0 0C10 -18 26 -18 32 -14C28 2 14 6 0 0Z', '#2EA84A'), s=s, sx=-1), at(x, y, sunflower(False), s=s))
    a.add(rect(0, 784, 1440, 116, INK), *(rect(20 + i * 104, 838, 60, 9, Y) for i in range(14)), at(396, 597, duck(), s=1.44), at(404, 736, bus(), s=3))
a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg')
a = Art(400, 820); cover(a); a.save(OUT + 'cover.svg')
a = Art(1440, 900); wide(a); a.save(OUT + 'wide.svg')
a = Art(240, 34); a.add(*(at(22 + i * 28, 17, circ(0, 0, 9, c)) for i, (c, _) in enumerate(WHEEL[1:4])), at(120, 17, circ(0, 0, 15, INK) + circ(0, 0, 11, Y)), *(at(162 + i * 28, 17, circ(0, 0, 9, c)) for i, (c, _) in enumerate(WHEEL[4:7]))); a.save(OUT + 'divider.svg')
