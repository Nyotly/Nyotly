"""Ganpati Visarjan (ganpati-visarjan-001): dusk at a city beach; the guest sends Bappa's raft of lamps out to sea."""
import os, re, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/ganpati-visarjan-001/assets/')
def murti(a, h):   # the kit's Ganpati turned for worship at home: trunk to his own left (vamamukhi), modak in the left hand, abhaya with the right,
    # sacred thread still over the left shoulder, ankush right and pasha left, now held in two visible rear hands, and his feet on the seat
    ink = '#7A2E12'; f = a.lin('#F6D36B', '#B8791F'); s = ganesh(a, h); k = f'stroke="{ink}" stroke-width="1" stroke-linejoin="round"'
    old = [re.search(p, s).group(0) for p in (r'<path d="M-34-70V-88M[^>]*/><ellipse cx="35"[^>]*/>', r'M12-46Q6-26-16-24', r'<path d="M-20-22Q0-14 20-22"')]
    arm = ''.join(f'<path d="M{x*29} -66Q{x*39} -72 {x*37} -81L{x*31} -81Q{x*31} -74 {x*24} -68Z" fill="{f}" {k}/>' for x in (-1, 1))
    fist = ''.join(f'<path d="M{x*30} -80Q{x*29} -86.5 {x*34} -86.5Q{x*39.5} -86.5 {x*38.5} -80Q{x*34} -77.5 {x*30} -80Z" fill="{f}" {k}/><path d="M{x*31.5} -83.6H{x*37.5}M{x*31.5} -81.4H{x*37.5}" stroke="{ink}" stroke-width=".6"/>' for x in (-1, 1))
    held = line('M34-74V-98M34-98q7 0 7 6', ink, 1.8) + ell(-34, -92, 4.5, 6.5, 'none', stroke=ink, sw=1.8)
    feet = ''.join(f'<path d="M{x*3} -4.5Q{x*4} -9 {x*11} -9.5Q{x*20} -9.5 {x*22} -6Q{x*18} -2.5 {x*10} -2.5Q{x*4} -2 {x*3} -4.5Z" fill="{f}" {k}/><path d="M{x*5} -7.2l{x*1.6} 1.8M{x*7.4} -8.4l{x*1.4} 1.8" stroke="{ink}" stroke-width=".6"/>' for x in (-1, 1))
    s = s.replace(old[0], arm + held + fist, 1).replace(old[1], 'M-12-46Q-6-26 16-24', 1).replace(old[2], feet + old[2], 1)
    return f'<g transform="scale(-1 1)">{s}</g>'
def bay(a, y):                                # the curve of the bay: hill on the left, towers thinning to the right
    r = a.rng; o = path(f'M0 {y}V{y-52}Q40 {y-70} 86 {y-44}Q120 {y-24} 160 {y-14}L230 {y}Z', '#8A4A6E'); x = 2
    while x < 206: h = r.uniform(20, 58) * (1 - x / 260); b = y - (40 * (1 - x / 200) if x < 150 else 6); w = r.uniform(7, 15); o += rect(x, b - h, w, h + (y - b), '#74406A' if r.random() > .5 else '#8A4A6E') + ''.join(rect(x + 2 + 4 * i, b - h + 4 + 7 * j, 1.8, 2.6, '#FFE0A0', o=.85) for i in range(int(w / 5)) for j in range(int(h / 9)) if r.random() > .55); x += w + r.uniform(0, 3)
    return o + rect(0, y - 3, 236, 3, '#5E3560') + ''.join(circ(x, y - 4, 1.2, '#FFE9B0') for x in range(4, 230, 11))
def boat(w, c='#5E3560', lamp=True): return path(f'M{-w*.5} {-w*.12}Q0 {w*.06} {w*.55} {-w*.2}L{w*.4} {w*.06}H{-w*.38}Z', c) + line(f'M{-w*.05} {-w*.06}V{-w*.62}L{w*.3} {-w*.12}', c, 1.2) + (circ(-w * .05, -w * .62, 1.8, '#FFF1B8') + circ(-w * .05, -w * .62, 6, '#FFC24A', o=.35) if lamp else '')
def gulal(a, r, c):                           # a cloud of thrown colour: soft puffs and dust
    q = a.rng; f = a.rad((c, 0, .75), (c, .5, .36), (c, 1, 0)); return ''.join(circ(q.uniform(-.6, .6) * r, q.uniform(-.45, .45) * r, r * q.uniform(.35, .62), f) for _ in range(6)) + ''.join(circ(q.uniform(-1, 1) * r, q.uniform(-.8, .8) * r, q.uniform(.8, 2), c, o=.85) for _ in range(16))
