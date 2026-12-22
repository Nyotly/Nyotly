"""Office retirement (office-retirement-001): the guest winds a gold wristwatch; the office door opens on a garden in evening light."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/office-retirement-001/assets/')
G1, G2, G3, G4 = '#6E4E14', '#F1D68A', '#B98A32', '#FFF3CB'
OL, OL2, OL3, NIGHT = '#4B5424', '#343B18', '#6D7738', '#20250F'
def gold(a, d=0): return a.lin(G1, G2, G3, G4, G3, G1, a=d)
def watch(a, R0=86, live=True):   # centred on (0,0); strap runs up and down
    w = R0 * .98; st = a.lin('#4A2A16', '#8A5530', '#6A3D20', '#3A2010', a=0); o = ''
    for s in (-1, 1):
        L = R0 * 2.72 if s > 0 else R0 * 2.5
        b = path(f'M{-w/2} 0V{L*.62}Q{-w*.44} {L*.93} {-w*.3} {L}Q0 {L*1.05} {w*.3} {L}Q{w*.44} {L*.93} {w/2} {L*.62}V0Z', st) + line(f'M{-w*.41} 0V{L*.62}Q{-w*.36} {L*.9} {-w*.24} {L*.95}Q0 {L*.99} {w*.24} {L*.95}Q{w*.36} {L*.9} {w*.41} {L*.62}V0', '#E2B684', 1.5, dash='5 4', o=.75)
        if s > 0: b += ''.join(ell(0, L * (.56 + i * .085), 4, 5, '#1E0F07') + ell(0, L * (.56 + i * .085) - 1, 4, 5, 'none', stroke='#B07A48', sw=.8) for i in range(5))
        else: b += rect(-w * .54, L * .74, w * 1.08, R0 * .13, a.lin('#5A3318', '#8A5530', '#4A2A16', a=0), 3)
        o += b if s > 0 else f'<g transform="scale(1 -1)">{b}</g>'
    lug = ''.join(path(f'M{x*w*.36} {y*R0*.86}L{x*w*.62} {y*R0*.72}L{x*w*.62} {y*R0*1.18}Q{x*w*.6} {y*R0*1.26} {x*w*.5} {y*R0*1.24}Z', gold(a)) for x in (-1, 1) for y in (-1, 1))
    crown = g('crown', at(R0 + 13, 0, rect(-9, -13, 18, 26, gold(a, 90), 4) + ''.join(rect(-7, -10.5 + i * 4.4, 15, 1.6, G1, .8, o=.65) for i in range(5))))
    o += lug + crown + circ(0, 0, R0 * 1.06, gold(a, 55)) + circ(0, 0, R0 * .99, gold(a, 235)) + circ(0, 0, R0 * .9, G1) + circ(0, 0, R0 * .875, a.rad('#FFFDF2', '#F6EED2', ('#DCCB99', 1), cx=.42, cy=.36, r=.75))
    o += ring(60, R0 * .8, rect(-.5, -2.2, 1, 4.4, OL2, o=.6)) + ring(12, R0 * .69, path(f'M-2.6 {-R0*.085}H2.6L1.4 {R0*.085}H-1.4Z', gold(a), stroke=G1, sw=.4)) + circ(0, 0, R0 * .52, 'none', stroke=G3, sw=.8, o=.6)
    o += at(0, R0 * .36, circ(0, 0, R0 * .19, '#EFE3BE', stroke=G3, sw=1) + ring(12, R0 * .15, rect(-.4, -1.5, .8, 3, OL2)) + g('sec', circ(0, 0, R0 * .19, '#fff', fo=0) + line(f'M0 {R0*.04}V{-R0*.14}', '#8C2F1B', 1.3)))
    h = lambda L, b, c: path(f'M{-b*.4} {R0*.12}L{-b} {-L*.42}L0 {-L}L{b} {-L*.42}L{b*.4} {R0*.12}Z', c)
    o += g('hr', circ(0, 0, R0 * .7, '#fff', fo=0) + h(R0 * .44, 4.6, OL2), **({} if live else {'t': 'rotate(150)'})) + g('mn', circ(0, 0, R0 * .7, '#fff', fo=0) + h(R0 * .67, 3.6, OL), **({} if live else {'t': 'rotate(0)'})) + circ(0, 0, 5, gold(a, 45)) + circ(0, 0, 1.8, G1)
    return o + path(f'M{-R0*.62} {-R0*.6}A{R0*.86} {R0*.86} 0 0 1 {R0*.3} {-R0*.8}Q{-R0*.2} {-R0*.52} {-R0*.62} {-R0*.6}Z', '#fff', o=.4)
def champa(a, r=12): return ring(5, 0, petal(r, r * .4, a.rad(('#FFD257', 0), ('#FFF2C4', .45), ('#FFFFFF', 1), cy=1, r=1))) 
def champatree(a, h=300, dark=False):   # frangipani: forked grey-brown limbs, long leaves in rosettes, white flowers
    b = a.lin('#8C7A5C', '#5E4C35', a=0) if not dark else a.lin('#6A5A3C', '#33291A', a=0); k = h / 300
    o = path('M-13 0Q-8 -60 -11 -108L-52 -168L-44 -174L-4 -128Q-4 -160 -22 -214L-13 -217Q4 -176 6 -128L54 -186L62 -180L15 -108Q10 -50 17 0Z', b)
    lf = a.sym(leaf(52, 9, '#7E9A48' if not dark else '#5E7434', '#4F6B2A' if not dark else '#3B4C1E'))
    for x, y in ((-50, -172), (-18, -216), (58, -184), (-78, -206), (22, -232), (84, -218), (-46, -246), (56, -254), (4, -270)):
        o += line(f'M{x*.8:.0f} {y+26}L{x} {y}', '#6A583D' if not dark else '#3A2F1E', 6) + ring(9, 0, lf, 10 + x) + at(x, y, '')
        o = o.replace(ring(9, 0, lf, 10 + x), at(x, y, ring(9, 0, lf, 10 + x)))
    o += ''.join(at(x + dx, y + dy, champa(a, 11)) for x, y in ((-50, -178), (-14, -226), (60, -192), (-80, -214), (24, -242), (86, -226), (4, -278), (-44, -254), (58, -262)) for dx, dy in ((0, 0), (13, 7), (-10, 9)))
    return at(0, 0, o, s=k)
def bench(a, w=170, c=('#A8703C', '#6B4220')):   # garden bench, front view, on (0,0); newspaper and spectacles waiting
    f = a.lin(*c); k = w / 170
    o = shadow(92, 8, .3, NIGHT) + ''.join(path(f'M{x} -92Q{x-3*s} -50 {x} 0H{x+7*s}Q{x+5*s} -50 {x+8*s} -92Z', '#2B2F18') for x, s in ((-80, 1), (80, -1))) + ''.join(rect(-82, y, 164, 11, f, 3) for y in (-92, -77, -62)) + path('M-86 -44H86L90 -32H-90Z', f) + rect(-90, -32, 180, 5, c[1], 2)
    o += line('M-84 -58Q-96 -56 -90 -40M84 -58Q96 -56 90 -40', '#2B2F18', 5) + at(34, -42, path('M-26 0L-20 -9H24L28 0Z', '#F4EFDD') + line('M-16 -6H20M-18 -3H22', '#8A8468', 1.2)) + at(-36, -42, circ(-7, -5, 5, '#fff', fo=.35, stroke=G3, sw=1.6) + circ(7, -5, 5, '#fff', fo=.35, stroke=G3, sw=1.6) + line('M-2 -6Q0 -8 2 -6M12 -6l9 4', G3, 1.6))
    return at(0, 0, o, s=k)
def can(a, h=52):   # brass watering can
    k = h / 52; m = gold(a); return at(0, 0, shadow(30, 5, .3, NIGHT) + line('M18 -30Q44 -38 40 -14Q36 -2 20 -6', G3, 4) + path('M-18 -34H18L22 0H-22Z', m) + path('M-20 -12L-52 -44L-46 -47L-18 -24Z', G3) + path('M-56 -40L-44 -54L-40 -50L-52 -37Z', G2) + ell(0, -34, 18, 3.6, G1) + line('M-14 -35Q0 -58 14 -35', G3, 3.6), s=k)
def pot(a, h=46, c=('#C77A4B', '#8E4A28'), fl='#E9A13B'):
    k = h / 46; return at(0, 0, shadow(20, 4, .3, NIGHT) + ''.join(at(x, -26, leaf(l, 8, '#7E9A48', '#4F6B2A'), r=q) for x, l, q in ((-6, 30, -48), (6, 30, 46), (-3, 36, -20), (4, 36, 22))) + ''.join(at(x, y, marigold(a, 8, ('#FFD56A', fl, '#A8641A'))) for x, y in ((-14, -46), (3, -56), (17, -44), (-2, -40))) + path('M-17 -26H17L12 0H-12Z', a.lin(c[0], c[1], a=0)) + rect(-19, -30, 38, 7, c[0], 2), s=k)
def garden(a, W=400, H=820, hor=470, dusk=False):
    r = a.rng; o = rect(0, 0, W, H, a.lin('#FFF3CE', '#FBE0A0', '#F0C878') if not dusk else a.lin(('#262B14', 0), ('#2B3116', .42), ('#5A5524', .72), ('#A88A3C', 1)))
    c1, c2, c3 = ('#B9BE7E', '#8D9A53', '#6D7F3A') if not dusk else ('#4C4E22', '#3A4020', '#2E3519')
    o += (at(W * .74, hor - 96, sun(a, 28, ('#FFFDF0', '#FFE08A'))) if not dusk else '') + hills(W, hor - 20, 80, c1, 3, H) + hills(W, hor + 6, 44, c2, 4, H, 1)
    o += rect(0, hor + 10, W, H, a.lin(c3, '#4F602A' if not dusk else '#232913'))
    o += ''.join(ell(x, hor + 14 + r.uniform(-4, 5), r.uniform(20, 34), r.uniform(15, 24), r.choice((c3, '#5E7233' if not dusk else '#343C1C'))) for x in range(-10, W + 30, 26))
    return o + rect(0, hor + 18, W, H, a.lin('#93A354', '#5F7333') if not dusk else a.lin('#3B4420', '#232913'))
def scene():
    a = Art(400, 820); H = 470
    a.add(garden(a, hor=H), path(f'M176 {H+18}H224Q230 600 330 840H40Q160 600 176 {H+18}Z', a.lin('#F6E6BC', '#D9BE86')), *(line(f'M{200-26-(y-H)*.24:.0f} {y}Q200 {y+7} {200+26+(y-H)*.24:.0f} {y}', '#B99A5E', 1.2, o=.6) for y in (520, 552, 592, 640)))
    a.add(at(66, 612, champatree(a, 330)), at(316, 574, bench(a, 128)), at(262, 640, can(a, 40)), *(at(x, y, pot(a, h)) for x, y, h in ((36, 672, 58), (84, 690, 50), (352, 664, 56), (316, 690, 46))))
    a.add(g('air', *(at(r_x, r_y, champa(a, 6)) for r_x, r_y in ((150, 560), (128, 640), (236, 588), (170, 690), (40, 640)))))
    # the office door: two olive leaves with frosted panes; a brass plate on the left one
    for s, n in ((-1, 'dl'), (1, 'dr')):
        x0 = 0 if s < 0 else 200; f = a.lin('#3A421B', '#59632C', '#434B20', a=0); X = lambda v: x0 + v
        p = rect(x0, 0, 200, 720, f) + rect(X(30), 218, 140, 214, a.lin('#D9D3A2', '#A9AC74', '#C6C48F', a=60), 3) + rect(X(30), 218, 140, 214, 'none', 3, stroke='#262B12', sw=5, o=.7) + ''.join(line(f'M{X(30+i*28)} 220V430', '#F6F0C8', 5, o=.2) for i in range(1, 5)) + path(f'M{X(33)} 380L{X(120)} 221H{X(150)}L{X(48)} 429H{X(33)}Z', '#fff', o=.16)
        p += ''.join(rect(X(30), y, 140, h, a.lin('#363D18', '#535C29'), 3) + rect(X(30), y, 140, 3, '#1F240E', 1, o=.8) + rect(X(30), y + h - 3, 140, 2, '#8A9450', 1, o=.6) for y, h in ((462, 192), (0, 190)))
        hx = X(182 if s < 0 else 18); p += rect(hx - 6, 440, 12, 104, gold(a), 6) + ''.join(circ(hx, y, 8, gold(a, 45)) for y in (448, 536)) + rect(X(8), 672, 184, 34, gold(a, 60), 2) + rect(X(199 if s < 0 else 0), 0, 1.5, 720, '#14180A')
        if s < 0: p += rect(42, 178, 118, 32, '#14180A', 4, o=.4) + rect(40, 174, 118, 34, gold(a, 20), 4) + rect(44, 178, 110, 26, 'none', 2, stroke=G1, sw=1) + ''.join(circ(x, 191, 2, G1) for x in (50, 148)) + line('M64 188H134M76 195H122', G1, 2.2, o=.7)
        a.add(g(n, p))
    a.add(rect(0, 706, 400, 114, a.lin('#6A5230', '#3A2A14')), rect(0, 700, 400, 9, gold(a, 0)))   # the sill in front
    a.add(g('halo', at(200, 440, glow(a, 210, '#FFE9A8', .8))))
    a.add(g('wt', circ(200, 440, 236, '#fff', fo=0), at(200, 440, ell(6, 14, 92, 96, '#14180A', o=.35) + watch(a)), svg_origin=True)); a.save(OUT + 'scene.svg')
def lampp(a, h=170): return shadow(16, 3, .4, '#0c0f05') + at(0, -h * .9, glow(a, 92, '#FFDF92', .7)) + rect(-3, -h * .84, 6, h * .84, '#14180A') + rect(-9, -8, 18, 8, '#14180A', 2) + path(f'M-11 {-h*.98}H11L8 {-h*.84}H-8Z', '#FFE9A8') + path(f'M-14 {-h*.98}L0 {-h*1.08}L14 {-h*.98}Z', '#14180A') + line(f'M0 {-h*.98}V{-h*.84}', '#14180A', 1.4)
def cover(W=400, H=820, name='cover.svg'):
    a = Art(W, H, seed=5); wide = W > 500; hor = 640 if not wide else 560; k = 1 if not wide else 1.35
    a.add(garden(a, W, H, hor, True), stars(a, 34 if not wide else 70, W, hor * .6, '#F6E9B4'), at(W * .17 if not wide else 250, H * .1 if not wide else 130, crescent(17 * k, '#F6E3A2')))
    cx = W * .5 if not wide else 1060
    a.add(path(f'M{cx-20} {hor+18}H{cx+18}Q{cx+30} {hor+120} {cx+130*k} {H+10}H{cx-110*k}Q{cx-26} {hor+120} {cx-20} {hor+18}Z', a.lin('#8C7A44', '#5A4C28')))
    L = [(at(cx + 128 * k, hor + 92 * k, champatree(a, 300 * k if wide else 196, True))), at(cx - 128 * k, hor + 78 * k, lampp(a, 176 * k if wide else 138)), at(cx - 104 * k, hor + 120 * k, bench(a, 170 * k if wide else 150, ('#B07A44', '#6B4220'))), at(cx + 74 * k, hor + 150 * k, can(a, 50 * k)), at(cx + 128 * k, hor + (176 * k if wide else 146), pot(a, 66 * k if wide else 52)), at(cx + 172 * k, hor + (158 * k if wide else 132), pot(a, 56 * k if wide else 44))]
    if wide: L += [at(1340, hor + 140, lampp(a, 236)), at(120, hor + 160, champatree(a, 300, True)), at(300, hor + 200, pot(a, 70)), at(212, hor + 220, pot(a, 84))]
    a.add(*L, *(at(cx + x * k, hor + y * k, champa(a, 6 * k)) for x, y in ((30, 60), (60, 110), (96, 130), (8, 150), (-20, 110), (-10, 200)))); a.save(OUT + name)
def divider():
    a = Art(240, 40); m = gold(a); a.add(line('M14 20H92M148 20H226', G3, 1.4), circ(120, 20, 17, m), circ(120, 20, 14, '#F8F0D6'), ring(12, 0, rect(-.6, -12.4, 1.2, 3, OL2)).join(('<g transform="translate(120 20)">', '</g>')), line('M120 20V11M120 20L126 24', OL2, 1.8), circ(120, 20, 1.6, G1), at(98, 20, leaf(12, 4, '#A9B35E', '#7F8A3C'), r=-90), at(142, 20, leaf(12, 4, '#A9B35E', '#7F8A3C'), r=90)); a.save(OUT + 'divider.svg')
scene(); cover(); cover(1440, 900, 'wide.svg'); divider()
