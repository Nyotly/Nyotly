"""Barbecue (bbq-party-001): a lime-green kettle grill in a night garden; the lid tips back on its hinge over glowing coals."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/bbq-party-001/assets/')
LIME = ('#5E7F10', '#C9EA45', '#9CC824', '#E9FA9A', '#4F6C0C')
def blob(q, r, f, **k):
    pts = [pt(r * q.uniform(.78, 1.12), i * 51 + q.uniform(-9, 9)) for i in range(7)]; return path('M' + 'L'.join('%.1f %.1f' % p for p in pts) + 'Z', f, join='round', stroke=f, sw=r * .25, **k)
def coals(a, rx, ry, n, r, hot=False):
    q = random.Random(4); o = ''
    for i in range(n):
        x, y = pt(math.sqrt((i + .5) / n), i * 137.5); p = (x * rx, y * ry)
        o += at(*p, blob(q, r, a.rad('#FFE27A', '#FF7A1F', '#C22A10') if hot else ('#3A3634', '#2A2725', '#474240')[i % 3]) + ('' if not hot else at(-r * .1, -r * .1, blob(q, r * .5, '#FFF1B0', o=.5))), s=round(q.uniform(.8, 1.1), 2))
    return o
def piece(a, k, s=26):   # one thing on a skewer, seen from a little above, s wide
    h = s * .92
    if k == 0: return rect(-s / 2, -h * .5, s, h, a.lin('#FFC56B', '#F08A2A', '#C75A16'), 4) + rect(-s / 2, -h * .5, s, h * .34, '#FFDDA0', 4, o=.8) + ''.join(line(f'M{x*s} {-h*.4}l{-s*.12} {h*.82}', '#5A2208', 2.6, o=.75) for x in (-.18, .2))     # paneer tikka
    if k == 1: return path(f'M{-s*.38} {-h*.5}Q{s*.1} {-h*.66} {s*.38} {-h*.42}Q{s*.5} 0 {s*.32} {h*.5}Q{-s*.1} {h*.62} {-s*.36} {h*.44}Q{-s*.5} 0 {-s*.38} {-h*.5}Z', a.lin('#8FD13F', '#3F8E2C')) + path(f'M{-s*.2} {-h*.36}Q{s*.05} {-h*.44} {s*.22} {-h*.3}', 'none', stroke='#DDF7A8', sw=2.4, cap='round') + line(f'M{s*.12} {-h*.1}l{-s*.08} {h*.4}', '#1F4A18', 2.4)
    if k == 2: return ell(0, 0, s * .4, h * .56, a.lin('#E27BB4', '#8E2A66')) + ell(-1, 0, s * .26, h * .42, '#F6CFE2') + ell(-2, 0, s * .14, h * .26, '#C25893')
    return circ(0, 0, s * .46, a.rad('#FF8A5C', '#D22B1A', cx=.35, cy=.3)) + ell(-s * .14, -s * .18, s * .12, s * .07, '#fff', o=.7)
def skewer(a, n=8, s=26, off=0, tail=34):
    w = n * s * .98; return ell(4, 13, w / 2 + 6, 8, '#1a0502', o=.4) + rect(-w / 2 - 14, -2, w + tail + 14, 4.4, a.lin('#F2F5F5', '#8E9AA0'), 2) + circ(w / 2 + tail + 5, 0, 7, 'none', stroke='#C9D2D4', sw=3.4) + ''.join(at(-w / 2 + s * .49 + i * s * .98, 0, piece(a, (0, 1, 0, 2, 0, 3)[(i + off) % 6], s)) for i in range(n))
def corn(a, l=110, husk=False):
    h = l * .3; o = ell(3, h * .5, l * .5, h * .28, '#1a0502', o=.4) + path(f'M{-l*.5} 0C{-l*.48} {-h*.62} {l*.2} {-h*.72} {l*.5} 0C{l*.2} {h*.72} {-l*.48} {h*.62} {-l*.5} 0Z', a.lin('#FFE26B', '#F3AE1D', '#B86C0C')); q = random.Random(6)
    for j in range(-2, 3):
        for i in range(13):
            x = -l * .43 + i * l * .069; lim = .5 * (1 - max(0, (x / l) + .1) * 1.35)
            if abs(j * .19) < lim: o += rect(x - l * .029, j * h * .2 - h * .085, l * .058, h * .17, ('#FFE98F', '#FFD54A', '#7A3A0C')[0 if q.random() < .45 else 1 if q.random() < .75 else 2], 2.2, o=.95)
    return o + (''.join(path(f'M{-l*.52} 0Q{-l*.2} {s*h*.9} {l*(.1+k)} {s*h*(.62+k)}Q{-l*.16} {s*h*.2} {-l*.52} 0Z', c) for s, k, c in ((-1, .1, '#7DB64B'), (1, .12, '#5C9A38'), (1, -.12, '#A8D572'))) + rect(-l * .66, -4, l * .17, 8, '#A8D572', 4) if husk else '')
def limeh(a, r=18): return ell(3, 5, r, r, '#0c0f08', o=.4) + circ(0, 0, r, a.lin('#A9DB35', '#5E8F14')) + circ(0, 0, r * .86, '#F3FBD0') + ring(8, r * .1, path(f'M0 0L{-r*.23} {-r*.6}Q0 {-r*.76} {r*.23} {-r*.6}Z', '#BFE650', join='round', stroke='#BFE650', sw=1.4), 0) + circ(-r * .3, -r * .3, r * .1, '#fff', o=.8)
def bowl(a, c=('#57A83A', '#2F6E22'), r=30): return ell(3, 14, r * 1.05, r * .4, '#0c0f08', o=.45) + path(f'M{-r} -4Q{-r*.86} {r*.62} 0 {r*.62}Q{r*.86} {r*.62} {r} -4Z', a.lin('#F4EFE2', '#B9B2A0', a=0)) + ell(0, -4, r, r * .36, '#FFFBEF') + ell(0, -3, r * .86, r * .28, a.lin(*c)) + ''.join(circ(x * r, y * r, 1.5, '#D7F0A0') for x, y in ((-.4, -.1), (.1, -.24), (.4, -.06), (-.1, .02)))
def bleaf(a, l=210, c=('#2E5A38', '#1A3A25')): return path(f'M0 0C{-l*.26} {-l*.2} {-l*.24} {-l*.8} 0 {-l}C{l*.24} {-l*.8} {l*.26} {-l*.2} 0 0Z', a.lin(*c, a=0)) + ''.join(line(f'M0 {-l*t}q{s*l*.1} {-l*.02} {s*l*.17*math.sin(math.pi*min(1,t+.06))**.6:.1f} {-l*.1}', '#0F2417', 2, o=.6) for t in [i / 12 for i in range(1, 11)] for s in (-1, 1)) + line(f'M0 0V{-l*.95}', '#6E9A4A', 2.4)
RX, RY, RIM = 156, 58, 488
def dome(): return f'M{200-RX-6} {RIM}C{200-RX-4} {RIM-150} 116 {RIM-204} 200 {RIM-204}C284 {RIM-204} {200+RX+4} {RIM-150} {200+RX+6} {RIM}A{RX+6} {RY+3} 0 0 1 {200-RX-6} {RIM}Z'
a = Art(400, 820); q = a.rng
a.add(rect(0, 0, 400, 820, a.lin('#10201A', '#1A2C22', ('#22362A', 1))), stars(a, 34, 400, 210, '#E9F5C8', 'bqStars'))
a.add(*(at(x, 300, ell(0, 0, r, r * .8, '#12251B')) for x, r in ((10, 70), (80, 52), (150, 60), (236, 56), (310, 66), (392, 62))))
a.add(*(rect(i * 34 - 6, 268 + (i % 2) * 6, 31, 420, a.lin('#2C4435', '#203328', a=0), 5) + line(f'M{i*34+8} 300v380', '#182a20', 1.4, o=.7) for i in range(13)), rect(0, 330, 400, 12, '#1A2C22'), rect(0, 560, 400, 12, '#1A2C22'))
a.add(at(-6, 560, bleaf(a, 250), r=18), at(-16, 600, bleaf(a, 220, ('#3C7346', '#224A2E')), r=-4), at(410, 570, bleaf(a, 260), r=-18), at(418, 610, bleaf(a, 214, ('#3C7346', '#224A2E')), r=6))
a.add(bulbs(a, -10, 214, 200, 224, 14, 5), bulbs(a, 200, 224, 410, 214, 14, 5))
a.add(g('bqHeat', at(200, 440, glow(a, 250, '#FF6A2B', .75))))
# the grill body
k = a.lin(*LIME, a=0); a.add(*(path(f'M{x1} 590L{x2} 760H{x2+s*12}L{x1+s*14} 590Z', '#0F1412') for x1, x2, s in ((110, 74, 1), (290, 326, -1))))
a.add(g('bqInner', ell(200, RIM - 156, 151, 110, '#0F1412'), ell(200, RIM - 158, 150, 109, k), ell(200, RIM - 156, 140, 100, a.rad('#4A3F36', '#26231F', '#141513', cy=.8, r=.8)), g('bqRef', ell(200, RIM - 130, 118, 70, a.rad(('#FF8A3A', 0, .75), ('#FF6A2B', 1, 0), cy=.85, r=.8))), ell(200, RIM - 206, 16, 9, '#0F1412'), *(circ(200 + x, RIM - 206, 2.6, '#FFB35C') for x in (-7, 0, 7)), path('M82 292A140 100 0 0 1 150 240', 'none', stroke='#fff', sw=4, so=.18, cap='round'), svg_origin=True))
a.add(rect(178, RIM - RY - 8, 44, 14, '#0F1412', 4))
a.add(path(f'M{200-RX-8} {RIM}C{200-RX+4} {RIM+104} 126 {RIM+150} 200 {RIM+150}C274 {RIM+150} {200+RX-4} {RIM+104} {200+RX+8} {RIM}Z', k), path(f'M{200-RX+14} {RIM+58}C96 {RIM+124} 140 {RIM+150} 200 {RIM+150}C260 {RIM+150} 304 {RIM+124} {200+RX-14} {RIM+58}Q200 {RIM+130} {200-RX+14} {RIM+58}Z', '#1D2B0A', o=.28), rect(186, RIM + 92, 28, 7, '#1D2B0A', 3))
a.add(ell(200, RIM, RX + 8, RY + 5, k), ell(200, RIM, RX, RY, '#0F0D0C'))
cp = a.clip(ell(200, RIM, RX - 2, RY - 1, '#000'))
grate = ''.join(line(f'M{x} {RIM-70}V{RIM+70}', '#0B0B0B', 3) + line(f'M{x-1} {RIM-70}V{RIM+70}', '#7B7F7A', .9) for x in range(52, 352, 13)) + line(f'M40 {RIM-24}H360M40 {RIM+26}H360', '#0B0B0B', 4)
a.add(f'<g clip-path="{cp}">' + at(200, RIM + 6, coals(a, 150, 54, 60, 13)) + g('bqHot', at(200, RIM + 6, coals(a, 150, 54, 60, 13, True))) + grate + '</g>')
a.add(g('bqFood', at(192, RIM - 27, skewer(a, 8, 24, 0, 16), r=-3), at(196, RIM + 1, skewer(a, 9, 26, 2, 14), r=-3), at(142, RIM + 33, corn(a, 112), r=-4), at(254, RIM + 31, corn(a, 104), r=6)))
a.add(path(f'M{200-RX-4} {RIM+6}A{RX+4} {RY+3} 0 0 0 {200+RX+4} {RIM+6}', 'none', stroke='#F3FFC0', sw=3, so=.7))
# lid, closed
a.add(g('bqLid', path(dome(), '#0b120c', o=.4, t='translate(0 7)'), path(dome(), k), path(dome(), a.lin(('#ffffff', 0, .35), ('#ffffff', .35, 0), ('#16240a', 1, .5))), path(f'M{200-RX+16} {RIM-40}C70 {RIM-120} 112 {RIM-168} 150 {RIM-180}', 'none', stroke='#FBFFE0', sw=9, so=.65, cap='round'), path(f'M{200-RX-6} {RIM}A{RX+6} {RY+3} 0 0 0 {200+RX+6} {RIM}', 'none', stroke='#3A5208', sw=5), path(f'M{200-RX-6} {RIM-4}A{RX+6} {RY+3} 0 0 0 {200+RX+6} {RIM-4}', 'none', stroke='#F3FFC0', sw=2, so=.8),
    path(f'M152 {RIM-198}V{RIM-222}Q152 {RIM-232} 164 {RIM-232}H236Q248 {RIM-232} 248 {RIM-222}V{RIM-198}', 'none', stroke='#C9D2D4', sw=6), rect(150, RIM - 242, 100, 17, a.lin('#D98B45', '#8A4A1C'), 8), circ(292, RIM - 116, 14, '#C9D2D4'), circ(292, RIM - 116, 10, '#7B868A'), *(circ(292 + pt(5.4, i * 90 + 45)[0], RIM - 116 + pt(5.4, i * 90 + 45)[1], 2, '#0F1412') for i in range(4)), svg_origin=True))
a.add(*(g(f'bqSm m{i}', path(f'M{x} {y}C{x-26} {y-40} {x+30} {y-70} {x} {y-120}C{x-16} {y-150} {x+10} {y-168} {x+4} {y-190}', 'none', stroke='#F4F1E6', sw=12, so=.16, cap='round')) for i, (x, y) in enumerate(((130, 470), (206, 460), (276, 470)))))
# table in front
a.add(path('M-10 664H410V830H-10Z', a.lin('#9A5F33', '#6B3C1D', '#432312')), rect(0, 660, 400, 8, '#C98A4B'), *(line(f'M0 {y}Q120 {y+3} 220 {y}T400 {y}', '#3A1D0D', 1.4, o=.5) for y in (690, 716, 748, 780, 806)))
a.add(at(70, 688, corn(a, 122, True), r=-8), at(160, 692, limeh(a, 20)), at(196, 702, limeh(a, 16)), at(250, 684, bowl(a)), at(330, 690, ell(4, 9, 48, 16, '#0c0f08', o=.45) + ell(0, 0, 48, 17, '#F4EFE2') + ell(0, -2, 48, 17, '#FFFBEF') + ell(0, -2, 34, 11, '#E3DCC8') + ell(0, -7, 48, 17, '#FFFBEF', stroke='#D5CDB8', sw=1) + ell(0, -7, 34, 11, '#EDE6D4')))
a.save(OUT + 'scene.svg')

# cover: straight down onto the hot grill
def limew(a): return limeh(a, 27)
a = Art(400, 480); a.add(rect(0, 0, 400, 480, a.lin('#22362A', '#1A1C1A')), *(at(x, y, bleaf(a, l, c), r=r) for x, y, l, c, r in ((-20, 120, 190, ('#3C7346', '#224A2E'), 30), (420, 90, 190, ('#2E5A38', '#1A3A25'), -40), (-10, 480, 170, ('#2E5A38', '#1A3A25'), 60), (414, 500, 190, ('#3C7346', '#224A2E'), -40))))
a.add(circ(205, 250, 206, '#000', o=.4), circ(200, 242, 204, a.lin(*LIME, a=35)), circ(200, 242, 190, '#141210'), f'<g clip-path="{a.clip(circ(200, 242, 188, "#000"))}">' + at(200, 242, coals(a, 184, 184, 150, 18, True)) + circ(200, 242, 190, a.rad(('#FF6A2B', 0, 0), ('#3A0A04', 1, .75))) + ''.join(line(f'M{x} 40V450', '#0B0B0B', 5) + line(f'M{x-1.4} 40V450', '#8A8F89', 1.4) for x in range(18, 392, 18)) + line('M0 150H400M0 334H400', '#0B0B0B', 7) + '</g>')
a.add(path('M40 150A186 186 0 0 1 130 60', 'none', stroke='#F6FFD0', sw=6, so=.8, cap='round'))
a.add(at(190, 158, skewer(a, 8, 38, 0, 24), r=-9), at(204, 214, skewer(a, 9, 38, 2, 20), r=-9), at(128, 296, corn(a, 170), r=-11), at(284, 286, corn(a, 150), r=-14), at(196, 372, skewer(a, 6, 38, 4, 26), r=-9), at(318, 352, limew(a)), at(74, 366, limeh(a, 22)))
a.add(rect(0, 472, 400, 8, '#FF6A2B')); a.save(OUT + 'cover.svg')
a = Art(240, 40); a.add(at(108, 20, skewer(a, 7, 24, 0, 22))); a.save(OUT + 'divider.svg')
