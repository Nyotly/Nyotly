"""School annual day (school-annual-day-001): a paper theatre. Pull the rope, the paper curtain goes up, the children's cut-out set pops into place."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/school-annual-day-001/assets/')
RED, COB, SUN, SKY, LEAF, PINK = '#DE3B34', '#1E4FA8', '#FFC52E', '#BDE6F8', '#4BAA5B', '#F27CA2'
def cut(d, f, dx=2.5, dy=4, e=1.4, o=.24):   # one piece of cut paper: soft shadow, white paper edge
    return path(d, '#0E2A55', o=o, t=f'translate({dx} {dy})') + path(d, f, stroke='#fff', sw=e, join='round')
def C(x, y, r): return f'M{x-r} {y}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0Z'
def face(y=-88, s=1): return ''.join(circ(x * 5 * s, y, 1.5 * s, '#3A2018') + circ(x * 8 * s, y + 4.5 * s, 2.3 * s, '#F0708A', o=.55) for x in (-1, 1)) + line(f'M{-3.6*s} {y+4*s}q{3.6*s} {4*s} {7.2*s} 0', '#3A2018', 1.3)
def doll(k):   # a paper child in costume, feet at (0,0), hands meet the neighbour's at x = +-33
    sk = ('#C98A5E', '#A86B43', '#D9A077', '#B87A4E', '#8F5836')[k]; o = ''
    if k == 4: o += ''.join(cut(f'M{s*4} -62C{s*16} -100 {s*46} -92 {s*36} -66C{s*50} -58 {s*36} -28 {s*18} -36C{s*8} -40 {s*4} -52 {s*4} -62Z', '#7C5CC4') + circ(s * 28, -72, 5, SUN) + circ(s * 26, -48, 4, PINK) for s in (-1, 1))
    o += ''.join(cut(f'M{x-4} -30H{x+4}V-3H{x-4}Z', sk, 1.5, 2, .8) + cut(f'M{x-6} -5h11q3 5-1 6h-10Z', '#3A2A4E', 1, 1.5, .8) for x in (-8, 8))
    arm = ('#F2B632', '#fff', SUN, '#1D8F86', '#3E9BD6')[k]
    o += ''.join(cut(f'M{s*8} -66L{s*33} -56L{s*31} -49L{s*8} -56Z', arm, 1.5, 2.5, 1) + circ(s * 32, -52, 4, sk) for s in (-1, 1))
    if k == 0: o += cut('M-10 -68H10L13 -48L28 -14Q0 -6-28 -14L-13 -48Z', PINK) + line('M-26 -18Q0 -10 26 -18M-14 -48H14', SUN, 2.4) + ''.join(circ(x, -30 + abs(x) * .12, 2, '#fff') for x in (-15, -5, 5, 15)) + path('M8 -68L-13 -46L-9 -42L12 -62Z', '#F2B632')
    if k == 1: o += cut('M-11 -69H11L18 -24H-18Z', '#fff') + line('M0 -68V-40', '#E4572E', 1.8) + ''.join(circ(0, y, 1.4, '#E4572E') for y in (-62, -55, -48)) + path('M-11 -69L-17 -30L-11 -30L-6 -69Z', '#E4572E') + path('M11 -69L17 -30L11 -30L6 -69Z', '#E4572E')
    if k == 2: o += cut('M-10 -68H10L22 -22Q0 -16-22 -22Z', '#2C6FD1') + ''.join(at(x, y, star5(4, SUN)) for x, y in ((-8, -32), (7, -40), (12, -28), (-2, -54)))
    if k == 3: o += cut('M-10 -68H10L14 -46L24 -20L12 -12L0 -20L-12 -12L-24 -20L-14 -46Z', '#1D8F86') + ''.join(line(f'M0 -46L{x} -17', '#F6C64A', 1.6) for x in (-16, -8, 0, 8, 16)) + line('M-14 -46H14M-10 -66L8 -48', '#E4405F', 3.4)
    if k == 4: o += cut('M-10 -68H10L17 -22H-17Z', '#3E9BD6') + ''.join(rect(-13 + abs(i - 1) * -1, -60 + i * 13, 26 + i * 2, 5, SUN) for i in range(3))
    hd = cut(C(0, -87, 15), sk, 1.5, 3)
    if k == 0: o += ''.join(line(f'M{s*13} -86q{s*9} 10 {s*5} 24', '#2A1A1A', 5) + circ(s * 18, -61, 3.2, SUN) for s in (-1, 1)) + hd + path('M-15 -88A15 15 0 0 1 15 -88Q8 -98 0 -99Q-8 -98-15 -88Z', '#2A1A1A') + circ(0, -95, 1.8, SUN)
    if k == 1: o += hd + cut('M-17 -91Q-20 -108-2 -107Q18 -110 17 -91Q0 -99-17 -91Z', '#F29A1C', 1, 2) + line('M-15 -95Q0 -108 15 -99M-12 -101Q2 -109 14 -104', '#C9560C', 1.4) + cut('M2 -104q2 -14 10 -13q0 9-6 14Z', '#E4405F', 1, 1.5)
    if k == 2: o += at(0, -87, path('M' + 'L'.join('%.1f %.1f' % pt(29 if i % 2 == 0 else 17, -90 + i * 36) for i in range(10)) + 'Z', '#0E2A55', o=.24, t='translate(2 4)') + path('M' + 'L'.join('%.1f %.1f' % pt(29 if i % 2 == 0 else 17, -90 + i * 36) for i in range(10)) + 'Z', SUN, stroke='#fff', sw=1.6, join='round')) + circ(0, -87, 13, sk) + path('M-13 -88A13 13 0 0 1 13 -88Q6 -96 0 -96Q-6 -96-13 -88Z', '#2A1A1A')
    if k == 3: o += circ(0, -105, 7, '#2A1A1A') + ''.join(circ(*pt(8.5, 180 + i * 30), 2.6, '#fff', t='translate(0 -105)') for i in range(7)) + hd + path('M-15 -88A15 15 0 0 1 15 -88Q6 -96 0 -101Q-6 -96-15 -88Z', '#2A1A1A') + line('M0 -101V-93', SUN, 1.8) + circ(0, -92, 1.8, SUN)
    if k == 4: o += hd + path('M-15 -87A15 15 0 0 1 15 -87Q10 -97 2 -95Q-8 -99-15 -87Z', '#2A1A1A') + ''.join(line(f'M{s*4} -101q{s*3} -12 {s*10} -13', '#3A2A4E', 1.8) + circ(s * 14, -114, 2.6, PINK) for s in (-1, 1))
    return at(0, 0, o) + (circ(0, -91, 1.3, '#C3272B') if k in (0, 3) else '') + face(-87)
def dolls(a, x, y, s=1): return at(x, y, ''.join(at((i - 2) * 64, 0, doll(i)) for i in range(5)), s=s)
def sunface(a, r=46): return ring(12, r * .9, cut(f'M{-r*.2} 0L0 {-r*.52}L{r*.2} 0Z', '#FF9A2E', 1.5, 3), 0, 90) + cut(C(0, 0, r), SUN) + circ(0, 0, r * .84, 'none', stroke='#FFE28A', sw=2, dash='3 4') + face(-4, 2)
def paper_cloud(w=80, f='#fff'): return cut(f'M{-w*.4} {w*.14}C{-w*.62} {w*.1} {-w*.52} {-w*.16} {-w*.32} {-w*.12}C{-w*.28} {-w*.34} {w*.04} {-w*.36} {w*.08} {-w*.16}C{w*.26} {-w*.28} {w*.42} {-w*.1} {w*.34} 0C{w*.52} 0 {w*.5} {w*.16} {w*.36} {w*.14}Z', f, 2.5, 5) + line(f'M{-w*.3} {w*.05}q{w*.1} {-w*.08} {w*.2} 0t{w*.2} 0', SKY, 2)
def paper_tree(k): return cut('M-4 0V-30H4V0Z', '#A5673F') + cut('M-16 0Q0 -9 16 0Z', '#C98A5E') + (cut('M0 -108L26 -66H14L32 -28H-32L-14 -66H-26Z', '#2F8F58') + line('M0 -100V-34', '#8FD08F', 1.4, dash='4 4') if k else cut(C(0, -56, 31), '#6CC067') + line('M0 -78V-30M0 -52L-14 -64M0 -46L15 -58', '#2F8F58', 2))
def hill(y, amp, f, seed=0, w=400, k=3): return cut(hills_d(w, y, amp, k, seed), f, 0, -5, 1.6, .16)
def hills_d(w, y, amp, k, seed): return f'M-10 {y}' + ''.join(f'Q{w*(i+.5)/k:.1f} {y-amp*(1 if (i+seed)%2 else .4):.1f} {w*(i+1)/k+(10 if i==k-1 else 0):.1f} {y}' for i in range(k)) + 'V900H-10Z'
def rainbow(x, y, r): return ''.join(at(x, y, path(f'M{-q} 0A{q} {q} 0 0 1 {q} 0H{q-13}A{q-13} {q-13} 0 0 0 {-q+13} 0Z', '#0E2A55', o=.14, t='translate(2 4)') + path(f'M{-q} 0A{q} {q} 0 0 1 {q} 0H{q-14}A{q-14} {q-14} 0 0 0 {-q+14} 0Z', c, stroke='#fff', sw=1.2)) for q, c in ((r, RED), (r - 14, '#FF9A2E'), (r - 28, SUN), (r - 42, LEAF), (r - 56, '#3E9BD6')))
def backdrop(a, y0, y1): return rect(0, y0, 400, y1 - y0, '#8ED0F0') + ''.join(path(f'M-10 {y0+i*46+30}' + ''.join(f'q25 {-26 if (j+i)%2 else 22} 52 0' for j in range(8)) + f'V{y1}H-10Z', c, stroke='#fff', sw=1, so=.7) for i, c in enumerate(('#A3DAF4', SKY, '#D3EFFB', '#E6F7FD')))
def scallops(x0, x1, y, n, d, f, top): w = (x1 - x0) / n; return cut(f'M{x0} {top}H{x1}V{y}' + ''.join(f'a{w/2} {d} 0 0 1 {-w} 0' for _ in range(n)) + 'Z', f, 0, 6, 1.6, .28)
def beam(a, x, y, tx, ty, w): return path(f'M{x-6} {y}L{tx-w} {ty}H{tx+w}L{x+6} {y}Z', a.lin(('#FFF6C8', 0, .5), ('#FFF6C8', 1, .04)))
def grain(a): return a.tile(60, 60, ''.join(line(f'M{a.rng.uniform(2,54):.0f} {a.rng.uniform(2,54):.0f}l{a.rng.uniform(-5,5):.0f} {a.rng.uniform(-3,3):.0f}', c, .7, o=.16) for c in ('#fff', '#0E2A55') * 9))
def scene(a):
    op = a.clip(rect(44, 226, 312, 420, '#fff'))
    board = a.lin('#D9A06A', '#B97A45'); s = backdrop(a, 226, 600)
    s += g('p-rain', rainbow(218, 512, 138)) + g('p-sun', at(116, 344, sunface(a, 36)))
    s += g('p-cl c1', line('M286 200V330', '#fff', 1.4) + at(286, 344, paper_cloud(86))) + g('p-cl c2', line('M206 200V280', '#fff', 1.4) + at(206, 292, paper_cloud(58)))
    s += g('p-hill h1', hill(520, 74, '#8CCB6A', 0)) + g('p-tree t1', at(84, 548, paper_tree(1), s=.95)) + g('p-tree t2', at(322, 552, paper_tree(0), s=1.1)) + g('p-hill h2', hill(556, 44, LEAF, 1))
    s += rect(40, 582, 320, 70, board) + ''.join(line(f'M{200+x*.86} 582L{200+x*1.12} 650', '#96602F', 1.2, o=.6) for x in range(-180, 181, 30)) + rect(40, 582, 320, 6, '#7A4A22', o=.35)
    s += g('p-doll', ell(200, 632, 152, 7, '#3A2018', o=.28) + dolls(a, 200, 632, .85))
    s += g('p-beam', beam(a, 66, 226, 136, 640, 66), beam(a, 334, 226, 264, 640, 66))
    fw = 312 / 8; cur = ''.join(rect(44 + i * fw, 190, fw + .5, 446, a.lin('#A81F25', RED, '#F05A4C', RED, '#A81F25', a=0)) for i in range(8)) + rect(44, 190, 312, 446, grain(a))
    cur += ''.join(path(f'M{44+i*fw} 612h{fw}v24q{-fw/2} 16 {-fw} 0Z', SUN, stroke='#fff', sw=1.2) + circ(44 + (i + .5) * fw, 622, 4, RED) for i in range(8)) + ''.join(at(44 + (i + .5) * fw, 330 + 90 * j + (45 if i % 2 else 0), star5(7, '#FF8A72')) for i in range(8) for j in range(3))
    s += g('curt', cur)
    a.add(rect(0, 0, 400, 820, '#153B82'), f'<g clip-path="{op}">{s}</g>')
    # rope, in front of the curtain
    a.add(g('rope', line('M314 60V452', '#0E2A55', 7, o=.22, t='translate(4 5)'), line('M314 60V452', '#FFF1C4', 7), line('M314 60V452', '#E0A93A', 7, dash='1.6 8'), cut(C(314, 458, 11), '#3E9BD6', 3, 5), cut('M304 466H324L331 512H297Z', SUN, 3, 5), line(''.join(f'M{306+i*4} 470L{302+i*6} 510' for i in range(5)), '#D98A1C', 1.4), rect(302, 464, 24, 6, '#fff', 3)))
    # proscenium
    for x in (0, 356):
        a.add(cut(f'M{x-4} 226H{x+48}V660H{x-4}Z', SUN, 0, 6), *(rect(x + 5 + i * 12, 232, 5, 420, '#FFDB70') for i in range(3)), *(at(x + 22, 300 + i * 90, cut(C(0, 0, 13), '#fff', 1, 2) + star5(9, RED)) for i in range(4)))
    a.add(scallops(30, 370, 236, 10, 20, RED, 190), scallops(18, 382, 214, 13, 14, '#fff', 180), rect(0, 0, 400, 214, a.lin('#2E66C9', COB)), rect(0, 0, 400, 214, grain(a)))
    a.add(cut('M-10 -10H410V34Q200 74-10 34Z', '#173E8C', 0, 5, 1.4), bunting(a, 400, 26, 15, 13, (SUN, RED, '#fff', '#5CC3EE', PINK)))
    a.add(*(at(x, y, star5(r, SUN if i % 2 else '#7DB3F2')) for i, (x, y, r) in enumerate(((34, 96, 7), (366, 100, 6), (26, 186, 5), (374, 186, 7)))))
    a.add(cut('M-10 206H410V222H-10Z', SUN, 0, 5))
    # apron with footlights, and the first row of parents
    a.add(cut('M-10 640H410V672H-10Z', '#8A4F26', 0, 5), scallops(-10, 410, 690, 14, 14, RED, 672), *(at(44 + i * 52, 660, path('M-13 6A13 13 0 0 1 13 6Z', '#fff') + g('p-foot', at(0, 0, glow(a, 26, '#FFE78A', .9))) + path('M-8 6A8 8 0 0 1 8 6Z', SUN)) for i in range(7)))
    a.add(rect(0, 704, 400, 120, a.lin('#14387C', '#0C2453')))
    for row, y, c in ((0, 742, '#1B459A'), (1, 782, '#0F2D66')):   # parents seen from behind
        for i in range(8):
            x, r, h = -4 + i * 58 + row * 28, 17 + (i * 7 + row) % 3, (i * 3 + row) % 4
            a.add(at(x, y, path(f'M-27 90V34Q-26 20 0 19Q26 20 27 34V90Z', c, stroke='#2C5DB8', sw=.8) + (circ(0, -r - 3, 7, c, stroke='#2C5DB8', sw=.8) if h == 1 else '') + (path(f'M{-r} 0V26Q0 34 {r} 26V0Z', c) if h == 3 else '') + circ(0, 0, r, c, stroke='#2C5DB8', sw=.8) + (path(f'M{-r-2} -1Q{-r} {-r*1.4} 0 {-r*1.4}Q{r} {-r*1.4} {r+2} -1Q0 -12 {-r-2} -1Z', '#2C5DB8') if h == 2 else '')))
def cover(a):
    a.add(backdrop(a, 0, 480), rainbow(222, 344, 168), at(84, 142, sunface(a, 44)))
    a.add(line('M300 0V120M184 0V74', '#fff', 1.4), at(300, 134, paper_cloud(110)), at(184, 88, paper_cloud(70)), line('M362 0V206', '#fff', 1.2), at(362, 216, star5(15, SUN)), line('M30 0V230', '#fff', 1.2), at(30, 240, star5(12, PINK)))
    a.add(hill(352, 84, '#8CCB6A', 0), at(52, 392, paper_tree(1), s=1.35), at(352, 396, paper_tree(0), s=1.5), hill(398, 46, LEAF, 1), rect(0, 424, 400, 60, a.lin('#D9A06A', '#B97A45')), *(line(f'M{200+x*.86} 424L{200+x*1.2} 482', '#96602F', 1.2, o=.6) for x in range(-240, 241, 34)))
    a.add(ell(200, 462, 176, 8, '#3A2018', o=.28), dolls(a, 200, 462, 1.1), scallops(-10, 410, 22, 11, 20, RED, -10), scallops(-10, 410, 8, 15, 12, '#fff', -20), rect(-10, -10, 420, 20, SUN), rect(0, 0, 400, 480, grain(a)))
for n, f, h in (('scene', scene, 820), ('cover', cover, 480)): a = Art(400, h); f(a); a.save(OUT + n + '.svg')
a = Art(240, 44); a.add(line('M8 22H86M154 22H232', '#1E4FA8', 2, dash='6 6'), at(120, 23, sunface(a, 13)), *(at(x, 22, star5(6, c)) for x, c in ((46, RED), (194, LEAF)))); a.save(OUT + 'divider.svg')
