"""Summer camp (summer-camp-001): inside an orange tent; the zip runs up, the flaps swing away and there is the lake, the canoe and a kingfisher."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/summer-camp-001/assets/')
def tea(a, x, y, w, h, c=('#58B368', '#2E8B57'), rows=7, cl=None):   # a tea hill: rounded slope with rows of bushes
    d = f'M{x} {y}Q{x+w*.2} {y-h*.9} {x+w*.5} {y-h}Q{x+w*.82} {y-h*.9} {x+w} {y}Z'; c_ = a.clip(path(d, '#000'))
    return path(d, a.lin(*c)) + f'<g clip-path="{c_}">' + ''.join(line(f'M{x-10} {y-h*(i/rows)+h*.16:.0f}Q{x+w*.5} {y-h*(i/rows)-h*.2:.0f} {x+w+10} {y-h*(i/rows)+h*.16:.0f}', '#1F7347', 3.4, o=.34, dash='11 3') for i in range(rows + 1)) + '</g>'
def coconut(a, h=170, lean=.12):   # coconut palm with drooping fronds, stands on (0,0)
    tx, ty = lean * h, -h * .86; o = path(f'M{-h*.03} 0Q{lean*h*.1:.1f} {-h*.45} {tx-h*.015:.1f} {ty}H{tx+h*.018:.1f}Q{lean*h*.1+h*.06:.1f} {-h*.45} {h*.035} 0Z', a.lin('#A87B50', '#6E4A2B', a=0))
    fr = path('M0 0C10 -18 40 -22 62 6C56 2 50 2 47 5C44 -2 38 -3 34 0C31 -5 25 -6 21 -3C16 -7 8 -5 0 0Z', '#2F9456') + line('M0 0C16 -13 40 -13 62 6', '#1E6B3D', 1.2)
    fr2 = fr.replace('#2F9456', '#4CB56C'); k = h / 170
    return o + at(tx, ty, ''.join(at(0, 0, fr if i % 2 else fr2, r=r, sx=s) for i, (r, s) in enumerate(((36, 1), (-36, -1), (4, 1), (-4, -1), (-34, 1), (34, -1), (-66, 1)))) + ''.join(circ(x, y, 5, '#C98A2E') for x, y in ((-4, 5), (4, 6), (0, 9))), s=k)
def canoe(a, w=170):   # sits on the water at (0,0)
    k = w / 170; return f'<g transform="scale({k:.3f})">' + path('M-85 -34C-78 -4 -60 6 -40 8H40C60 6 78 -4 85 -34C74 -24 62 -20 40 -20H-40C-62 -20 -74 -24 -85 -34Z', a.lin('#FF9A3D', '#E4571B')) + path('M-79 -16C-70 0 -58 6 -40 8H40C58 6 70 0 79 -16C64 -7 52 -5 40 -5H-40C-52 -5 -64 -7 -79 -16Z', '#0F9FB0') + path('M-62 -21Q0 -14 62 -21Q40 -29 0 -29Q-40 -29 -62 -21Z', '#7A3414') + ''.join(rect(x - 4, -27, 8, 9, '#F2C68A', 1) for x in (-28, 28)) + line('M-46 -20L44 -58', '#8A5A2C', 3.6) + ell(50, -61, 13, 6, '#FFD23F', t='rotate(-24 50 -61)') + '</g>'
def kingfisher(a, s=1):   # perched, facing right, feet at (0,0)
    t, t2 = a.lin('#19C3D6', '#0A7F99', a=60), '#06637A'
    return f'<g transform="scale({s})">' + path('M-18 -10L-30 20L-14 17L-6 -6Z', t2) + line('M-3 -8V0M7 -8V0', '#D9421E', 3) + path('M2 -6C-28 -8 -32 -46 -14 -62C4 -76 30 -64 31 -40C32 -18 20 -4 2 -6Z', a.lin('#FFA13D', '#EE6A1C')) + path('M-14 -64C-38 -48 -38 -20 -24 4C-14 0 -2 -14 0 -30C2 -44 0 -56 -4 -64Z', t) + ''.join(ell(-16 + i % 3 * 5, -46 + i * 6.4, 1.8, 1.2, '#BDF3F7') for i in range(6)) + path('M-14 -62C-18 -92 8 -104 24 -92C34 -84 34 -70 26 -62C14 -54 -4 -54 -14 -62Z', t) + path('M28 -84L72 -76L28 -68Z', '#1C2B3A') + path('M28 -76L72 -76L28 -68Z', '#E4571B') + path('M28 -68C20 -58 6 -56 -4 -62C6 -70 18 -72 28 -72Z', '#fff') + path('M10 -72C2 -78 -10 -76 -14 -68C-6 -64 4 -64 10 -72Z', '#FFA13D') + circ(19, -80, 4.6, '#1C2B3A') + circ(20.4, -81.4, 1.5, '#fff') + ''.join(circ(x, y, 1.3, '#BDF3F7') for x, y in ((0, -88), (7, -92), (15, -93), (-6, -82), (4, -84))) + '</g>'
def ikite(a, s=1, c=('#F0467E', '#FFD23F'), tail=1):   # Indian fighter kite with a long line
    return f'<g transform="scale({s})">' + path('M0 -34L32 0L0 30L-32 0Z', c[0]) + path('M0 -34L32 0H-32Z', c[1]) + path('M0 -34L0 30L32 0Z', '#000', o=.08) + line('M0 -34V30M-32 0Q0 -28 32 0', '#6b3a22', 1.6) + path('M0 28L-9 42H9Z', c[0]) + '</g>'
def tent(a, w=170):   # stands on (0,0)
    k = w / 170; return f'<g transform="scale({k:.3f})">' + ell(8, 0, 100, 9, '#1F5B3A', o=.3) + path('M-85 0L-10 -104L85 0Z', a.lin('#FF9A3D', '#E4571B', a=0)) + path('M-10 -104L85 0H104L6 -106Z', '#C44512') + path('M-85 0L-10 -104L-14 0Z', '#FFB25C') + path('M-44 0Q-12 -40 -10 -84Q-8 -40 18 0Z', '#4A1E0E') + path('M-44 0Q-26 -26 -10 -84Q-34 -30 -58 0Z', '#0F9FB0') + path('M18 0Q2 -26 -10 -84Q14 -30 32 0Z', '#0B8494') + line('M-85 0L-104 8M104 0L118 8M-10 -104V-114', '#7A3414', 2.4) + path('M-10 -114L14 -108L-10 -101Z', '#0F9FB0') + '</g>'
def water(a, x, y, w, h, c=('#8FE3EA', '#19A8BC')):
    r = random.Random(3); return rect(x, y, w, h, a.lin(*c)) + ''.join(line(f'M{r.uniform(x, x+w):.0f} {y+8+(i/34)**1.5*(h-14):.0f}q{6+i*.5:.0f} -3 {12+i:.0f} 0', '#fff', 1 + i * .05, o=round(r.uniform(.3, .75), 2)) for i in range(int(34 * max(1, w / 500))))
def reeds(n=7, seed=1):
    r = random.Random(seed); return ''.join(line(f'M{i*7} 0Q{i*7+r.uniform(-4,4):.0f} {-h*.5:.0f} {i*7+r.uniform(-14,14):.0f} {-h:.0f}', c, 3) for i in range(n) for h, c in ((r.uniform(34, 70), r.choice(('#2E8B57', '#4CB56C', '#1F7347'))),))
def scene():
    a = Art(400, 820)
    a.add(rect(0, 0, 400, 480, a.lin('#6FD3E8', '#D9F6F4')), at(286, 352, g('sc-sunny', glow(a, 120, '#FFE27A', .9), ring(16, 46, path('M-5 0L0 -20L5 0Z', '#FFC01F')), circ(0, 0, 40, a.rad('#FFF1A8', '#FFC01F')))))
    a.add(at(92, 262, cloud(84)), at(318, 246, cloud(60)))
    a.add(tea(a, 160, 474, 330, 100, ('#8FD0A0', '#62B57C'), 5), tea(a, -120, 474, 320, 128, ('#6CC07C', '#3B9A62'), 7), tea(a, 90, 476, 220, 58, ('#58B368', '#2E8B57'), 4))
    a.add(water(a, 0, 474, 400, 190), path('M250 476q40 90 -10 186h100q-50 -90 -20 -186z', '#FFF3B8', o=.4))
    a.add(at(38, 494, coconut(a, 210, .16)), at(4, 492, coconut(a, 170, -.02)), at(382, 488, coconut(a, 150, -.18)))
    a.add(g('sm-canoe', at(196, 572, ell(0, 9, 84, 7, '#0B6C7C', o=.35) + canoe(a, 176))))
    a.add(path('M0 700V628Q60 604 128 640Q210 672 300 640Q360 618 400 634V700Z', a.lin('#5DBB63', '#2E8B57')), at(10, 646, reeds(8, 1)), at(352, 648, reeds(6, 4)))
    a.add(g('sm-kite sm-k0', line('M116 268Q150 420 236 660', '#fff', 1.4, o=.85), at(116, 268, ikite(a, .95), r=-14)), g('sm-kite sm-k1', line('M318 300Q300 440 262 660', '#fff', 1.4, o=.85), at(318, 300, ikite(a, .72, ('#0F9FB0', '#FF7A2F')), r=12)))
    a.add(at(330, 648, rect(-7, -6, 14, 70, a.lin('#A87B50', '#6E4A2B', a=0), 2) + ell(0, -6, 9, 3, '#D1A878')), g('sm-bird', at(330, 642, kingfisher(a, .95), sx=-1)))
    # the door of the tent: two flaps with a zip between them, sun and palm shadows on the cloth
    def flap(s):
        X = lambda x: 200 + s * x; f = a.lin('#FFB04F', '#FF8A2B', '#F1701A', a=90); c = a.clip(rect(min(X(0), X(196)), -40, 196, 760, '#000'))
        sh = a.rad(('#FFF0B0', 0, .85), ('#FFF0B0', 1, 0)); pl = coconut(a, 330, .1 * -s); pl = re.sub(r'(fill|stroke)="(?!none)[^"]*"', r'\1="#B9430A"', pl)
        o = rect(min(X(0), X(196)), -40, 196, 760, f) + f'<g clip-path="{c}">' + circ(262, 330, 210, sh) + f'<g opacity=".3">{at(X(118), 700, pl)}</g></g>'
        o += line(f'M{X(98)} -40V720', '#E2620F', 1.6, dash='6 5') + line(f'M{X(12)} -40V720', '#E2620F', 1.4, dash='5 4') + rect(min(X(0), X(7)), -40, 7, 760, '#0F7F90') + path(f'M{X(2.2)} -40V720', stroke='#E9FDFF', sw=3.4, dash='3.2 3')
        return o
    def badge(c, art): return circ(1, 3, 37, '#8A3208', o=.35) + circ(0, 0, 37, c) + circ(0, 0, 32, 'none', stroke='#fff', sw=2, dash='5 3.4') + art
    b1 = badge('#0F9FB0', at(-2, 13, canoe(a, 48)) + line('M-22 20q5 -4 11 0t11 0t11 0t11 0', '#fff', 2)); b2 = badge('#FFD23F', at(-6, 22, kingfisher(a, .44)))
    b3 = badge('#1F7347', ring(4, 0, path('M0 -26L6 0H-6Z', '#fff')) + ring(4, 0, path('M0 -14L4 0H-4Z', '#BDF3F7'), a0=45) + path('M0 -26L6 0H-6Z', '#FF7A2F') + circ(0, 0, 4, '#1F7347')); b4 = badge('#F0467E', path('M-16 16L0 -6L16 16Z', '#fff') + path('M0 -22C9 -12 8 -4 0 0C-8 -4 -9 -12 0 -22Z', '#FFD23F') + line('M-18 18L18 10M-18 10L18 18', '#7A2447', 4))
    a.add(g('sm-fl', flap(-1), at(112, 286, b1, r=-6), at(96, 520, b3, r=5), svg_origin=True), g('sm-fr', flap(1), at(292, 262, b2, r=5), at(304, 500, b4, r=-5), svg_origin=True))
    # the tent's own wall with its arched door, floor and kit
    hole = 'M24 704V214C24 92 92 8 200 8C308 8 376 92 376 214V704Z'
    a.add(path('M-20 -20H420V840H-20Z' + hole, a.lin('#F1701A', '#D6530E'), rule='evenodd'), path(hole, 'none', stroke='#0F7F90', sw=7), path(hole, 'none', stroke='#FFD9A6', sw=1.4, dash='5 4'), path('M-20 -20H60C30 30 6 90 2 180H-20ZM420 -20H340C370 30 394 90 398 180H420Z', '#B5430A', o=.35))
    a.add(g('sm-roll', *(at(x, 0, rect(-15, 196, 30, 500, a.lin('#E2620F', '#FFB04F', '#C44A0B', a=0), 14) + ''.join(rect(-18, y, 36, 9, '#0F9FB0', 3) + path(f'M{s*14} {y+4}l{s*13} -7v14z', '#0F7F90') for y in (300, 520))) for x, s in ((30, 1), (370, -1)))))
    mat = a.tile(400, 26, rect(0, 0, 400, 26, '#0F9FB0') + rect(0, 0, 400, 7, '#FFD23F') + rect(0, 13, 400, 4, '#E9FDFF'))
    a.add(rect(-20, 698, 440, 140, mat), rect(-20, 696, 440, 8, '#7A2E08', o=.5), rect(-20, 698, 440, 140, a.lin(('#053A44', 0, .3), ('#053A44', .4, 0))))
    bag = shadow(52, 9, .4) + rect(-42, -84, 84, 84, a.lin('#1F7347', '#2E9C63', '#1A5F3B', a=0), 16) + path('M-42 -58V-72Q-42 -96 0 -96Q42 -96 42 -72V-58Q0 -42 -42 -58Z', '#35B073') + rect(-30, -40, 60, 34, '#1A5F3B', 8) + line('M-24 -30H24', '#FFD23F', 2.4) + ''.join(rect(x - 4, -62, 8, 20, '#FFD23F', 2) for x in (-20, 20)) + path('M-14 -95Q0 -114 14 -95', 'none', stroke='#1A5F3B', sw=5) + rect(-46, -114, 92, 22, a.lin('#FF8FB3', '#E03A72'), 11) + ''.join(rect(x, -114, 7, 22, '#FFD23F') for x in (-26, 20))
    boot = path('M-14 -44H10V-20Q34 -18 36 -4V0H-14Z', '#8A4A22') + rect(-16, -4, 54, 7, '#3b2416', 3) + rect(-16, -48, 28, 8, '#F2C68A', 3) + line('M10 -34L0 -30M10 -26L0 -22', '#FFD23F', 2)
    a.add(at(66, 790, bag), at(322, 780, shadow(34, 6, .35) + boot, s=1.05), at(346, 796, shadow(34, 6, .35) + boot, s=1.1))
    a.add(g('sm-zip', at(200, 588, path('M-10 -16H10L8 6H-8Z', '#E9FDFF', stroke='#0F7F90', sw=2) + rect(-3, 2, 6, 12, '#0F7F90') + rect(-10, 12, 20, 54, a.lin('#FFE27A', '#FFC01F'), 10, stroke='#B5430A', sw=2) + rect(-3, 22, 6, 30, '#B5430A', 3))))
    a.save(OUT + 'scene.svg')
def cover():
    a = Art(400, 820); a.add(rect(0, 0, 400, 820, a.lin(('#BFEFF4', 0), ('#E9FAFB', .5), ('#E9FAFB', 1))))
    a.add(at(332, 588, glow(a, 110, '#FFE27A', .9) + circ(0, 0, 32, a.rad('#FFF1A8', '#FFC01F'))))
    a.add(at(48, 74, ikite(a, .8), r=-16), line('M52 104Q20 300 -10 420', '#7FB9C4', 1.2), at(356, 96, ikite(a, .62, ('#0F9FB0', '#FF7A2F')), r=14), line('M354 122Q376 260 410 380', '#7FB9C4', 1.2))
    a.add(tea(a, 150, 668, 330, 74, ('#8FD0A0', '#62B57C'), 5), tea(a, -110, 668, 310, 92, ('#6CC07C', '#3B9A62'), 6), water(a, 0, 666, 400, 160), at(236, 716, ell(0, 9, 74, 6, '#0B6C7C', o=.35) + canoe(a, 150)), at(392, 690, coconut(a, 130, -.2)))
    a.add(path('M0 820V716Q70 690 150 742Q250 792 400 756V820Z', a.lin('#5DBB63', '#2E8B57')), at(84, 742, tent(a, 150)), at(18, 760, reeds(4, 2)), at(338, 768, rect(-7, -6, 14, 60, '#8A6038', 2)), at(338, 762, kingfisher(a, .82), sx=-1)); a.save(OUT + 'cover.svg')
    a = Art(1440, 900); a.add(rect(0, 0, 1440, 900, a.lin(('#8FE0EC', 0), ('#E9FAFB', .62), ('#E9FAFB', 1))), at(520, 300, glow(a, 260, '#FFE27A', .9) + ring(16, 74, path('M-7 0L0 -28L7 0Z', '#FFC01F')) + circ(0, 0, 64, a.rad('#FFF1A8', '#FFC01F'))))
    a.add(at(180, 150, cloud(150)), at(660, 120, cloud(110)), at(300, 220, ikite(a, 1.7), r=-14), line('M304 280Q340 480 420 690', '#fff', 2), at(84, 120, ikite(a, 1.2, ('#0F9FB0', '#FF7A2F')), r=12), line('M86 162Q180 460 400 690', '#fff', 2), at(1350, 130, ikite(a, 1.1, ('#FFD23F', '#F0467E')), r=16), line('M1348 170Q1400 300 1450 420', '#7FB9C4', 1.6))
    a.add(tea(a, 700, 690, 900, 58, ('#A9DDB4', '#7CC594'), 4), tea(a, -200, 690, 840, 230, ('#6CC07C', '#3B9A62'), 9), tea(a, 330, 692, 560, 110, ('#58B368', '#2E8B57'), 5), water(a, 0, 688, 1440, 220), at(880, 772, ell(0, 14, 130, 10, '#0B6C7C', o=.35) + canoe(a, 270)), at(1420, 740, coconut(a, 330, -.16)), at(1330, 730, coconut(a, 240, .1)))
    a.add(path('M0 900V740Q200 690 460 800Q760 900 1040 868Q1260 820 1440 850V900Z', a.lin('#5DBB63', '#2E8B57')), at(60, 780, coconut(a, 430, .1)), at(270, 812, tent(a, 290)), at(20, 850, reeds(12, 2)), at(1100, 862, reeds(8, 5)), at(540, 838, rect(-10, -8, 20, 80, '#8A6038', 3)), at(540, 832, kingfisher(a, 1.35))); a.save(OUT + 'wide.svg')
scene(); cover()
a = Art(260, 44); a.add(line('M6 30q8 -7 16 0t16 0t16 0t16 0t16 0M174 30q8 -7 16 0t16 0t16 0t16 0t16 0', '#0F9FB0', 2.6), at(130, 34, canoe(a, 70))); a.save(OUT + 'divider.svg')
