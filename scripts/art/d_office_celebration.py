"""Office celebration (office-celebration-001): one tap on the office printer prints the party: a bright sheet, streamers, and cupcakes in the drawer."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/office-celebration-001/assets/')
INK, PLUM, SKY, DSKY, PEACH, COR, YEL, MINT, WH = '#2B2358', '#5B2A86', '#BFE6FB', '#7CC6EE', '#FFC7A3', '#FF6F59', '#FFCB3D', '#4CC9A7', '#FFFFFF'
CS = (COR, YEL, MINT, PLUM, '#3E9BE0')
def streamer(l, w, c, n=5):   # a paper curl rising from (0,0)
    d = 'M0 0' + ''.join(f'q{w*(1 if i%2 else -1)} {-l/n/2:.1f} 0 {-l/n:.1f}' for i in range(n)); return line(d, c, 6) + line(d, '#fff', 1.4, o=.55)
def cupcake(a, h=60, ic=('#FFB3C7', '#F0628A'), top='cherry'):
    k = h / 60; o = path('M-20 -28H20L14 0H-14Z', a.lin('#F9A94B', '#E27D2B', a=0)) + ''.join(line(f'M{x} -28L{x*.7:.1f} 0', '#B95A17', 1.4, o=.55) for x in (-12, -4, 4, 12))
    o += path('M-25 -26Q-29 -38 -17 -40Q-18 -50 -5 -50Q0 -62 7 -50Q19 -49 17 -40Q29 -37 25 -26Q0 -20 -25 -26Z', a.lin(ic[0], ic[1])) + line('M-19 -34Q0 -28 20 -35M-12 -44Q0 -39 13 -45', '#fff', 2, o=.6)
    o += ''.join(at(x, y, rect(-2.6, -1, 5.2, 2, c, 1), r=r) for x, y, r, c in ((-15, -31, 20, YEL), (-3, -34, -40, MINT), (10, -30, 60, WH), (-8, -45, 10, PLUM), (8, -42, -20, YEL)))
    o += circ(0, -58, 5, a.rad('#FF8A7A', '#C9213A', cx=.35, cy=.3)) if top == 'cherry' else rect(-2, -76, 4, 20, '#fff') + line('M-2 -64L2 -68M-2 -71L2 -75', COR, 1.6) + at(0, -76, flame(12))
    return at(0, 0, o, s=k)
def partyhat(a, h=70, c=(COR, '#D9472F')): return path(f'M0 {-h}L{h*.36} -4Q0 7 {-h*.36} -4Z', a.lin(c[0], c[1], a=0)) + ''.join(circ(x * h, y * h, h * .045, q) for x, y, q in ((-.06, -.62, YEL), (.08, -.42, WH), (-.13, -.32, WH), (.17, -.18, YEL), (-.02, -.14, WH), (-.2, -.1, YEL))) + ring(9, 0, at(0, 0, ell(0, -h * .09, h * .03, h * .09, YEL))).join((f'<g transform="translate(0 {-h})">', '</g>'))
def printer(a):   # front view, 240 wide, stands on (0,0); the paper leaves the slot at y = -132
    b = a.lin('#FFFFFF', '#E3E6F5'); d = a.lin('#D4D8EE', '#BCC2E2')
    return shadow(128, 9, .28, INK) + path('M-120 -112Q-120 -132 -100 -132H100Q120 -132 120 -112V-8Q120 0 112 0H-112Q-120 0 -120 -8Z', b) + path('M-120 -58H120V-8Q120 0 112 0H-112Q-120 0 -120 -8Z', d) + rect(-120, -60, 240, 3, '#fff') + \
        rect(-94, -44, 188, 30, '#A9B0D6', 5) + rect(-94, -44, 188, 5, '#8E96C2', 3) + rect(-26, -33, 52, 9, '#fff', 4.5, o=.8) + rect(-100, -116, 66, 38, INK, 7) + rect(-94, -110, 54, 26, '#8FE3FF', 3) + path('M-79 -97L-70 -88L-54 -105', 'none', stroke=INK, sw=4, cap='round') + \
        ''.join(circ(x, -97, 6.5, c) for x, c in ((52, YEL), (72, COR))) + circ(97, -97, 10, MINT) + line('M97 -102V-97', '#fff', 2.4)
SX, SY, SW, SH = 200, 494, 218, 306   # the slot, and the printed sheet
def sheet(a):   # stands on (0,0) and is SH tall; the middle is left empty for the name
    r = a.rng; o = rect(-SW/2, -SH, SW, SH + 6, a.lin('#FFFFFF', '#FFF7F0'), 3) + rect(-SW/2, -SH, SW, 5, COR, 2)
    o += line(f'M{-SW/2} {-SH+16}Q0 {-SH+58} {SW/2} {-SH+16}', INK, 1.4) + ''.join((lambda t: at(-SW/2 + SW * t, -SH + 16 + 84 * t * (1 - t), path('M-10 0H10L0 21Z', CS[i % 5]), r=(.5 - t) * -34))((i + .5) / 9) for i in range(9))
    o += ''.join(at(x, y, rect(-3.4, -1.7, 6.8, 3.4, r.choice(CS), .8) if i % 3 else circ(0, 0, 2.6, r.choice(CS)), r=r.uniform(0, 180)) for i, (x, y) in enumerate([(s * r.uniform(88, 101), -SH + 70 + j * 20) for j in range(10) for s in (-1, 1)]))
    o += at(-44, -14, cupcake(a, 48, ('#BFEFE2', '#4CC9A7'))) + at(0, -10, cupcake(a, 52)) + at(44, -14, cupcake(a, 48, ('#FFE9A8', '#FFC02E')))
    return o
def scene():
    a = Art(400, 820); r = a.rng
    a.add(rect(0, 0, 400, 620, a.lin('#A9DCF8', '#CDECFC', '#E8F7FF')))
    # office behind: a big window with soft blocks, a wall clock would only say work, so there is a calendar with one ringed day
    a.add(rect(-6, 214, 134, 250, '#fff', 4), rect(0, 220, 58, 238, a.lin('#FFE2CC', '#FFF3E6')), rect(64, 220, 58, 238, a.lin('#FFE2CC', '#FFF3E6')), f'<g clip-path="{a.clip(rect(0, 220, 122, 238, "#000"))}">' + at(0, 458, skyline(a, 122, 0, '#F6B690', '#FFF1D8', 5, 110)) + '</g>', rect(56, 214, 9, 250, '#fff'), rect(-6, 334, 134, 7, '#fff'), rect(-10, 460, 144, 10, '#F4FBFF', 3))
    a.add(at(334, 300, rect(-42, -40, 90, 100, DSKY, 6, o=.45) + rect(-45, -44, 90, 100, '#fff', 5) + rect(-45, -44, 90, 22, COR, 5) + ''.join(circ(-32 + (i % 5) * 16, -8 + (i // 5) * 15, 4, '#D5DBF0') for i in range(20)) + circ(16, 22, 9.5, 'none', stroke=COR, sw=2.6) + circ(16, 22, 4, INK) + circ(-26, -44, 3, INK) + circ(26, -44, 3, INK)))
    a.add(rect(262, 402, 150, 7, '#fff', 2), rect(262, 409, 150, 4, DSKY, o=.5), *(rect(272 + i * 17, 402 - h, 14, h, c, 2) + rect(275 + i * 17, 402 - h + 8, 8, 9, '#fff', 1, o=.85) for i, (h, c) in enumerate(((50, PLUM), (50, COR), (50, MINT), (44, YEL)))), at(368, 402, path('M-15 -24H15L11 0H-11Z', COR) + ''.join(at(x, -22, leaf(l, 8, '#5FD0AE', '#208A6C'), r=q) for x, l, q in ((-3, 34, -40), (3, 36, 38), (0, 46, 0)))))
    a.add(g('bunt', bunting(a, 400, -4, 7, 11, CS)))
    # streamers wait inside the printer
    cl = a.clip(rect(0, 0, 400, SY, '#000')); 
    a.add(f'<g clip-path="{cl}">', *(g(f'stm m{i}', at(x, 620, streamer(l, w, c, n), r=q)) for i, (x, l, w, c, n, q) in enumerate(((112, 350, 26, COR, 6, -9), (292, 340, 26, MINT, 6, 9), (96, 250, 22, YEL, 5, -17), (306, 262, 22, PLUM, 5, 17)))), g('sheet', at(SX, SY + 4, sheet(a))), '</g>')
    a.add(rect(0, 622, 400, 198, a.lin('#FFC9A6', '#F6A173')), rect(0, 612, 400, 14, a.lin('#FFE3CF', '#FFCFAE')), rect(0, 626, 400, 7, '#D97F4F', o=.35))
    a.add(g('prn', at(SX, SY + 132, printer(a)), rect(SX - SW/2 - 8, SY - 5, SW + 16, 8, INK, 4)))
    a.add(at(40, 622, shadow(24, 5, .25, INK) + path('M-19 -44H19V-8Q19 0 11 0H-11Q-19 0 -19 -8Z', a.lin('#7D4AAE', PLUM, a=0)) + line('M19 -34Q33 -34 31 -21Q29 -10 18 -12', PLUM, 6) + ell(0, -44, 19, 4, '#3E1B60') + star5(9, YEL).join(('<g transform="translate(0 -23)">', '</g>'))))
    # the drawer: front view; it slides out towards the guest
    a.add(rect(66, 646, 268, 82, '#8E4526', 6), rect(74, 654, 252, 70, a.lin('#6B2F1A', '#A9593A')), f'<g clip-path="{a.clip(rect(66, 560, 268, 164, "#000"))}">', g('cups', *(at(x, 742, cupcake(a, 62, c, t)) for x, c, t in ((112, ('#FFB3C7', '#F0628A'), 'cherry'), (171, ('#BFEFE2', '#4CC9A7'), 'candle'), (230, ('#FFE9A8', '#FFC02E'), 'cherry'), (288, ('#D9C2F2', '#9C6BD0'), 'candle')))), '</g>')
    a.add(g('front', rect(60, 642, 280, 92, a.lin('#FFD9BF', '#FBB88F'), 8) + rect(68, 650, 264, 76, 'none', 5, stroke='#E08A59', sw=2) + rect(160, 678, 80, 13, a.lin('#fff', '#C9CEE8'), 6.5) + rect(162, 692, 76, 4, '#D97F4F', 2, o=.5)))
    a.add(rect(0, 646, 48, 200, a.lin('#FFD9BF', '#FBB88F'), 6), rect(352, 646, 60, 200, a.lin('#FFD9BF', '#FBB88F'), 6))
    a.save(OUT + 'scene.svg')
def cover():   # the desk, ten minutes later
    a = Art(400, 480); r = a.rng
    a.add(rect(0, 0, 400, 480, a.lin('#A9DCF8', '#D7F0FD')), at(210, 200, glow(a, 230, '#fff', .8)), bunting(a, 400, 6, 14, 10, CS), confetti(a, 46, 400, 270, CS))
    a.add(rect(0, 352, 400, 128, a.lin('#FFC9A6', '#F6A173')), rect(0, 344, 400, 14, '#FFE3CF'), rect(0, 358, 400, 6, '#D97F4F', o=.35))
    # monitor wearing a party hat
    a.add(at(214, 348, shadow(64, 7, .25, INK) + path('M-22 -40H22L30 0H-30Z', a.lin('#E8EBF8', '#B4BBDD')) + rect(-112, -196, 224, 160, INK, 12) + rect(-103, -187, 206, 142, a.lin('#6A35A0', '#3E1B70'), 5) + g('', *(at(r.uniform(-94, 94), r.uniform(-178, -56), rect(-3.4, -1.7, 6.8, 3.4, r.choice((COR, YEL, MINT, '#8FE3FF')), .8), r=r.uniform(0, 180)) for _ in range(34))) + at(0, -58, cake(a, 104, ('#FFD9C4', COR, '#FFF6EC'), 2, '#fff')) + ''.join(at(x, -58 + cake_top(104, 2), candle(a, 24, (YEL, COR))) for x in (-14, 0, 14))))
    a.add(at(122, 158, partyhat(a, 82), r=-17))
    a.add(at(60, 372, shadow(34, 7, .25, INK) + cupcake(a, 104, top='candle')), at(352, 376, shadow(34, 6, .25, INK) + cupcake(a, 86, ('#BFEFE2', '#4CC9A7'))))
    # keyboard with streamers across it, stapler
    a.add(at(206, 400, ell(0, 16, 118, 9, '#B4552A', o=.3) + path('M-100 -16H100L112 14Q112 18 106 18H-106Q-112 18 -112 14Z', a.lin('#fff', '#D9DDF1')) + ''.join(rect(-92 + i * 15.6 - j * 3, -11 + j * 9, 12.4 + j * .4, 6.4, (COR if (i, j) == (11, 2) else YEL if (i, j) == (3, 0) else MINT if (i, j) == (7, 1) else '#A9B0D6'), 1.6) for j in range(3) for i in range(12))))
    a.add(line('M-10 448Q40 414 88 440T186 442T290 446T410 430', COR, 8), line('M-10 445Q40 411 88 437T186 439T290 443T410 427', '#fff', 1.6, o=.5), line('M-10 470Q60 494 120 462T240 470T410 462', MINT, 8), line('M-10 467Q60 491 120 459T240 467T410 459', '#fff', 1.6, o=.5))
    a.save(OUT + 'cover.svg')
def divider():
    a = Art(240, 40); a.add(line('M10 20q12 -13 24 0t24 0t24 0', COR, 5), line('M230 20q-12 -13 -24 0t-24 0t-24 0', MINT, 5), at(120, 38, cupcake(a, 36))); a.save(OUT + 'divider.svg')
scene(); cover(); divider()
