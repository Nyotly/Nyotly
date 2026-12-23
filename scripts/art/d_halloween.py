"""Halloween (halloween-001): a chalk-marked pumpkin on the steps of an old bungalow; one touch carves it, the house wakes up."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/halloween-001/assets/')
def pumpkin(a, r, face='', dark=False):   # centre at (0,0), about 2.1r wide, 1.6r high
    c = ('#C25A1B', '#7E2F12', '#4A1A14') if dark else ('#FFA63E', '#E8641A', '#9A3410')
    f = a.rad((c[0], 0), (c[1], .6), (c[2], 1), cx=.38, cy=.28, r=.85)
    o = ell(0, r * .76, r * 1.08, r * .13, '#0C0418', o=.55)
    for x, w in ((-.68, .38), (.68, .38), (-.38, .43), (.38, .43), (0, .37)): o += ell(x * r, 0, w * r, r * (.79 - abs(x) * .16), f, stroke=c[2], sw=max(.8, r * .012), so=.55)
    o += path(f'M{-r*.1} {-r*.7}Q{-r*.02} {-r*.98} {-r*.24} {-r*1.1}L{-r*.06} {-r*1.16}Q{r*.14} {-r*1.02} {r*.13} {-r*.7}Q0 {-r*.62} {-r*.1} {-r*.7}Z', a.lin('#8FA84A', '#3F5A2C', a=20))
    o += line(f'M{r*.1} {-r*.76}C{r*.4} {-r*1.05} {r*.5} {-r*.7} {r*.7} {-r*.94}q{r*.12} {-r*.14} {-r*.02} {-r*.14}', '#6B8A3A', max(1.2, r * .03))
    return o + ell(-r * .42, -r * .42, r * .1, r * .2, '#fff', o=.12 if dark else .28, t=f'rotate(24 {R(-r*.42)} {R(-r*.42)})') + face
EYES = {'joy': ('M-.46 -.08Q-.42 -.4 -.24 -.42Q-.1 -.36 -.12 -.08Q-.28 -.18 -.46 -.08Z', 'M.46 -.08Q.42 -.4 .24 -.42Q.1 -.36 .12 -.08Q.28 -.18 .46 -.08Z'),
        'tri': ('M-.5 -.06L-.28 -.42L-.1 -.06Z', 'M.5 -.06L.28 -.42L.1 -.06Z'), 'oh': ('M-.44 -.2A.14 .17 0 1 1 -.16 -.2A.14 .17 0 1 1 -.44 -.2Z', 'M.44 -.2A.14 .17 0 1 0 .16 -.2A.14 .17 0 1 0 .44 -.2Z')}
MOUTH = {'joy': 'M-.66 .1Q-.4 .22 -.26 .2V.32H-.1V.23Q0 .24 .12 .22V.33H.28V.19Q.44 .18 .66 .1Q.54 .52 .16 .56V.45H0V.58Q-.5 .54 -.66 .1Z',
         'tri': 'M-.62 .16L-.44 .28L-.3 .16L-.14 .3L0 .18L.14 .3L.3 .16L.44 .28L.62 .16Q.44 .56 0 .56Q-.44 .56 -.62 .16Z', 'oh': 'M-.2 .32A.2 .19 0 1 1 .2 .32A.2 .19 0 1 1 -.2 .32Z'}
def sc(d, r):   # scale a unit path; arcs' flags are kept
    import re
    out = ''; 
    for cmd, body in re.findall(r'([A-Z])([^A-Z]*)', d):
        n = [float(x) for x in re.findall(r'-?\.?\d+\.?\d*', body)]
        if cmd == 'A': n = [v if i % 7 in (2, 3, 4) else v * r for i, v in enumerate(n)]; out += cmd + ' '.join(R(int(v)) if i % 7 in (2, 3, 4) else R(v) for i, v in enumerate(n))
        else: out += cmd + ' '.join(R(v * r) for v in n)
    return out
def carve(a, d, r, cut='#6A2408'):   # a hole in thick skin with candle light behind it
    p = sc(d, r); f = a.rad(('#FFFBD0', 0), ('#FFD24A', .5), ('#FF9A1E', 1), cy=.7, r=.8)
    return path(p, cut, stroke=cut, sw=r * .075, join='round') + at(0, r * .022, path(p, f, t='scale(.95)' if 0 else None))
NOSE = 'M0 -.06L.09 .08H-.09Z'
def face(a, r, k): return ''.join(carve(a, d, r) for d in (*EYES[k], MOUTH[k])) + (carve(a, NOSE, r) if k != 'oh' else '')
def bat(s=1, c='#12071F'): return path('M0-4L-3-9L-5-4C-14-12-26-10-32-2C-26-4-21-2-19 4C-14 0-9 2-6 7L0 11L6 7C9 2 14 0 19 4C21-2 26-4 32-2C26-10 14-12 5-4L3-9Z', c) + circ(-2, -2.5, .9, '#FFC24A') + circ(2, -2.5, .9, '#FFC24A')
def ghost(a, h=70, wave=True):
    f = a.lin('#FFFFFF', '#E4DAFF', '#B9A6EC'); w = h * .34
    o = path(f'M{-w} 0V{-h*.62}C{-w} {-h*1.12} {w} {-h*1.12} {w} {-h*.62}V0Q{w*.8} {-h*.13} {w*.5} 0Q{w*.25} {-h*.13} 0 0Q{-w*.25} {-h*.13} {-w*.5} 0Q{-w*.8} {-h*.13} {-w} 0Z', f)
    if wave: o += path(f'M{w*.85} {-h*.5}Q{w*1.5} {-h*.56} {w*1.55} {-h*.8}Q{w*1.28} {-h*.86} {w*1.2} {-h*.7}Q{w*1.1} {-h*.62} {w*.85} {-h*.62}Z', '#EFE8FF')
    return o + ell(-w * .36, -h * .66, h * .045, h * .07, '#2A1747') + ell(w * .36, -h * .66, h * .045, h * .07, '#2A1747') + ell(-w * .62, -h * .53, h * .05, h * .03, '#FF9DB0', o=.8) + ell(w * .62, -h * .53, h * .05, h * .03, '#FF9DB0', o=.8) + path(f'M{-h*.07} {-h*.53}Q0 {-h*.4} {h*.07} {-h*.53}Z', '#2A1747')
def cat(c='#0E0519', eyes=True): return path('M-13 0C-18-14-11-25-7-29L-11-43L-4-38H4L11-43L8-29C15-21 16-8 12 0Z', c) + line('M11-3C26-2 28-18 22-26q-3-5 2-7', c, 5) + (ell(-4, -33, 2, 2.5, '#FFD24A') + ell(4, -33, 2, 2.5, '#FFD24A') + ell(-4, -33, .7, 2.2, '#1a0a26') + ell(4, -33, .7, 2.2, '#1a0a26') if eyes else '')
def candy(c='#FF5E7E', d='#fff', r=9): return path(f'M{-r*.8} 0L{-r*1.9} {-r*.7}Q{-r*1.6} 0 {-r*1.9} {r*.7}ZM{r*.8} 0L{r*1.9} {-r*.7}Q{r*1.6} 0 {r*1.9} {r*.7}Z', c) + circ(0, 0, r, c) + path(f'M{-r*.5} {-r*.86}Q{r*.2} 0 {-r*.3} {r*.95}L{r*.25} {r*.97}Q{r*.6} 0 {r*.1} {-r}Z', d, o=.85) + ell(-r * .4, -r * .45, r * .2, r * .13, '#fff', o=.7)
def window(a, w, h, x, y, k, extra='', lit=True):
    glowf = a.lin('#FFE98A', '#FF9A2E'); d = f'M{x-w/2} {y}V{y-h*.62}Q{x} {y-h*1.25} {x+w/2} {y-h*.62}V{y}Z'
    on = path(d, glowf) + extra; bars = line(f'M{x} {y}V{y-h*.92}M{x-w/2} {y-h*.42}H{x+w/2}', '#1B0D31', 2.4)
    return path(d, '#120822', stroke='#5A3A8A', sw=5) + (g(f'hw-win w{k}', on) if lit else on) + bars + rect(x - w * .66, y, w * 1.32, 5, '#6B489C', 1.5)
def tiles(w, y0, y1, x0, x1, c, n): return ''.join(line(f'M{x0+(w/2-x0)*0} {y0+(y1-y0)*i/n}H{x1}', c, 1, o=.4) for i in range(1, n))
def house(a, lit=True):   # an old hill bungalow: gable, turret, deep porch. ground at y 612
    wall = a.lin('#4A2C78', '#2C1850'); side = a.lin('#38205F', '#231142'); roof = a.lin('#2A1547', '#150928'); edge = '#7450A8'
    o = rect(70, 330, 78, 282, side) + path('M58 334L109 228L160 334Z', roof, stroke=edge, sw=1.4, so=.7) + line('M109 230V206', edge, 2) + path('M109 206l17 5l-17 6Z', '#FF8A2A')
    o += rect(140, 318, 188, 294, wall) + path('M122 330L236 236L348 330L338 336L236 254L132 336Z', edge, o=.9) + path('M132 332L236 246L338 332Z', a.lin('#51317F', '#3E2468')) + circ(236, 302, 15, '#120822', stroke='#6B489C', sw=4) + (g('hw-win w1', circ(236, 302, 14, '#FFC24A')) if lit else circ(236, 302, 14, '#FFC24A')) + line('M221 302H251M236 287V317', '#1B0D31', 2)
    o += rect(290, 246, 20, 44, '#231142') + rect(286, 242, 28, 8, edge)
    o += ''.join(line(f'M{140} {y}H{328}', '#24123F', 1, o=.55) for y in range(346, 450, 12))
    o += window(a, 34, 54, 109, 404, 0, '', lit) + window(a, 40, 62, 186, 410, 2, at(186, 416, ghost(a, 48, False)) if 0 else '', lit) + window(a, 40, 62, 284, 410, 3, '', lit)
    o += path('M44 462L70 426H330L356 462Z', roof, stroke=edge, sw=1.4, so=.8) + ''.join(line(f'M{70-26*k} {426+36*k}H{330+26*k}', edge, 1, o=.35) for k in (.33, .66))
    o += rect(66, 462, 268, 150, '#1A0C31') + rect(168, 482, 64, 130, '#0E0519', 3, stroke='#5A3A8A', sw=4) + (g('hw-win w4', rect(170, 484, 60, 128, a.lin('#FFD86A', '#F07A1E'))) if lit else rect(170, 484, 60, 128, a.lin('#FFD86A', '#F07A1E')))
    for x in (56, 118, 270, 332): o += rect(x, 462, 12, 150, a.lin('#6B489C', '#3B2264', a=0)) + rect(x - 3, 462, 18, 7, edge, 2) + line(f'M{x-14} 463Q{x-1} 466 {x} 482M{x+26} 463Q{x+13} 466 {x+12} 482', '#4A2C78', 3)
    o += ''.join(rect(x, 560, 4, 52, '#53347F') for x in (*range(72, 118, 9), *range(286, 332, 9))) + rect(62, 556, 60, 6, edge, 2) + rect(278, 556, 60, 6, edge, 2)
    web = lambda x, s: at(x, 469, ''.join(line(f'M0 0L{s*c} {d}', '#CDB9F2', .8, o=.7) for c, d in ((34, 0), (30, 14), (18, 24), (0, 30))) + line(f'M{s*12} 0Q{s*11} 7 {s*7} 9Q{s*4} 11 0 11M{s*23} 0Q{s*21} 12 {s*13} 17Q{s*8} 20 0 21', '#CDB9F2', .8, o=.7))
    return o + web(130, 1) + web(270, -1)
def dead_tree(s=1): return line('M0 0C-4-60 10-90 0-150', '#150928', 13) + line('M2-70C20-90 34-92 44-122M34-104q14-2 20-14M2-110C-14-126-20-130-26-160M-14-134q-16-4-22-18M0-148C4-168 12-176 10-200M7-178q12-6 16-20', '#150928', 6)
def ground(a, w, y, h=300): return path(f'M0 {y+14}Q{w*.25} {y-10} {w*.5} {y}T{w} {y+6}V{y+h}H0Z', a.lin('#3A2160', '#160A2A'))
def leaves(a, n, x0, x1, y0, y1): r = a.rng; return ''.join(at(r.uniform(x0, x1), r.uniform(y0, y1), path('M0 0C-5-3-6-9 0-13C6-9 5-3 0 0ZM0 0V3', r.choice(('#E8641A', '#C9402A', '#F2A72E')), o=.8), r=r.randint(0, 360), s=r.uniform(.6, 1)) for _ in range(n))
def sky(a, w, h): return rect(0, 0, w, h, a.lin(('#1D0F36', 0), ('#3B1C66', .38), ('#7A2F6E', .62), ('#C9563C', .8)))
def moon(a, r): return glow(a, r * 2.1, '#FFC98A', .5) + circ(0, 0, r, a.rad('#FFF4D2', '#FFC36B', cx=.4, cy=.35, r=.8)) + circ(-r * .3, r * .1, r * .16, '#EFA95A', o=.35) + circ(r * .3, -r * .3, r * .1, '#EFA95A', o=.35) + circ(r * .2, r * .45, r * .13, '#EFA95A', o=.3)
def scene():
    a = Art(); a.add(sky(a, 400, 820), stars(a, 46, 400, 290, '#FFE6C4', 'hw-stars'), at(318, 268, moon(a, 58)))
    a.add(g('hw-bats', *(g(f'hw-bat b{i}', at(x, y, bat(), s=s)) for i, (x, y, s) in enumerate(((60, 250, .8), (180, 226, .55), (332, 262, 1), (365, 330, .6), (30, 318, .55), (282, 222, .5), (24, 60, .6), (374, 74, .7))))))
    a.add(path('M0 560Q60 500 130 540T290 520T400 550V640H0Z', '#2A1547', o=.8), at(22, 624, dead_tree(), s=1.5), at(388, 624, dead_tree(), s=1.2, sx=-1), house(a))
    a.add(g('hw-boo', at(286, 412, ghost(a, 50, False))), rect(262, 410, 48, 6, '#6B489C', 1.5), at(92, 428, g('hw-cat', cat())), ground(a, 400, 612, 220))
    for i, (w, y) in enumerate(((190, 612), (222, 628), (254, 646))): a.add(rect(200 - w / 2, y, w, 19, a.lin('#7450A8', '#3B2264'), 2), rect(200 - w / 2, y, w, 4, '#9A78CC', 2))
    a.add(leaves(a, 26, 10, 390, 668, 815), at(42, 676, pumpkin(a, 36, dark=True, face=g('hw-face f1', face(a, 36, 'tri')))), at(360, 680, pumpkin(a, 38, dark=True, face=g('hw-face f2', face(a, 38, 'oh')))))
    r = 116; chalk = ''.join(path(sc(d, r), 'none', stroke='#FFF3DA', sw=2.6, dash='6 6', join='round', cap='round') for d in (*EYES['joy'], MOUTH['joy'], NOSE))
    a.add(g('hw-halo', at(200, 588, glow(a, 230, '#FFB347', .8))), at(200, 588, pumpkin(a, r, dark=True)), g('hw-warm', at(200, 588, pumpkin(a, r))), g('hw-chalk', at(200, 588, chalk)))
    for i, d in enumerate((*EYES['joy'], NOSE, MOUTH['joy'])): a.add(g(f'hw-cut c{i}', at(200, 588, carve(a, d, r))))
    a.add(g('hw-floor', ell(200, 700, 150, 24, a.rad(('#FFC04A', 0, .7), ('#FFC04A', 1, 0)))))
    a.add(at(300, 712, path('M-34-18H34Q30 12 0 12T-34-18Z', a.lin('#8E5BD0', '#4A2C78')) + ell(0, -18, 34, 7, '#2A1547') + ''.join(at(x, y, candy(c), r=q, s=.8) for x, y, c, q in ((-18, -20, '#FF5E7E', 20), (4, -23, '#3CC9A7', -24), (20, -19, '#FFC24A', 40), (-6, -30, '#FF8A2A', 5)))))
    a.save(OUT + 'scene.svg')
def row(a, y, items):
    return ''.join(at(x, y - r * .3 + d, glow(a, r * 1.7, '#FFB347', .45) + pumpkin(a, r, face(a, r, k))) for x, r, k, d in items)
def cover(w, h, wide=False):
    a = Art(w, h, 11); a.add(rect(0, 0, w, h, '#1D0F36'))
    if not wide:
        a.add(rect(0, 520, w, 300, a.lin(('#3B1C66', 0, 0), ('#7A2F6E', .6, 1), ('#C9563C', 1))), stars(a, 40, w, 520, '#FFE6C4', 'x'), *(at(x, y, bat(c='#7450A8'), s=s, r=q) for x, y, s, q in ((46, 92, .8, -8), (352, 78, 1, 10), (366, 560, .6, -12), (28, 548, .5, 14))))
        a.add(at(22, 760, dead_tree(), s=1.1), at(384, 760, dead_tree(), s=1.2, sx=-1), ground(a, w, 742, 100), at(118, 690, ghost(a, 74)), row(a, 742, ((52, 44, 'tri', 0), (352, 40, 'oh', 4))), row(a, 760, ((206, 64, 'joy', 0),)), at(306, 768, cat(), s=1.1), leaves(a, 16, 0, 400, 776, 815))
        a.add(*(at(x, 796, candy(c), r=q) for x, c, q in ((100, '#FF5E7E', 20), (284, '#3CC9A7', -20), (126, '#FFC24A', -34))))
    else:
        a.add(rect(0, 0, 1440, 900, a.lin(('#1D0F36', 0), ('#3B1C66', .5), ('#7A2F6E', .8), ('#C9563C', 1))), rect(560, 0, 880, 900, a.lin(('#1D0F36', 0, 0), ('#1D0F36', .3, 1), a=0)), stars(a, 90, w, 560, '#FFE6C4', 'x'), at(560, 220, moon(a, 90)), *(at(x, y, bat(), s=s, r=q) for x, y, s, q in ((590, 200, 1.5, -8), (500, 290, 1, 10), (640, 120, 1, 6), (120, 160, 1.4, 8))))
        a.add(at(70, 830, dead_tree(), s=3), at(80, -128, house(a, False), s=1.55), at(80 + 286 * 1.55, 412 * 1.55 - 128, ghost(a, 78, False)), rect(486, 508, 76, 10, '#6B489C', 2), at(690, 830, dead_tree(), s=1.7, sx=-1), ground(a, 1440, 810, 120), rect(900, 780, 540, 120, a.lin(('#1D0F36', 0, 0), ('#1D0F36', 1), a=0)))
        a.add(at(620, 800, ghost(a, 120)), row(a, 830, ((160, 74, 'tri', 0), (520, 64, 'oh', 6))), row(a, 846, ((340, 112, 'joy', 0),)), at(706, 850, cat(), s=1.8), leaves(a, 40, 0, 1000, 850, 890), *(at(x, 872, candy(c), r=q, s=1.7) for x, c, q in ((590, '#FF5E7E', 20), (640, '#3CC9A7', -20), (220, '#FFC24A', -34))))
    a.save(OUT + ('wide.svg' if wide else 'cover.svg'))
scene(); cover(400, 820); cover(1440, 900, True)
a = Art(240, 44); a.add(line('M14 26q18-8 36 0t36 0M154 26q18 8 36 0t36 0', '#7450A8', 2), at(120, 24, pumpkin(a, 19, face(a, 19, 'tri'))), at(72, 18, bat(c='#8E5BD0'), s=.5), at(168, 18, bat(c='#8E5BD0'), s=.5)); a.save(OUT + 'divider.svg')
