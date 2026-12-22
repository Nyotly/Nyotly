"""Grandparents' Day (grandparents-day-001): an old valve radio on a crochet cloth before a mustard knit; the dial turns, songs drift, the family photo lights up."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/grandparents-day-001/assets/')
M, ML, MD, BERRY, TEAL, CREAM = '#F5BE45', '#FACF6B', '#E5A62B', '#A3224C', '#17727A', '#FFF6E0'
# ── knitting: one stitch is a small V ──
def stitch(w, h, c, d=None): return path(f'M{w*.5} {h*1.12}C{w*.12} {h*.95} {-w*.02} {h*.4} {w*.08} 0C{w*.3} {-h*.05} {w*.5} {h*.35} {w*.5} {h*1.12}ZM{w*.5} {h*1.12}C{w*.88} {h*.95} {w*1.02} {h*.4} {w*.92} 0C{w*.7} {-h*.05} {w*.5} {h*.35} {w*.5} {h*1.12}Z', c)
def knit(a, W, H, w=15, h=12): return rect(0, 0, W, H, MD) + rect(0, 0, W, H, a.tile(w, h, stitch(w, h, M) + at(0, -h, stitch(w, h, M)) + line(f'M{w*.2} {h*.2}Q{w*.22} {h*.6} {w*.4} {h*.85}', ML, 1.4)))
HEART = ('.X.X.', 'XXXXX', 'XXXXX', '.XXX.', '..X..')
def band(a, W, w=8, h=7, base=CREAM, cs=(BERRY, TEAL)):   # a fair-isle strip, 9 rows
    n = int(W / w); S = {c: a.sym(stitch(w, h, c)) for c in (base, *cs, '#E08A1E')}; o = rect(0, 0, W, 9 * h, '#E2D2B0')
    for r in range(9):
        for i in range(n):
            k = i % 10; c = base
            if r in (0, 8): c = cs[1] if i % 2 else base
            elif 2 <= r <= 6 and k < 5 and HEART[r - 2][k] == 'X': c = cs[(i // 10) % 2]
            elif 2 <= r <= 6 and k == 7 and r in (3, 5) or (r == 4 and k in (6, 7, 8)): c = '#E08A1E'
            o += at(i * w, r * h, S[c])
    return o
# ── things ──
def wool(a, r=36, c=('#D8436E', '#A3224C', '#7A1436')):
    o = shadow(r * 1.05, r * .22, .3) + circ(0, -r, r, a.rad(c[0], c[1], cx=.38, cy=.3, r=.8)); cp = a._d(lambda i: f'<clipPath id="{i}"><circle cx="0" cy="{-r}" r="{r}"/></clipPath>')
    b = ''.join(line(f'M{-r*1.1} {-r+k*r*.2}Q0 {-r*1.75+k*r*.2} {r*1.1} {-r*.75+k*r*.2}', c[2] if k % 2 else '#F0809F', 1.7, o=.75) for k in range(-1, 4)) + ''.join(line(f'M{-r*.9+k*r*.2} {-r*2}Q{-r*.2+k*r*.2} {-r} {-r*1.1+k*r*.24} {-r*.2}', c[2] if k % 2 else '#F0809F', 1.7, o=.7) for k in range(0, 4)) + ''.join(line(f'M{r*(.2+.2*k)} {-r*2.05}Q{r*(.95+.1*k)} {-r*1.1} {r*(.1+.24*k)} 0', c[2] if k % 2 else '#F0809F', 1.7, o=.7) for k in range(3))
    return o + f'<g clip-path="{cp}">{b}</g>'
def needles(l=120): return ''.join(at(0, 0, rect(-2.4, -l, 4.8, l, '#E9C48C', 2) + rect(.4, -l, 1.4, l, '#B98448') + circ(0, -l, 6, TEAL) + circ(-1.6, -l - 1.8, 1.8, '#7FC9CC'), r=d) for d in (-24, 20))
def specs(c='#4A2413'):
    lens = lambda x: ell(x, 0, 24, 21, '#DFF4F5', o=.55) + ell(x, 0, 24, 21, 'none', stroke=c, sw=4.4) + line(f'M{x-13} -5q5 -8 12 -9', '#fff', 3, o=.9)
    return ell(0, 19, 62, 7, '#0A3A40', o=.3) + line('M-52 -8Q-66 -30 -44 -42M52 -8Q68 -26 60 -44', c, 4) + lens(-29) + lens(29) + line('M-7 -4Q0 -12 7 -4', c, 4.4)
def chai(): return ell(0, 4, 38, 9, '#0A3A40', o=.3) + ell(0, 0, 36, 9, '#fff') + ell(0, -1, 27, 6, '#E3D8C2') + path('M-22 -40H22C22 -14 14 -2 0 -2C-14 -2 -22 -14 -22 -40Z', '#fff') + path('M-21 -28H21L20 -22H-20Z', BERRY) + line('M22 -34q14 -2 11 10t-15 9', '#fff', 5) + ell(0, -40, 22, 5.4, '#F3E8D2') + ell(0, -39.4, 18, 3.8, '#B8692E')
def steam(): return line('M-7 -50q-7 -9 0 -18t0 -18M7 -52q-7 -9 0 -18t0 -16', '#fff', 3.4, o=.75)
def note(c, two=False): return (ell(-8, 9, 6.4, 4.8, c, t='rotate(-18 -8 9)') + ell(10, 5, 6.4, 4.8, c, t='rotate(-18 10 5)') + line('M-2.4 8V-15M15.6 4V-19', c, 2.8) + path('M-3.8 -16L17 -20.4V-13L-3.8 -8.6Z', c)) if two else ell(0, 10, 7, 5.2, c, t='rotate(-18 0 10)') + line('M6.2 8V-18', c, 2.8) + path('M5 -19C8 -10 18 -10 15 2C14 -5 9 -6 5 -7Z', c)
def radio(a):   # stands on (0,0), 286 wide, 176 high
    wd = a.lin('#C97A41', '#A65A2A', '#7E3E1B'); o = ell(0, 3, 158, 13, '#0A3A40', o=.35)
    o += ''.join(rect(x, -10, 26, 12, '#4A2413', 4) for x in (-122, 96)) + path('M-143 -28V-132Q-143 -176 -99 -176H99Q143 -176 143 -132V-28Q143 -8 123 -8H-123Q-143 -8 -143 -28Z', wd) + path('M-136 -130Q-136 -170 -98 -170H98Q136 -170 136 -130', stroke='#EDB07C', sw=2.4, so=.8)
    o += ''.join(line(f'M{x} {y}q{l*.5} {b} {l} 0', '#6E3315', 1.2, o=.4) for x, y, l, b in ((-120, -166, 90, -4), (-30, -164, 120, 4), (-136, -24, 80, 4), (30, -18, 90, -3), (-60, -14, 70, 3)))
    o += path('M-128 -34V-126Q-128 -158 -96 -158H96Q128 -158 128 -126V-34Q128 -22 116 -22H-116Q-128 -22 -128 -34Z', '#FFF3D6')
    # speaker cloth
    cloth = a.tile(6, 6, rect(0, 0, 6, 6, '#C98B3C') + rect(0, 0, 3, 3, '#E2AC5C') + rect(3, 3, 3, 3, '#A86C26')); o += path('M-118 -40V-122Q-118 -148 -92 -148H-6V-32H-110Q-118 -32 -118 -40Z', cloth) + ''.join(rect(-104 + i * 18, -148 + (5 if not i else 0), 5, 116 - (5 if not i else 0), '#8A4A20', 2) for i in range(6)) + path('M-118 -40V-122Q-118 -148 -92 -148H-6V-32H-110Q-118 -32 -118 -40Z', 'none', stroke='#7E3E1B', sw=3) + g('puls', circ(-62, -90, 22, '#FFF3D6') + circ(-62, -90, 17, BERRY) + at(-64, -89, note('#FFF3D6'), s=.78))
    # dial glass
    o += path('M8 -148H92Q118 -148 118 -122V-92H8Z', '#3B2418') + g('dial', path('M12 -144H91Q114 -144 114 -121V-96H12Z', a.lin('#FFF3B8', '#FFC94A')))
    ticks = lambda c: ''.join(line(f'M{20+i*7.2:.1f} -122V{-113 if i%3 else -108}', c, 1.5) for i in range(13)) + line('M18 -122H108', c, 1.5) + line('M20 -102H50M58 -102H74M82 -102H106', c, 2.4, o=.7) + ''.join(f'<text x="{23+i*19.6:.1f}" y="-128" font-family="Albert Sans,Arial,sans-serif" font-weight="700" font-size="9.6" text-anchor="middle" fill="{c}">{t}</text>' for i, t in enumerate((55, 70, 90, 120, 160)))
    o += g('dim', ticks('#D9A868')) + g('lit', ticks('#5A2A10')) + g('needle', rect(28, -141, 3, 43, '#E3342F', 1.5)) + path('M16 -141H60L38 -98H16Z', '#fff', o=.14)
    knob = lambda r: circ(1.5, 3, r + 1, '#4A2413', o=.35) + circ(0, 0, r, a.lin('#8E4A20', '#4A2413')) + ''.join(at(0, 0, rect(-1.2, -r, 2.4, r * .26, '#D9A05C', 1), r=i * 30) for i in range(12)) + circ(0, 0, r * .62, a.lin('#F0B774', '#B06A34')) + line(f'M0 {-r*.52}V{-r*.12}', '#4A2413', 3)
    o += at(36, -58, g('kn2', knob(15))) + at(88, -58, g('knob', circ(0, 0, 25, '#fff', fo=0) + knob(23)))
    return o
def face(x, y, r, c): return ell(x, y, r * .86, r, c) + ell(x - r * .86, y + r * .08, r * .16, r * .22, c) + ell(x + r * .86, y + r * .08, r * .16, r * .22, c)
def feat(x, y, r, ink='#5A2A1E', ch='#E88A72'): return ''.join(line(f'M{x+s*r*.36-r*.14} {y}q{r*.14} {-r*.16} {r*.28} 0', ink, 1.9) + circ(x + s * r * .5, y + r * .34, r * .15, ch, o=.55) for s in (-1, 1)) + line(f'M{x-r*.26} {y+r*.42}q{r*.26} {r*.28} {r*.52} 0', ink, 2)
def family(a):   # portrait 150 x 168, centred: Dadi, Dada and a grandchild
    sk = ('#D99A6C', '#C98858', '#E0A578'); o = rect(-75, -84, 150, 168, a.lin('#BFE6E2', '#E9F6E6'))
    o += ''.join(ell(x, y, 5, 3, c, t=f'rotate({d} {x} {y})') for x, y, d, c in ((-62, -70, 30, '#5AA874'), (-54, -76, 70, '#3E8E5C'), (-66, -58, -10, '#3E8E5C'), (62, -74, -30, '#5AA874'), (68, -62, 20, '#3E8E5C'), (54, -78, -60, '#3E8E5C')))
    # Dada: kurta and waistcoat
    o += path('M4 84C4 38 14 26 38 24C64 26 76 38 78 84Z', '#fff') + path('M8 84C8 42 16 30 28 27L36 50V84ZM76 84C76 42 66 30 50 27L42 50V84Z', '#24457F') + line('M39 34V84', '#D9DEE8', 1.6) + ''.join(circ(39, y, 1.5, '#8A93A8') for y in (42, 54, 66)) + rect(31, 12, 15, 18, sk[1], 4)
    o += path('M18 -14C12 -40 26 -52 39 -52C54 -52 66 -40 60 -14Z', '#EDEFF2') + face(39, -10, 22, sk[1]) + path('M19 -14C18 -34 30 -40 40 -39C52 -38 60 -32 59 -14C55 -24 48 -29 38 -28C28 -28 22 -24 19 -14Z', '#EDEFF2') + feat(39, -9, 22) + path('M27 1Q33 -5 39 -1Q45 -5 51 1Q45 5 39 2Q33 5 27 1Z', '#F7F8FA', stroke='#C6CBD4', sw=.7) + ''.join(circ(39 + s * 8.6, -9.5, 7.2, 'none', stroke='#3B2A26', sw=1.7) for s in (-1, 1)) + line('M37.4 -10h3.2', '#3B2A26', 1.7) + line('M28 -20q4 -3 8 -1M42 -21q4 -2 8 1', '#DDE0E6', 2.2)
    # Dadi: sari with a gold border, grey bun
    o += circ(-37, -45, 12, '#D5D8DE') + path('M-76 84C-76 40 -62 28 -38 27C-14 28 -2 40 0 84Z', BERRY) + rect(-45, 12, 15, 18, sk[0], 4) + path('M-48 27Q-38 38 -28 27L-22 30Q-36 48 -54 30Z', '#F0A93A') + path('M-24 28C-44 44 -62 58 -66 84H-46C-42 62 -28 46 -13 35Z', '#C43A66') + line('M-24 28C-44 44 -62 58 -66 84M-13 35C-28 46 -42 62 -46 84', '#FFC94A', 2.6)
    o += path('M-59 -8C-64 -36 -50 -46 -38 -46C-24 -46 -12 -36 -17 -8Z', '#D5D8DE') + face(-38, -9, 21, sk[0]) + path('M-38 -33C-52 -32 -58 -22 -58 -8C-52 -14 -42 -20 -38 -30C-34 -20 -24 -14 -18 -8C-18 -22 -24 -32 -38 -33Z', '#E4E6EA') + feat(-38, -8, 21) + circ(-38, -19, 2, '#C3272B') + ''.join(circ(-38 + s * 19.6, 0, 2, '#FFC94A') for s in (-1, 1)) + ''.join(circ(*(-38 + pt(15, d)[0], 26 + pt(8, d)[1]), 1.4, '#FFC94A') for d in range(20, 170, 18))
    # the grandchild in front
    o += ''.join(path(f'M{s*13} 22C{s*28} 22 {s*30} 40 {s*22} 50C{s*17} 44 {s*13} 36 {s*13} 22Z', '#2E1A16') + circ(s * 17, 25, 4, '#FFC94A') for s in (-1, 1)) + path('M-26 84C-26 62 -14 54 0 53C14 54 26 62 26 84Z', '#fff') + path('M-15 84V60L-8 56V70H8V56L15 60V84Z', TEAL) + rect(-5, 44, 10, 13, sk[2], 3) + circ(0, 24, 20, '#2E1A16') + face(0, 29, 18, sk[2]) + path('M-17 26C-16 10 -6 8 0 8C8 8 16 10 17 26C10 22 4 18 1 11C-2 18 -10 22 -17 26Z', '#2E1A16') + feat(0, 30, 18)
    return o
def frame(a, lit=False):   # 190 x 208, centred
    fr = a.lin('#D8894E', '#9A5024', a=30); o = rect(-91, -98, 190, 210, '#6B3A08', 12, o=.3) + rect(-95, -104, 190, 208, fr, 12) + rect(-89, -98, 178, 196, 'none', 9, stroke='#F0B983', sw=2) + rect(-82, -91, 164, 182, '#FFF8E8', 4) + family(a)
    return o + ('' if lit else g('shade', rect(-75, -84, 150, 168, '#2A2348', o=.62))) + path('M-75 -84H-20L-60 84H-75Z', '#fff', o=.13)
def cloth_table(a, y, W, H):   # teal cloth with a crochet edge along the back
    o = rect(0, y, W, H - y, a.lin('#1F858D', '#125E66')) + rect(0, y - 1, W, 5, '#0D4C53', o=.5)
    dots = a.sym(ring(6, 7, circ(0, 0, 2.7, CREAM)) + circ(0, 0, 2.4, CREAM)); return o + ''.join(at(x, yy, dots, s=.8 + (yy - y) / 260, sx=1) for r_, yy in enumerate((y + 24, y + 66, y + 116, y + 174)) for x in range(-10 + 34 * (r_ % 2), int(W) + 20, 68)).replace('<use', '<use opacity=".28"')
def scene(a):
    a.add(knit(a, 400, 820), rect(0, 0, 400, 820, a.rad(('#fff', 0, .22), ('#fff', .6, 0), ('#B5700F', 1, .28), cy=.4, r=.75)))
    a.add(line('M160 226L200 192L240 226', '#7E3E1B', 2.6), circ(200, 191, 5, '#7E3E1B'), g('halo', at(200, 326, glow(a, 186, '#FFFBE2', .95))), at(200, 326, frame(a)))
    a.add(cloth_table(a, 612, 400, 820), at(196, 628, radio(a)))
    for i, (x, y, c, two, s) in enumerate(((66, 408, BERRY, True, 1.15), (50, 326, TEAL, False, 1.1), (76, 250, '#8A3A10', True, .95), (334, 414, TEAL, False, 1.15), (352, 336, BERRY, True, 1.1), (326, 254, '#8A3A10', False, 1))): a.add(g(f'nt{" r" if x > 200 else ""}', at(x, y, note(c, two), s=s), st=f'--i:{i%3 + (.5 if x > 200 else 0)}'))
    a.add(line('M312 700C270 716 262 690 232 704S196 738 168 724', '#7A1436', 5, o=.35), line('M312 697C270 713 262 687 232 701S196 735 168 721', '#D8436E', 3.6), at(330, 700, needles(104)), at(326, 712, wool(a, 37)), at(92, 690, specs(), s=1.05, r=-5))
def cover(a):
    a.add(knit(a, 400, 400), at(200, 190, glow(a, 200, '#FFFBE2', .95)), *(at(x, y, note(c, t), s=s) for x, y, c, t, s in ((32, 116, BERRY, True, 1.15), (36, 214, TEAL, False, 1.15), (366, 104, TEAL, False, 1.15), (362, 196, BERRY, True, 1.05))))
    a.add(at(0, 34, bunting(a, 400, 0, 9, 13, (BERRY, CREAM, TEAL, '#E9682C'))))
    cp = a._d(lambda i: f'<clipPath id="{i}"><path d="M0 360H400V458' + ''.join('a20 18 0 0 1 -40 0' for _ in range(10)) + 'Z"/></clipPath>')
    a.add(f'<g clip-path="{cp}">' + cloth_table(a, 372, 400, 480) + '</g>', path('M400 458' + ''.join('a20 18 0 0 1 -40 0' for _ in range(10)), stroke=CREAM, sw=4.5), *(circ(x * 40 + 20, 463, 3.6, CREAM) for x in range(10)), rect(0, 452, 400, 4, CREAM), at(200, 236, frame(a, True), s=1.36), at(66, 420, chai(), s=1.15), g('st', at(66, 420, steam(), s=1.15)), at(338, 398, needles(110)), at(334, 424, wool(a, 40)), at(204, 420, specs(), s=.9, r=4))
for n, f, h in (('scene', scene, 820), ('cover', cover, 480)): a = Art(400, h); f(a); a.save(OUT + n + '.svg')
a = Art(400, 63); a.add(band(a, 400)); a.save(OUT + 'band.svg')
a = Art(240, 40); a.add(line('M4 20H88Q100 20 104 24M236 20H152Q140 20 136 24', BERRY, 3), *(at(x, 20, stitch(10, 9, c)) for x, c in ((30, TEAL), (52, BERRY), (178, BERRY), (200, TEAL))), at(120, 37, needles(34), s=1), at(120, 38, wool(a, 15))); a.save(OUT + 'divider.svg')
a = Art(30, 24); a.add(knit(a, 30, 24)); a.save(OUT + 'knit.svg')
