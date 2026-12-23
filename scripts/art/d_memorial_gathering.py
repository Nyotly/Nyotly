"""Memorial gathering (memorial-gathering-001): one white flower and one small candle on still water before dawn. No religious sign of any kind."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/memorial-gathering-001/assets/')
def bloom(a, R):   # white water lily seen a little from above, in true perspective; its waterline is y 0
    back, front = [], []
    f = a.lin('#FFFFFF', '#F4F7F9', '#C3D0DA'); f2 = a.lin('#FFFFFF', '#E3EAEF', '#B4C4D0'); f3 = a.lin('#FFFFFF', '#FBF8EE', '#DCE0DA')
    for n, r, lift, wd, a0, fl in ((11, 1, .06, .19, 8, f2), (11, .86, .3, .18, 24, f), (9, .64, .55, .16, 10, f), (7, .4, .68, .13, 30, f3)):
        for i in range(n):
            t = math.radians(a0 + i * 360 / n); c, s = math.cos(t), math.sin(t)
            bx, by, tx, ty = c * R * .12, s * R * .05 - R * .05, c * R * r, s * R * r * .36 - R * lift
            L = math.hypot(tx - bx, ty - by); d = math.degrees(math.atan2(ty - by, tx - bx)) + 90; w = R * wd * (1 + .25 * abs(s))
            p = at(bx, by, path(f'M0 0C{-w*1.05:.1f} {-L*.28:.1f} {-w*.95:.1f} {-L*.78:.1f} 0 {-L:.1f}C{w*.95:.1f} {-L*.78:.1f} {w*1.05:.1f} {-L*.28:.1f} 0 0Z', fl, stroke='#9FB2C0', sw=.6, so=.75) + line(f'M0 {-L*.2:.1f}Q{w*.12:.1f} {-L*.55:.1f} 0 {-L*.86:.1f}', '#A9BBC7', .6, o=.5), r=d)
            (back if s < .15 else front).append((s + (1 - r) * (1 if s < .15 else -1), p))
    st = ''.join(line(f'M{x*R*.5:.1f} {-R*.12:.1f}Q{x*R*.9:.1f} {-R*.3:.1f} {x*R*.8:.1f} {-R*(.42-abs(x)*.4):.1f}', '#D9B45A', R * .018) + circ(x * R * .8, -R * (.42 - abs(x) * .4), R * .02, '#F0D58C') for x in [i * .045 - .2 for i in range(10)])
    return ''.join(p for _, p in sorted(back)) + st + ''.join(p for _, p in sorted(front))
def pad(a, r, c=('#7E98A0', '#4E6C78')):   # a leaf lying on the water
    return ell(0, r * .05, r, r * .27, '#22343F', o=.3) + path(f'M0 0L{r*.93:.1f} {r*.1:.1f}A{r} {r*.27:.1f} 0 1 1 {r*.99:.1f} {-r*.05:.1f}Z', a.lin(*c)) + ''.join(line(f'M0 0L{math.cos(t)*r*.85:.1f} {math.sin(t)*r*.22:.1f}', '#B9CAD0', .7, o=.45) for t in (.6, 1.3, 2, 2.7, 3.4, 4.1, 4.8, 5.5)) + ell(0, -r * .02, r * .97, r * .25, 'none', stroke='#C7D5DA', sw=.8, so=.4)
def floating(a, h, lit=''):   # a plain candle in a low glass bowl; the waterline is y 0
    w = h * .42; o = ell(0, 2, w * 1.25, h * .11, '#1E303C', o=.35)
    o += rect(-h * .17, -h * .72, h * .34, h * .62, a.lin('#D9DEE0', '#FFFFFF', '#F6F3EA', '#C9D0D4', a=0), h * .03) + ell(0, -h * .72, h * .17, h * .045, '#FBF8EF') + line(f'M0 {-h*.72}V{-h*.8}', '#3A3E44', 1.8)
    o += path(f'M{-w} {-h*.4}C{-w*1.05} {-h*.08} {-w*.6} {h*.04} 0 {h*.04}C{w*.6} {h*.04} {w*1.05} {-h*.08} {w} {-h*.4}Z', a.lin(('#FFFFFF', 0, .5), ('#C9DAE4', .5, .22), ('#FFFFFF', 1, .5), a=0)) + ell(0, -h * .4, w, h * .075, 'none', stroke='#F3F8FA', sw=1.3) + line(f'M{-w*.78} {-h*.3}Q{-w*.74} {-h*.12} {-w*.45} {-h*.04}', '#fff', 2, o=.8)
    return o + (at(0, -h * .77, g('mgFlame', flame(h * .36, ('#E8A04A', '#FFD27A', '#FFF8DC')))) if lit else '')
def reeds(a, seed, c, n=9, h=150):
    r = a.rng; o = ''
    for i in range(n): x = r.uniform(-34, 34); l = h * r.uniform(.5, 1); b = r.uniform(-24, 30); o += line(f'M{x:.0f} 0Q{x+b*.1:.0f} {-l*.6:.0f} {x+b:.0f} {-l:.0f}', c, r.uniform(1.4, 2.8))
    return o
def ripl(cx, cy, w, n=5, c='#fff', o=.5): return ''.join(path(f'M{cx-w*q:.0f} {cy+dy}Q{cx} {cy+dy+3} {cx+w*q:.0f} {cy+dy}Q{cx} {cy+dy+6} {cx-w*q:.0f} {cy+dy}Z', c, o=round(o * (1 - i / (n + 1)), 2)) for i, (q, dy) in enumerate(((.5, 0), (.9, 9), (.7, 19), (1, 31), (.6, 45), (.8, 62), (.5, 82))[:n]))
def land(a, W, y, dim=False, seed=0):   # far shores in mist, and their still reflection
    k = W / 400; cs = ('#6E8294', '#5B7184', '#485E70') if dim else ('#CFDAE2', '#B5C5D0', '#97ABB9'); o = ''
    for i, (dy, amp, n) in enumerate(((0, 74, 2), (0, 44, 3), (0, 20, 4))):
        n = round(n * max(1, k * .7)); d = f'M0 {y}' + ''.join(f'Q{W*(j+.5)/n:.0f} {y-amp*2*(.95 if (i+j+seed)%2 else .5):.0f} {W*(j+1)/n:.0f} {y-(amp*.3 if j<n-1 else 0):.0f}' for j in range(n)) + f'V{y}Z'
        o += path(d, cs[i]) + f'<g transform="translate(0 {y*2}) scale(1 -1)" opacity=".34">{path(d, cs[i])}</g>'
    r = a.rng; o += ''.join(ell(x, y - 4, r.uniform(5, 13), r.uniform(5, 15), cs[2]) for x in range(0, int(W * .34), 9)) + ''.join(ell(x, y - 3, r.uniform(5, 11), r.uniform(4, 11), cs[2]) for x in range(int(W * .74), W + 10, 9))
    return o + rect(0, y - 1, W, 2.4, '#fff', o=.12 if dim else .6)
def setpiece(a, x, y, R, cx, cy, h, lit=True, anim=False):
    o = at(x - R * .95, y + R * .2, pad(a, R * .62)) + at(x + R * .85, y + R * .05, pad(a, R * .5, ('#8FA8AE', '#5C7A85'))) + at(x + R * .1, y + R * .42, pad(a, R * .5, ('#8AA4AB', '#557480')))
    o += f'<g transform="translate({x} {y+R*.12}) scale(1 -.72)" opacity=".2">{bloom(a, R)}</g>' + ell(x, y + R * .22, R * .8, R * .16, '#2E4350', o=.28) + at(x, y, bloom(a, R))
    return o
def scene(a):
    a.add(rect(0, 0, 400, 820, a.lin('#4C6073', '#64798B', ('#8296A5', .5), ('#5B7082', .51), '#2E4252')), land(a, 400, 420, True))
    a.add(g('mgDawn', rect(0, 0, 400, 820, a.lin(('#DCE5EC', 0), ('#EFF2F3', .32), ('#FBF3E6', .5), ('#E4E9EA', .515), ('#B9C9D3', .72), ('#8FA6B4', 1))), at(262, 414, glow(a, 210, '#FFEFD2', .95)), land(a, 400, 420), ''.join(ripl(262, 432 + i * 16, 46 + i * 9, 1, '#FFF8EA', .8) for i in range(9))))
    a.add(g('mgMist', *(ell(x, y, rx, ry, a.rad(('#fff', 0, .55), ('#fff', 1, 0))) for x, y, rx, ry in ((90, 404, 210, 26), (320, 424, 200, 20), (200, 388, 240, 16)))))
    a.add(''.join(ripl(x, y, w, 2, '#fff', .16) for x, y, w in ((70, 470, 60), (330, 505, 50), (110, 650, 80), (340, 700, 60), (60, 730, 50))))
    cx, cy = 292, 636
    a.add(g('mgFlw', setpiece(a, 158, 566, 104, cx, cy, 90)))
    a.add(g('mgRip', *(ell(cx, cy + 2, r, r * .26, 'none', stroke='#fff', sw=1.4, so=o) for r, o in ((52, .8), (84, .55), (122, .35)))))
    a.add(at(cx, cy + 8, g('mgRef', *(ell(0, 14 + i * 13, 17 - i * 1.6 + (i % 2) * 4, 2.6, '#FFE2A6', o=round(.85 - i * .11, 2)) for i in range(7)))))
    a.add(g('mgGlow', at(cx, cy - 78, glow(a, 150, '#FFE3AE', .85))), at(cx, cy, floating(a, 88, True)))
    a.add(at(24, 826, reeds(a, 1, '#25394A', 10, 190)), at(384, 826, reeds(a, 2, '#2C4153', 8, 130)))
def cover(a, W, H, wide=False):
    hy = 585 if wide else 548
    a.add(rect(0, 0, W, hy + 1, a.lin('#E3EAEF', '#F1F4F5', '#F8F3E9')), rect(0, hy, W, H - hy, a.lin('#E1E8EB', '#B4C6D1')), at(W * (.2 if wide else .7), hy - 4, glow(a, 330 if wide else 190, '#FFF1D8', .95)), land(a, W, hy, seed=1 if wide else 0))
    a.add(*(ell(W * x, hy + d, W * .4, 24, a.rad(('#fff', 0, .75), ('#fff', 1, 0))) for x, d in ((.2, -14), (.8, 4), (.5, -26))))
    a.add(''.join(ripl(W * x, hy + d, w, 3, '#fff', .4) for x, d, w in ((.12, 60, 70), (.9, 90, 60), (.62, 40, 60), (.7, 200, 90), (.45, 120, 60))))
    x, y, R, cx, cy, h = (330, 745, 190, 600, 815, 140) if wide else (150, 716, 96, 300, 752, 78)
    a.add(setpiece(a, x, y, R, cx, cy, h), *(ell(cx, cy + 2, h * r, h * r * .24, 'none', stroke='#fff', sw=1.3, so=.6) for r in (.7, 1.1, 1.6)), *(ell(cx, cy + 10 + i * h * .13, h * .2, h * .028, '#FFE2A6', o=.75 - i * .15) for i in range(4)), at(cx, cy - h * .9, glow(a, h * 1.5, '#FFE3AE', .8)), at(cx, cy, floating(a, h, True)))
    if wide: a.add(at(30, 910, reeds(a, 1, '#5B7385', 12, 300)), at(1410, 910, reeds(a, 1, '#7F97A6', 12, 210)))
a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg')
a = Art(400, 820); cover(a, 400, 820); a.save(OUT + 'cover.svg')
a = Art(1440, 900); cover(a, 1440, 900, True); a.save(OUT + 'wide.svg')
a = Art(160, 40); a.add(line('M6 30H54M106 30H154', '#8DA2B0', 1), at(80, 31, bloom(a, 21))); a.save(OUT + 'divider.svg')
