"""Gudi Padwa (gudi-padwa-001): from a carved wada gallery the guest raises the gudi into the morning; Paithani silk, neem, gathi, kalash."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/gudi-padwa-001/assets/'); os.makedirs(OUT, exist_ok=True)
MAG, PUR, PEA, ZARI = '#C2186B', '#6A1B6E', '#0C7A78', '#F4C443'
def kal(a, h=70):   # copper-silver lota, turned upside down; mouth at (0,0), base up
    m = a.lin('#8A4A22', '#FFD9A8', '#D9853F', '#F7BE82', '#7A3A18', a=0); w = h * .42
    return path(f'M{-w*.62} 0H{w*.62}L{w*.5} {-h*.1}V{-h*.2}C{w*1.3} {-h*.34} {w*1.24} {-h*.84} {w*.5} {-h*.98}H{-w*.5}C{-w*1.24} {-h*.84} {-w*1.3} {-h*.34} {-w*.5} {-h*.2}V{-h*.1}Z', m) + rect(-w * .7, -h * .045, w * 1.4, h * .075, m, 3) + ell(0, -h * .97, w * .5, h * .035, '#FFE0B8') + line(f'M{-w*1.02} {-h*.45}Q0 {-h*.36} {w*1.02} {-h*.45}M{-w*1.06} {-h*.64}Q0 {-h*.55} {w*1.06} {-h*.64}', '#8A4A22', 1.4, o=.7) + at(0, -h * .5, swastik(h * .1)) + ell(-w * .62, -h * .66, w * .13, h * .13, '#fff', o=.55)
def mor(a, s=1, c=(PEA, '#19A39A', ZARI, '#C2186B')):   # woven Paithani peacock, facing right, about 40 x 40
    o = ''.join(at(-4, 2, petal(24, 5, c[0] if i % 2 else c[1], stroke=c[2], sw=.7) + circ(0, -18, 2.3, c[2]) + circ(0, -18, 1.1, c[3]), r=-150 + i * 17) for i in range(7))
    return at(0, 0, o + path('M-8 4C-6 14 8 14 12 4C14 -3 9 -8 11 -14C12 -18 18 -18 18 -14L23 -12L18 -10.5C17 -4 20 2 16 8C10 18 -6 16 -8 4Z', c[1], stroke=c[2], sw=1) + circ(15, -14.4, 1, '#22120a') + line('M14 -18L12 -23M15 -18.4L16 -24M16.5 -17.6L19.5 -22.5', c[2], 1) + line('M2 15V21M7 15V21', c[2], 1), s=s)
def lotus_b(c=MAG): return ''.join(at(0, 5, petal(12 - abs(d) * .05, 3.6, c, stroke=ZARI, sw=.7), r=d) for d in (-70, 70, -36, 36, 0)) + line('M-9 7H9', '#1E8A5A', 2)
def border_h(a, w, h=40, seed=0):   # Paithani border running left to right from (0,0): zari ground, peacocks and lotuses, narwel edge
    n = max(1, round(w / 46)); u = w / n; o = rect(0, 0, w, h, a.lin('#0A5E60', PEA, '#0A5E60')) + rect(0, 0, w, 4, ZARI) + rect(0, h - 4, w, 4, ZARI)
    return o + ''.join(at(u * (i + .5), h * .5, a.sym(mor(a, h / 60)) if i % 2 == seed % 2 else a.sym(at(0, -h * .04, lotus_b('#F06BA0'), s=h / 30))) for i in range(n)) + ''.join(path(f'M{i*8} {h}l4 6l4 -6Z', ZARI) for i in range(int(w / 8)))
def silk(a, w=122, h=270):   # the Paithani, tied at the top in pleats and falling open; hangs from (0,0)
    o = ''; n = 9; f1, f2 = a.lin('#E23C86', MAG, '#A01258'), a.lin('#8E0F50', '#A01258', '#7A0C48')
    X = lambda t, y: (-w * .5 + w * t) * (.17 + .83 * min(1, (y / (h * .42)) ** .75)) + math.sin(y * .02 + t * 2) * 3
    def strip(t0, t1, y0, y1, f, wave=0): k = 7; ys = [y0 + (y1 - y0) * i / k for i in range(k + 1)]; return path('M' + 'L'.join(f'{X(t0, y):.1f} {y:.1f}' for y in ys) + 'L' + 'L'.join(f'{X(t1, y) :.1f} {y + (wave if y == y1 else 0):.1f}' for y in ys[::-1]) + 'Z', f)
    for i in range(n): d = 7 if i % 2 else -7; o += strip(i / n, (i + 1) / n + .004, 0, h, f1 if i % 2 == 0 else f2, 0)
    r = random.Random(2)
    for j in range(5):
        for i in range(4): y = h * (.34 + j * .085); t = (i + .5 + (j % 2) * .5) / 4.5; o += at(X(t, y), y, circ(0, 0, 2.1, ZARI) + ring(4, 3.4, circ(0, 0, 1, ZARI)))
    y0 = h * .77
    for i in range(n): o += strip(i / n, (i + 1) / n + .004, y0, h + 1, a.lin('#0A5E60', PEA) if i % 2 == 0 else a.lin('#07494E', '#0A5E60'))
    for y, k in ((y0, 5), (h - 5, 6), (y0 + 9, 1.4), (h - 10, 1.4)): o += path('M' + 'L'.join(f'{X(t/8, y):.1f} {y}' for t in range(9)) + 'L' + 'L'.join(f'{X(t/8, y+k):.1f} {y+k}' for t in range(8, -1, -1)) + 'Z', ZARI)
    o += at(-w * .27, h * .885, mor(a, .92)) + at(w * .1, h * .885, lotus_b('#F27BAA'), s=1.15) + at(w * .36, h * .885, mor(a, .62))
    for s in (0, .965): o += path('M' + 'L'.join(f'{X(s, y):.1f} {y:.1f}' for y in range(20, int(y0), 16)) + 'L' + 'L'.join(f'{X(s+.035, y):.1f} {y:.1f}' for y in range(int(y0) - 6, 19, -16)) + 'Z', ZARI)
    return o + ''.join(line(f'M{X((i+.5)/16, h):.1f} {h+1}v9', ZARI, 1.6) for i in range(16))
def gathi(a, w=66, l=112):   # saakhar gathi: sugar discs on a thread
    o = ''; n = 15
    for i in range(n + 1): t = i / n; x = -w / 2 + w * t; y = l * 4 * t * (1 - t) * .92; o += at(x, y, circ(0, 0, 6.6, '#FFF7F2' if i % 2 else '#FFD3DF', stroke='#D98FA6', sw=.8) + ring(6, 3.2, circ(0, 0, .9, '#E59AB2')))
    return o + at(0, l * .96, circ(0, 0, 11, '#FFF7F2', stroke='#D98FA6', sw=1) + ring(8, 7, circ(0, 0, 1.4, '#E07A9C')) + circ(0, 0, 3, '#E07A9C'))
def neem_twig(a, l=84):   # drooping neem sprig with serrated paired leaves
    lf = a.sym(path('M0 0Q-6 -5 -5 -12L-6.5 -13L-4 -17L-5 -19L0 -27Q3 -18 1.6 -13L2.6 -11L.8 -7Z', '#4E9A3A') + line('M0 0Q-2.6 -12 -.4 -24', '#BFE39A', .7)); o = line(f'M0 0Q4 {l*.5} 0 {l}', '#5B7A2A', 1.7)
    for i in range(8): y = l * (.08 + .11 * i); o += at(2, y, lf, r=118 + i * 5, s=1.05 - i * .04) + at(2, y, lf, r=-118 - i * 5, sx=-1, s=1.05 - i * .04)
    return o + at(0, l, lf, r=178)
def pole(a, y0, y1): return rect(-5, y0, 10, y1 - y0, a.lin('#8A6A24', '#E8CF7A', '#B8923C', '#7A5A1C', a=0), 4) + ''.join(rect(-6, y, 12, 4, '#8A6420', 2) + line(f'M-5 {y+5}H5', '#F6E6A6', 1) for y in range(int(y0) + 40, int(y1) - 10, 62))
def gudi(a, L=470, front=''):   # the whole gudi; knot where cloth meets kalash at (0,0)
    return pole(a, -40, L) + at(-15, 6, neem_twig(a, 92), r=28) + at(14, 6, neem_twig(a, 96), r=-26) + at(0, 4, silk(a)) + ''.join(at(d, 4, leaf(-46, 9, '#5FA63C', '#2F7428'), r=r) for d, r in ((-10, 42), (10, -42), (-4, 18), (4, -18))) + at(0, 12, gathi(a)) + garland(a, -24, 8, 24, 8, 36, 12, lambda i: marigold(a, 6.4, ('#FFC83A', '#F08A14', '#C9560C') if i % 3 else ('#FFF6DC', '#F4DDA6', '#D8B25E'))) + at(0, 4, kal(a, 74)) + rect(-15, 1, 30, 8, '#C3272B', 3) + line('M-14 5H14', '#FFDD6B', 1.4)
def wada(a, x, w, h, c, d, seed=0, gud=True):   # far old-Pune house front with tiled roof and gallery, standing at (x,0)
    o = path(f'M-10 {-h}L{w*.08} {-h-26}H{w*.92}L{w+10} {-h}Z', a.lin('#B5533C', '#8E3A34')) + ''.join(line(f'M{i*w/9:.1f} {-h}l{(4.5-i)*-1.6+0:.1f} -25', '#7A2C2C', .8, o=.6) for i in range(1, 9)) + rect(0, -h, w, h + 4, c)
    for r in range(2):
        for i in range(int(w / 26)): o += at(14 + i * 26, -h + 48 + r * 54, path(pointed(14, 30), d) + rect(-10, 0, 20, 4, d))
    if gud: o = at(w * .5, -h - 18, g('mini', line('M0 34V-34', '#C9A24A', 2.4) + path('M-1 -30C-14 -20 -11 -6 -12 6H12C12 -6 13 -20 1 -30Z', (MAG, '#F08A14', '#2F8A4A')[seed % 3]) + rect(-12, 1, 24, 5, ZARI) + path('M-5 -31H5L7 -40Q0 -46 -7 -40Z', '#D9853F'))) + o
    return at(x, 0, o)
def wood(a, d=0): return a.lin('#3A160E', '#7A3A20', '#5A2616', '#2E100A', a=d)
def pillar(a, h, s=1):   # carved teak column, 46 wide, standing on (0,0)
    w = wood(a); o = rect(-15, -h, 30, h, w) + rect(-22, -34, 44, 34, w, 2) + rect(-24, -8, 48, 8, '#2E100A') + rect(-19, -46, 38, 10, w, 4) + rect(-19, -h * .62, 38, 9, w, 4) + rect(-19, -h * .62 + 13, 38, 5, w, 2)
    return o + ''.join(line(f'M{x} {-52}V{-h*.62+22}', '#A8643A', 1, o=.55) for x in (-8, 0, 8)) + at(0, -18, a.sym(ring(8, 0, petal(11, 4, '#B8743A')) + circ(0, 0, 2.6, '#E8B870')))
def arches(a, W):   # beam and two cusped brackets of the gallery
    w = wood(a, 90); o = rect(0, -20, W, 62, w) + rect(0, 40, W, 5, '#2E100A') + rect(0, 34, W, 2, '#B8743A') + ''.join(at(20 + i * 40, 18, a.sym(ring(8, 0, petal(12, 4.4, '#B8743A')) + circ(0, 0, 3, '#E8B870')) if i % 2 else a.sym(path('M-10 0L0 -9L10 0L0 9Z', 'none', stroke='#B8743A', sw=2))) for i in range(int(W / 40)))
    br = path('M0 0H64Q60 12 48 13Q46 26 33 26Q32 42 18 43Q17 60 0 66Z', w) + path('M4 4H54Q50 9 42 9Q40 20 28 21Q26 36 14 37Q12 50 4 54Z', 'none', stroke='#B8743A', sw=1.3)
    return o + at(36, 44, br) + at(W - 36, 44, br, sx=-1)
def rail(a, W, h=104):   # carved balcony rail, bottom at (0,0)
    w = wood(a, 90); o = rect(0, -h, W, 13, w) + rect(0, -h, W, 2.4, '#C98B5A') + rect(0, -16, W, 16, w)
    b = a.sym(path('M-6 0Q-11 -16 -4 -26Q-10 -40 -4 -56Q-7 -66 -6 -77H6Q7 -66 4 -56Q10 -40 4 -26Q11 -16 6 0Z', wood(a)) + line('M-2 -8Q-5 -18 -1 -26Q-5 -40 -1 -56', '#A8643A', 1.1, o=.8)); n = int(W / 25)
    return o + ''.join(at(W * (i + .5) / n, -15, b) for i in range(n))
def sky(a, W, H): return rect(0, 0, W, H, a.lin(('#5B2A7A', 0), ('#A23F86', .28), ('#EE7F8E', .55), ('#FFC48A', .78), ('#FFE3AE', 1)))
def rang(a, r):   # rangoli of dots, lotus and gudi colours
    c = ('#FFF3F6', '#E8408A', '#F4C443', '#159C94', '#7A2A86'); o = circ(0, 0, r, c[4]) + ring(20, r * .84, petal(r * .17, r * .09, c[0])) + circ(0, 0, r * .84, c[1]) + ring(16, r * .56, petal(r * .28, r * .1, c[2], stroke=c[0], sw=1)) + circ(0, 0, r * .56, c[3]) + ring(8, 0, petal(r * .53, r * .17, c[0], stroke=c[1], sw=2)) + ring(8, 0, petal(r * .34, r * .1, c[1]), 22.5) + circ(0, 0, r * .12, c[2])
    return o + ring(20, r * 1.1, circ(0, 0, r * .03, '#FFF3F6'))
def scene(a):
    a.add(sky(a, 400, 700), g('sol', at(200, 505, sun(a, 58, ('#FFF7D6', '#FFD57A')))), ''.join(at(x, y, cloud(w, '#FFD9D0', o_)) for x, y, w, o_ in ((92, 268, 92, .5), (322, 236, 110, .42), (300, 352, 74, .5))))
    a.add(at(0, 640, wada(a, -34, 128, 196, '#C9748A', '#6A2A5A', 0) + wada(a, 300, 140, 226, '#B9628A', '#5A2350', 1) + wada(a, 92, 96, 140, '#E09A92', '#8A3F62', 2, False) + wada(a, 212, 92, 152, '#DB8E90', '#8A3F62', 2)))
    a.add(at(0, 660, ''.join(at(x, 0, tree(a, h, ('#6B9A4A', '#3F7440'))) for x, h in ((70, 74), (182, 60), (300, 84)))))
    a.add(g('birds', ''.join(at(x, y, line('M-8 -3Q-3 -7 0 0Q4 -7 9 -4', '#5B2A5A', 1.8), s=s) for x, y, s in ((96, 330, .9), (116, 318, .7), (80, 312, .6)))))
    a.add(g('dusk', rect(0, 0, 400, 700, a.lin('#241046', '#4A1F6A', '#7A3A7E'), o=.8)), g('gudi', at(200, 342, gudi(a, 400), s=.9)))
    a.add(rect(0, 690, 400, 130, a.lin('#8A4A38', '#4A1E1C')), *(rect(0, 690 + i * i * 5.2 + i * 9, 400, 1.6, '#3A1412', o=.6) for i in range(1, 5)))
    a.add(g('rang', at(0, 0, f'<g transform="translate(200 762) scale(1 .3)">{rang(a, 176)}</g>')))
    a.add(at(0, 706, rail(a, 400)))
    a.add(at(200, 602, rect(-13, -4, 26, 12, '#C3272B', 3) + line('M-12 2H12M-12 5H12', '#FFDD6B', 1.4) + marigold(a, 9)))
    for x, s in ((14, 1), (386, -1)): a.add(at(x, 720, pillar(a, 700)))
    a.add(arches(a, 400)); a.add(g('tor', toran(a, 400, 44, 9, 7, c=('#FFC83A', '#F08A14', '#C9560C'))))
def cover(a):   # looking up: the raised gudi close, sun behind it
    a.add(sky(a, 400, 400), rect(0, 398, 400, 82, '#FFE3AE'), at(236, 250, sun(a, 92, ('#FFF7D6', '#FFD57A')))); a.add(*(at(x, y, cloud(w, '#FFE3DA', o_)) for x, y, w, o_ in ((70, 120, 120, .45), (350, 90, 130, .4), (60, 330, 110, .6))))
    a.add(at(0, 482, wada(a, -30, 120, 110, '#D9849A', '#8A3F6A', 1) + wada(a, 292, 140, 128, '#CC7492', '#7A3560', 2) + wada(a, 80, 100, 62, '#EBA79C', '#A85A74', 2, False)))
    a.add(at(200, 148, gudi(a, 380), s=1.06)); a.add(rect(0, 400, 400, 80, a.lin(('#FFF3F4', 0, 0), ('#FFF3F4', 1, 1))))
if __name__ == '__main__':
    a = Art(); scene(a); a.save(OUT + 'scene.svg'); a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
    a = Art(240, 44); a.add(line('M4 22H82M158 22H236', '#C2186B', 1.6), line('M20 27H82M158 27H220', '#D9A02A', 1), at(100, 22, mor(a, .8)), at(140, 22, mor(a, .8), sx=-1), at(120, 25, lotus_b(MAG), s=.9)); a.save(OUT + 'divider.svg')
    a = Art(368, 44); a.add(border_h(a, 368, 38)); a.save(OUT + 'paithani.svg')
