"""Parent orientation (parent-orientation-001): a kraft folder on a teal desk opens on a map of the school year; the route runs from April to March."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/parent-orientation-001/assets/')
INK, TEAL, RED = '#123F45', '#1C8C8A', '#E2553D'; F = 'font-family="Zilla Slab,Rockwell,Georgia,serif" font-weight="700" text-anchor="middle"'
def txt(x, y, s, t, c=INK, ls=0): return f'<text x="{x}" y="{y}" {F} font-size="{s}" fill="{c}"' + (f' letter-spacing="{ls}"' if ls else '') + f'>{t}</text>'
# ── landmarks of the year, each stands on (0,0), about 56 wide ──
def school(a): return shadow(30, 4) + rect(-28, -26, 56, 26, '#FFD15C') + path('M-32 -26L-24 -38H24L32 -26Z', RED) + rect(-10, -42, 20, 42, '#FFE08A') + path('M-14 -42L0 -56L14 -42Z', RED) + circ(0, -32, 5, '#fff', stroke=INK, sw=1.2) + line('M0 -32V-35M0 -32H2', INK, 1.1) + path('M-5 0V-12a5 5 0 0 1 10 0V0Z', '#9C4B2A') + ''.join(rect(x, -19, 8, 10, '#2E8E9E', stroke='#fff', sw=1.4) for x in (-24, 16)) + line('M0 -56V-68', INK, 1.4) + path('M0 -68L12 -64L0 -60Z', TEAL)
def mango(a): return shadow(24, 4) + path('M-4 0Q-2 -14 -3 -26H3Q2 -14 5 0Z', '#8B5A33') + ''.join(circ(x, y, r, c) for x, y, r, c in ((-14, -30, 13, '#2F8F55'), (14, -31, 13, '#2F8F55'), (0, -42, 16, '#3FA765'), (-4, -30, 13, '#3FA765'), (9, -38, 9, '#54B877'))) + ''.join(at(x, y, path('M0 -4C5 -4 6 4 1 6C-4 6 -4 -3 0 -4Z', '#FFB01F') + line('M0 -4V-7', '#1F6B3E', 1)) for x, y in ((-15, -26), (2, -27), (15, -27), (-6, -43), (9, -44)))
def umbrella(a): c = [RED, '#fff', '#FFC845', '#fff']; return shadow(18, 3) + line('M0 -40V-6q0 6 -6 6t-5 -5', INK, 2.4) + ''.join(path(f'M0 -48Q{x1*1.1} -46 {x1} -26q{(x2-x1)/2} -5 {x2-x1} 0Q{x2*1.1} -46 0 -48Z', c[i % 4], stroke='#C24531', sw=.5) for i, (x1, x2) in enumerate(((-28, -14), (-14, 0), (0, 14), (14, 28)))) + line('M0 -48V-53', INK, 2) + ''.join(line(f'M{x} {y}l-2 7', '#3BA0C9', 2) for x, y in ((-34, -48), (-24, -60), (25, -60), (35, -46), (-33, -24), (34, -20)))
def notebook(a): return shadow(26, 4) + at(0, -20, rect(-22, -20, 40, 40, '#2C7FB8', 3) + rect(-17, -17, 33, 35, '#fff', 1) + ''.join(line(f'M-13 {y}H12', '#9CC6E0', 1.4) for y in (-10, -3, 4, 11)) + ''.join(circ(-20, y, 1.6, '#fff') for y in (-13, -4, 5, 14)) + at(20, 6, rect(-3, -28, 6, 24, '#FFB01F') + path('M-3 -4L0 4L3 -4Z', '#FFE4BD') + rect(-3, -32, 6, 5, '#F58CA6', 1.5), r=24), r=-7)
def stage(a): return shadow(30, 4) + rect(-30, -8, 60, 8, '#B06A34', 1) + rect(-27, -44, 54, 36, '#2A3F7A') + at(0, -26, star5(9, '#FFD15C')) + ''.join(path(f'M{s*28} -46H{s*4}Q{s*8} -24 {s*20} -20L{s*18} -8H{s*28}Z', a.lin('#E2553D', '#B8372A', a=0)) for s in (-1, 1)) + path('M-30 -50H30V-42' + ''.join('q-5 6 -10 0' for _ in range(6)) + 'Z', '#FFC845')
def peak(a): return shadow(36, 4) + path('M-36 0L-10 -44L4 -24L14 -36L36 0Z', a.lin('#5D9DB0', '#2F6E84')) + path('M-10 -44L-18 -30L-12 -32L-8 -27L-3 -34Z', '#fff') + path('M14 -36L8 -28L14 -30L19 -27Z', '#fff') + line('M-10 -44V-62', INK, 1.6) + path('M-10 -62L6 -57L-10 -52Z', RED)
def report(a): return shadow(22, 3) + at(0, -26, rect(-18, -24, 36, 48, '#fff', 3, stroke='#8FB8BC', sw=1.2) + rect(-18, -24, 36, 11, TEAL, 3) + ''.join(line(f'M-12 {y}H{x}', '#9FC4C6', 1.8) + line(f'M8 {y}l2 2l4 -5', '#2F8F55', 2) for y, x in ((-6, 3), (1, 0), (8, 4))) + at(10, 20, circ(0, 0, 8, '#FFC845') + star5(5, '#fff')), r=5)
def lamp(a): return at(-4, 0, diya(a, 34)) + at(20, 2, ring(8, 0, petal(8, 3, '#F0589B')) + circ(0, 0, 2.6, '#FFC845'))
STOPS = [('APR', 92, 606, school, 0, -20), ('MAY', 205, 618, mango, 0, -20), ('JUL', 305, 566, umbrella, 0, -18), ('SEP', 205, 516, notebook, 0, -18), ('NOV', 96, 478, lamp, 0, -18), ('DEC', 146, 388, stage, 0, -20), ('FEB', 262, 420, peak, 0, -18), ('MAR', 296, 318, report, 0, -18)]
def curve(ps, step=7.6):   # evenly spaced points of a smooth line through ps
    out, P = [], [ps[0]] + ps + [ps[-1]]
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i-1:i+3]
        for k in range(60): t = k / 60; out.append(tuple(.5 * (2*p1[j] + (p2[j]-p0[j])*t + (2*p0[j]-5*p1[j]+4*p2[j]-p3[j])*t*t + (3*p1[j]-p0[j]-3*p2[j]+p3[j])*t**3) for j in (0, 1)))
    res, d = [out[0]], 0
    for a_, b_ in zip(out, out[1:]):
        d += math.dist(a_, b_)
        if d >= step: res.append(b_); d = 0
    return res
def tag(t, c): return rect(-19, -9, 38, 18, c, 9) + txt(0, 5, 13.5, t, '#fff', .5)
def sheet(a):   # the map: paper from 52,236 to 348,652
    o = rect(54, 240, 296, 416, '#0B3B40', 4, o=.22) + rect(52, 236, 296, 416, '#FDFEF7', 4); cp = a._d(lambda i: f'<clipPath id="{i}"><rect x="60" y="244" width="280" height="400" rx="3"/></clipPath>')
    m = rect(60, 244, 280, 400, a.lin('#A9E0E6', '#CBEFEA')) + path('M52 660V452Q84 426 78 380Q74 330 128 318Q170 308 190 276Q214 240 262 262L356 236V660Z', '#fff', o=.6) + path('M52 660V462Q92 432 88 386Q84 338 132 328Q178 318 198 286Q220 254 266 274L356 250V660Z', a.lin('#D9F0B4', '#BFE39A'))
    m += path('M60 560Q120 520 180 560T340 520V644H60Z', '#A9D884', o=.55) + path('M210 330Q260 300 340 330V400Q270 440 210 400Z', '#CDE9C2', o=.9) + path('M340 470Q290 474 262 494T160 556Q120 566 60 548', 'none', stroke='#8FD6E0', sw=7, cap='round') + ''.join(line(f'M{x} {y}q4 -5 8 0t8 0', '#5FB8C6', 1.6) for x, y in ((76, 276), (110, 300), (150, 270), (68, 330), (96, 258), (176, 256)))
    m += at(104, 288, path('M-14 0H14L9 8H-9Z', RED) + line('M0 0V-22', INK, 1.4) + path('M2 -21Q14 -12 12 -3H2Z', '#fff') + path('M-2 -17Q-10 -10 -10 -3H-2Z', '#FFD15C'))
    m += ''.join(at(x, y, path('M0 -14L7 0H-7Z', '#3FA765') + rect(-1, 0, 2, 4, '#8B5A33')) for x, y in ((74, 520), (86, 526), (326, 624), (315, 630), (240, 566), (252, 570), (326, 496), (314, 372), (330, 380), (200, 346), (188, 352), (150, 448), (162, 452), (74, 560)))
    m += at(232, 296, circ(0, 0, 17, '#fff', o=.85) + ring(4, 0, path('M0 -15L3.4 -3.4H-3.4Z', TEAL)) + path('M0 -15L3.4 -3.4H-3.4Z', RED) + circ(0, 0, 2.4, INK) + txt(0, -19, 10, 'N'))
    return o + f'<g clip-path="{cp}">{m}</g>' + rect(60, 244, 280, 400, 'none', 3, stroke=TEAL, sw=2) + rect(145, 236, 1.4, 416, INK, o=.13) + rect(146.4, 236, 30, 416, a.lin((INK, 0, .07), (INK, 1, 0), a=0)) + rect(238, 236, 1.4, 416, INK, o=.13) + rect(210, 236, 28, 416, a.lin((INK, 0, 0), (INK, 1, .06), a=0)) + rect(52, 443, 296, 1.4, INK, o=.12)
def folder_back(a): return rect(38, 232, 330, 436, '#0B3B40', 8, o=.25) + path('M34 232Q34 224 42 224H232L246 210H330Q338 210 338 218V224H358Q366 224 366 232V656Q366 664 358 664H42Q34 664 34 656Z', a.lin('#D9AE76', '#C0905A', a=20))
def grain(a, x, y, w, h, n=70): r = a.rng; return ''.join(line(f'M{r.uniform(x+6, x+w-14):.0f} {r.uniform(y+6, y+h-6):.0f}l{r.randint(3, 8)} {r.randint(-1, 1)}', r.choice(('#A87843', '#F0D3A6')), .9, o=.6) for _ in range(n))
def front(a):   # the closed cover
    o = path('M34 236Q34 228 42 228H358Q366 228 366 236V656Q366 664 358 664H42Q34 664 34 656Z', a.lin('#E3BB86', '#CC9C63', a=25)) + grain(a, 34, 228, 332, 436) + rect(48, 228, 2, 436, '#A87843', o=.6) + rect(51, 228, 1.4, 436, '#F3DCB4', o=.8)
    o += at(204, 356, rect(-106, -66, 214, 134, '#7A5226', 6, o=.3) + rect(-108, -70, 216, 134, '#fff', 6) + rect(-100, -62, 200, 118, 'none', 4, stroke=TEAL, sw=2) + txt(0, -22, 23, 'The School Year') + txt(0, 14, 30, '2027–28', RED) + ''.join(circ(-49 + i * 14, 36, 2.6 if i < 7 else 0, TEAL) for i in range(8)) + at(54, 40, path('M0 0C-9 -10 -8 -20 0 -20C8 -20 9 -10 0 0Z', RED) + circ(0, -12, 3, '#fff')))
    o += at(100, 560, school(a), s=1.25) + at(300, 566, mango(a), s=1.2) + ''.join(circ(142 + i * 12, 568 - 13 * math.sin(i / 9 * math.pi), 2.6, '#fff') for i in range(10)) + line('M66 586H338', '#A87843', 2, o=.6)
    return o + line('M352 446Q312 446 312 446', RED, 0) + circ(338, 446, 13, '#A87843') + circ(337, 445, 12, RED) + circ(337, 445, 4, '#fff') + line('M366 420Q344 428 337 433Q324 440 328 450Q334 462 346 455Q352 446 366 470', '#fff', 2.4)
def desk(a): a.add(rect(0, 0, 400, 820, a.lin('#C5EBE4', '#9FD9D2', '#7FC8C3')), *(rect(0, y, 400, 1.4, '#1C8C8A', o=.16) for y in (118, 330, 540, 744)), *(line(f'M{x} {y}q40 -5 90 0t100 -2', '#1C8C8A', 1, o=.13) for x, y in ((20, 60), (190, 160), (30, 705), (240, 790), (210, 90))))
def crayon(c, d): return rect(-6, -62, 12, 62, c, 2) + path('M-5 -62L-2.4 -74H2.4L5 -62Z', c) + rect(-6, -52, 12, 42, d, o=.5) + rect(-6, -48, 12, 2, '#fff', o=.6) + rect(-6, -16, 12, 2, '#fff', o=.6)
def bus(): return ell(0, 1, 36, 4, '#0B3B40', o=.25) + rect(-34, -32, 62, 28, '#FFC21F', 6) + path('M26 -20H33Q37 -20 37 -14V-4H26Z', '#FFC21F') + rect(-34, -14, 71, 3, INK) + ''.join(rect(x, -27, 11, 10, '#E3F6FA', 2) for x in (-29, -15, -1, 13)) + ''.join(circ(x, -3, 7, INK) + circ(x, -3, 3, '#fff') for x in (-18, 20))
def scene(a):
    desk(a); a.add(*(rect(356, 262 + i * 58, 24, 46, c, 4) for i, c in enumerate(('#FFC845', '#F0589B', '#3BA0C9', '#7CC36A', RED, '#8A6BD1'))), folder_back(a), sheet(a))
    pts = curve([(x, y) for _, x, y, *_ in STOPS]); n = len(pts)
    idx = [min(range(n), key=lambda i: math.dist(pts[i], (x, y))) for _, x, y, *_ in STOPS]
    a.add(g('lm', *(at(x, y - 15, f(a), s=.92) for _, x, y, f, *_ in STOPS)))
    for i in range(0, n - 1, 2): x, y = pts[i]; x2, y2 = pts[i + 1]; a.add(g('rt', line(f'M{x:.1f} {y:.1f}L{x2:.1f} {y2:.1f}', '#fff', 7) + line(f'M{x:.1f} {y:.1f}L{x2:.1f} {y2:.1f}', RED, 4), st=f'--i:{i}'))
    for k, (t, x, y, *_) in enumerate(STOPS): a.add(g('pin', at(x, y, circ(0, 0, 12, '#fff', fo=0) + rect(-21, -11, 42, 22, '#fff', 11) + tag(t, INK if 0 < k < 7 else RED)), st=f'--i:{idx[k]}'))
    a.add(g('inner', path('M34 228V664L-60 690V206Z', a.lin('#C0905A', '#DDB37C', a=0)) + grain(a, -30, 240, 60, 400, 16)))
    a.add(g('front', front(a)))
    a.add(at(330, 727, crayon('#E2553D', '#B8372A'), r=68), at(352, 752, crayon('#3BA0C9', '#22789E'), r=80), at(58, 724, bus()), at(30, 780, rect(-20, -10, 40, 20, '#fff', 4) + rect(-20, -10, 24, 20, '#F0589B', 4), r=-14))
def cover(a):   # the year as a country: the road runs from the school in front to the results on the far hill
    a.add(rect(0, 0, 400, 480, a.lin('#BDEBF0', '#EAF9EC', '#CFEFB0')), at(70, 62, cloud(84)), at(210, 40, cloud(56, o=.8)), at(332, 66, sun(a, 24, ('#FFF6C9', '#FFD23F'))))
    a.add(path('M0 210Q60 150 128 190T262 168T400 196V480H0Z', '#A6DCCB'), at(262, 186, peak(a), s=1.7), path('M0 250Q90 190 200 224T400 214V480H0Z', '#B9E39B'), path('M0 330Q110 270 230 300T400 280V480H0Z', '#9DD783'), path('M0 400Q120 356 250 384T400 372V480H0Z', '#83CB74'))
    road = 'M150 480C140 440 250 430 270 398C292 362 120 366 104 326C90 290 280 300 292 262C300 236 214 238 208 214C205 200 236 196 246 186'
    a.add(line(road, '#fff', 25), line(road, '#F0B98A', 19), line(road, RED, 3.4, dash='9 9'))
    a.add(at(146, 262, stage(a), s=.95), at(70, 300, lamp(a), s=1.15), at(330, 226, report(a), s=.95), at(222, 342, notebook(a), s=1.15), at(346, 342, umbrella(a), s=1.3), at(338, 436, mango(a), s=1.75), at(72, 440, school(a), s=1.75))
    a.add(*(at(x, y, path('M0 -20L10 0H-10Z', '#2F8F55') + rect(-1.6, 0, 3.2, 5, '#8B5A33'), s=s) for x, y, s in ((16, 262, .8), (30, 268, .9), (384, 262, .9), (370, 268, .8), (14, 362, 1.2), (180, 392, 1), (196, 398, 1.1), (384, 372, 1.2), (276, 330, .9), (196, 188, .6), (206, 190, .6))))
    for t, x, y, c in (('APR', 136, 466, RED), ('MAY', 262, 412, INK), ('JUL', 268, 366, INK), ('SEP', 170, 357, INK), ('NOV', 120, 306, INK), ('DEC', 212, 284, INK), ('MAR', 290, 246, RED)): a.add(at(x, y, rect(-21, -11, 42, 22, '#fff', 11) + tag(t, c), s=.9))
    a.add(*(rect(x, 0, 1.6, 480, INK, o=.1) + rect(x + 1.6, 0, 34, 480, a.lin((INK, 0, .07), (INK, 1, 0), a=0)) for x in (133, 266)), rect(0, 240, 400, 1.4, INK, o=.08))
for n, f, h in (('scene', scene, 820), ('cover', cover, 480)): a = Art(400, h); f(a); a.save(OUT + n + '.svg')
a = Art(240, 40); a.add(line('M10 28Q50 6 90 24T170 22T230 18', RED, 3.4, dash='8 8'), at(10, 28, circ(0, 0, 5, TEAL)), at(120, 24, path('M0 6C-11 -7 -10 -20 0 -20C10 -20 11 -7 0 6Z', RED) + circ(0, -9, 4, '#fff')), at(230, 18, circ(0, 0, 5, TEAL))); a.save(OUT + 'divider.svg')
