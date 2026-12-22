"""Roka (roka-001): a brass shagun thaal seen from above on mustard khaddar; dry fruits, coconut and a phulkari chunni are placed."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/roka-001/assets/')
PINK, HOT, ORG, YEL, GRN, IV = '#B5124F', '#E8337C', '#F47A1F', '#FFC93C', '#1F8A5B', '#FFF4DC'
def dn(cx, cy, w, h, c, v=False, st=2.4):   # one darn-stitched diamond: parallel silk threads, as in phulkari
    L, S = (h, w) if v else (w, h); n = max(2, int(S / st)); d = ''
    for i in range(n + 1):
        q = -S / 2 + i * S / n; x = L / 2 * (1 - abs(q) / (S / 2))
        if x > .5: d += f'M{cx+q:.1f} {cy-x:.1f}V{cy+x:.1f}' if v else f'M{cx-x:.1f} {cy+q:.1f}H{cx+x:.1f}'
    return path(d, 'none', stroke=c, sw=st * .78)
def tri(cx, cy, w, h, c, up=True, st=2.4):
    n = int(h / st); return path(''.join(f'M{cx-w/2*(i/n):.1f} {cy+(i*h/n if up else -i*h/n):.1f}H{cx+w/2*(i/n):.1f}' for i in range(1, n + 1)), 'none', stroke=c, sw=st * .78)
def flower_ph(cx, cy, s, cs):   # the eight-diamond phulkari flower
    o = ''
    for i, (dx, dy) in enumerate(((0, -1), (1, 0), (0, 1), (-1, 0))): o += dn(cx + dx * s, cy + dy * s, s * 1.9 if dx else s * .95, s * .95 if dx else s * 1.9, cs[0], bool(dx))
    for dx, dy in ((1, 1), (1, -1), (-1, 1), (-1, -1)): o += dn(cx + dx * s * .98, cy + dy * s * .98, s * .8, s * .8, cs[1], st=min(2.4, s * .2))   # small diamonds, all one way: never hooked arms
    return o + dn(cx, cy, s * .7, s * .7, cs[2])
def bagh(a, base=PINK):   # all-over embroidery
    W = 84; o = rect(0, 0, W, W, base)
    for x, y, c in ((W/2, W/2, (ORG, YEL, IV)), (0, 0, (HOT, IV, YEL)), (W, 0, (HOT, IV, YEL)), (0, W, (HOT, IV, YEL)), (W, W, (HOT, IV, YEL))): o += flower_ph(x, y, 14, c)
    for x, y in ((W/2, 0), (W/2, W), (0, W/2), (W, W/2)): o += dn(x, y, 19, 19, GRN) + dn(x, y, 8, 8, YEL, True)
    for x in (W/4, 3*W/4):
        for y in (W/4, 3*W/4): o += dn(x, y, 7, 7, IV, True)
    return a.tile(W, W, o)
def bstrip(a, h=44):   # a woven border: triangles and small flowers between lines
    o = rect(0, 0, 44, h, '#8E0C3D') + rect(0, 0, 44, 3, YEL) + rect(0, h - 3, 44, 3, YEL)
    return a.tile(44, h, o + tri(22, 7, 40, 14, ORG, False if 0 else True) + tri(0, 21, 40, 14, HOT, False) + tri(44, 21, 40, 14, HOT, False) + path(f'M0 {h/2+2}H44', stroke=IV, sw=1.6, dash='4 3') + dn(22, h - 12, 15, 15, YEL) + dn(0, h - 12, 12, 12, GRN) + dn(44, h - 12, 12, 12, GRN))
def tassel(l=46, c=(HOT, PINK)): return line('M0 0V8', YEL, 1.6) + circ(0, 11, 5, YEL) + path(f'M-5 15Q-8 {l*.6} -8 {l}L8 {l}Q8 {l*.6} 5 15Z', c[1]) + path(''.join(f'M{x*.6} 16L{x*1.05} {l+(2 if x%2 else -1)}' for x in (-6, -3, 0, 3, 6)), 'none', stroke=c[0], sw=1.7) + rect(-6, 17, 12, 3.4, YEL, 1.5)
def khaddar(a, H): return rect(0, 0, 400, H, a.lin('#F9BE45', '#F3A92B', '#E8921E', a=70)) + rect(0, 0, 400, H, a.tile(6, 6, path('M0 1.5H6M0 4.5H6', stroke='#C46E0C', sw=.5, o=.28) + path('M1.5 0V6M4.5 0V6', stroke='#FFE59A', sw=.5, o=.3)))
def thaal(a, r=142):   # engraved brass platter from above, light from the top left
    o = circ(4, 9, r * 1.01, '#5A2A05', o=.18) + circ(3, 6, r, '#5A2A05', o=.2) + circ(0, 0, r, a.lin('#FFF0AE', '#D9A032', '#8F5A12', '#E9BE55', a=48)) + circ(0, 0, r * .965, 'none', stroke='#7C4C0C', sw=1, so=.7)
    o += ring(72, r * .93, a.sym(circ(0, 0, r * .021, a.rad('#FFF6C8', '#B07A1E', cx=.35, cy=.3)))) + circ(0, 0, r * .895, a.lin('#8F5A12', '#F1CD6C', '#FFEFAF', a=48)) + circ(0, 0, r * .87, a.rad(('#EFC75F', 0), ('#E0AC3E', .6), ('#C58B25', 1), cx=.4, cy=.36, r=.7))
    e = '#8A5A12'
    o += ring(36, r * .77, a.sym(path('M-5.4 0Q0 -13 5.4 0Q0 4 -5.4 0Z', 'none', stroke=e, sw=.9, o=.75))) + circ(0, 0, r * .75, 'none', stroke=e, sw=.8, so=.7) + circ(0, 0, r * .72, 'none', stroke=e, sw=.8, so=.7)
    return o + ring(16, 0, a.sym(path(f'M0 {-r*.18}Q{r*.075} {-r*.42} 0 {-r*.68}Q{-r*.075} {-r*.42} 0 {-r*.18}Z', 'none', stroke=e, sw=.8, o=.5))) + path(f'M{-r*.8} {-r*.2}A{r*.83} {r*.83} 0 0 1 {-r*.1} {-r*.82}', 'none', stroke='#FFF9DA', sw=4, so=.55, cap='round')
def katori(a, r, fill, tex=''):
    m = a.lin('#FFFFFF', '#C9CDD6', '#7E8594', '#E9ECF2', a=50); return circ(2, 5, r * 1.02, '#4A2404', o=.28) + circ(0, 0, r, m) + circ(0, 0, r * .86, '#6C7282') + circ(0, 0, r * .84, fill) + tex + path(f'M{-r*.92} {-r*.1}A{r*.93} {r*.93} 0 0 1 {-r*.1} {-r*.92}', 'none', stroke='#fff', sw=1.6, so=.9)
def almond(a): return a.sym(path('M0 -8C5 -5 5.4 3 0 7C-5.4 3 -5 -5 0 -8Z', a.lin('#C98244', '#8A4A1C', a=20)) + path('M0 -7V6M-2.4 -4Q-3 0 -1.6 4M2.4 -4Q3 0 1.6 4', 'none', stroke='#6B3411', sw=.5, o=.6))
def cashew(a): return a.sym(path('M-7 -3C-6 -9 6 -9 7 -1C7.4 3 4 5 2.6 2C1.6 -1 -1.6 -2 -3 0C-4.4 3 -8 1 -7 -3Z', a.lin('#FFF6DF', '#E3C48C'), stroke='#C29B5C', sw=.5))
def pista(a): return a.sym(ell(0, 0, 4.4, 6.6, '#E8D3A4', stroke='#B08E50', sw=.5) + path('M0 -5.6C3 -3 3 3 0 5.6C-1.6 3 -1.6 -3 0 -5.6Z', '#7FA83E'))
def raisin(a): return a.sym(ell(0, 0, 3.6, 5, a.rad('#C98A2B', '#7A4310', cx=.35, cy=.3)) + path('M-1.4 -3Q0 0 -1 3M1.6 -2.4Q.6 0 1.6 2.6', 'none', stroke='#5A2E08', sw=.5))
def chuhara(a): return a.sym(ell(0, 0, 4.6, 9, a.lin('#A84B23', '#6E2710', a=20)) + path('M-2 -7Q-3.6 0 -1.6 7M1.4 -7.6Q.2 0 1.6 7M3.4 -5Q2.6 0 3.2 5', 'none', stroke='#4A1606', sw=.7, o=.7) + circ(0, -8.6, 1.5, '#D9B27A'))
def dryfruit(a, r=42):   # one silver bowl with five fillings: almond, cashew, pistachio, raisin and chuhara (dried date)
    rr = random.Random(4); o = ''
    for k, f in enumerate((almond, cashew, pista, raisin, chuhara)):
        for n in range(11 if f in (raisin, pista) else 8):
            ang = -90 + 72 * k + rr.uniform(-25, 25); d = r * (.24 + .5 * ((n % 4) / 3)) if n else r * .5; x, y = pt(d, ang); o += at(x, y, f(a), r=rr.randint(0, 180), s=r / 44)
    div = ''.join(line('M0 0L%.1f %.1f' % pt(r * .84, -54 + 72 * k), '#EDEFF4', 2.6) + line('M.8 1.4L%.1f %.1f' % pt(r * .84, -52 + 72 * k), '#6C7282', .8) for k in range(5))
    return katori(a, r, '#8E6A3C', o + div + circ(0, 0, 4.4, '#F4F6FA', stroke='#8A90A0', sw=.8))
def coconut_m(a, s=1):   # a whole coconut, tuft up, wound with red and yellow mauli
    c = a.clip('CID', path('M0 -30C20 -30 31 -14 31 4C31 24 17 36 0 36C-17 36 -31 24 -31 4C-31 -14 -20 -30 0 -30Z', '#000')) if 0 else None
    o = ell(3, 9, 33, 35, '#4A2404', o=.28) + path('M-9 -26Q-13 -44 -4 -52Q-3 -42 0 -54Q3 -43 8 -50Q12 -42 9 -26Z', a.lin('#D9A867', '#8A5A2C')) + path('M-5 -28Q-7 -40 -3 -48M0 -28V-50M5 -28Q8 -40 6 -47', 'none', stroke='#6B3F1C', sw=.9)
    o += path('M0 -31C20 -31 31 -14 31 4C31 24 17 36 0 36C-17 36 -31 24 -31 4C-31 -14 -20 -31 0 -31Z', a.rad('#C08A55', '#8A5428', '#5B3214', cx=.36, cy=.3, r=.8))
    rr = random.Random(2); o += path(''.join(f'M{x:.1f} {y:.1f}q{rr.uniform(-2,2):.1f} 5 {rr.uniform(-1,1):.1f} 9' for x, y in ((rr.uniform(-22, 22), rr.uniform(-24, 22)) for _ in range(54))), 'none', stroke='#E3B884', sw=.6, o=.55)
    for i, (y, cc) in enumerate(((-5, '#D3202E'), (-1.4, '#FFC93C'), (2.2, '#D3202E'), (5.8, '#D3202E'), (9.4, '#FFC93C'), (13, '#D3202E'))): e = 31 - abs(y - 3) * .16; o += line(f'M{-e} {y-2}Q0 {y+9} {e} {y-2}', '#5E0A12', 4, o=.35) + line(f'M{-e} {y-3}Q0 {y+8} {e} {y-3}', cc, 3.1) + line(f'M{-e} {y-3}Q0 {y+8} {e} {y-3}', '#fff', .7, dash='2 3', o=.45)
    o += line('M8 12Q16 22 12 34M10 12Q22 20 22 31', '#D3202E', 2.2) + line('M9 12Q19 24 16 35', '#FFC93C', 1.8) + circ(9, 10, 3.6, '#D3202E') + path('M0 -25C3 -20 3 -14 0 -12C-3 -14 -3 -20 0 -25Z', '#C3121F')
    return at(0, 0, o, s=s)
def ladoo(a, r=15): 
    rr = random.Random(5); return a.sym(circ(1.5, 3, r, '#4A2404', o=.3) + circ(0, 0, r, a.rad('#FFD367', '#F09A1E', '#B9600C', cx=.36, cy=.32, r=.75)) + ''.join(circ(*pt(rr.uniform(0, r * .86), rr.uniform(0, 360)), rr.uniform(1, 1.9), rr.choice(('#FFE08A', '#D97A12', '#FFC247'))) for _ in range(44)) + path(f'M{-r*.4} {-r*.5}L{r*.1} {-r*.6}L{r*.4} {-r*.1}L0 {r*.1}Z', '#F5F7FA', o=.9) + at(r * .1, -r * .22, pista(a), s=.5, r=40))
def envelope(a): return rect(-41, -19, 86, 44, '#4A2404', 2, o=.25) + rect(-43, -23, 86, 44, a.lin('#E8337C', '#B5124F', a=60), 2) + rect(-43, -23, 86, 44, a.tile(10, 10, circ(5, 5, .9, YEL, o=.7)), 2) + path('M-43 -23L0 4L43 -23', '#C71C5F', stroke=YEL, sw=1.3) + circ(1, 6, 11, '#4A2404', o=.3) + circ(0, 4, 11, a.lin('#FFFFFF', '#AEB4C2', a=50)) + circ(0, 4, 8.8, 'none', stroke='#8088 98'.replace(' ', ''), sw=.7) + f'<text x="0" y="8.6" font-family="Noto Sans Devanagari,Arial,sans-serif" font-weight="700" font-size="12" text-anchor="middle" fill="#5C6374">₹1</text>'
def contents(a, full=False):
    rr = random.Random(9); rice = ''.join(at(rr.uniform(-15, 15), rr.uniform(-15, 15), a.sym(ell(0, 0, 1.2, 3.4, '#FFFDF4', stroke='#CDBF9C', sw=.4)), r=rr.randint(0, 180)) for _ in range(60))
    o = at(-60, -62, katori(a, 25, a.rad('#E22A36', '#A80E1C'), circ(-1, -1, 15, '#EE3F46', o=.35) + circ(-3, -4, 9, '#F7686A', o=.35) + circ(-5, -6, 4, '#FF9A94', o=.4))) + at(60, -62, katori(a, 25, '#F1E7CC', rice))
    o += ''.join(at(x, y, ladoo(a, 16)) for x, y in ((62, 24), (92, 30), (70, 54), (78, 36))) + at(0, 88, envelope(a), r=-5)
    o += ''.join(at(*pt(104, d), at(0, 0, a.sym(path('M0 -6C6 -5 6 4 0 7C-6 4 -6 -5 0 -6Z', a.lin('#FF6A9A', '#C2185B')))), r=d * 2) for d in (-97, -84, 4, 178, 128))
    return o + (at(-74, 38, dryfruit(a)) + at(0, -6, coconut_m(a)) if full else circ(-74, 38, 41, 'none', stroke='#8A5A12', sw=1.2, dash='2 5', so=.8) + ell(0, 0, 33, 36, 'none', stroke='#8A5A12', sw=1.2, dash='2 5', so=.8))
def gota(w, n, c=(YEL, '#C98A1C')): return ''.join(path(f'M{i*w/n} 0L{(i+.5)*w/n} {w/n*.62}L{(i+1)*w/n} 0Z', c[i % 2]) for i in range(n))
def bundle(a, bg):   # the chunni folded square, tassels at its corner
    o = path('M-58 -28H62V38H-58Z', '#4A2404', o=.3)
    for i in range(3): o += rect(-60, -24 + i * 6, 120, 52 - 0, ('#8E0C3D', HOT, '#8E0C3D')[i], 5)
    o += rect(-60, -36, 120, 60, bg, 5) + rect(-60, -36, 120, 60, a.lin(('#fff', 0, .22), ('#fff', .5, 0), ('#3A0418', 1, .25), a=70), 5) + rect(-60, 12, 120, 5, YEL) + at(-60, 17, gota(120, 12)) + line('M-60 30H60M-60 36H60', '#5E0628', 1, o=.6)
    return o + at(-52, 30, tassel(34)) + at(52, 30, tassel(34)) + path('M-60 -36H60', stroke='#FF9CC2', sw=1.4, o=.8)
def scene():
    a = Art(400, 820); B = bagh(a); S = bstrip(a); cx, cy = 200, 440
    a.add(khaddar(a, 820), rect(0, 0, 400, 44, S), rect(0, 44, 400, 5, '#7A3A04', o=.18), *(at(x, 44, tassel(52, c)) for x, c in ((10, (HOT, PINK)), (36, ('#FFA64D', '#D9560B')), (364, ('#FFA64D', '#D9560B')), (390, (HOT, PINK)))))
    a.add(*(flower_ph(x, y, 6, ('#D9560B', '#C71C5F', '#FFF4DC')) for x, y in ((38, 236), (362, 236), (30, 780), (370, 780), (120, 800), (280, 800))))
    def panel(y, h, edge): return rect(-4, y, 408, h, B) + (rect(-4, y, 408, 34, '#8E0C3D') + at(0, y, rect(0, 0, 400, 34, S)) if edge < 0 else at(0, y + h - 34, rect(0, 0, 400, 34, S)))
    a.add(g('phu', rect(-4, 262, 408, 146, '#7A3A04', o=.2, t='translate(0 -4)'), panel(258, 150, -1), rect(-4, 258, 408, 150, a.lin(('#fff', 0, .16), ('#3A0418', 1, .22)))))
    a.add(g('phd', rect(-4, 476, 408, 142, '#7A3A04', o=.25, t='translate(0 8)'), panel(472, 146, 1), rect(-4, 472, 408, 146, a.lin(('#3A0418', 0, .22), ('#fff', .6, .1), ('#fff', 1, 0))), *(at(12 + i * 47, 616, tassel(30, ((HOT, PINK), ('#FFA64D', '#D9560B'))[i % 2])) for i in range(9))))
    a.add(g('phm', rect(-4, 404, 408, 78, '#5A2A05', o=.25), rect(-4, 400, 408, 76, B), rect(-4, 400, 408, 76, a.lin(('#fff', 0, .28), ('#fff', .4, 0), ('#3A0418', 1, .4)))))
    a.add(g('gl', at(cx, cy, circ(0, 0, 190, a.rad(('#FFF2B0', .6, .95), ('#FFD95C', .8, .5), ('#FFC93C', 1, 0))))))
    a.add(g('gen', *(g(f'gm', at(*(cx + pt(149, i * 12)[0], cy + pt(149, i * 12)[1]), marigold(a, 15 if i % 2 else 13, ('#FFC83A', '#F08A14', '#C9560C') if i % 2 else ('#FFE9A0', '#FFC22E', '#E08E10'))), st=f'--n:{i}') for i in range(30))))
    a.add(at(cx, cy, thaal(a) + contents(a)))
    a.add(g('item i1', at(82, 672, circ(0, 0, 46, '#fff', fo=0) + dryfruit(a)), tap=True), g('item i3', at(200, 676, rect(-62, -40, 124, 100, '#fff', fo=0) + bundle(a, B)), tap=True), g('item i2', at(322, 668, coconut_m(a) + circ(0, 0, 46, '#fff', fo=0)), tap=True))
    a.save(OUT + 'scene.svg')
def cover():
    a = Art(400, 480, 3); B = bagh(a); S = bstrip(a)
    a.add(rect(0, 0, 400, 480, B), rect(0, 0, 400, 480, a.rad(('#3A0418', 0, .35), ('#3A0418', .75, .12), ('#3A0418', 1, 0), cx=.5, cy=.56)))
    a.add(*(at(200 + pt(171, i * 11.25)[0], 262 + pt(171, i * 11.25)[1], marigold(a, 18 if i % 2 else 16, ('#FFC83A', '#F08A14', '#C9560C') if i % 2 else ('#FFE9A0', '#FFC22E', '#E08E10'))) for i in range(32)), at(200, 262, thaal(a) + contents(a, True), s=1.14))
    a.add(rect(0, 436, 400, 44, S)); a.save(OUT + 'cover.svg')
def small():
    a = Art(176, 44); a.add(rect(0, 0, 176, 44, bstrip(a))); a.save(OUT + 'border.svg')
    a = Art(200, 48); a.add(flower_ph(100, 24, 11, (HOT, ORG, YEL)), *(flower_ph(x, 24, 6, (ORG, HOT, GRN)) for x in (62, 138)), *(dn(x, 24, 10, 10, HOT) for x in (38, 162)), *(dn(x, 24, 6, 6, ORG) for x in (22, 178))); a.save(OUT + 'divider.svg')
scene(); cover(); small()
