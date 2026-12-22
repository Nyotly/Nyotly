"""Film screening (film-screening-001): a single-screen deco cinema on a wet monsoon street; tear the ticket, doors open, sign lights."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/film-screening-001/assets/')
TE, TD, CO, CD, CR, GO = '#14747A', '#0A3C44', '#E8604C', '#A93226', '#FFF0D9', '#F5B84B'
FS = 'Limelight,Josefin Sans,Futura,Century Gothic,sans-serif'
def txt(x, y, s, size, c, ls=0): return f'<text x="{x}" y="{y}" font-family="{FS}" font-size="{size}" letter-spacing="{ls}" text-anchor="middle" fill="{c}">{s}</text>'
def block(a, x0, x1, top, bot, f, r=16): return path(f'M{x0} {bot}V{top+r}Q{x0} {top} {x0+r} {top}H{x1-r}Q{x1} {top} {x1} {top+r}V{bot}Z', f)
def poster(a, k):   # 40 x 58, invented film art without titles
    b = [('#F5B84B', CD), ('#1F7A7A', CR), (CO, '#2B1A3E'), ('#33264F', GO)][k]
    art = [ell(20, 58, 26, 22, b[1]) + circ(20, 20, 9, CR), path('M0 58L20 14L40 58Z', b[1]) + circ(30, 12, 5, GO), path('M6 58Q8 26 20 24Q32 26 34 58Z', b[1]) + circ(20, 17, 7, b[1]) + line('M8 8H32', CR, 2), path('M4 40Q20 10 36 40Z', b[1]) + line('M20 40V52q0 4-5 3', b[1], 2)][k]
    return rect(-4, -4, 48, 66, '#5E3A28', 2) + rect(-2, -2, 44, 62, GO, 1) + rect(0, 0, 40, 58, b[0]) + f'<g clip-path="{a.clip(rect(0, 0, 40, 58, "#fff"))}">{art}</g>' + path('M0 0H16L0 30Z', '#fff', o=.18)
def lamp(a): return rect(-2.5, -150, 5, 150, '#0B2A33') + path('M-9 0H9L5-14H-5Z', '#0B2A33') + rect(-13, -154, 26, 4, '#0B2A33', 2) + g('fm-lit', *(at(x, -146, glow(a, 34, '#FFE0A0', .8)) for x in (0,))) + ''.join(at(x, -166, circ(0, 0, 8, '#FFEFC9') + rect(-4, 7, 8, 5, '#0B2A33')) for x in (-13, 13)) + at(0, -176, circ(0, 0, 9, '#FFEFC9') + rect(-4, 8, 8, 14, '#0B2A33'))
def cinema(a):
    wall = a.lin('#F2D7AE', '#D9AC8A', '#B57F70'); wl = a.lin('#C99A80', '#FBE6C4', '#D9AC8A', a=0); o = ''
    o += block(a, 26, 374, 372, 594, wall) + block(a, 74, 326, 338, 594, a.lin('#F6DFB9', '#D3A282')) + block(a, 116, 284, 300, 594, a.lin('#FBE8C8', '#D9AC8A'))
    for y in (384, 392, 400): o += line(f'M32 {y}H112M288 {y}H368', TE, 2.6)
    for y in (350, 357): o += line(f'M82 {y}H114M286 {y}H318', CO, 2.4)
    for x in (54, 88, 312, 346): o += circ(x, 420, 11, '#8A5548') + circ(x, 420, 9, '#25404F') + line(f'M{x-9} 420H{x+9}M{x} 411V429', '#F2D7AE', 1.4)
    for i, (x, t) in enumerate(((128, 286), (140, 268), (152, 250), (238, 250), (250, 268), (262, 286))): o += block(a, x, x + 10, t, 440, a.lin(TD, TE, '#4FB0AC', a=0), 5)
    o += block(a, 164, 236, 232, 440, wl, 34) + block(a, 172, 228, 243, 440, a.lin(CD, CO, CD, a=0), 27) + rect(197, 219, 6, 16, TE, 2) + circ(200, 217, 4.5, GO) + rect(192, 226, 16, 3, GO)
    for i, c in enumerate('CINEMA'): o += txt(200, 280 + i * 28, c, 25, '#7A1E17')
    o += rect(26, 482, 348, 112, a.lin('#7D4A42', '#A86C5C')) + ''.join(rect(x, 482, 9, 112, a.lin('#9A5E50', '#F2D7AE', '#9A5E50', a=0)) for x in (30, 101, 290, 361))
    o += ''.join(at(x, y, poster(a, k)) for k, (x, y) in enumerate(((50, 506), (310, 506)))) + rect(26, 588, 348, 8, '#5E3A34')
    return o
def doors(a):
    o = rect(116, 486, 168, 106, '#2A1714') + g('fm-hall', rect(118, 488, 164, 104, a.rad('#FFFBE8', '#FFD98A', '#E8873E', cx=.5, cy=.45, r=.7)), path('M150 592V540Q200 520 250 540V592Z', '#C9502E', o=.55), rect(176, 506, 48, 28, '#FFFFFF', 2, o=.9), path('M118 488H146Q138 540 126 592H118ZM282 488H254Q262 540 274 592H282Z', '#A93226'))
    for i, x in enumerate((118, 159, 200, 241)):
        leaf_ = rect(x, 488, 41, 104, a.lin(TD, TE, TD, a=0)) + rect(x + 5, 494, 31, 74, a.lin('#23424C', '#4C7480'), 3) + path(f'M{x+5} 568L{x+36} 494V516L{x+18} 568Z', '#fff', o=.12) + ''.join(path(f'M{x+20.5+s*15.5:.1f} 494Q{x+20.5+s*3:.1f} 531 {x+20.5+s*15.5:.1f} 568', stroke=GO, sw=1.6) for s in (-1, 1)) + rect(x + (33 if i % 2 == 0 else 4), 526, 4, 22, GO, 2) + rect(x + 5, 574, 31, 12, GO, 1, o=.75)
        o += g(f'fm-door d{i}', leaf_)
    return o
def canopy(a):
    o = path('M34 478H366L352 490H48Z', '#4A231F') + block(a, 26, 374, 436, 480, a.lin(CO, CD), 14) + rect(56, 443, 288, 28, '#FFF8E8', 5, stroke=GO, sw=2) + line('M58 452.5H342M58 462H342', '#E5D3B4', 1) + txt(200, 466, 'WELCOME', 24, '#22151A', 7)
    b = [(x, 475.5) for x in range(40, 366, 13)] + [(x, 439.5) for x in range(46, 360, 13)]
    o += ''.join(circ(x, y, 2.4, '#8a5a3a') for x, y in b)
    lit = lambda k: g(f'fm-bulb b{k}', ''.join(at(x, y, a.sym(circ(0, 0, 7, a.rad(('#FFE9A8', 0, .9), ('#FFC24A', 1, 0))) + circ(0, 0, 2.7, '#FFFBE6'))) for i, (x, y) in enumerate(b) if i % 2 == k))
    return o + lit(0) + lit(1)
def edge(x, y0, y1, d=1):   # the torn, perforated edge as path points
    n = 11; return ''.join(f'L{x + (3.4 if i % 2 else -2.2) * d:.1f} {y0 + (y1 - y0) * i / n:.1f}' for i in range(n + 1))
def ticket(a):
    y0, y1, xs = 606, 692, 262; f = a.lin('#FFF6E2', '#F3D9AE', a=30); r = 9
    sc = lambda x: ''.join(circ(x, y, 3.2, '#22303a') for y in range(616, 690, 11))
    L = f'M52 {y0}L{xs} {y0}' + edge(xs, y0, y1) + f'L52 {y1}A{r} {r} 0 0 0 43 {y1-r}V{y0+r}A{r} {r} 0 0 0 52 {y0}Z'
    Rr = f'M{xs} {y0}' + edge(xs, y0, y1) + f'L350 {y1}A{r} {r} 0 0 1 359 {y1-r}V{y0+r}A{r} {r} 0 0 1 350 {y0}Z'
    main = path(L, '#000', o=.35, t='translate(4 7)') + path(L, f) + rect(56, 614, 196, 70, 'none', 3, stroke=CO, sw=1.6) + rect(60, 618, 188, 62, 'none', 2, stroke=CO, sw=.7) + txt(154, 657, 'ADMIT ONE', 27, CD, 1) + line('M84 667H224', CO, 1) + ''.join(star5(4, CO) if 0 else at(x, 628, star5(4, CO)) for x in (130, 154, 178))
    stub = path(Rr, '#000', o=.35, t='translate(4 7)') + path(Rr, a.lin('#FFF6E2', '#F0CF9E', a=30)) + rect(271, 614, 79, 70, CO, 3) + rect(275, 618, 71, 62, 'none', 2, stroke='#FFE9C8', sw=.8) + at(310, 641, reel(13, '#FFF0D9', CO)) + txt(310, 673, 'YOUR SEAT', 10.5, '#FFF6E2', .4)
    return g('fm-tm', main) + g('fm-stub', stub, svg_origin=True)
def reel(r, c, hole): return circ(0, 0, r, c) + ''.join(circ(*pt(r * .58, i * 72 - 90), r * .24, hole) for i in range(5)) + circ(0, 0, r * .13, hole)
def scene(a):
    a.add(rect(0, 0, 400, 820, a.lin(('#0B2A3D', 0), ('#14505C', .3), ('#C46A5C', .56), ('#F2A765', .7), ('#F2A765', 1)))); a.add(stars(a, 34, 400, 210, '#FFF3D0'))
    a.add(*(at(x, y, f'<g opacity="{o}">{ell(0, 0, w, h, c)}{ell(-w*.5, 5, w*.7, h*.7, c)}{ell(w*.55, 4, w*.6, h*.65, c)}</g>') for x, y, w, h, c, o in ((60, 300, 70, 11, '#7A4A5E', .55), (350, 270, 80, 12, '#5A4A60', .5), (330, 340, 60, 8, '#E88E6C', .6), (30, 352, 50, 7, '#F2A765', .6))))
    a.add(g('fm-beam q0', path('M112 372L-60-40H40Z', a.lin(('#FFF3C8', 0, .16), ('#FFF3C8', 1, .5))), svg_origin=True), g('fm-beam q1', path('M288 372L360-40H460Z', a.lin(('#FFF3C8', 0, .16), ('#FFF3C8', 1, .5))), svg_origin=True))
    a.add(path('M0 470H30V420H0ZM400 470H372V404H400Z', '#3E3448'), rect(0, 440, 40, 160, '#33303F'), rect(362, 430, 40, 170, '#33303F'))
    a.add(cinema(a), g('fm-dim', path('M26 594V388Q26 372 42 372H74V354Q74 338 90 338H116V316Q116 300 128 298V286Q133 276 140 280V268Q145 260 152 262V250Q158 240 164 262Q168 232 200 232Q232 232 236 262Q242 240 248 250V262Q255 260 260 268V280Q267 276 272 286V298Q284 300 284 316V338H310Q326 338 326 354V372H358Q374 372 374 388V594Z', '#16202F', o=.42)))
    a.add(doors(a), canopy(a))
    neon = ''.join(txt(200, 280 + i * 28, c, 25, '#FFF6D8') for i, c in enumerate('CINEMA'))
    a.add(g('fm-lit', at(200, 340, glow(a, 150, '#FF9A6A', .55)), path('M172 440V270Q172 243 200 243Q228 243 228 270V440', stroke='#FFD98A', sw=2.4), *(line(f'M{x+5} {t+8}V432', '#9BF2E6', 2.2) for x, t in ((128, 286), (140, 268), (152, 250), (238, 250), (250, 268), (262, 286))), neon, line('M32 392H112M288 392H368', '#9BF2E6', 2), *(circ(x, 420, 9, '#FFD98A') + line(f'M{x-9} 420H{x+9}M{x} 411V429', '#A86C5C', 1.4) for x in (54, 88, 312, 346)), *(at(x, 512, glow(a, 46, '#FFE0A0', .55)) for x in (70, 330))))
    a.add(rect(0, 594, 400, 226, a.lin('#4A4250', '#2B2C3B', '#171C2A')), rect(0, 594, 400, 5, '#8A7068'))
    a.add(''.join(rect(x, y, w, 1.6, '#C98A74', .8, o=.35) for x, y, w in ((20, 612, 60), (300, 616, 80), (90, 706, 110), (240, 714, 90), (10, 734, 80), (300, 742, 70), (130, 756, 120), (40, 786, 90), (220, 792, 110))))
    a.add(g('fm-lit', path('M118 594H282L350 820H50Z', a.lin(('#FFDE97', 0, .85), ('#F28A4A', .55, .35), ('#F28A4A', 1, 0))), *(rect(x, y, w, 3, c, 1.5, o=.55) for x, y, w, c in ((170, 700, 60, '#FF9A6A'), (160, 716, 90, '#FFE0A0'), (178, 734, 50, '#FF9A6A'), (150, 752, 100, '#FFE0A0'), (70, 706, 40, '#9BF2E6'), (296, 708, 44, '#9BF2E6'), (180, 772, 44, '#FF9A6A'), (60, 728, 26, '#9BF2E6')))))
    for x in (14, 386): a.add(at(x, 604, lamp(a)))
    a.add(ticket(a))
def house(a, W, H, mx, mt, mb, seat_w):   # the page's border: a deco auditorium round a lit screen
    S = '#FFF3E2'; a.add(rect(0, 0, W, H, a.lin(TD, '#0E555C', TD)))
    fx = W / 2; n = 25
    a.add(*(path(f'M{fx} {mt+30}L{fx+math.cos(math.pi*(i+.18)/n)*W*.75:.1f} {mt+30-math.sin(math.pi*(i+.18)/n)*W*.75:.1f}L{fx+math.cos(math.pi*(i+.82)/n)*W*.75:.1f} {mt+30-math.sin(math.pi*(i+.82)/n)*W*.75:.1f}Z', '#14747A' if i % 2 else '#1B8C8C') for i in range(n)))
    for y in range(int(mt + 40), int(H), 22): a.add(line(f'M0 {y}H{mx-14}M{W-mx+14} {y}H{W}', '#1B8C8C', 2.4, o=.75))
    st = 18 if W < 600 else 34
    def step(k, c):   # stepped corners at the top of the screen
        d = k; return path(f'M{mx-d} {H}V{mt+st*2-d}H{mx+st-d}V{mt+st-d}H{mx+st*2-d}V{mt-d}H{W-mx-st*2+d}V{mt+st-d}H{W-mx-st+d}V{mt+st*2-d}H{W-mx+d}V{H}Z', c)
    a.add(step(14, CD), step(11, CO), step(6, GO), step(4, TD), step(0, S))
    a.add(at(fx, mt - 16, circ(0, 0, 21 if W < 600 else 34, TD) + reel(17 if W < 600 else 28, GO, TD)))
    a.add(rect(0, H - mb, W, mb, a.lin((S, 0, 0), ('#F2C9A0', .35, .7), ('#0A3C44', 1))))
    sh = lambda c1, c2, e: path('M-24 60V8Q-24-12 0-12Q24-12 24 8V60Z', a.lin(c1, c2)) + path('M-24 60V8Q-24-12 0-12Q24-12 24 8', stroke=e, sw=1.4) + line('M-12 0V50M0-3V50M12 0V50', c2, 1.6, o=.7)
    k = seat_w / 50
    for row, (y, s, c) in enumerate(((H - mb * .62, .86, ('#C94A39', '#7E2219', '#F2A28E')), (H - mb * .34, 1.08, (CO, CD, '#FFC4A8')))):
        x = -(seat_w * s / 2) * (row % 2)
        while x < W + seat_w: a.add(at(x, y, sh(*c), s=k * s)); x += seat_w * s * 1.06
a = Art(); scene(a); a.save(OUT + 'scene.svg')
a = Art(400, 820); house(a, 400, 820, 30, 84, 118, 46); open(OUT + 'cover.svg', 'w').write(a.svg().replace('<svg ', '<svg preserveAspectRatio="none" ', 1))
a = Art(1440, 900); house(a, 1440, 900, 210, 100, 170, 78); open(OUT + 'wide.svg', 'w').write(a.svg().replace('<svg ', '<svg preserveAspectRatio="none" ', 1))
a = Art(240, 40); a.add(rect(8, 13, 78, 14, TE, 2), rect(154, 13, 78, 14, TE, 2), *(rect(x, y, 4, 2.6, '#FFF3E2', .8) for x0 in (12, 158) for x in range(x0, x0 + 72, 8) for y in (15, 22.4)), at(120, 20, reel(17, CO, '#FFF3E2'))); a.save(OUT + 'divider.svg')
