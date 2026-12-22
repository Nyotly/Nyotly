"""Garba (garba-001): the garba ground seen from above. Three rings of dancers in mirror-work chaniyas round the garbo lamp; one touch and the
rings turn. Own motifs here: chaniya from above, garbo from above and from the side, Kutchi toran, mirror-work border, bandhani ground."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/garba-001/assets/')
def mirror(a, r, c='#FFC928'): return a.sym(circ(0, 0, r * 1.42, c) + ''.join(line('M%.1f %.1fL%.1f %.1f' % (*pt(r * 1.02, i * 30), *pt(r * 1.4, i * 30)), '#8E0F5C', r * .14) for i in range(12)) + circ(0, 0, r, a.lin('#FFFFFF', '#BFD6E4', '#F4FBFF', '#8FAEC2', a=45)) + path(f'M{-r*.6} {r*.1}L{r*.1} {-r*.62}L{r*.4} {-r*.42}L{-r*.36} {r*.42}Z', '#fff', o=.75))
SK = [('#E3126E', '#FFC928', '#0FA39A'), ('#0E9C94', '#FF7A2E', '#FFE27A'), ('#F26A1B', '#7A1FA0', '#FFE27A'), ('#6A22B0', '#FF5FA2', '#FFC928'), ('#D31F34', '#FFC928', '#1B7F4C'), ('#1C8A4E', '#FFC928', '#E3126E'), ('#1F4FC0', '#FF7A2E', '#FFE27A')]
def dancer(a, k, R=31):   # from above, facing up (-y): flared chaniya, arms out in a clap step, hair with flowers, odhni behind
    b, t, u = SK[k % len(SK)]; n = 14; o = ''
    rim = lambda r, q, m=0: 'M%.1f %.1f' % pt(r, -90) + ''.join('Q%.1f %.1f %.1f %.1f' % (*pt(r * q, -90 + (i + .5) * 360 / m), *pt(r, -90 + (i + 1) * 360 / m)) for i in range(m)) + 'Z'
    dots = lambda r_, c, w, m: circ(0, 0, R * r_, 'none', stroke=c, sw=round(R * w, 2), cap='round', dash=f'0 {2*math.pi*R*r_/m:.3f}')   # few shapes: the rings must turn smoothly on a small phone
    o += path(rim(R, 1.12, n), t) + path(rim(R * .88, 1.1, n), b) + path(''.join('M0 0L%.1f %.1fL%.1f %.1fZ' % (*pt(R * .86, i * 360 / n), *pt(R * .86, (i + .5) * 360 / n)) for i in range(n)), '#000', o=.15)
    o += circ(0, 0, R * .66, 'none', stroke=u, sw=R * .055) + dots(.78, u, .19, n) + dots(.78, '#fff', .13, n) + dots(.52, t, .07, n) + circ(0, 0, R * .4, 'none', stroke=t, sw=R * .04) + dots(.955, b, .06, n * 2)
    o += path(f'M{-R*.2} {-R*.02}C{-R*.5} {R*.2} {-R*.42} {R*.72} {-R*.1} {R*.98}L{R*.34} {R*.86}C{R*.1} {R*.6} {R*.2} {R*.24} {R*.22} {R*.02}Z', u, o=.93) + line(f'M{-R*.1} {R*.98}L{R*.34} {R*.86}', t, 2)
    skin = ('#C98A5C', '#AE7046', '#D69A6C')[k % 3]; arm = f'M{-R*.2} {-R*.02}Q{-R*.8} {-R*.06} {-R*.7} {-R*.72}M{R*.2} {-R*.02}Q{R*.92} {R*.06} {R*.86} {-R*.6}'; o += line(arm, '#4A1408', R * .19, o=.5) + line(arm, skin, R * .14) + circ(-R * .7, -R * .76, R * .1, skin) + circ(R * .86, -R * .64, R * .1, skin) + line(f'M{-R*.8} {-R*.5}L{-R*.62} {-R*.49}M{-R*.8} {-R*.42}L{-R*.62} {-R*.41}M{R*.8} {-R*.38}L{R*.98} {-R*.38}M{R*.8} {-R*.3}L{R*.98} {-R*.3}', '#FFE27A', R * .055)
    o += ell(0, 0, R * .33, R * .17, t) + ell(0, 0, R * .33, R * .17, 'none', stroke=b, sw=R * .04) + ell(0, -R * .05, R * .165, R * .19, '#24120E') + line(f'M0 {-R*.22}V{-R*.06}', '#E8532E', R * .035) + circ(0, R * .15, R * .125, '#fff') + circ(0, R * .15, R * .09, '#24120E') + line(f'M{-R*.09} {-R*.13}Q0 {-R*.22} {R*.09} {-R*.13}', '#6B4030', R * .03)
    return a.sym(o)
def garbo_top(a, r=44):   # painted clay pot from above, light through its holes
    c = a.rad(('#F2A56B', 0), ('#C65F2C', .6), ('#7E3012', 1), cx=.42, cy=.38, r=.65); o = circ(3, 5, r * 1.03, '#1E0318', o=.5) + circ(0, 0, r, c) + circ(0, 0, r * .92, 'none', stroke='#FFF3DC', sw=1.6, dash='.1 5', cap='round') + ring(12, r * .74, path(f'M0 {-r*.11}L{r*.11} {r*.07}H{-r*.11}Z', '#FFE27A')) + ring(12, r * .54, circ(0, 0, r * .07, '#FFE9A0'), 15)
    return o + circ(0, 0, r * .4, '#7E3012') + circ(0, 0, r * .36, a.rad('#FFFBE0', '#FFD24A', '#F07F1E')) + ring(8, 0, petal(r * .3, r * .08, '#FFFBE0', o=.9))
def garbo_side(a, h=110):   # stands on (0,0)
    c = a.lin('#7E3012', '#E38A50', '#C65F2C', '#742A0E', a=0); k = h / 110
    o = path('M-26 0H26C58 -14 62 -62 28 -78V-88H-28V-78C-62 -62 -58 -14 -26 0Z', c) + ell(0, -88, 31, 6, '#5A200A') + ell(0, -89, 25, 4, '#FFD24A') + line('M-49 -50Q0 -36 49 -50', '#FFF3DC', 2) + line('M-46 -22Q0 -6 46 -22', '#FFF3DC', 2) + ''.join(at(x, -36 - x * x * .003 + 7, path('M0 -6L4.6 4H-4.6Z', '#FFF3A8')) for x in (-38, -23, -8, 8, 23, 38)) + ''.join(at(x, y, circ(0, 0, 3.4, '#FFF3A8') + circ(0, 0, 8, '#FFD24A', o=.25)) for x, y in ((-30, -62), (-15, -58), (0, -56), (15, -58), (30, -62), (-18, -14), (0, -11), (18, -14)))
    return at(0, 0, at(0, -48, glow(a, 92, '#FFC24A', .75)) + shadow(38) + o + at(0, -90, flame(26)), s=k)
def toran(a, w=400, n=8, h=58, y=0):   # Kutchi doorway hanging: strip, pointed leaves with mirrors, tassels
    cs = ('#0E9C94', '#F26A1B', '#FFC928', '#6A22B0'); u = w / n; o = rect(0, y, w, 15, '#D31F34') + rect(0, y + 14, w, 4, '#FFC928') + ''.join(at(u * (i + .5) / 2, y + 7.5, mirror(a, 3)) for i in range(n * 2)) + ''.join(path(f'M{u*i/4} {y+18}h{u/4}l{-u/8} 6Z', '#fff') for i in range(n * 4))
    for i in range(n):
        x = u * (i + .5); c = cs[i % 4]; o += at(x, y + 18, path(f'M{-u*.46} 0H{u*.46}V{h*.42}L0 {h*.86}L{-u*.46} {h*.42}Z', c) + path(f'M{-u*.36} 3H{u*.36}V{h*.38}L0 {h*.7}L{-u*.36} {h*.38}Z', 'none', stroke='#fff', sw=1.4, dash='3 2') + at(0, h * .28, mirror(a, 5.4, '#FFE27A')) + ring(6, 0, circ(0, 0, 0, c)) + line(f'M0 {h*.86}v8', '#fff', 1.4) + circ(0, h * .86 + 9, 4, '#E3126E') + ''.join(line(f'M0 {h*.86+11}l{d} 10', '#E3126E', 1.6) for d in (-3, 0, 3)))
    return o
def bandhani(a, c='#FF9CC8', o=.32): return a.tile(44, 44, ''.join(circ(x, y, 1.5, c, o=o) for x, y in [tuple(22 + v for v in pt(14, i * 45)) for i in range(8)]) + circ(22, 22, 2, '#FFC928', o=o + .1) + ''.join(circ(x, y, 1.1, '#fff', o=o * .7) for x, y in ((2, 2), (42, 2), (2, 42), (42, 42))))
def rings(a, cx, cy, spec, R=31):
    return ''.join(g(f'rg r{j}', at(cx, cy, ring(n, r, a.sym(at(0, 0, g('dn', dancer(a, 0, R)))) if 0 else '', 0)) + ''.join(at(cx + r * math.cos(t), cy + r * math.sin(t), f'<g transform="rotate({math.degrees(t):.1f})">' + g('dn', dancer(a, i * 3 + j * 2, R)) + '</g>') for i in range(n) for t in [2 * math.pi * i / n + j * .22]), svg_origin=True) for j, (n, r) in enumerate(spec))
def ground(a, cx, cy, w, h, R3):
    o = rect(0, 0, w, h, a.rad(('#A4146A', 0), ('#6E0D4E', .5), ('#3A0630', 1), cx=cx / w, cy=cy / h, r=.62)) + rect(0, 0, w, h, bandhani(a))
    for r_, c, d in ((R3 + 40, '#FFC928', '.1 9'), (176, '#FF9CC8', '.1 7'), (116, '#FFC928', '.1 7')): o += circ(cx, cy, r_, 'none', stroke=c, sw=3, dash=d.replace('.1', '0'), cap='round', so=.7)
    return o
def rays(a, r0, r1, n=24): f = a.rad(('#FFD24A', .1, .85), ('#FF9A3A', 1, 0), cx=.5, cy=1, r=1); return ring(n, r0, path(f'M-2 0L{-r1*.055:.1f} {-r1}H{r1*.055:.1f}L2 0Z', a.lin(('#FF9A3A', 0, 0), ('#FFC24A', 1, .62))))
def scene():
    a = Art(400, 820); cx, cy = 200, 502; a.add(ground(a, cx, cy, 400, 820, 204))
    a.add(at(cx, cy, g('halo', circ(0, 0, 270, a.rad(('#FFC24A', 0, .75), ('#FF7A2E', .42, .3), ('#FF7A2E', 1, 0))))), at(cx, cy, g('rays', rays(a, 40, 210), circ(0, 0, 252, '#fff', fo=0))))
    a.add(rings(a, cx, cy, ((8, 86), (13, 146), (18, 206)))); a.add(at(cx, cy, g('pot', garbo_top(a, 43))), toran(a, 400, 8, 38)); a.save(OUT + 'scene.svg')
def cloth(a, w, h, b):   # an embroidered, mirrored border all round (stretches with the screen)
    pk, tq = '#C4127A', '#0B7F79'; o = path(f'M0 0H{w}V{h}H0ZM{b} {b}V{h-b}H{w-b}V{b}Z', tq, rule='evenodd') + path(f'M{b*.18} {b*.18}H{w-b*.18}V{h-b*.18}H{b*.18}ZM{b*.8} {b*.8}V{h-b*.8}H{w-b*.8}V{b*.8}Z', '#D31F34', rule='evenodd')
    n1, n2 = max(4, round((w - 2 * b) / (b * 1.18))), max(4, round((h - 2 * b) / (b * 1.18)))
    def unit(i): return at(0, 0, path(f'M0 {-b*.3}L{b*.44} 0L0 {b*.3}L{-b*.44} 0Z', '#FFC928' if i % 2 else '#FF8A3A') + (mirror(a, b * .13, '#fff') if i % 2 == 0 else ring(6, 0, petal(b * .2, b * .07, '#8E0F5C')) + circ(0, 0, b * .05, '#fff')))
    for i in range(n1): x = b + (w - 2 * b) * (i + .5) / n1; o += at(x, b * .5, unit(i)) + at(x, h - b * .5, unit(i))
    for i in range(n2): y = b + (h - 2 * b) * (i + .5) / n2; o += at(b * .5, y, unit(i), r=90) + at(w - b * .5, y, unit(i), r=90)
    for x in (b * .5, w - b * .5):
        for y in (b * .5, h - b * .5): o += at(x, y, rect(-b * .5, -b * .5, b, b, '#6A22B0') + ring(8, 0, petal(b * .44, b * .13, '#FFC928')) + mirror(a, b * .15, '#FF8A3A'))
    o += path(f'M{b} {b}H{w-b}V{h-b}H{b}Z', 'none', stroke='#FFC928', sw=2.4) + path(f'M{b+7} {b+7}H{w-b-7}V{h-b-7}H{b+7}Z', 'none', stroke='#FF9CC8', sw=2, dash='.1 7', cap='round'); return o
def cover(w, h, b, name, dn):
    a = Art(w, h); BG = '#7E0D55'; a.add(rect(0, 0, w, h, BG)); cp = a.clip(rect(b, b, w - 2 * b, h - 2 * b, '#000')); a.add(f'<g clip-path="{cp}">' + dn(a) + '</g>', cloth(a, w, h, b)); a.save(OUT + name)
    p = OUT + name; s = open(p, encoding='utf-8').read().replace('<svg ', '<svg preserveAspectRatio="none" ', 1); open(p, 'w', encoding='utf-8').write(s)
def tall(a): return at(200, 818, circ(0, 0, 210, a.rad(('#FFB04A', 0, .6), ('#FF7A2E', .5, .2), ('#FF7A2E', 1, 0)))) + at(48, 776, dancer(a, 1, 58), r=18) + at(352, 776, dancer(a, 2, 58), r=-18) + at(128, 800, dancer(a, 3, 40), r=8) + at(272, 800, dancer(a, 4, 40), r=-8) + at(200, 744, garbo_side(a, 78))
def big(a):
    o = ''
    for cx in (0, 1440): o += at(cx, 900, circ(0, 0, 620, a.rad(('#FFB04A', 0, .7), ('#FF7A2E', .5, .2), ('#FF7A2E', 1, 0)))) + at(cx, 900, f'<g transform="scale(1.62)">{rays(a, 40, 250, 30)}</g>') + ''.join(at(cx + r * math.cos(t), 900 + r * math.sin(t), dancer(a, i * 3 + j * 2, 52), r=math.degrees(t)) for j, (n, r) in enumerate(((9, 178), (15, 298), (21, 418))) for i in range(n) for t in [2 * math.pi * i / n + j * .22] if math.sin(t) < .3 and (math.cos(t) > -.2 if cx == 0 else math.cos(t) < .2)) + at(cx, 900, f'<g transform="scale(1.9)">{garbo_top(a, 46)}</g>')
    return o
scene(); cover(400, 820, 30, 'cover.svg', tall); cover(1440, 900, 40, 'wide.svg', big)
a = Art(250, 50); a.add(line('M6 25H244', '#FFC928', 1.6), *(at(x, 25, mirror(a, r)) for x, r in ((26, 6), (54, 8), (196, 8), (224, 6))), at(90, 25, dancer(a, 1, 17), r=90), at(160, 25, dancer(a, 2, 17), r=-90), at(125, 25, garbo_top(a, 17))); a.save(OUT + 'divider.svg')
