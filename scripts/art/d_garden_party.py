"""Garden party (garden-party-001): a white iron gate under a wisteria arch; the gate opens on the lawn, the lemonade and the butterflies."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/garden-party-001/assets/')
LI = ('#EFE0FF', '#BF9BEB', '#8A5FCB', '#5E3A9E')
def floret(a, s, i):   # one pea flower of the wisteria
    c = LI[i]; d = LI[min(i + 1, 3)]; return a.sym(path(f'M0 {-s*.2}C{-s} {-s*1.1}{-s*1.2} {s*.55} 0 {s*.5}C{s*1.2} {s*.55} {s} {-s*1.1} 0 {-s*.2}Z', c) + path(f'M{-s*.5} {s*.1}Q0 {s*1.2} {s*.5} {s*.1}Q0 {-s*.2}{-s*.5} {s*.1}Z', d) + circ(0, -s * .02, s * .16, '#FFF4B8'))
def wisteria(a, l=110, w=22):   # a hanging cluster, top at (0,0)
    o = line(f'M0-6V{l*.9:.0f}', '#6C8F4E', 1.4); n = int(l / 7)
    for k in range(n):
        t = k / (n - 1); hw = w * (1 - t) ** .75 * min(1, .55 + t * 3); m = max(1, round(hw / 6) + (1 if k % 2 else 0)); i = min(2, int(t * 2.4 + (k % 3) * .22))
        o += ''.join(at((j - (m - 1) / 2) * 10 + (2 if k % 2 else -1), 4 + t * l, floret(a, 8.6 - 3 * t, i), r=(j - (m - 1) / 2) * -12) for j in range(m))
    return a.sym(o)
def wleaf(a, l=52):   # compound leaf
    c = ('#8CBF6A', '#3F7F4A'); return a.sym(line(f'M0 0Q4 {-l*.5} 0 {-l}', c[1], 1.4) + ''.join(at(1.6, -l * (.18 + .15 * i), leaf(17 - i * 1.2, 4.6, *c), r=s * 62) for i in range(5) for s in (-1, 1)) + at(0, -l, leaf(16, 4.6, *c)))
def foliage(a, w=84, c=('#3E8450', '#2C6B41', '#5DA061', '#235838'), base='#2A6540', seed=3):
    r = random.Random(seed); o = rect(0, 0, w, w, base)
    for i in range(46):
        x, y, d, k = r.uniform(0, w), r.uniform(0, w), r.uniform(-70, 70), r.choice(c)
        for dx in (-w, 0, w):
            for dy in (-w, 0, w):
                if -14 < x + dx < w + 14 and -14 < y + dy < w + 14: o += at(x + dx, y + dy, path('M0 9C-7 4-5-6 0-10C5-6 7 4 0 9Z', k), r=d)
    return a.tile(w, w, o)
def lavender(a, h=90): return a.sym(line(f'M0 0Q{h*.06} {-h*.5} 0 {-h*.98}', '#5E8C56', 1.8) + at(1, -h * .18, leaf(h * .3, 3, '#8DB57C', '#4E8350'), r=-24) + at(1, -h * .22, leaf(h * .28, 3, '#8DB57C', '#4E8350'), r=22) + ''.join(ell(s * 3.4, -h * (.56 + .055 * i), 4.6 - i * .28, 3.4, LI[2 if (i + s) % 2 else 1], t=f'rotate({s*-28} {s*3.4} {R(-h*(.56+.055*i))})') for i in range(8) for s in (-1, 1)) + ell(0, -h, 3, 5, LI[2]))
def daisy(a, r=14): return a.sym(ring(14, r * .2, petal(r * .84, r * .19, '#FFFFFF', stroke='#CFC4E4', sw=.6)) + circ(0, 0, r * .3, a.rad('#FFE27A', '#E9A92C')))
def stem(a, h, d=0, r=14): x, y = pt(h, -90 + d); return line(f'M0 0Q{x*.2:.1f} {y*.6:.1f} {x:.1f} {y:.1f}', '#4E8350', 2) + at(x * .4, y * .5, leaf(h * .26, 5, '#7DB36B', '#3F7F4A'), r=d - 40) + at(x, y, daisy(a, r))
def foxglove(a, h=170):   # bells down one spike
    o = line(f'M0 0Q{h*.04} {-h*.5} 0 {-h}', '#4E8350', 3) + at(0, -4, leaf(h * .36, h * .07, '#7DB36B', '#3F7F4A'), r=-46) + at(0, -4, leaf(h * .34, h * .07, '#7DB36B', '#3F7F4A'), r=48)
    for i in range(11): t = i / 10; s = 1 - t * .68; o += at((-1 if i % 2 else 1) * 5 * s, -h * (.3 + .66 * t), path('M-4-4Q-2-9 3-7C12-4 15 6 19 12Q16 20 6 21Q2 15-2 8Q-7 0-4-4Z', a.lin(LI[0], LI[1], a=60), stroke=LI[2], sw=.8) + ell(13, 17, 6.5, 3.4, LI[2], t='rotate(-38 13 17)') + circ(12, 16, 1.2, '#fff'), s=s, sx=-1 if i % 2 else None)
    return a.sym(o)
def fern(a, h=150): o = line(f'M0 0Q{h*.06} {-h*.55} {h*.22} {-h}', '#3F7F4A', 2); return a.sym(o + ''.join(at(h * (.02 + .2 * t * t), -h * t, path(f'M0 0Q{s*h*.13*(1.1-t)} {-h*.1*(1.1-t)} {s*h*.3*(1.08-t)} {-h*.04}Q{s*h*.13*(1.1-t)} {h*.02} 0 0Z', '#7DB36B' if s > 0 else '#5C9A58'), r=8 * t) for t in [.1 + i * .062 for i in range(15)] for s in (-1, 1)))
def butterfly(a, s=1, c=('#FFFFFF', '#D9C4F7', '#8A5FCB')):
    w = path('M1-2C8-26 34-30 36-15C37-4 18 3 1 2Z', a.lin(c[0], c[1]), stroke=c[2], sw=1.6) + path('M1 2C16 2 29 10 25 21C20 31 6 20 1 6Z', a.lin(c[1], c[0]), stroke=c[2], sw=1.6) + line('M4-3Q18-12 29-17M4-1Q18-4 30-9M4 5Q14 10 20 18', c[2], .9, o=.7) + circ(29, -18, 2.2, c[2]) + circ(20, 19, 2, '#F2B632')
    return at(0, 0, g('gpW', w + f'<g transform="scale(-1 1)">{w}</g>') + ell(0, 2, 2, 10, '#3A2A55') + line('M-.5-8Q-4-16-8-18M.5-8Q4-16 8-18', '#3A2A55', 1), s=s)
def gate(a):   # the left leaf, hinge at x=0, 130 wide, stands on y=0
    W, SH = '#FFFFFF', '#B9A9D6'; T = lambda x: 300 + 46 * math.sin(x / 130 * math.pi / 2); o = ''
    for dx, c in ((2.4, SH), (0, W)):
        o += path(f'M{4+dx} 0V-318M{126+dx} 0V-344', stroke=c, sw=7, cap='round') + path(f'M{4+dx} -300Q{70+dx} -306 {126+dx} -346M4 {-18+dx}H126M4 {-128+dx}H126M4 {-160+dx}H126', stroke=c, sw=5)
        o += ''.join(path(f'M{x+dx} -18V{-T(x)+(4 if x<60 else 0):.0f}', stroke=c, sw=3.4) for x in (24, 45, 66, 87, 108)) + ''.join(path(f'M{x+dx} {-T(x):.0f}l-5-9l5-15l5 15Z', c) for x in (24, 45, 66, 87, 108))
        o += ''.join(circ(x + dx, -144, 9.6, 'none', stroke=c, sw=3) for x in (14, 35, 56, 77, 98, 118)) + path(f'M{12+dx} -28C{12+dx} -80 {64+dx} -80 {64+dx} -46C{64+dx} -30 {44+dx} -30 {44+dx} -46M{118+dx} -28C{118+dx} -80 {66+dx} -80 {66+dx} -46C{66+dx} -30 {86+dx} -30 {86+dx} -46M{65+dx} -70V-120', stroke=c, sw=3.2, cap='round')
    return o + circ(4, -326, 7, W, stroke=SH, sw=1)
def lemonade(a, h=92): b = h * .3; return ell(0, 0, b * 1.1, h * .05, '#3F6B45', o=.35) + rect(-b * .8, -h * .16, b * 1.6, h * .16, '#C9A06A', 3) + path(f'M{-b} {-h*.16}V{-h*.84}Q{-b} {-h*.92} {-b*.7} {-h*.94}H{b*.7}Q{b} {-h*.92} {b} {-h*.84}V{-h*.16}Z', '#F4FFFA', o=.65) + rect(-b * .93, -h * .72, b * 1.86, h * .54, a.lin('#FFF2A0', '#FFD84D'), 3) + ''.join(at(x * b, -h * y, circ(0, 0, h * .085, '#F5C518') + circ(0, 0, h * .07, '#FFF9D0') + ring(6, h * .008, petal(h * .056, h * .02, '#FFE15A'))) for x, y in ((-.45, .34), (.4, .5), (-.3, .6), (.35, .28))) + rect(-b * .75, -h, b * 1.5, h * .07, '#8A5FCB', 3) + circ(0, -h * 1.02, h * .03, '#5E3A9E') + rect(-h * .03, -h * .24, h * .06, h * .1, '#5E3A9E', 2) + line(f'M{-b*.82} {-h*.8}V{-h*.3}', '#fff', 3, o=.8)
def cloth_table(a):   # round table, foot at (0,0), top at y=-74
    o = shadow(92, 12, .3, '#1F4A2C') + path('M-78-74L-92 0Q-78 9-64 0Q-48 9-32 0Q-16 9 0 0Q16 9 32 0Q48 9 64 0Q78 9 92 0L78-74Z', a.lin('#FFFFFF', '#E7DCF6', '#CDBBE8', a=20)) + ''.join(line(f'M{x*.84}-66L{x} 0', '#B9A2DC', 1.4, o=.7) for x in (-64, -32, 0, 32, 64)) + ell(0, -74, 79, 15, '#FFFFFF') + ell(0, -74, 79, 15, 'none', stroke='#CDBBE8', sw=1.2)
    o += at(-34, -72, lemonade(a, 82)) + ''.join(at(x, -67, rect(-6, -19, 12, 19, '#F4FFFA', 2, o=.8) + rect(-5, -13, 10, 12, '#FFD84D', 1.5) + line('M2-18L7-29', '#8A5FCB', 2)) for x in (4, 20))
    return o + at(50, -72, rect(-2, -14, 4, 14, '#CDBBE8') + ell(0, -15, 24, 5, '#fff', stroke='#CDBBE8', sw=1) + rect(-17, -36, 34, 20, a.lin('#F7E3C2', '#FFF4DE', '#EBCF9F', a=0), 3) + path('M-18-36Q0-46 18-36V-31q-4.5 6-9 0t-9 0t-9 0t-9 0Z', '#EFE0FF') + ''.join(circ(x, -40, 3, '#8A5FCB') for x in (-9, 0, 9)))
def chair(m=1): return f'<g transform="scale({m} 1)">' + line('M-15-44L-19 0M15-44L19 0M-15-44H17M-15-44V-92Q-13-100 0-100Q13-100 15-92V-44M-15-78H15M-7-98V-46M0-100V-46M7-98V-46', '#8A5FCB', 3.4) + ell(0, -44, 18, 4.4, '#A884DD') + '</g>'
def pine(h, c): return ''.join(path(f'M0 {-h*(1-.2*k)}Q{h*(.05+.03*k)} {-h*(.84-.2*k)} {h*(.11+.05*k)} {-h*(.7-.2*k)}Q0 {-h*(.64-.2*k)} {-h*(.11+.05*k)} {-h*(.7-.2*k)}Q{-h*(.05+.03*k)} {-h*(.84-.2*k)} 0 {-h*(1-.2*k)}Z', c) for k in (2.6, 1.7, .8, 0)) + rect(-h * .02, -h * .18, h * .04, h * .18, c)
def lawn(a):   # what waits behind the gate
    a.add(rect(40, 200, 320, 520, a.lin('#CFE8F5', '#F3EBFF', '#FFF6DD')), at(292, 300, glow(a, 120, '#FFF0B0', .95)), hills(400, 470, 80, '#B9C9E8', 3, 200), hills(400, 488, 56, '#8FB9A6', 4, 200, 1), ''.join(at(x, 506, pine(h, c)) for x, h, c in ((74, 96, '#5E9A78'), (104, 128, '#4C8A68'), (132, 84, '#5E9A78'), (276, 92, '#5E9A78'), (304, 134, '#4C8A68'), (332, 104, '#5E9A78'))))
    a.add(rect(30, 498, 340, 220, a.lin('#A9D67E', '#6DB262')), ''.join(path(f'M{200+x*.2:.0f} 498H{200+(x+44)*.2:.0f}L{200+(x+44)*1.1:.0f} 720H{200+x*1.1:.0f}Z', '#C5E796', o=.55) for x in range(-308, 300, 88)), bunting(a, 400, 372, 17, 13, ('#FFFFFF', '#BF9BEB', '#FFE27A', '#8CBF6A')))
    a.add(at(104, 672, chair(), s=.95), at(298, 672, chair(-1), s=.95), at(200, 690, cloth_table(a)))
def bed(a, x, y, s=1, m=None): return at(x, y, at(6, 0, fern(a, 120), r=-34) + at(34, 0, foxglove(a, 176)) + at(66, 4, lavender(a, 118), r=4) + at(84, 4, lavender(a, 98), r=9) + at(98, 6, lavender(a, 78), r=14) + at(12, 6, stem(a, 98, -8, 17)) + at(54, 6, stem(a, 70, 6, 15)) + at(74, 8, stem(a, 46, 16, 13)) + at(16, 8, lavender(a, 66), r=-14), s=s, sx=m)
a = Art(); lawn(a); a.add(g('gpMist', rect(40, 200, 320, 520, a.lin('#EFE6FB', '#D9E7DA'), o=.72)))
a.add(g('gpLeafL', at(66, 706, gate(a)), svg_origin=True), g('gpLeafR', at(334, 706, f'<g transform="scale(-1 1)">{gate(a)}</g>'), svg_origin=True))
AR = 'M62 712V392A138 138 0 0 1 338 392V712Z'; hd = f'M-10 830V300Q30 272 62 262Q96 196 200 190Q304 196 338 262Q370 272 410 300V830Z'
a.add(f'<path d="M-10-10H410V300Q370 272 338 262Q304 196 200 190Q96 196 62 262Q30 272-10 300Z" fill="{a.lin("#EFE4FF", "#FBF6FF", "#FFFDF4")}"/>', at(80, 238, cloud(110, '#fff', .8)), at(338, 214, cloud(90, '#fff', .8)))
a.add(path(hd + AR.replace('M62 712V392A138 138 0 0 1 338 392V712Z', 'M62 712H338V392A138 138 0 0 0 62 392Z'), foliage(a), rule='evenodd'), path(hd + 'M62 712H338V392A138 138 0 0 0 62 392Z', a.lin(('#F3FFD0', 0, .28), ('#123A24', .45, .12), ('#0E2E1D', 1, .5)), rule='evenodd'), path('M62 712V392A138 138 0 0 1 338 392V712', stroke='#173F28', sw=9, so=.55))
a.add(rect(-10, 706, 420, 120, a.lin('#6DB262', '#3F7F4A')), path('M96 706H304L372 830H28Z', a.lin('#F7ECD6', '#E4D0B0')), ''.join(ell(200 + x, y, 24 + (y - 700) * .12, 6, '#D3BC98', o=.55) for x, y in ((-54, 722), (12, 718), (62, 728), (-26, 742), (44, 752), (-84, 758), (98, 760), (0, 778), (-60, 796), (66, 800))))
arch = lambda t, r=138: (200 - r * math.cos(math.pi * t), 392 - r * math.sin(math.pi * t))
for i in range(19): t = i / 18; x, y = arch(t, 146); a.add(at(x, y, wleaf(a, 46), r=(t - .5) * 200 + (28 if i % 2 else -28)))
for i in range(11): t = .04 + i * .092; x, y = arch(t, 142); l = (124, 92, 78, 66, 82, 60, 80, 68, 80, 96, 120)[i]; a.add(g(f'gpBloom b{i%4}', at(x, y - 6, wisteria(a, l, 25))))
a.add(bed(a, -14, 778, 1.02), bed(a, 414, 778, 1.02, -1))
for i, (x, y, s, r, c) in enumerate(((120, 330, .95, -22, 0), (268, 360, 1.15, 18, 1), (92, 520, .8, 24, 1), (322, 560, .9, -16, 0), (206, 470, .7, -8, 0))): a.add(g(f'gpFly y{i}', at(x, y, butterfly(a, s, ('#FFFFFF', '#D9C4F7', '#8A5FCB') if not c else ('#FFF6C9', '#FFD84D', '#C98A12')), r=r)))
a.save(OUT + 'scene.svg')
def border(a, W, H, k, bw):   # pressed flowers all round a white page
    a.add(rect(0, 0, W, H, '#FBF8FF'), rect(bw, bw, W - 2 * bw, H - 2 * bw, 'none', 6, stroke='#CDBBE8', sw=1.4), rect(bw + 6, bw + 6, W - 2 * bw - 12, H - 2 * bw - 12, 'none', 4, stroke='#CDBBE8', sw=.8)); n = int(W / (30 * k)); r = random.Random(5)
    for i in range(n + 1): a.add(at(W * i / n, -8, wleaf(a, 52), r=180 + r.uniform(-50, 50), s=k))
    for i in range(n): t = abs((i + .5) / n - .5) * 2; a.add(at(W * (i + .5) / n, -10, wisteria(a, round((46 + 104 * t ** 2.2) / 14) * 14, 24), s=k))
    for m, x in ((None, -16), (-1, W + 16)): a.add(at(x, H * .56, wleaf(a, 60) , r=60 if not m else -60, s=k), at(x, H * .68, fern(a, 120), r=34 if not m else -34, s=k, sx=m), bed(a, x, H - 4, 1.15 * k, m))
    N = int((W - 200 * k) / (19 * k))
    for i in range(N + 1): t = abs(i / N - .5) * 2; x = 100 * k + (W - 200 * k) * i / N; z = .62 + .75 * t * t; a.add(at(x, H + 6, (fern(a, 50) if i % 5 == 4 else stem(a, r.choice((34, 52, 26, 44)), r.choice((-8, 6, 10, -4)), r.choice((15, 13, 11))) if i % 2 else lavender(a, r.choice((48, 62, 74)))), s=k * z, r=r.uniform(-6, 6)))
    a.add(at(W - 16 * k, H * .235, butterfly(a, .8 * k), r=20), at(bw + 12 * k, H * .42, butterfly(a, .75 * k, ('#FFF6C9', '#FFD84D', '#C98A12')), r=-24), at(W - 18 * k, H * .405, butterfly(a, .62 * k, ('#FFF6C9', '#FFD84D', '#C98A12')), r=-14))
def fsave(a, p): a.svg_ = a.svg; a.svg = lambda: a.svg_().replace('<svg ', '<svg preserveAspectRatio="none" ', 1); a.save(p)
a = Art(400, 820); border(a, 400, 820, 1, 20); fsave(a, OUT + 'cover.svg')
a = Art(1440, 900); border(a, 1440, 900, 1.35, 34); fsave(a, OUT + 'wide.svg')
a = Art(240, 40); a.add(line('M8 22Q60 14 98 22M142 22Q180 14 232 22', '#5E8C56', 1.6), *(at(x, 20, leaf(14, 4.4, '#8CBF6A', '#3F7F4A'), r=d) for x, d in ((30, -62), (46, 118), (66, -58), (82, 118), (158, 62), (174, -118), (194, 58), (212, -118))), at(120, 22, butterfly(a, .62))); a.save(OUT + 'divider.svg')
