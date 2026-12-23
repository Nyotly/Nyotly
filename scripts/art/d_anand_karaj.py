"""Anand Karaj (anand-karaj-001): the darbar hall. Sri Guru Granth Sahib rests in the palki sahib, covered with a rumala; four laavan draw four rings of petals round it, clockwise.
No people, no picture of the Gurus, no fire. The rings lie on the floor round the palki and never cross it."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/anand-karaj-001/assets/')
BL, BL2, BL3, SA, SA2, BS, GO, GO2 = '#1F3C88', '#142A63', '#4C6FC0', '#F29A3C', '#D9702A', '#F9C9B4', '#F1C768', '#A8752A'
gold = lambda a: a.lin(GO2, '#FCE5A0', '#DBA544', '#97651F', a=0)
def khanda(s, c):
    o = path('M0-52C7-44 9-34 7-22L5 30H-5L-7-22C-9-34-7-44 0-52Z', c) + path('M-13 28H13L10 34H-10Z', c) + rect(-3, 34, 6, 12, c) + circ(0, 49, 4.4, c) + circ(0, -8, 21, 'none', stroke=c, sw=5)
    for m in (1, -1): o += at(0, 0, path('M-27-44C-47-24-49 8-30 27C-21 36-10 41 6 45L9 39C-6 34-16 29-23 21C-37 5-38-20-27-44Z', c) + path('M3 40L15 47L12 53L0 46Z', c) + line('M-13 45L-7 32', c, 3), sx=m)
    return at(0, 0, o, s=s/52)
def ribdome(a, w, h, c=None, ln='#B9822F', fin=True):
    f = a.lin(*(c or ('#C9D3EA', '#FFFFFF', '#EEF1FA', '#A9B6D6')), a=0); r = w/2; o = path(f'M{-r*.86} 0C{-r*1.22} {-h*.4} {-r*.86} {-h*.84} {-r*.2} {-h*.98}H{r*.2}C{r*.86} {-h*.84} {r*1.22} {-h*.4} {r*.86} 0Z', f)
    o += ''.join(path(f'M{k*r*.86:.1f} 0C{k*r*1.22:.1f} {-h*.4:.1f} {k*r*.86:.1f} {-h*.84:.1f} {k*r*.2:.1f} {-h*.98:.1f}', 'none', stroke=ln, sw=.7, so=.4) for k in (-.72, -.42, -.14, .14, .42, .72))
    g_ = gold(a); o += ''.join(at((i-3.5)*r*.235, 0, petal(h*.14, r*.1, g_)) for i in range(8)) + ell(0, -h, r*.24, h*.04, g_)
    return o + (circ(0, -h*1.07, h*.06, g_) + ell(0, -h*1.16, h*.035, h*.02, g_) + path(f'M{-h*.02} {-h*1.15}L0 {-h*1.4}L{h*.02} {-h*1.15}Z', g_) if fin else '')
def rumala(a, w, h):   # the brocade over Sri Guru Granth Sahib: the open pages' gentle shape under silk, falling over the manji
    f = a.lin('#2C52AE', BL, BL2); t = a.tile(15, 15, at(7.5, 7.5, ring(4, 0, petal(4.4, 1.7, GO, o=.9)) + circ(0, 0, 1, '#fff')))
    top = f'M{-w*.5} {-h*.62}Q{-w*.5} {-h*.86} {-w*.36} {-h*.93}Q{-w*.17} {-h*1.03} 0 {-h*.86}Q{w*.17} {-h*1.03} {w*.36} {-h*.93}Q{w*.5} {-h*.86} {w*.5} {-h*.62}'
    d = top + f'L{w*.53} 0H{-w*.53}Z'
    o = path(d, f) + path(d, t, o=.75) + path(top.replace('M', 'M', 1), 'none', stroke='#7FA0E6', sw=1.4)
    o += path(f'M{-w*.53} {-h*.13}H{w*.53}V0H{-w*.53}Z', SA) + line(f'M{-w*.53} {-h*.13}H{w*.53}', GO, 1.6) + ''.join(line(f'M{-w*.53+w*1.06*i/30} 0v5', GO, 1.6) for i in range(31)) + ''.join(at(-w*.53+w*1.06*(i+.5)/11, -h*.065, circ(0, 0, 2.2, '#FFF1D8')) for i in range(11))
    b = f'M{-w*.13} {-h*.965}L{-w*.15} {-h*.13}H{w*.15}L{w*.13} {-h*.965}Q{w*.05} {-h*.93} 0 {-h*.86}Q{-w*.05} {-h*.93} {-w*.13} {-h*.965}Z'
    return o + path(b, a.lin('#FBD9A0', SA, SA2)) + path(b, a.tile(9, 9, path('M4.5 .5L8.5 4.5L4.5 8.5L.5 4.5Z', 'none', stroke='#FFF1D8', sw=.8)), o=.8)
def palki(a, w=170):   # white and gold palanquin on (0,0): plinth, four posts, dome, chandoa within
    g_ = gold(a); m = a.lin('#D5DCEF', '#FFFFFF', '#F3F5FC', '#BFC9E3', a=0); h = w*1.2; x = w*.44
    o = ell(0, 2, w*.62, w*.09, '#142A63', o=.18) + rect(-w*.56, -w*.1, w*1.12, w*.1, m, 3) + rect(-w*.53, -w*.2, w*1.06, w*.1, m, 2) + line(f'M{-w*.56} {-w*.1}H{w*.56}M{-w*.53} {-w*.2}H{w*.53}', GO, 1.6) + ''.join(at(-w*.46+i*w*.115, -w*.15, a.sym(ring(4, 0, petal(6, 2.4, BL3)) + circ(0, 0, 1.3, SA))) for i in range(9))
    o += path(f'M{-x} {-w*.2}V{-h*.72}H{x}V{-w*.2}Z', a.lin('#FFE9D6', '#FFF8EE', '#FBD3BE')) + at(0, -h*.45, glow(a, w*.42, '#FFF3C9', .95))
    o += ''.join(path(f'M{s*x} {-h*.7}Q{s*x*.62} {-h*.66} {s*x*.78} {-h*.42}Q{s*x*.84} {-h*.3} {s*x*.98} {-h*.24}Z', a.lin(BS, '#F29F85')) + at(s*x*.8, -h*.42, ell(0, 0, 4, 2.6, g_)) for s in (-1, 1))
    o += ell(0, -w*.2, w*.36, w*.04, '#142A63', o=.2) + rect(-w*.36, -w*.27, w*.72, w*.07, a.lin('#FFFFFF', '#D5DCEF'), 4) + ell(-w*.27, -w*.275, w*.1, w*.045, '#FFF6E6') + ell(w*.27, -w*.275, w*.1, w*.045, '#FFF6E6') + at(0, -w*.22, rumala(a, w*.62, w*.32))
    c = f'M{-x} {-h*.76}H{x}V{-h*.69}' + ''.join(f'q{-w*.055} {w*.07} {-w*.11} 0' for _ in range(8)) + 'Z'   # chandoa valance
    o += path(c, a.lin(BL, '#2C52AE')) + path(c, 'none', stroke=GO, sw=1.2) + ''.join(circ(x-w*.055-i*w*.11, -h*.68+w*.028, 1.8, GO) for i in range(8)) + line(f'M{-x} {-h*.735}H{x}', GO, 1.2)
    for s in (-1, 1): o += rect(s*x-w*.03, -h*.77, w*.06, h*.77-w*.2, g_, 2) + ''.join(ell(s*x, -y*w, w*.045, w*.014, g_) for y in (.22, .5, .84)) + at(s*x, -h*.8, ribdome(a, w*.15, w*.13))
    return o + rect(-w*.52, -h*.8, w*1.04, w*.055, m, 2) + line(f'M{-w*.52} {-h*.8}H{w*.52}M{-w*.52} {-h*.755}H{w*.52}', GO, 1.4) + path(f'M{-w*.3} {-h*.8}Q0 {-h*.86} {w*.3} {-h*.8}Z', m) + at(0, -h*.815, ribdome(a, w*.5, w*.32))
def motif(a, k): return [a.sym(rose(a, 6.6, ('#FBD9C6', '#F2A488', '#C9674E'))), marigold(a, 6.4, ('#FFD071', '#F29A3C', '#D9702A')), a.sym(ring(5, 0, petal(6.6, 3, '#FFFFFF', stroke='#A9B6D6', sw=.5)) + circ(0, 0, 1.5, SA)), a.sym(rose(a, 6.6, ('#7F9BE0', '#3F62BC', BL2)))][k]
def halfring(a, k, cx, cy, rx, ry, front):   # petals in the order they are walked: from the front, clockwise seen from above
    n = 30+k*8; o = ''
    for i in range(n):
        th = 90+(i+.5)*360/n; s = math.sin(math.radians(th))
        if (s > .12) != front: continue
        x, y = cx+rx*math.cos(math.radians(th)), cy+ry*s; o += f'<g class="pt" style="--i:{i}">' + at(x, y, f'<g transform="scale(1 .74)">{motif(a, [1, 0, 2, 3][k] if i % 3 else [0, 2, 1, 2][k])}</g>', s=.72+.3*(s+1)/2+k*.05) + '</g>'
    return o
def bowl(a, w, k, num):
    g_ = gold(a); r = random.Random(k); o = ell(0, 2, w*.5, w*.09, '#142A63', o=.25)
    o += g('heap', ''.join(at(r.uniform(-w*.32, w*.32), -w*.42-r.uniform(0, w*.17), motif(a, k)) for _ in range(11)))
    o += path(f'M{-w*.5} {-w*.42}C{-w*.46} {-w*.12} {-w*.2} {-w*.08} {-w*.16} {-w*.04}L{-w*.22} 0H{w*.22}L{w*.16} {-w*.04}C{w*.2} {-w*.08} {w*.46} {-w*.12} {w*.5} {-w*.42}Q0 {-w*.31} {-w*.5} {-w*.42}Z', g_)
    return o + circ(0, -w*.21, w*.13, '#FFF8EE') + f'<text x="0" y="{-w*.21+w*.075:.1f}" font-family="Noto Serif Gurmukhi,Mukta Mahee,Noto Sans Gurmukhi,serif" font-weight="600" font-size="{w*.21:.1f}" text-anchor="middle" fill="{BL2}">{num}</text>'
def hall(a, W, fy, H):
    a.add(rect(0, 0, W, fy, a.lin('#FBE6DC', '#FCEFE6', '#FFF8F0')))
    for i, x in enumerate((-10, 88, 312, 410)):   # dawn in cusped windows
        a.add(at(x, fy-52, path(cusped(92, 176, 9), '#EBCFC2')), at(x, fy-52, path(cusped(80, 166, 9), a.lin('#A9BFEA', '#F9D3C0', '#FBE0B0'))), at(x, fy-52, path(cusped(92, 176, 9), 'none', stroke=GO2, sw=.9, so=.6)))
        a.add(at(x, fy-52, a.sym(rect(-40, -50, 80, 50, a.tile(13, 13, path('M6.5 0L13 6.5L6.5 13L0 6.5Z', 'none', stroke='#fff', sw=1.6)), o=.95) + rect(-46, -54, 92, 5, '#fff'))))
    a.add(rect(0, fy-46, W, 46, a.lin('#FFFFFF', '#F1E6E2')), rect(0, fy-46, W, 2, GO), rect(0, fy-40, W, 26, a.tile(40, 26, at(20, 13, ring(4, 0, petal(10, 3.6, BL3)) + circ(0, 0, 2.4, SA)) + path('M0 3Q8 13 0 23M40 3Q32 13 40 23', 'none', stroke=BL3, sw=1.4))))
    a.add(rect(0, fy, W, H-fy, a.lin('#EDE3E6', '#FBF6F4', '#F3E9E6')))
    a.add(''.join(line(f'M{W/2+k*26} {fy}L{W/2+k*78} {H}', '#CFC3CB', .8, o=.6) for k in range(-9, 10)), ''.join(line(f'M0 {fy+i*i*6+i*9}H{W}', '#CFC3CB', .8, o=.6) for i in range(1, 9)))
def scene(a):
    W, H, fy = 400, 820, 452; hall(a, W, fy, H); cx, cy = 200, 516
    ringst = [(112, 36), (131, 54), (151, 73), (172, 92)]
    a.add(ell(cx, cy, 187, 105, a.rad('#FFFFFF', '#DCE4F6', '#C4D0EE')), ell(cx, cy, 187, 105, 'none', stroke=BL3, sw=1.4), ell(cx, cy, 182, 101.5, 'none', stroke=GO2, sw=.8), g('light', at(cx, cy, f'<g transform="scale(1 .52)">{glow(a, 210, "#FFE3A6", .95)}</g>')))
    for k, (rx, ry) in enumerate(ringst): a.add(g(f'rg r{k}', ell(cx, cy, rx, ry, 'none', stroke='#fff', sw=3, so=.9, cls='tr'), halfring(a, k, cx, cy, rx, ry, False)))
    for s in (-1, 1): a.add(at(cx+s*113, cy-22, a.sym(rect(-13, -26, 26, 26, a.lin('#FFFFFF', '#D5DCEF'), 3) + ''.join(at(q*9, -26-abs(q)*-3, rose(a, 9, ('#FFFFFF', '#FBD9C6', '#E0A48E'))) for q in (-1, 0, 1)) + at(-5, -36, rose(a, 8.4, ('#FBD9C6', '#F2A488', '#C9674E'))) + at(6, -37, rose(a, 8.4, ('#FFFFFF', '#FBD9C6', '#E0A48E'))))))
    a.add(g('halo', at(cx, 390, glow(a, 190, '#FFF1C4', .95))), at(cx, cy+4, palki(a, 178)))
    for k, (rx, ry) in enumerate(ringst): a.add(g(f'rg r{k}', halfring(a, k, cx, cy, rx, ry, True)))
    for k, x in enumerate((62, 154, 246, 338)): a.add(g(f'lv o{k}', at(x, 672, circ(0, -20, 42, '#fff', fo=0) + bowl(a, 66, k, '੧੨੩੪'[k])), tap=True))
def gurdwara(a, w):   # white marble gurdwara, on (0,0)
    m = a.lin('#C9D3EA', '#FFFFFF', '#F6F3F6', '#B7C3E0', a=0); k = w/300; o = ''
    def r_(x, y, ww, hh, f=m, rx=0): return rect(x*k, y*k, ww*k, hh*k, f, rx)
    def arch(x, y, ww, hh): return at(x*k, y*k, path(cusped(ww*k, hh*k, 9), a.lin('#8FA5DB', '#F3B79C', '#FFE0A6'))) + at(x*k, y*k, path(cusped(ww*k, hh*k, 9), 'none', stroke=GO2, sw=.9))
    o += r_(-150, -92, 300, 92) + ''.join(arch(x, 0, 30, 66) for x in (-126, -86, 86, 126)) + arch(0, 0, 62, 84) + r_(-154, -98, 308, 8, '#fff') + r_(-154, -92, 308, 2.4, GO)
    o += r_(-96, -152, 192, 56) + ''.join(arch(x, -98, 22, 42) for x in (-76, -46, 46, 76)) + ''.join(arch(x, -98, 26, 46) for x in (-15.5, 15.5)) + r_(-102, -158, 204, 8, '#fff') + r_(-102, -152, 204, 2.4, GO)
    for x, ww, hh in ((-138, 30, 27), (138, 30, 27)): o += r_(x-14, -122, 28, 24) + arch(x, -98, 14, 20) + r_(x-17, -125, 34, 4, '#fff') + at(x*k, -125*k, ribdome(a, ww*k, hh*k))
    for x in (-88, 88): o += r_(x-12, -180, 24, 22) + arch(x, -158, 12, 18) + r_(x-15, -183, 30, 4, '#fff') + at(x*k, -183*k, ribdome(a, 26*k, 24*k))
    return o + r_(-50, -176, 100, 20) + r_(-56, -180, 112, 5, '#fff') + at(0, -180*k, ribdome(a, 104*k, 78*k))
def nishan(a, h): return rect(-8, -7, 16, 7, '#fff', 1) + rect(-2.2, -h, 4.4, h-6, a.lin('#D9A60F', '#FFE36B', '#D9A60F', a=0)) + at(0, -h-7, khanda(8, '#5C6E9E')) + path(f'M2 {-h+10}Q24 {-h+8} 52 {-h+30}Q26 {-h+34} 2 {-h+48}Z', a.lin('#FFDF4F', '#F6C81E', a=0)) + at(17, -h+28, khanda(9.5, BL2))
def cover(a):
    W, H = 400, 480; wy = 268
    a.add(rect(0, 0, W, wy, a.lin('#BFD0F2', '#F6D5CD', '#FCE3C2')), at(200, 210, glow(a, 230, '#FFF3CE', .95)), *(at(x, y, cloud(w, '#fff', .75)) for x, y, w in ((56, 62, 92), (338, 44, 104), (300, 104, 60))))
    a.add(rect(0, wy-24, W, 24, a.lin('#E3DDEB', '#F4E9E6')), ''.join(at(10+i*20, wy-2, path(cusped(12, 18, 7), '#B9B5D2')) for i in range(20)), at(200, wy, gurdwara(a, 246)), at(346, wy+2, nishan(a, 180)))
    a.add(rect(0, wy, W, H-wy, a.lin(('#F3D9CF', 0), ('#A9BEE6', .4), ('#8FAAE0', .66), ('#FDF4EE', 1))), f'<g opacity=".34">{at(200, wy, f"<g transform=\'scale(1 -.62)\'>{gurdwara(a, 246)}</g>")}</g>', rect(0, wy-1, W, 5, '#fff'))
    for k in range(4): rx, ry = 62+k*40, 13+k*11; a.add(ell(200, 360, rx+4, ry+2, 'none', stroke='#fff', sw=6, so=.28), ''.join(at(200+rx*math.cos(t), 360+ry*math.sin(t), f'<g transform="scale(1 .7)">{motif(a, [1, 0, 2, 0][k] if i % 3 else [0, 2, 1, 2][k])}</g>', s=.75+.16*(math.sin(t)+1)) for i, t in enumerate(2*math.pi*(j+.5)/(18+k*9) for j in range(18+k*9))))
a = Art(400, 820); scene(a); a.save(OUT+'scene.svg')
a = Art(400, 480); cover(a); a.save(OUT+'cover.svg')
a = Art(240, 40); a.add(line('M12 20H84M156 20H228', GO2, 1.2), *(ell(120, 20, r, r*.42, 'none', stroke=c, sw=2) for r, c in ((13, SA2), (21, '#F2A488'), (29, GO2), (37, BL))), at(120, 20, rose(a, 5.5, ('#FBD9C6', '#F2A488', '#C9674E')))); a.save(OUT+'divider.svg')
