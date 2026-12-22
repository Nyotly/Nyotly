"""Golden jubilee (golden-jubilee-001): the old wedding album. The guest turns the page and the sepia wedding photograph comes back in colour."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/golden-jubilee-001/assets/')
_at = at
def at(x, y, *art, **k): return _at(x, y, ''.join(art), **k)
BG = '#0E3A2E'
def car(a):   # an Ambassador seen from behind, just married, wheels on (0,0), 176 wide
    b = a.lin('#FFFDF4', '#EFE6CE', '#C9BC9C'); ch = a.lin('#FFFFFF', '#9AA3A8', '#E9EDEE', '#6E777C'); o = ell(0, 2, 98, 9, '#1c1712', o=.35)
    o += ''.join(rect(s * 62 - 13, -26, 26, 27, '#26221f', 6) + rect(s * 62 - 9, -22, 18, 20, '#3a3531', 5) for s in (-1, 1))
    o += path('M-58 -72C-54 -112 -44 -128 -30 -131Q0 -136 30 -131C44 -128 54 -112 58 -72Z', b) + path('M-40 -80C-38 -104 -33 -117 -25 -119Q0 -123 25 -119C33 -117 38 -104 40 -80Q0 -75 -40 -80Z', a.lin('#7C97A0', '#4A5F66', '#33444A'), stroke='#B9B29C', sw=3)
    # the couple through the rear window
    o += g('x', path('M-34 -76C-34 -88 -28 -90 -22 -91C-27 -95 -28 -110 -17 -111C-6 -111 -6 -96 -11 -91C-4 -90 0 -87 0 -76Z', '#2A2320') + path('M-25 -101C-27 -112 -19 -114 -15 -113C-7 -113 -6 -104 -9 -99Q-17 -104 -25 -101Z', '#C8871F') + path('M-22 -113l4 -5l4 4Z', '#C8871F') + path('M1 -76C0 -90 1 -108 13 -109C25 -109 28 -94 33 -76Z', '#B3202E') + line('M4 -78C3 -92 5 -105 13 -106C22 -106 25 -92 29 -78', '#F0B93E', 1.6) + ''.join(circ(x, y, .9, '#F0B93E') for x, y in ((9, -98), (16, -98), (12, -91), (20, -90), (8, -84), (16, -83), (24, -83))), cp=a.clip(path('M-40 -80C-38 -104 -33 -117 -25 -119Q0 -123 25 -119C33 -117 38 -104 40 -80Q0 -75 -40 -80Z'))) + path('M-34 -108L-22 -117H-14L-32 -88Z', '#fff', o=.22)
    o += path('M-88 -22C-92 -46 -88 -70 -66 -73Q0 -80 66 -73C88 -70 92 -46 88 -22Z', b) + path('M-46 -74Q0 -79 46 -74C52 -58 52 -42 47 -28H-47C-52 -42 -52 -58 -46 -74Z', a.lin('#FFFEF8', '#DDD2B4'), stroke='#A99C7B', sw=1.1) + path('M-85 -44C-84 -60 -76 -69 -62 -70M85 -44C84 -60 76 -69 62 -70', stroke='#fff', sw=2, so=.8)
    o += ''.join(ell(s * 70, -46, 7, 10, ch) + ell(s * 70, -48, 4.6, 6, '#C4281C') + ell(s * 70 - 1.4, -50, 1.4, 2, '#FFC9B8') + circ(s * 70, -39, 2.4, '#F0A32A') for s in (-1, 1)) + rect(-22, -46, 44, 13, '#20201e', 2) + rect(-9, -53, 18, 4, ch, 2)
    o += rect(-94, -29, 188, 10, ch, 5) + ''.join(rect(s * 34 - 4, -34, 8, 18, ch, 4) for s in (-1, 1))
    mg = lambda r, c=('#FFC83A', '#F08A14', '#C9560C'): marigold(a, r, c)
    def gar(x1, y1, x2, y2, sag, n, r): return garland(a, x1, y1, x2, y2, sag, n, lambda i: mg(r) if i % 3 else jasmine(a, r * 1.2))
    o += gar(-54, -84, 54, -84, -52, 26, 4.2) + gar(-78, -68, 0, -62, 17, 15, 3.8) + gar(0, -62, 78, -68, 17, 15, 3.8) + at(0, -62, ring(8, 9, ell(0, -3, 4.6, 8, '#C4243E')), ring(7, 4, ell(0, -2, 3.6, 6, '#E8566B')), circ(0, 0, 4, '#FFC83A')) + ''.join(path(f'M{s*4} -54q{s*7} 9 {s*4} 24l{s*4} -4l{s*4} 5q0 -14 {s*-9} -27Z', '#F0B93E') for s in (-1, 1))
    return o
def photo(sepia=False, W=268, H=268):   # the wedding-day photograph: the car leaves the decorated house
    a = Art(W, H, 9); rg = a.rng; a.add(rect(0, 0, W, H, a.lin('#8FC3CF', '#F6E3BF', '#F6E3BF')))
    a.add(''.join(circ(x, y, r, c) for x, y, r, c in ((8, 66, 40, '#4E7F45'), (44, 40, 28, '#639552'), (-6, 110, 40, '#3F6B3A'), (262, 60, 42, '#4E7F45'), (228, 36, 26, '#639552'), (274, 108, 38, '#3F6B3A'))))
    w = a.lin('#F3B79A', '#DE8F74'); a.add(rect(36, 58, 196, 150, w), rect(28, 50, 212, 11, '#FBE9CF', 2), ''.join(rect(34 + i * 13.4, 34, 6, 16, '#FBE9CF', 2) for i in range(16)), rect(28, 30, 212, 5, '#FBE9CF', 1), at(134, 30, path('M-34 0Q-30 -20 0 -24Q30 -20 34 0Z', '#FBE9CF'), circ(0, -9, 6, '#DE8F74')))
    for x in (70, 134, 198): a.add(at(x, 204, path(cusped(50, 104, 7), '#FBE9CF'), at(0, 0, path(cusped(40, 95, 7), a.lin('#7A3B2A', '#4A2018') if x == 134 else '#2F6B5A'), ('' if x == 134 else line('M0 0V-84', '#1F4D40', 1.5) + ''.join(line(f'M{s*3} {-y}H{s*17}', '#5C9A86', 1.6) for s in (-1, 1) for y in range(6, 66, 6))))))
    a.add(at(28, 60, garland(a, 0, 0, 212, 0, 0, 38, lambda i: marigold(a, 4, ('#FFC83A', '#F08A14', '#C9560C')) if i % 2 else at(0, 2, leaf(-13, 3.6)))), ''.join(garland(a, 36 + i * 49, 66, 85 + i * 49, 66, 11, 11, lambda k: marigold(a, 3.2, ('#FF9A3A', '#E8501E', '#B5340F'))) for i in range(4)))
    for cx, cy, n, sp in ((38, 92, 46, 25), (232, 84, 40, 22)): a.add(''.join(circ(cx + rg.gauss(0, sp * .5), cy + rg.gauss(0, sp), rg.uniform(3, 6), rg.choice(('#D4317A', '#F06CA4', '#B0205F', '#4E8A47'))) for _ in range(n)))
    a.add(rect(0, 202, W, 70, a.lin('#D9BE94', '#B8946A')), path('M0 214Q134 206 268 214V218Q134 210 0 218Z', '#F0DDB5', o=.7), at(134, 246, car(a)), ''.join(at(rg.uniform(6, 262), rg.uniform(222, 264), ell(0, 0, 3, 1.7, rg.choice(('#D4317A', '#F29A1C', '#C4243E', '#FFD98A'))), r=rg.randint(0, 180)) for _ in range(46)))
    t = a.svg(); d, b = re.search(r'<defs>(.*)</defs>(.*)</svg>', t, re.S).groups(); k = 's' if sepia else 'p'; t = f'<defs>{d}</defs>{b}'; t = re.sub(r'id="g(\d+)"', rf'id="{k}\1"', t); t = re.sub(r'#g(\d+)(["\)])', rf'#{k}\1\2', t)
    if sepia:
        def tone(m):
            h = m.group(1); h = ''.join(c * 2 for c in h) if len(h) == 3 else h; l = (int(h[:2], 16) * .34 + int(h[2:4], 16) * .52 + int(h[4:], 16) * .14) / 255; l = .1 + l * .84
            return '#%02X%02X%02X' % tuple(int(x0 + (x1 - x0) * l) for x0, x1 in ((38, 250), (20, 232), (8, 196)))
        t = re.sub(r'(?<!url\()#([0-9A-Fa-f]{6}|[0-9A-Fa-f]{3})(?=")', tone, t)
    return t
def corner(a, r=34):   # a tooled gold photo corner, right angle at (0,0)
    f = a.lin('#FFF0B8', '#D9A53A', '#9A6A18', a=45); return path(f'M-3 -3H{r}L-3 {r}Z', '#1c1408', o=.3, t='translate(2 3)') + path(f'M-3 -3H{r}Q{r*.55} {r*.1} {r*.45} {r*.45}Q{r*.1} {r*.55} -3 {r}Z', f) + path(f'M2 2H{r*.7}Q{r*.42} {r*.14} {r*.36} {r*.36}Q{r*.14} {r*.42} 2 {r*.7}Z', stroke='#7A5010', sw=.9) + circ(r * .2, r * .2, r * .07, '#7A5010')
def mounted(a, ph, W=268, H=268):   # a photograph with a deckled white border and gold corners, top left at (0,0)
    n = 24; e = 'M-9 -9' + ''.join(f'q{(W+18)/n/2:.1f} 2.4 {(W+18)/n:.1f} 0' for _ in range(n)) + ''.join(f'q-2.4 {(H+18)/n/2:.1f} 0 {(H+18)/n:.1f}' for _ in range(n)) + ''.join(f'q{-(W+18)/n/2:.1f} -2.4 {-(W+18)/n:.1f} 0' for _ in range(n)) + ''.join(f'q2.4 {-(H+18)/n/2:.1f} 0 {-(H+18)/n:.1f}' for _ in range(n)) + 'Z'
    c = corner(a); return path(e, '#1c1408', o=.35, t='translate(3 5)') + path(e, '#FFFDF5') + f'<g clip-path="{a.clip(rect(0, 0, W, H, "#000"))}">{ph}</g>' + rect(0, 0, W, H, a.lin(('#fff', 0, .16), ('#fff', .4, 0), ('#2a1a08', 1, .14), a=50)) + at(-9, -9, c) + at(W + 9, -9, c, r=90) + at(W + 9, H + 9, c, r=180) + at(-9, H + 9, c, r=270)
def laurel(a, s=1):   # 50 between two gold sprays
    f = ('#F3D27A', '#B07D22'); d = 'M-3 -17H-22L-24 -1C-17 -7 -3 -4 -3 9C-3 23 -21 24 -26 15M17 -18C7 -18 5 -8 5 2C5 13 8 21 17 21C26 21 29 13 29 2C29 -8 26 -18 17 -18Z'
    def spray(m): return ''.join(at(m * (34 + 14 * math.sin(t)), 26 - 50 * t / 1.75, leaf(15, 4.6, *f), r=m * (30 - t * 34 + q)) for t in (0, .35, .7, 1.05, 1.4, 1.75) for q in (-34, 34))
    return at(0, 0, spray(1), spray(-1), path(d, stroke='#5E3F0C', sw=6.4, cap='round', join='round', t='translate(1 1.6)'), path(d, stroke='#C8922E', sw=6, cap='round', join='round'), path(d, stroke='#F7DE94', sw=2, cap='round', join='round', t='translate(-.8 -.8)'), s=s)
def camera(a, w=110):   # a simple box camera of the 1960s and 70s, stands on (0,0)
    k = w / 110; b = a.lin('#3B3733', '#1E1B19'); ch = a.lin('#fff', '#8F979B', '#E4E8E9', '#666F73')
    return at(0, 0, shadow(58, 7, .4), rect(-52, -58, 104, 58, b, 10), ''.join(path(f'M{-48+i*8} -40V-6', stroke='#4d4843', sw=1) for i in range(13)), rect(-52, -66, 104, 20, ch, 7), rect(-20, -80, 40, 18, ch, 5), rect(-13, -75, 26, 10, '#24343A', 2), path('M-11 -74h9l-6 8h-3Z', '#9DB8C0', o=.8), rect(30, -73, 15, 8, ch, 3), circ(-38, -57, 5, '#20201e'), circ(0, -27, 25, ch), circ(0, -27, 20, '#1d1b1a'), circ(0, -27, 14, '#35302c', stroke='#8F979B', sw=1.4), circ(0, -27, 9, a.rad('#8FB6C4', '#2A4A5A', '#0e1a22', cx=.35, cy=.3, r=.8)), ell(-4, -31, 2.6, 3.6, '#fff', o=.75), line('M-52 -50C-74 -30 -70 6 -48 16', '#5E3A1E', 4), s=k)
def gajra(a, d, pts):   # a string of jasmine through pts
    return ''.join(at(x, y, jasmine(a, 8), r=i * 47) + at(x + 5, y + 5, jasmine(a, 7), r=i * 31) for i, (x, y) in enumerate(pts))
def silk(a, w, h): return rect(0, 0, w, h, a.lin('#0B3026', '#124A3A', '#0C352A', a=70)) + rect(0, 0, w, h, a.tile(44, 44, ''.join(at(x, y, path('M0 -9C-5 -4 -5 3 0 9C5 3 5 -4 0 -9Z', '#1B5C49') + circ(-7, 0, 1.6, '#1B5C49') + circ(7, 0, 1.6, '#1B5C49')) for x, y in ((11, 11), (33, 33)))))
def album(a, back):   # the open album: board, block of pages, last page; spine at x=34
    o = rect(24, 236, 368, 446, '#04140f', 10, o=.45, t='translate(6 12)') + rect(20, 232, 368, 446, a.lin('#5E1A22', '#7C2630', '#4A1219', a=30), 9) + rect(26, 238, 356, 434, 'none', 6, stroke='#D9A53A', sw=1.6)
    o += ''.join(rect(34, 246 + i, 340 - i * 1.6 + 4, 418, c, 3) for i, c in ((8, '#CDBB94'), (6, '#EFE2C4'), (4, '#CDBB94'), (2, '#EFE2C4'))) + rect(34, 246, 340, 418, a.lin(('#C9B68E', 0), ('#F6ECD4', .1), ('#F3E7CB', 1), a=0), 3)
    return o + back
if __name__ == '__main__':
    a = Art(400, 820); a.add(silk(a, 400, 820), circ(200, 440, 330, a.rad(('#3E8A6C', 0, .5), ('#124A3A', 1, 0))))
    page = lambda ph: at(70, 272, mounted(a, ph)) + at(204, 606, laurel(a, 1.12))
    a.add(album(a, page(photo())), g('shade', rect(34, 246, 340, 418, a.lin(('#1c1408', 0, .75), ('#1c1408', 1, .15), a=0), 3)))
    pg = a.lin(('#C9B68E', 0), ('#F6ECD4', .1), ('#F3E7CB', 1), a=0)
    a.add(g('leaf', rect(34, 246, 340, 418, pg, 3), g('front', page(photo(True)))))
    em = a.tile(38, 38, ''.join(at(x, y, ring(4, 2, path('M0 0Q-4 -5 0 -10Q4 -5 0 0', stroke=c, sw=.8), 45), t) for x, y in ((9.5, 9.5), (28.5, 28.5)) for c, t in (('#B7A67F', ''), ('#fff', ''))) + path('M19 0L38 19L19 38L0 19Z', stroke='#fff', sw=.9))
    a.add(g('tissue', rect(34, 246, 334, 418, '#FBF6E8', 3, o=.24), rect(34, 246, 334, 418, em, 3, o=.6), rect(366, 246, 2, 418, '#fff', o=.8)))   # the embossed glassine sheet between album pages
    a.add(rect(20, 232, 14, 446, a.lin('#3A0D13', '#7C2630', '#3A0D13', a=0), 5), at(330, 762, rose(a, 21, ('#F0B93E', '#D9861F', '#9A5410'))), at(372, 744, rose(a, 17, ('#F7DE94', '#E3A93A', '#A66E18'))))
    a.add(at(74, 786, camera(a, 122)), gajra(a, 0, [(236 + 11 * i, 806 - 26 * math.sin(i * .42)) for i in range(16)]), at(300, 800, leaf(34, 9, '#3E8E57', '#1F5A3A'), r=-70), at(382, 786, leaf(34, 9, '#3E8E57', '#1F5A3A'), r=40))
    a.add(g('glint', *(at(x, y, path(f'M0 {-r}Q{r*.08} {-r*.08} {r} 0Q{r*.08} {r*.08} 0 {r}Q{-r*.08} {r*.08} {-r} 0Q{-r*.08} {-r*.08} 0 {-r}Z', '#FFF6D6')) for x, y, r in ((66, 268, 15), (346, 270, 11), (232, 590, 9), (346, 548, 13)))))
    a.save(OUT + 'scene.svg')
    # cover: the two prints together on the green silk
    a = Art(400, 480); a.add(silk(a, 400, 480), circ(210, 220, 300, a.rad(('#3E8A6C', 0, .55), ('#124A3A', 1, 0))))
    a.add(at(20, 74, at(0, 0, mounted(a, photo(True)), s=.62), r=-9), at(118, 126, mounted(a, photo()), s=.95, r=4), at(322, 72, laurel(a, 1.25)))
    a.add(at(66, 456, camera(a, 128)), gajra(a, 0, [(150 + 11 * i, 452 - 20 * math.sin(i * .4)) for i in range(24)]), at(168, 440, rose(a, 22, ('#F0B93E', '#D9861F', '#9A5410'))), at(204, 456, rose(a, 17, ('#F7DE94', '#E3A93A', '#A66E18'))), at(150, 460, leaf(34, 9, '#3E8E57', '#1F5A3A'), r=-60)); a.save(OUT + 'cover.svg')
    a = Art(240, 56); a.add(line('M6 32H62M178 32H234', '#D9A53A', 1.4), circ(66, 32, 2.4, '#D9A53A'), circ(174, 32, 2.4, '#D9A53A'), at(120, 28, laurel(a, .85))); a.save(OUT + 'divider.svg')