def raft(a):                                  # bamboo raft with a marigold arch, four diyas, and Bappa facing us; waterline at (0,0)
    bam = a.lin('#F0C27A', '#B07A34', '#7A4C1E'); o = ell(0, 10, 122, 12, '#07333D', o=.45)
    for s in (-1, 1): o += path(f'M{s*84} -8C{s*92} -120 {s*62} -196 0 -204', 'none', stroke='#3F7A45', sw=5)
    dense = [(-math.cos(math.pi * k / 400) * 84, -20 - math.sin(math.pi * k / 400) ** .8 * 184) for k in range(401)]; pts = [dense[0]]
    for p in dense:
        if math.dist(p, pts[-1]) > 13.2: pts.append(p)
    for i, (x, y) in enumerate(pts): o += (at(x, y, a.sym(leaf(15, 5)), r=(i * 137) % 360) if i % 2 else '') + at(x, y, marigold(a, 8.6 if i % 2 else 7.6, ('#FFC83A', '#F08A14', '#C9560C') if i % 3 else ('#FFF6DC', '#F4DDA6', '#D8B25E')))
    o += at(0, -92, glow(a, 92, '#FFE9A8', .75)) + at(0, -24, murti(a, 142))
    o += rect(-56, -26, 112, 12, a.lin('#D4384F', '#8E1B2E'), 3) + rect(-56, -28, 112, 4, '#F2B632', 2)
    for i in range(3): o += rect(-112 + i * 3, -14 + i * 7, 224 - i * 6, 8, bam, 4)
    for x in range(-96, 100, 24): o += line(f'M{x} -14V6', '#6B4423', 2) + line(f'M{x+4} -14V6', '#6B4423', 1)
    for x in (-88, 88): o += at(x, -14, diya(a, 28), sx=1 if x < 0 else -1)
    return o + garland(a, -108, -8, -56, -10, 6, 7, lambda i: marigold(a, 4.4)) + garland(a, 56, -10, 108, -8, 6, 7, lambda i: marigold(a, 4.4)) + ''.join(at(x, -16, hibiscus(a, 7)) for x in (-66, 66))
def lamp_leaf(a, w=26): return path(f'M{-w*.6} 0Q0 {w*.3} {w*.6} 0Q0 {-w*.12} {-w*.6} 0Z', '#2F7034') + at(-w * .1, 1, diya(a, w * .6))
def glints(a, n, y1, y2, c, cx=200, sp=60, op=(.3, .8)):   # broken light on the water, wider towards the guest
    q = a.rng; o = ''
    for _ in range(n): t = q.random() ** .8; y = y1 + (y2 - y1) * t; w = 8 + 46 * t; o += path(f'M{-w:.1f} 0Q0 {-1-2.4*t:.1f} {w:.1f} 0Q0 {1+2.4*t:.1f} {-w:.1f} 0Z', c, o=round(q.uniform(*op), 2), t=f'translate({cx+q.uniform(-1,1)*sp*(.35+t):.1f} {y:.1f})')
    return o
def swell(y, amp, c, k, h, **kw): w = 400 / k; return path(f'M-40 {y}' + ''.join(f'q{w/4:.1f} {-amp} {w/2:.1f} 0t{w/2:.1f} 0' for _ in range(k + 1)) + f'V{y+h}H-40Z', c, **kw)
def sea(a, y, H):
    o = rect(0, y, 400, H - y, a.lin(('#F2A07C', 0), ('#C96F78', .1), ('#3C7F8E', .34), ('#0F6473', .62), ('#0A4F5E', 1)))
    return o + ''.join(swell(y + d, amp, c, k, H, o=op) for d, amp, c, k, op in ((26, 2, '#A9627A', 9, .3), (58, 4, '#2E7D8C', 7, .4), (104, 6, '#136A78', 5, .5), (164, 9, '#0C5664', 4, .55), (228, 12, '#0A4A58', 3, .5)))
def shore(a, y, H, sand=('#D9A47C', '#A8745A')):
    q = a.rng; o = path(f'M0 {y-10}Q90 {y-34} 190 {y-6}T400 {y-16}V{H}H0Z', '#8FC6C4', o=.55) + path(f'M0 {y}Q90 {y-22} 190 {y+4}T400 {y-6}V{H}H0Z', '#FFF6EC') + path(f'M0 {y+8}Q90 {y-12} 190 {y+13}T400 {y+4}V{H}H0Z', '#9A6A56') + path(f'M0 {y+22}Q90 {y+2} 190 {y+26}T400 {y+18}V{H}H0Z', a.lin(*sand))
    return o + ''.join(ell(q.uniform(0, 400), q.uniform(y + 40, H), q.uniform(.8, 2), q.uniform(.6, 1.2), '#7A4C3A', o=.5) for _ in range(70))
def sky(a, hy): return rect(0, 0, 400, hy + 2, a.lin(('#4E3372', 0), ('#94426F', .3), ('#C4566A', .5), ('#EE7C5E', .7), ('#FFA868', .88), ('#FFD59A', 1)))
def clouds(a):
    return ''.join(path(f'M{x} {y}q{w*.2} -7 {w*.4} -3q{w*.2} -8 {w*.6} 3q-{w*.3} 5 -{w} 0Z', c, o=op) for x, y, w, c, op in ((-20, 236, 190, '#FFB08A', .7), (230, 262, 200, '#FFC79A', .7), (60, 300, 150, '#FFD9AE', .6), (250, 206, 130, '#D8607A', .55), (-30, 180, 120, '#C2547C', .5), (270, 330, 160, '#FFE0B4', .6)))
