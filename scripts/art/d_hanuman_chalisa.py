"""Sundarkand & Hanuman Chalisa (hanuman-chalisa-001): forty lamps, one for each chaupai, round a gada on a sindoor disc."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/hanuman-chalisa-001/assets/')
def gada(a, h=230):   # broad temple mace, fluted head, middle on (0,0)
    m = a.lin('#6B3A08', '#FFD978', '#FFF3C0', '#D08A22', '#7A430A', a=0); r = h * .215; y = -h * .25; seg = ''
    for i in range(7):   # fluted segments
        x0, x1 = math.cos(math.pi * i / 7), math.cos(math.pi * (i + 1) / 7); f = ('#8A4F0E', '#C07C1E', '#E8AE42', '#FFE9A0', '#F2C257', '#C98428', '#8A4F0E')[6 - i]
        seg += path(f'M0 {y-r}C{-x0*r*1.36} {y-r*.62} {-x0*r*1.36} {y+r*.62} 0 {y+r}C{-x1*r*1.36} {y+r*.62} {-x1*r*1.36} {y-r*.62} 0 {y-r}Z', f, stroke='#6B3A08', sw=.7)
    o = path(f'M{-h*.03} {y+r*.9}H{h*.03}L{h*.038} {h*.36}H{-h*.038}Z', m) + ''.join(path(f'M{-h*.034} {y+r+h*(.09+.055*i)}L{h*.034} {y+r+h*(.06+.055*i)}V{y+r+h*(.078+.055*i)}L{-h*.034} {y+r+h*(.108+.055*i)}Z', '#C3341A') for i in range(5))
    o += ell(0, h * .36, h * .07, h * .022, m) + ell(0, h * .4, h * .045, h * .035, m) + path(f'M{-h*.03} {h*.42}Q0 {h*.5} {h*.03} {h*.42}Z', m) + ell(0, y + r * 1.02, r * .5, r * .13, m) + ell(0, y + r * 1.22, r * .3, r * .1, m) + seg
    o += path(f'M{-r*1.0} {y-r*.1}Q0 {y+r*.26} {r} {y-r*.1}L{r*.985} {y+r*.1}Q0 {y+r*.47} {-r*.985} {y+r*.1}Z', m, stroke='#6B3A08', sw=.7) + ''.join(circ(x * r, y + r * (.185 - .34 * x * x), r * .06, '#C3341A', stroke='#FFF3C0', sw=.6) for x in (-.78, -.52, -.26, 0, .26, .52, .78))
    return o + ell(0, y - r * .98, r * .34, r * .1, m) + circ(0, y - r * 1.16, r * .17, m) + path(f'M{-r*.1} {y-r*1.28}L0 {y-r*1.68}L{r*.1} {y-r*1.28}Z', m) + line(f'M{-r*.52} {y-r*.52}Q{-r*.78} {y-r*.2} {-r*.7} {y+r*.02}', '#fff', r * .07, o=.65)
def diyo(a, w=20):   # a small lamp seen from the front, unlit; its flame is drawn apart
    return a.sym(ell(0, 4, w * .5, w * .1, '#04110b', o=.4) + path(f'M{-w*.5} {-w*.2}Q{-w*.34} {w*.22} 0 {w*.22}Q{w*.34} {w*.22} {w*.5} {-w*.2}Z', a.lin('#E08A4A', '#7A3012')) + ell(0, -w * .2, w * .5, w * .13, '#4A1C08') + ell(0, -w * .19, w * .38, w * .08, '#D99A3A'))
def light(a, w=20): return a.sym(at(0, -w * .5, glow(a, w * 1.1, '#FFB03A', .75)) + at(0, -w * .18, flame(w * .95)))
def laddu(a, r=11):   # boondi laddoo
    return a.sym(circ(0, 0, r, a.rad('#FFC65A', '#E8871E', '#A8480E', cx=.36, cy=.3, r=.8)) + ''.join(circ(*pt(rr * r, i * 137.5), r * .13, ('#FFD98A', '#F29A2E', '#C9601A')[i % 3]) for i in range(26) for rr in [.88 * math.sqrt((i + .5) / 26)]))
def aak(a, r=8):   # crown flower (aak / madar), given to Hanuman ji
    return a.sym(ring(5, r * .2, petal(r, r * .4, a.lin('#D9C6F0', '#F7F1FC'), stroke='#9A7FBF', sw=.4)) + ring(5, 0, petal(r * .42, r * .2, '#B79AD6'), 36) + circ(0, 0, r * .14, '#FFF6DC'))
def katori(a, w=64): m = a.lin('#8A5A12', '#F9DE8C', '#A8701A', a=0); return path(f'M{-w*.5} {-w*.3}Q{-w*.44} 0 {-w*.2} 0H{w*.2}Q{w*.44} 0 {w*.5} {-w*.3}Z', m) + ell(0, -w * .3, w * .5, w * .11, '#7A4C0E') + path(f'M{-w*.44} {-w*.3}Q{-w*.2} {-w*.62} 0 {-w*.6}Q{w*.22} {-w*.6} {w*.44} {-w*.3}Q0 {-w*.18} {-w*.44} {-w*.3}Z', a.lin('#FF7A2A', '#D93A0E'))
def gutka(a, w=92):   # the small red Chalisa book
    return path(f'M{-w*.5} 0L{-w*.42} {-w*.5}H{w*.42}L{w*.5} 0Z', a.lin('#E2401A', '#A3200C')) + path(f'M{-w*.5} 0H{w*.5}V{w*.09}H{-w*.5}Z', '#FFF3D6') + line(f'M{-w*.5} {w*.03}H{w*.5}M{-w*.5} {w*.06}H{w*.5}', '#D9BE93', .7) + path(f'M{-w*.5} {w*.09}H{w*.5}V{w*.12}H{-w*.5}Z', '#8A1A0A') + path(f'M{-w*.42} {-w*.04}L{-w*.36} {-w*.45}H{w*.36}L{w*.42} {-w*.04}Z', 'none', stroke='#FFC65A', sw=1.3) + at(0, -w * .24, f'<g transform="scale(1 .72)">{at(0, 0, gada(a, w * .46), r=0)}</g>')
def disc(a, r):   # sindoor disc with rays
    return circ(0, 0, r, a.rad(('#FF8A3A', 0), ('#EE4F14', .62), ('#B92E08', 1))) + circ(0, 0, r - 5, 'none', stroke='#FFC65A', sw=1.4) + ring(40, r - 9, a.sym(circ(0, 0, 1.3, '#FFD98A'))) + ring(20, r * .52, a.sym(petal(r * .34, r * .062, '#FFB05A', o=.42)))
def ringof(a, cx, cy, r, n=40, w=21, lit=False):
    o = ''.join(at(cx + math.cos(t) * r, cy + math.sin(t) * r, diyo(a, w)) for t in [-math.pi / 2 + 2 * math.pi * i / n for i in range(n)])
    for i in range(n):
        t = -math.pi / 2 + 2 * math.pi * i / n; f = at(cx + math.cos(t) * r, cy + math.sin(t) * r, light(a, w)); o += f if lit else g('fl', f, st=f'--t:{i/n:.3f}')
    return o
def wall(a, W, H, fy):
    a.add(rect(0, 0, W, H, a.lin('#0B2A1E', '#16452F', '#0E3324')), rect(0, 0, W, fy, a.tile(50, 50, at(25, 25, ring(8, 5, petal(9, 2.6, '#6FA765', o=.16)) + circ(0, 0, 1.8, '#FFB05A', o=.3)) + circ(0, 0, 1.6, '#FFB05A', o=.25))))
def offerings(a, y, s=1):
    a.add(at(200, y + 8, shadow(170, 16, .5, '#020a06')), at(200, y, ell(0, 0, 164, 24, a.lin('#F9DE8C', '#8A5A12')) + ell(0, -4, 152, 19, '#B8791F') + ell(0, -4, 140, 16, '#D9A33A')))
    for x, yy in ((-124, -10), (-104, -8), (-84, -10), (-114, -26), (-94, -26), (-104, -42)): a.add(at(200 + x, y + yy, laddu(a, 11.5)))
    a.add(at(200, y - 6, gutka(a, 92)), at(306, y - 4, katori(a, 62)))
    a.add(*(at(200 + x, y + yy, aak(a, 9), r=r) for x, yy, r in ((62, -4, 0), (-60, -2, 20), (150, -2, 30), (66, 8, 50), (-150, -2, 10))))
def scene(a):
    wall(a, 400, 820, 690); a.add(rect(0, 690, 400, 130, a.lin('#7A230E', '#3E0F08')), rect(0, 688, 400, 4, '#FFB05A', o=.7))
    a.add(at(200, 430, g('halo', glow(a, 300, '#FF8A2A', .62))), at(200, 430, g('rays', ring(20, 118, a.sym(path('M-9 0L0 -150L9 0Z', a.lin(('#FFB03A', 0, 0), ('#FFB03A', 1, .4))))))))
    a.add(at(200, 430, circ(0, 0, 168, '#08221A', o=.75) + circ(0, 0, 168, 'none', stroke='#FFB05A', sw=1.2, so=.6) + circ(0, 0, 126, 'none', stroke='#FFB05A', sw=1.2, so=.6)))
    a.add(at(200, 430, g('disc', disc(a, 114))), ringof(a, 200, 434, 147), at(200, 432, g('gada', gada(a, 236))))
    a.add(at(200, 340, garland(a, -44, 40, 44, 40, 34, 13, lambda i: aak(a, 8) if i % 2 else marigold(a, 7, ('#FF9A3C', '#E8501E', '#A8300E')))))
    offerings(a, 708)
    for s, x in ((1, 20), (-1, 380)): a.add(at(x, 690, rect(-2, -430, 4, 430, a.lin('#6B3A14', '#D9A05A', '#6B3A14', a=0)) + circ(0, -434, 5, '#FFC65A') + g('jh', path('M2 -426C22 -434 30 -414 58 -420L30 -396L62 -374C36 -372 24 -384 2 -376Z', a.lin('#FF8A2A', '#E2401A'))), sx=s))
def cover(a):   # after the path: the lamps in a wide arc, seen from close by
    W, H = 400, 480; wall(a, W, H, 480); a.add(at(200, 250, glow(a, 330, '#FF8A2A', .75)), at(200, 250, ring(32, 150, a.sym(path('M-9 0L0 -190L9 0Z', a.lin(('#FFB03A', 0, 0), ('#FFB03A', 1, .42)))))))
    a.add(at(200, 250, circ(0, 0, 192, '#08221A', o=.6) + circ(0, 0, 192, 'none', stroke='#FFB05A', sw=1.4, so=.7) + disc(a, 146)), ringof(a, 200, 254, 169, 40, 25, True), at(200, 262, gada(a, 330)))
    a.add(at(200, 134, garland(a, -62, 54, 62, 54, 48, 17, lambda i: aak(a, 10) if i % 2 else marigold(a, 9, ('#FF9A3C', '#E8501E', '#A8300E')))))
    a.add(rect(0, 330, W, 150, a.lin(('#0E3324', 0, 0), ('#0E3324', .7, .96), ('#0E3324', 1)))); offerings(a, 424)
a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg')
a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
a = Art(260, 40); a.add(*(at(130 + s * (34 + 24 * i), 24, diyo(a, 19) + light(a, 19), s=1 - .1 * i) for i in range(4) for s in (-1, 1)), at(130, 20, gada(a, 40))); a.save(OUT + 'divider.svg')
