"""Buddha Purnima (buddha-purnima-001): the Vaishakha full moon rises behind a stupa, seen from under a Bodhi tree with its empty seat; lotus lamps drift out."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/buddha-purnima-001/assets/')
BLADE = 'M0 0C-3-4-10-6-15-2C-23 5-20 18-12 27C-7 32-3 37-1.5 43Q-.5 50 .6 58Q1.300 50 2.200 43C4 37 8 32 12.500 27C20 18 23 5 15-2C10-6 3-4 0 0Z'.replace('.500', '.5').replace('.300', '.3').replace('.200', '.2')
def peepal(c, c2, vein, o=1):   # a Bodhi leaf hanging from (0,0): heart shape with the long drip tip
    return line('M0-15Q2-7 0 0', vein, 1.3) + path(BLADE, c, o=o if o != 1 else None) + path('M0 0C3-4 10-6 15-2C23 5 20 18 12.5 27C8 32 4 37 2.2 43Q1.3 50 .6 58Q0 30 0 0Z', c2, o=.55) + line('M0 0Q.4 26 .5 50M0 5Q-8 5-15 3M0 11Q-9 12-16 13M0 18Q-7 20-12 24M0 5Q8 5 15 3M0 11Q9 12 16 13M0 18Q7 20 12 24', vein, .7, o=.7)
def bez(p, t): a, b, c, d = p; u = 1 - t; return tuple(u**3 * a[i] + 3*u*u*t * b[i] + 3*u*t*t * c[i] + t**3 * d[i] for i in (0, 1))
def limb(p, w0, w1, f, n=18):   # a branch that gets thinner
    L, Rr = [], []
    for i in range(n + 1):
        t = i / n; x, y = bez(p, t); x2, y2 = bez(p, min(1, t + .01)); x1, y1 = bez(p, max(0, t - .01)); d = math.hypot(x2 - x1, y2 - y1) or 1; nx, ny = -(y2 - y1) / d, (x2 - x1) / d; w = (w0 + (w1 - w0) * t) / 2; L.append((x + nx * w, y + ny * w)); Rr.append((x - nx * w, y - ny * w))
    return path('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in L + Rr[::-1]) + 'Z', f)
def moon(a, r):
    q = random.Random(4); return circ(0, 0, r, a.rad(('#FFFEF6', 0), ('#FBF1D2', .7), ('#EAD9A8', 1), cx=.42, cy=.4, r=.65)) + ''.join(ell(x * r, y * r, w * r, h * r, '#D9C795', o=.32) for x, y, w, h in ((-.3, -.32, .26, .2), (-.02, -.44, .16, .12), (.3, -.12, .2, .24), (-.42, .1, .16, .2), (.12, .34, .28, .16), (.46, .3, .1, .12), (-.12, .02, .12, .09))) + ''.join(circ(q.uniform(-.6, .6) * r, q.uniform(-.6, .7) * r, q.uniform(.015, .04) * r, '#FFFDF0', o=.8) for _ in range(12))
def stupa(a, w=200):   # after Sanchi: dome on a drum, stone railing, harmika with three parasols, one torana; stands on (0,0)
    u = w / 200; st = a.lin('#5E7189', '#C9D2D8', '#8596A9', '#43546C', a=0); lt, dk = '#DDE3E4', '#3B4B63'; rl = a.sym(rect(0, -15, 2.6, 15, '#A9B6C3') + ''.join(ell(4.3, -y, 2.4, 1.5, '#A9B6C3') for y in (4, 8, 12)))
    o = path('M-84-30C-86-84-46-116 0-116C46-116 86-84 84-30Z', st) + ''.join(path(f'M{-84*k:.1f} {-y0}Q0 {-y0+7} {84*k:.1f} {-y0}', 'none', stroke=dk, sw=.6, so=.35) for k, y0 in ((.985, 46), (.955, 62), (.87, 80), (.68, 98)))
    o += rect(-92, -32, 184, 20, a.lin('#6E8098', '#B9C5CE', '#74869C', '#4A5B73', a=0)) + ''.join(at(-92 + i * 7.1, -30, rl, s=.9) for i in range(26)) + rect(-93, -45, 187, 2.6, lt, 1)
    o += rect(-17, -131, 34, 16, a.lin('#8E9FB1', '#DDE3E4', '#6E8098', a=0)) + ''.join(line(f'M{-15+i*6}-130V-116', dk, .9, o=.6) for i in range(6)) + rect(-19, -133, 38, 3, lt, 1) + rect(-1.4, -166, 2.8, 34, lt) + ''.join(path(f'M{-r} {y}Q0 {y-9} {r} {y}Q0 {y+4} {-r} {y}Z', a.lin('#EDE9D6', '#9AA9B8')) for r, y in ((19, -140), (14, -150), (9, -160))) + circ(0, -168, 2.4, '#F2DFA8')
    o += rect(-100, -15, 200, 15, '#5B6D86', o=.65) + ''.join(at(-100 + i * 6.6, 0, rl) for i in range(31) if abs(-100 + i * 6.6 + 1) > 20) + ''.join(rect(x, -17, 80, 2.8, lt, 1) for x in (-100, 20))
    t = a.lin('#8C9CAF', '#EFF0EA', '#8C9CAF', a=0); o += ''.join(rect(s * 17 - 3.5, -56, 7, 56, t) for s in (-1, 1)) + ''.join(path(f'M-29 {y+1}Q-30 {y-5}-25 {y-4}Q0 {y-9} 25 {y-4}Q30 {y-5} 29 {y+1}Q0 {y-3} -29 {y+1}Z', t, stroke=dk, sw=.4) for y in (-42, -52, -62)) + ''.join(rect(x, y, 2, 8, lt) for x in (-8, -1, 6) for y in (-51, -61)) + circ(0, -73, 4.6, 'none', stroke=lt, sw=1.5) + at(0, -73, ring(8, 0, line('M0 0V-4.4', lt, .8))) + rect(-1, -69, 2, 5, lt)
    return at(0, 0, ell(0, 0, 112, 6, '#0d1626', o=.4) + o, s=u)
def chakra(r, c, w=1.6):   # Dharma wheel, eight spokes
    return circ(0, 0, r, 'none', stroke=c, sw=w * 1.7) + circ(0, 0, r * .8, 'none', stroke=c, sw=w * .8) + ring(8, 0, line(f'M0 {-r*.2}V{-r*.8}', c, w) + circ(0, -r * .5, r * .055, c) + circ(0, -r * 1.09, r * .05, c)) + ring(8, 0, path(f'M{-r*.06} {-r*.74}Q0 {-r*.9} {r*.06} {-r*.74}', 'none', stroke=c, sw=w * .7), 22.5) + circ(0, 0, r * .2, 'none', stroke=c, sw=w) + circ(0, 0, r * .07, c)
def lotuslamp(a, w=58, cls='flame', c=('#FFF4F2', '#F2B7C4', '#C9708C')):   # a floating lotus lamp on (0,0) with its light on the water
    return ell(0, 5, w * .72, w * .12, a.rad(('#FFD98A', 0, .75), ('#FFD98A', 1, 0))) + ''.join(ell(0, 12 + i * 7, w * (.3 - .06 * i), 1.5, '#FFE2A4', o=round(.5 - .12 * i, 2)) for i in range(4)) + ell(0, 1, w * .5, w * .085, '#2E5A55') + g(cls + '-g', at(0, -w * .3, glow(a, w * .95, '#FFD98A', .8))) + lotus(a, w, c) + at(0, -w * .02, path(f'M{-w*.17} {-w*.12}Q0 {w*.06} {w*.17} {-w*.12}Z', a.lin('#E9B25A', '#A8641C')) + ell(0, -w * .12, w * .17, w * .03, '#FFE2A4')) + at(0, -w * .14, g(cls, flame(w * .4)))
def dark_leaf(): return peepal('#2C4A55', '#1B313F', '#5E8288')
def canopy(a, tufts, n, s0=.5, s1=.95, seed=3):   # leaves hanging around the tufts: dark ones, and the same leaves lit by the moon
    r = random.Random(seed); da, li = a.sym(dark_leaf()), a.sym(peepal('#C9D3A6', '#8FAE8C', '#F4EBC2')); D, Lg = '', ''
    P = []
    for _ in range(n): x, y, rx, ry = r.choice(tufts); q = r.random() ** .5; t = r.uniform(0, 6.283); P.append((x + rx * q * math.cos(t), y + ry * q * math.sin(t), r.uniform(-34, 34), r.uniform(s0, s1)))
    for i, (x, y, d, s) in enumerate(sorted(P, key=lambda p: p[1])):
        D += at(x, y, da, s=s, r=d)
        if i % 5 < 3: Lg += at(x, y, li, s=s, r=d)
    return D, Lg
def water(a, y, h, top='#5B7690', bot='#14223A'): return rect(0, y, 400, h, a.lin(top, '#2F4866', bot))
def glints(a, cx, y0, y1, n, sp0, sp1, c='#F6E7BC'):
    r = a.rng; o = ''
    for i in range(n): t = (i + r.random()) / n; w = (8 + 34 * t) * r.uniform(.5, 1.2); o += rect(cx + r.uniform(-1, 1) * (sp0 + (sp1 - sp0) * t) - w / 2, y0 + (y1 - y0) * t, w, 1 + 1.6 * t, c, 1, o=round(r.uniform(.35, .9), 2))
    return o
def seat(a, w=112):   # the empty diamond seat (vajrasana) with flowers laid on it
    s = a.lin('#C9CED0', '#8292A3'); o = ell(4, 0, w * .62, 7, '#0a1220', o=.45) + rect(-w * .46, -26, w * .92, 26, a.lin('#93A1AF', '#4F6078')) + rect(-w * .5, -33, w, 9, s, 1.5) + path(f'M{-w*.5}-33L{-w*.42}-43H{w*.42}L{w*.5}-33Z', a.lin('#E9E9E0', '#AEBAC2')) + rect(-w * .5, -5, w, 6, s, 1)
    o += ''.join(path(f'M{-w*.43+i*w*.096:.1f} -15l{w*.043:.1f}-7l{w*.043:.1f} 7l{-w*.043:.1f} 7Z', '#C2CBD1', o=.75) for i in range(9))
    return o + ''.join(at(x, y, lotus(a, q, ('#FFFFFF', '#F3C6D0', '#C9708C'))) for x, y, q in ((-16, -36, 24), (14, -37, 24), (0, -34, 28))) + ''.join(at(x, -36 + abs(x) * .03, jasmine(a, 4.4)) for x in (-40, -33, 31, 38, 26, -27))
def scene(a):
    a.add(rect(0, 0, 400, 600, a.lin('#101B31', '#1E3150', '#456080', '#7F93A6')), stars(a, 70, 400, 420, '#F4EFD9', 'bp-stars'))
    a.add(g('bp-light', rect(0, 0, 400, 600, a.lin(('#27405F', 0, .5), ('#7E93A8', .6, .75), ('#E7D9B4', 1, .85)))))
    a.add(at(244, 366, g('bp-moon', glow(a, 200, '#F8EBC0', .62), moon(a, 82))))
    a.add(hills(400, 556, 46, a.lin('#5D7690', '#48617D'), 3, 40, 1), hills(400, 562, 26, '#3A526E', 5, 40))
    for x, h in ((22, 60), (52, 44), (340, 52), (372, 74), (392, 50)): a.add(at(x, 568, path(f'M0 0C{-h*.5} {-h*.1} {-h*.42} {-h*.8} 0 {-h}C{h*.42} {-h*.8} {h*.5} {-h*.1} 0 0Z', '#2B4059')))
    a.add(at(244, 570, stupa(a, 196)), water(a, 566, 260), rect(0, 565, 400, 2, '#BFCBD0', o=.6))
    a.add(at(244, 566, path('M-82 2C-84 34-44 62 0 62C44 62 84 34 82 2Z', '#9FB0BE', o=.2)), g('bp-path', glints(a, 244, 572, 790, 46, 16, 84)))
    # the far lamps, then the tree on its bank
    for i, (x, y, w) in enumerate(((318, 612, 27), (186, 634, 32), (268, 664, 40))): a.add(at(x, y, g(f'bp-lamp l{i}', lotuslamp(a, w))))
    a.add(path('M-10 612C50 606 128 632 168 668C186 686 150 706 96 716C50 724 10 722-10 726Z', a.lin('#38504F', '#16262F')), path('M-10 612C50 606 128 632 168 668Q120 640 60 626Q20 618-10 620Z', '#8AA39A', o=.55))
    tr = a.lin('#1E2A36', '#5C6B70', '#2C3A45', '#141E2A', a=0)
    dk = '#26343F'; a.add(limb(((58, 470), (54, 420), (30, 370), (-20, 330)), 24, 8, dk), limb(((62, 500), (74, 400), (112, 340), (190, 316)), 18, 3, dk), limb(((60, 400), (56, 320), (40, 270), (-14, 240)), 24, 6, dk))
    a.add(limb(((60, 650), (88, 560), (52, 480), (62, 400)), 28, 12, tr), limb(((58, 645), (66, 520), (34, 420), (66, 286)), 46, 18, tr), limb(((58, 420), (62, 290), (150, 258), (300, 262)), 16, 5, a.lin('#4F6068', '#33434E')), limb(((270, 261), (330, 264), (372, 252), (412, 284)), 7, 3, dk))
    a.add(''.join(limb(((x0, 604), (x0 + d * .3, 636), (x0 + d * .7, 640), (x0 + d, 654 + abs(d) * .08)), 13, 2, '#25333E') for x0, d in ((44, -50), (54, -22), (66, 30), (76, 66))))
    T = [(20, 238, 56, 32), (84, 228, 50, 30), (146, 226, 46, 24), (206, 230, 46, 22), (268, 224, 46, 22), (326, 232, 46, 26), (384, 244, 36, 38), (6, 300, 40, 40), (66, 276, 36, 26), (124, 286, 42, 24), (180, 292, 30, 16), (396, 296, 22, 34), (344, 262, 30, 18)]; T = [(x, y + 16, rx, ry) for x, y, rx, ry in T]
    r = a.rng; up = a.sym(peepal('#243C48', '#172A37', '#4C6E75')); a.add(''.join(at(x + rx * math.cos(t), y - ry * .55 * math.sin(t), up, s=r.uniform(.45, .7), r=math.degrees(math.pi / 2 - t) + 180 + r.uniform(-25, 25)) for x, y, rx, ry in T[:7] for t in (.35, .8, 1.25, 1.7, 2.2, 2.75)), ''.join(ell(x, y, rx * .92, ry * .8, '#1A2C3B') for x, y, rx, ry in T[:10]))
    D, Lg = canopy(a, T, 250, .42, .84); a.add(D, g('bp-leaves', Lg))
    a.add(at(122, 676, seat(a, 104)))
    for i, (x, y, w) in enumerate(((216, 706, 52), (330, 716, 60)), 3): a.add(at(x, y, g(f'bp-lamp l{i}', lotuslamp(a, w))))
    r = a.rng; a.add(''.join(line(f'M{(x:=r.uniform(-4,60)):.0f} 830Q{x-3:.0f} {(h:=r.uniform(740,790)):.0f} {x+r.uniform(-14,16):.0f} {h-24:.0f}', r.choice(('#2F4A4A', '#1B2E38', '#486560')), 2.2) for _ in range(20)), ''.join(line(f'M{(x:=r.uniform(340,404)):.0f} 830Q{x+3:.0f} {(h:=r.uniform(752,800)):.0f} {x+r.uniform(-16,14):.0f} {h-24:.0f}', r.choice(('#2F4A4A', '#1B2E38', '#486560')), 2.2) for _ in range(20)))
def cover(a):
    B = '#16233A'; a.add(rect(0, 0, 400, 820, a.lin((B, 0), (B, .56), ('#2F4866', .72), ('#8495A2', .795), ('#8495A2', .8))))
    a.add(stars(a, 60, 400, 560, '#F4EFD9'), at(200, 642, glow(a, 190, '#F8EBC0', .7)), f'<g clip-path="{a.clip(rect(0, 0, 400, 652, "#fff"))}">{at(200, 642, moon(a, 58))}</g>')
    a.add(hills(400, 650, 30, '#4A627C', 3, 20, 1), hills(400, 654, 16, '#33495F', 5, 20), rect(0, 652, 400, 170, a.lin('#6F8595', '#31496A', '#13203A')), rect(0, 651, 400, 1.6, '#F6E7BC', o=.7), glints(a, 200, 658, 812, 44, 24, 120))
    for x, y, w in ((60, 676, 26), (338, 672, 24), (272, 690, 32), (120, 712, 46), (322, 742, 64)): a.add(at(x, y, lotuslamp(a, w)))
    a.add(at(186, 784, lotuslamp(a, 104)))
    li, da = a.sym(peepal('#9FB596', '#5E7F78', '#DDE3BC')), a.sym(dark_leaf()); r = a.rng
    for s, x0 in ((1, 0), (-1, 400)):
        a.add(at(x0, 0, line('M-6 34Q46 26 88 2M-4 60Q22 58 40 30', '#3A4C55', 3) + ''.join(at(x, y, da if i % 3 else li, r=d, s=q) for i, (x, y, d, q) in enumerate(((78, 8, -16, .6), (60, 18, 8, .8), (42, 26, -12, .95), (22, 30, 14, 1), (4, 34, -8, 1.05), (30, 46, 10, .8), (12, 60, -6, .95), (52, 6, 20, .7), (18, 8, 0, .9), (0, 84, 12, .8)))), sx=s))
for n, f in (('scene', scene), ('cover', cover)): a = Art(400, 820, 21); f(a); a.save(OUT + n + '.svg')
a = Art(240, 44); a.add(at(120, 22, chakra(16, '#E9CF94', 1.4)), *(at(120 + s * 32, 15 + 0, peepal('#E9CF94', '#C9AE70', '#16233A'), r=s * -78, s=.72) for s in (-1, 1)), line('M8 22H62M178 22H232', '#E9CF94', 1, o=.6)); a.save(OUT + 'divider.svg')
a = Art(100, 100); a.add(at(50, 50, chakra(43, '#1A2438', 3))); a.save(OUT + 'seal.svg')