def scene(a, cover=False):
    H, hy = (480, 218) if cover else (820, 424)
    a.add(at(0, -70 if cover else 0, sky(a, hy + (70 if cover else 0)) + clouds(a)))
    a.add(g('sunset', at(206, hy - 22, glow(a, 170, '#FFE9B0', .9) + circ(0, 0, 40, a.lin('#FFF6D0', '#FFB25A')))))
    a.add(bay(a, hy + 2), sea(a, hy, H))
    a.add(glints(a, 46, hy + 6, H - 130, '#FFE3A6', 214, 40), glints(a, 30, hy + 20, H - 90, '#7CC4C6', 200, 240, (.15, .4)))
    a.add(at(318, hy + 12, boat(34)), at(272, hy + 5, boat(18)), at(372, hy + 24, boat(48, '#4A2C56')))
    if cover:
        for x, y, r, c in ((60, 60, 54, '#E4305F'), (348, 74, 50, '#FF7A2A'), (180, 34, 40, '#FFC23A')): a.add(at(x, y, gulal(a, r, c)))
        a.add(at(200, 340, raft(a), s=1.08), glints(a, 14, 352, 392, '#FFE3A6', 200, 90))
        for x, y, w in ((48, 372, 30), (352, 366, 28), (118, 398, 34), (300, 404, 36), (30, 300, 18), (366, 296, 18)): a.add(at(x, y, glow(a, w * 1.4, '#FFC24A', .4) + lamp_leaf(a, w)))
        a.add(path('M0 436Q60 416 120 432T240 434T400 424V480H0Z', '#8FC6C4', o=.7), path('M0 446Q60 426 120 442T240 444T400 434V480H0Z', '#FFFFFF'), path('M0 453Q60 433 120 449T240 451T400 441V480H0Z', '#FFF1EA'))
        return
    for i, (x, y, r, c) in enumerate(((52, 330, 62, '#E4305F'), (350, 300, 66, '#FF7A2A'), (120, 268, 48, '#FFC23A'), (296, 372, 44, '#D8286E'))): a.add(g(f'gulal u{i}', at(x, y, gulal(a, r, c))))
    a.add(g('raft', at(200, 612, g('bob', g('wake', *(path(f'M{-w} {y}Q0 {y+9} {w} {y}', 'none', stroke='#DFF6F2', sw=2.4, so=.7) for w, y in ((104, 16), (128, 26), (150, 38)))), raft(a)))))
    a.add(*(g(f'dip d{i}', at(x, y, glow(a, w * 1.5, '#FFC24A', .45) + lamp_leaf(a, w))) for i, (x, y, w) in enumerate(((64, 596, 26), (338, 572, 24), (108, 536, 18), (300, 520, 16), (38, 520, 15), (366, 632, 32)))))
    a.add(g('foam', shore(a, 690, 880)))
    # left on the sand: a coconut, flowers, the empty aarti tray, footprints coming down to the water
    f = a.sym(ell(0, 0, 4.2, 8.4, '#8A5C48', o=.65) + ''.join(circ(-3.6 + i * 2, -10.6 + abs(i - 1) * .8, 1.6 - i * .2, '#8A5C48', o=.65) for i in range(5)))
    a.add(*(at(168 + (i % 2) * 20 + i * 3, 800 - i * 15, f, r=4) for i in range(5)))
    a.add(at(60, 748, shadow(52, 9, .3) + ell(0, -5, 48, 14, a.lin('#8A5A12', '#FBE08A', '#A8701A', a=0)) + ell(0, -7, 41, 10.6, '#C98B22') + at(-16, -8, diya(a, 24)) + at(15, -8, hibiscus(a, 9)) + at(26, -11, marigold(a, 6)) + at(4, -4, marigold(a, 6))))
    a.add(at(334, 752, shadow(20, 5, .3) + at(0, -12, coconut(a, 16), r=68) + at(-24, 2, marigold(a, 8)) + at(24, 6, marigold(a, 7, ('#FFF6DC', '#F4DDA6', '#D8B25E'))) + at(-38, 12, hibiscus(a, 7))), at(276, 790, marigold(a, 6)), at(128, 772, marigold(a, 5)))
for n, c in (('scene', False), ('cover', True)): a = Art(400, 480 if c else 820); scene(a, c); a.save(OUT + n + '.svg')
a = Art(240, 44); a.add(line('M4 32q14 -9 28 0t28 0t28 0', '#0B5B66', 2.2), line('M152 32q14 -9 28 0t28 0t28 0', '#0B5B66', 2.2), line('M22 40q14 -7 28 0t28 0', '#E8705E', 1.8), line('M162 40q14 -7 28 0t28 0', '#E8705E', 1.8), at(121, 34, lamp_leaf(a, 38))); a.save(OUT + 'divider.svg')
