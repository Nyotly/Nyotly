"""Studio opening (studio-opening-001): a lump of clay on the wheel grows into a vase while the guest holds; then it is glazed and filled."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/studio-opening-001/assets/')
CL, CD, IND = '#D98258', '#9A4526', '#2B3578'
N, VH = 30, 186                      # rings of clay, height of the finished vase
def prof(t):                         # half width of the finished vase, t = 0 foot … 1 lip
    k = ((0, 34), (.06, 36), (.2, 55), (.38, 69), (.54, 66), (.68, 46), (.8, 27), (.88, 24), (.95, 29), (1, 36))
    for (a, x), (b, y) in zip(k, k[1:]):
        if t <= b: u = (t - a) / (b - a); u = u * u * (3 - 2 * u); return x + (y - x) * u
    return k[-1][1]
def lump(t): return 58 * (1 - t ** 2.4) ** .5 * (.96 if t < .1 else 1) + 3     # half width of the lump it starts as
LH = 62                              # height of the lump
def rings(a):   # each ring is drawn finished; theme.css squeezes it (--w) and lowers it (--d) at the start
    f = a.lin('#8E3F22', '#D07A50', '#EBA57F', '#C96F46', '#7E3519', a=0); o = ''; h = VH / N
    for i in range(N):
        t = (i + .5) / N; w = prof(t); y = -(i + 1) * h
        band = path(f'M{-w} 0V{h+1.5}A{w} {w*.17} 0 0 0 {w} {h+1.5}V0A{w} {w*.17} 0 0 1 {-w} 0Z', f) + ell(0, 0, w, w * .17, a.lin('#E9A27C', '#C1683F', a=0)) + (path(f'M{-w} 1A{w} {w*.17} 0 0 0 {w} 1', 'none', stroke='#7E3519', sw=.8, so=.45) if i % 3 == 0 else '')
        if i == N - 1: band += ell(0, 0, w * .8, w * .125, '#5E2410')
        o += at(0, y, g('cr', band, st=f'--w:{lump(t)/w - 1:.3f};--d:{(i+1)*h - (i+1)*LH/N:.1f}'))
    return o
def vase_d(s=1, top=1):
    p = [(prof(i / 60 * top) * s, -VH * i / 60 * top * s) for i in range(61)]
    return 'M' + 'L'.join(f'{-x:.1f} {y:.1f}' for x, y in p) + f'A{p[-1][0]:.1f} {p[-1][0]*.17:.1f} 0 0 0 {p[-1][0]:.1f} {p[-1][1]:.1f}L' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in p[::-1]) + f'A{p[0][0]:.1f} {p[0][0]*.17:.1f} 0 0 1 {-p[0][0]:.1f} 0Z'
def glazed(a):   # the finished pot: indigo glaze that stops short of the foot, with a white brush pattern
    c = a.clip(path(vase_d(), '#fff')); body = path(vase_d(), a.lin('#B95F39', '#E39A72', '#8E3F22', a=0))
    dip = 'M-90 -200H90V-34Q74 -20 58 -31T26 -25T-8 -32T-40 -24T-90 -34Z'
    o = body + f'<g clip-path="{c}">' + path(dip, a.lin('#1B2358', '#5563B8', '#3A469A', '#141A45', a=0)) + path('M-90 -34Q-58 -22 -40 -24T-8 -32T26 -25T58 -31T90 -34', 'none', stroke='#8E9AE0', sw=2, so=.7)
    o += ''.join(path(f'M-80 {y}Q0 {y+22} 80 {y}', 'none', stroke='#F2ECE0', sw=1.8) for y in (-126, -121, -62)) + ''.join(at(-60 + i * 24, -88 + 6 - abs(i - 2.5) * 2.2, ring(5, 0, petal(10, 3, '#F2ECE0')) + circ(0, 0, 1.8, '#E39A72')) for i in range(6)) + path('M-44 -140Q-62 -90 -42 -48', 'none', stroke='#fff', sw=7, so=.28, cap='round') + '</g>'
    return o + ell(0, -VH, 36, 6.1, '#4753A6') + ell(0, -VH, 29, 4.5, '#141A45')
def stems(a):   # dried grasses and marigold-coloured billy buttons
    o = ''
    for x, h, r in ((-46, 96, -20), (-20, 128, -8), (12, 118, 5), (40, 100, 18)): o += line(f'M0 0Q{x*.3} {-h*.5} {x} {-h}', '#7C8A4F', 1.8)
    o += ''.join(at(x, y, circ(0, 0, 9, a.rad('#FFD676', '#E39A24', cx=.35, cy=.3)) + ''.join(circ(*pt(5, k * 60), 1, '#B87414') for k in range(6))) for x, y in ((-46, -98), (12, -122), (40, -102)))
    return o + at(-20, -128, ''.join(at(0, i * 7, leaf(17, 4, '#E8D3A6', '#C4A366'), r=d) for i in range(6) for d in (-34, 34)) + leaf(18, 4, '#E8D3A6', '#C4A366')) + line('M0 0Q26 -30 30 -62', '#7C8A4F', 1.6) + ''.join(at(9 + i * 5.5, -14 - i * 11, leaf(20, 6, '#8FA36A', '#5E7443'), r=62 if i % 2 else -30) for i in range(4))
def window(a, x, y, w, h, cols=3, rows=4):   # tall workshop window with a view of hills
    gl = a.lin('#BFD9EC', '#E7EEE8', '#FBE9CB'); o = rect(x - 9, y - 9, w + 18, h + 18, '#1D2456', 3) + rect(x, y, w, h, gl)
    c = a.clip(rect(x, y, w, h, '#fff')); o += f'<g clip-path="{c}">' + circ(x + w * .74, y + h * .3, 24, '#FFF4D6') + at(x, y + h * .66, hills(w, 0, 46, '#A9C2C4', 3)) + at(x, y + h * .78, hills(w, 0, 34, '#7FA59A', 2, seed=1)) + at(x, y + h * .93, hills(w, 0, 24, '#557F6C', 3)) + ''.join(at(x + w * q, y + h, tree(a, s, ('#5F8F72', '#3F6F57'), '#5a4636')) for q, s in ((.08, 92), (.9, 116))) + '</g>'
    return o + ''.join(rect(x + w * i / cols - 2.5, y, 5, h, '#1D2456') for i in range(1, cols)) + ''.join(rect(x, y + h * j / rows - 2, w, 4, '#1D2456') for j in range(1, rows)) + rect(x - 14, y + h + 8, w + 28, 10, '#4A57A6', 2)
def pot(a, w, h, c, d='#0000', neck=.5): return path(f'M{-w*.3} 0C{-w*.62} {-h*.3} {-w*.52} {-h*.72} {-w*neck*.5} {-h*.84}V{-h}H{w*neck*.5}V{-h*.84}C{w*.52} {-h*.72} {w*.62} {-h*.3} {w*.3} 0Z', a.lin(*c, a=0)) + ell(0, -h, w * neck * .5, w * .05, '#3A1A10') + line(f'M{-w*.5} {-h*.46}Q0 {-h*.38} {w*.5} {-h*.46}', d, 2.4)
def shelf(a, x, y, w): return rect(x, y, w, 7, '#C98F5E', 1) + rect(x, y + 7, w, 4, '#141A45', o=.35)
def camera(): return rect(-19, -24, 38, 24, '#20264F', 4) + rect(-19, -20, 38, 5, '#C98F5E') + rect(-8, -30, 16, 7, '#20264F', 2) + circ(0, -11, 9.5, '#C9CEE6') + circ(0, -11, 6.5, '#141A45') + circ(-2, -13, 2, '#fff', o=.7)
def mats(a): return ''.join(at(x, y, circ(0, 0, 11, c) + circ(0, 0, 7.4, 'none', stroke='#fff', sw=1, so=.55) + circ(0, 0, 4, 'none', stroke='#fff', sw=1, so=.55)) for x, y, c in ((-12, -11, '#D98258'), (12, -11, '#8FA36A'), (0, -30, '#E8B04A')))
def ghungroo(a): return line('M-15 -8Q0 4 15 -8', '#8E3F22', 5) + ''.join(circ(-15 + i * 5, -4 + (1 - abs(i - 3) / 3) * 5, 3.4, a.rad('#FBE08A', '#A8701A', cx=.35, cy=.3)) for i in range(7))
def wheelhead(a):   # potter's wheel in its splash tray; the clay stands on (0,0)
    top = a.lin('#7C84A8', '#D3D8EA', '#8F97BA', '#5C648C', a=0)
    o = path('M-154 34Q-150 112 -118 122H118Q150 112 154 34Z', a.lin('#46529E', '#2B3578', '#1A2150', a=20)) + ell(0, 34, 154, 33, '#6673C4') + ell(0, 35, 145, 28, '#1A2150') + rect(-15, 8, 30, 34, '#5C648C') + path('M-104 2V10A104 20 0 0 0 104 10V2Z', '#5C648C') + ell(0, 2, 104, 20, top)
    return o + f'<g transform="translate(0 2) scale(1 .192)">{g("spin", circ(0, 0, 104, "#fff", fo=0), *(circ(0, 0, r, "none", stroke="#5C648C", sw=1.6, so=.6) for r in (94, 78, 62)), *(path("M0 0L%.1f %.1fA96 96 0 0 1 %.1f %.1fZ" % (*pt(96, d), *pt(96, d + 26)), "#fff", o=.3) for d in (10, 190)), circ(74, 30, 7, "#B95F39"), circ(-60, -58, 5, "#B95F39"), circ(-20, 84, 6, "#C96F46"))}</g>'
def room(a, W, H, fl):   # indigo wall, warm floor
    a.add(rect(0, 0, W, H, a.lin('#3A469A', '#2B3578', '#232B66')), rect(0, fl, W, H - fl, a.lin('#C98F5E', '#8A5230')), *(line(f'M{200+(x-200)*.62} {fl}L{200+(x-200)*1.9} {H}', '#7A4526', 1.2, o=.6) for x in range(-160, 600, 58)), rect(0, fl - 12, W, 12, '#1D2456'))
def tools(a): return at(0, 0, ell(0, 2, 36, 8, '#141A45', o=.4) + path('M-32 -22Q-30 0 -16 0H16Q30 0 32 -22Z', a.lin('#F2ECE0', '#BDB4A2', a=0)) + ell(0, -22, 32, 7, '#F9F5EC') + ell(0, -21, 27, 5, '#8FB6C7') + path('M-4 -24Q8 -36 20 -28Q22 -20 10 -19Z', '#F0C35A'))
def scene(a):
    room(a, 400, 820, 640); a.add(window(a, 98, 232, 204, 276), path('M98 232L302 232L392 640H40Z', a.lin(('#FFE9BF', 0, .26), ('#FFE9BF', 1, .02))))
    a.add(shelf(a, 12, 330, 66), at(46, 330, pot(a, 38, 46, ('#B95F39', '#E39A72', '#8E3F22'), '#F2ECE0')), shelf(a, 12, 432, 66), at(45, 432, mats(a)), shelf(a, 324, 330, 66), at(357, 330, camera()), shelf(a, 324, 432, 66), at(343, 432, pot(a, 30, 52, ('#C9BCA4', '#F9F5EC', '#B5A88F'), '#3A469A', .36)), at(373, 432, ghungroo(a)))
    a.add(at(200, 706, ell(0, 0, 190, 26, '#3A1A10', o=.45)), at(200, 592, wheelhead(a)), g('spshade', at(200, 596, ell(0, 0, 66, 11, '#3A1A10', o=.35))))
    a.add(g('stems', at(200, 592 - VH, stems(a))), g('clay', at(200, 592, rings(a))), g('glaze', at(200, 592, glazed(a))))
    a.add(at(54, 700, tools(a)), at(346, 704, line('M-22 0L14 -34', '#C98F5E', 5) + path('M14 -34Q26 -56 34 -44Q34 -34 14 -34', 'none', stroke='#D3D8EA', sw=2.4) + rect(-30, 2, 60, 9, '#C98F5E', 4)))
def cover(a):   # opening day: shelves full, the first vase in front of the window
    room(a, 400, 480, 420); a.add(window(a, 132, 34, 236, 296, 3, 4), path('M132 34H368L400 470H90Z', a.lin(('#FFE9BF', 0, .28), ('#FFE9BF', 1, .03))))
    a.add(shelf(a, 0, 120, 108), at(34, 120, pot(a, 46, 58, ('#B95F39', '#E39A72', '#8E3F22'), '#F2ECE0')), at(82, 120, camera()), shelf(a, 0, 226, 108), at(32, 226, mats(a)), at(80, 226, pot(a, 40, 66, ('#C9BCA4', '#F9F5EC', '#B5A88F'), '#3A469A', .36)), shelf(a, 0, 324, 108), at(36, 324, pot(a, 56, 44, ('#3A469A', '#7C89D8', '#1B2358'), '#F2ECE0', .7)), at(86, 318, ghungroo(a)))
    a.add(rect(0, 398, 400, 82, a.lin('#D9A06E', '#B97A49')), rect(0, 398, 400, 5, '#F0C79A'), at(244, 412, ell(14, 2, 74, 11, '#3A1A10', o=.4) + at(0, -VH * 1.1, stems(a), s=1.05) + at(0, 0, glazed(a), s=1.1)), at(116, 420, pot(a, 52, 40, ('#B95F39', '#E39A72', '#8E3F22'), '#F2ECE0', .8)), at(348, 422, tools(a), s=.8))
a = Art(); scene(a); a.save(OUT + 'scene.svg'); a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
a = Art(240, 40); a.add(*(at(x, 36, pot(a, w, h, c, d, n)) for x, w, h, c, d, n in ((78, 22, 18, ('#B95F39', '#E39A72', '#8E3F22'), '#F2ECE0', .8), (104, 18, 30, ('#3A469A', '#7C89D8', '#1B2358'), '#F2ECE0', .4), (132, 26, 25, ('#B95F39', '#E39A72', '#8E3F22'), '#F2ECE0', .5), (161, 17, 20, ('#3A469A', '#7C89D8', '#1B2358'), '#F2ECE0', .5))), line('M20 37H220', '#B4603A', 1.4)); a.save(OUT + 'divider.svg')
