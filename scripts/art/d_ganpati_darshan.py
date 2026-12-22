"""Ganpati Darshan (ganpati-darshan-001): a mandal's pandal at night; one ring of the bell switches the bulbs on, row by row."""
import os, re, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/ganpati-darshan-001/assets/')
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
CS = (('#FFF3C4', '#FFC24A'), ('#FFB3D0', '#FF4F8B'), ('#B9FFF1', '#2FD6C0'), ('#FFD0A0', '#FF8A2A'))
def bulb(a, k=0, r=2.3): c = CS[k]; return a.sym(circ(0, 0, r * 4, a.rad((c[1], 0, .75), (c[1], .4, .28), (c[1], 1, 0))) + circ(0, 0, r, c[0]))
def walk(pts, step):                         # even points along a polyline
    out = []; left = 0
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        d = math.hypot(x2 - x1, y2 - y1); t = left
        while t < d: out.append((x1 + (x2 - x1) * t / d, y1 + (y2 - y1) * t / d)); t += step
        left = t - d
    return out
def row(a, cls, lines, step=8, ks=(0,), r=2.3):   # unlit sockets, and the lit bulbs in their own group
    P = [p for l in lines for p in walk(l, step)]; off = a.sym(circ(0, 0, 1.3, '#6E78B0'))
    return ''.join(at(x, y, off) for x, y in P), g('row ' + cls, *(at(x, y, bulb(a, ks[i % len(ks)], r)) for i, (x, y) in enumerate(P)))
def arch(cx, y, w, h, n=16): r = w / 2; s = y - h + r; return [(cx - r, y), (cx - r, s)] + [(cx - math.cos(math.pi * i / n) * r, s - math.sin(math.pi * i / n) * r * 1.12) for i in range(1, n)] + [(cx + r, s), (cx + r, y)]
def tower(a, h, c1='#F7D9A8', c2='#C97B3C'):  # ribbed set-piece tower with a kalash, standing on (0,0)
    w = h * .42; f = a.lin(c2, c1, c2, a=0); prof = [(1, 0), (.96, .22), (.84, .45), (.62, .66), (.36, .82), (.2, .88)]
    o = path('M' + 'L'.join(f'{-w*x:.1f} {-h*y:.1f}' for x, y in prof) + 'L' + 'L'.join(f'{w*x:.1f} {-h*y:.1f}' for x, y in reversed(prof)) + 'Z', f)
    for x, y in prof[1:-1]: o += rect(-w * x - 2, -h * y - 2, w * 2 * x + 4, 4, '#E84A7F', 2)
    o += ''.join(path('M' + 'L'.join(f'{w*x*q:.1f} {-h*y:.1f}' for x, y in prof), 'none', stroke=c2, sw=1, so=.6) for q in (-.6, -.25, .25, .6))
    return o + ell(0, -h * .89, w * .3, h * .03, '#E8B04A') + path(f'M{-w*.13} {-h*.9}Q{-w*.2} {-h*.96} 0 {-h*.97}Q{w*.2} {-h*.96} {w*.13} {-h*.9}Z', '#E8B04A') + line(f'M0 {-h*.96}V{-h*1.04}', '#E8B04A', 2)
def tower_line(cx, y, h): w = h * .42; prof = [(1, 0), (.96, .22), (.84, .45), (.62, .66), (.36, .82), (.2, .88)]; return [(cx - w * p, y - h * q) for p, q in prof] + [(cx, y - h)] + [(cx + w * p, y - h * q) for p, q in reversed(prof)]
def pandal(a, by):                            # the grand set, standing on y = by; returns (building, sockets, lit rows)
    pil = a.lin('#C9A06A', '#FFF1D2', '#C9A06A', a=0); wall = a.lin('#D8436E', '#A32556'); wall2 = a.lin('#1BA39B', '#0F6E70'); o = ''
    o += at(200, by - 218, tower(a, 112)) + ''.join(at(x, by - 184, tower(a, 62)) for x in (126, 274)) + ''.join(at(x, by - 142, tower(a, 74)) for x in (76, 324))
    o += rect(142, by - 222, 116, 40, wall2) + ''.join(at(x, by - 184, path(cusped(20, 30, 7), '#FFE3A0', o=.85)) for x in (160, 186.7, 213.3, 240)) + rect(136, by - 224, 128, 6, pil, 2)
    o += rect(100, by - 184, 200, 44, wall) + ''.join(at(x, by - 142, path(cusped(20, 34, 7), '#FFE3A0', o=.85) + line('M-10 -10H10', '#A8701A', 2)) for x in (118, 145, 172, 200, 228, 255, 282)) + rect(94, by - 188, 212, 7, pil, 2)
    o += rect(46, by - 142, 308, 142, a.lin('#E45A86', '#A32556')) + rect(38, by - 146, 324, 9, pil, 3) + rect(46, by - 132, 308, 14, wall2)
    o += ''.join(at(x, by - 125, a.sym(ring(8, 0, petal(5.4, 2, '#FFD35A')))) for x in range(56, 350, 16))
    for x in (92, 308): o += at(x, by, path(cusped(56, 98, 9), '#5A1638') + path(cusped(46, 90, 9), a.lin('#FFCF7A', '#D9771E')) + ''.join(at(0, -62 + i * 0, string_of(a, 18, 7, marigold(a, 3.4)), 1) for i in (0,)) + at(0, 0, lamp_samai(a, 44, 'sl')))
    for x in (50, 134, 266, 350): o += rect(x - 7, by - 118, 14, 118, pil) + rect(x - 10, by - 122, 20, 7, '#E8B04A', 2) + rect(x - 10, by - 8, 20, 8, '#E8B04A', 2) + ''.join(line(f'M{x-5} {by-20-i*22}l10 -10', '#C9A06A', 1.4) for i in range(5))
    o += at(200, by, path(cusped(122, 152, 9), '#E8B04A') + path(cusped(112, 146, 9), a.rad(('#FFF6D2', 0), ('#FFD06A', .5), ('#D9641E', 1), cy=.55, r=.7)))
    for s in (-1, 1): o += path(f'M{200+s*56} {by-96}C{200+s*30} {by-80} {200+s*44} {by-40} {200+s*56} {by-22}Z', a.lin('#8E1B3E', '#E4405F'))
    o += at(200, by - 20, ell(0, -44, 50, 50, 'none', stroke='#E8B04A', sw=3, dash='2 4')) + rect(152, by - 20, 96, 10, '#E8B04A', 2) + rect(146, by - 11, 108, 11, '#A32556', 2)
    o += at(200, by - 20, g('bappa', murti(a, 98))) + garland(a, 150, by - 13, 250, by - 13, 5, 14, lambda i: marigold(a, 3.6))
    R_ = [row(a, 'r0', [arch(200, by, 122, 152), arch(92, by, 56, 98), arch(308, by, 56, 98)], 7), row(a, 'r1', [[(40, by - 149), (360, by - 149)], [(42, by), (42, by - 136)], [(358, by), (358, by - 136)]], 8, (1, 0)),
          row(a, 'r2', [[(95, by - 191), (305, by - 191)], tower_line(76, by - 150, 68), tower_line(324, by - 150, 68)], 7, (2, 0)), row(a, 'r3', [[(137, by - 227), (263, by - 227)], tower_line(126, by - 190, 56), tower_line(274, by - 190, 56)], 7, (3, 0)), row(a, 'r4', [tower_line(200, by - 224, 106)], 6.4, (0,), 2.7)]
    return o, ''.join(x[0] for x in R_), ''.join(x[1] for x in R_)
def chawl(a, x, y, w, h, s=1):                # old Mumbai chawl with galleries, lamps in a few windows
    o = rect(x, y - h, w, h, '#1B2458') + rect(x - 3, y - h - 5, w + 6, 7, '#2B3670')
    for j in range(int(h / 34)):
        yy = y - h + 10 + j * 34; o += ''.join(rect(x + 7 + i * 15, yy, 8, 15, '#FFD27A' if (i * 5 + j * 3 + s) % 4 == 0 else '#101742', o=.9) for i in range(int((w - 8) / 15))) + rect(x, yy + 20, w, 2, '#3A4688') + ''.join(line(f'M{x+3+i*5} {yy+14}v7', '#3A4688', .8) for i in range(int(w / 5)))
    return o
def rail(a, s, by):                           # queue posts and rope, from the arch out towards the guest
    br = a.lin('#8A5A12', '#FBE08A', '#8A5A12', a=0); P = [(200 + s * (62 + 120 * t ** 1.5), by + 14 + 160 * t ** 1.4, 22 + 62 * t) for t in (0, .22, .46, .72, 1)]; o = ''
    for (x1, y1, h1), (x2, y2, h2) in zip(P, P[1:]): o += line(f'M{x1:.1f} {y1-h1:.1f}Q{(x1+x2)/2:.1f} {(y1-h1+y2-h2)/2+h2*.5:.1f} {x2:.1f} {y2-h2:.1f}', '#7A0F2A', h2 * .085) + line(f'M{x1:.1f} {y1-h1-1:.1f}Q{(x1+x2)/2:.1f} {(y1-h1+y2-h2)/2+h2*.5-1:.1f} {x2:.1f} {y2-h2-1:.1f}', '#F0476A', h2 * .035)
    for x, y, h in P: o += ell(x, y, h * .2, h * .06, '#5A3A0A') + rect(x - h * .04, y - h, h * .08, h, br) + circ(x, y - h - h * .05, h * .085, a.rad('#FFF1B0', '#A8701A', cx=.35, cy=.3))
    return o
def scene(a, cover=False):
    H, by = 820, 806 if cover else 640
    a.add(rect(0, 0, 400, H, a.lin(('#0B1238', 0), ('#0B1238', .5), ('#1D2A72', .78), ('#46408E', 1)) if cover else a.lin('#0B1238', '#141C56', '#2A2F7E', '#463A86')), stars(a, 46, 400, by - 330))
    b, off, on = pandal(a, by)
    if cover:
        a.add(chawl(a, -22, by, 62, 250), chawl(a, 360, by, 66, 220, 2), g('beam', *(at(x, by, spotlight(a, 420, 60, '#8FA8FF', .32), r=180 + r_) for x, r_ in ((30, 16), (370, -16)))), at(200, by - 120, glow(a, 230, '#FF9A3A', .5)), b, on, at(200, by - 66, glow(a, 96, '#FFF0B0', .5)), at(200, by - 20, murti(a, 98)), rect(0, by, 400, 14, '#0A0F2E'))
        for s in (0, 1): a.add(row(a, 'x', [[(s * 400, by - 356), *((s * 400 + (1 - 2 * s) * 200 * t, by - 356 + 26 * t + 60 * 4 * t * (1 - t) * .5) for t in [i / 12 for i in range(1, 13)])]], 13, (0, 1, 2, 3), 2.2)[1])
        return
    a.add(chawl(a, -14, 652, 74, 300), chawl(a, 344, 652, 76, 268, 2), g('beam', *(at(x, 640, spotlight(a, 460, 70, '#9FB4FF', .4), r=180 + r_) for x, r_ in ((44, 14), (356, -14)))), g('halo', at(200, 500, glow(a, 240, '#FF8A2A', .7))))
    a.add(b, off, rect(0, 640, 400, 180, a.lin('#2A2A5E', '#0D1236')), path('M140 640H260L372 820H28Z', a.lin('#8E1B3E', '#C3264F')), line('M144 640L36 820M256 640L364 820', '#FFD35A', 2.4))
    a.add(g('dusk', rect(0, 260, 400, 560, a.lin(('#0B1238', 0, 0), ('#0B1238', .2, .6), ('#0B1238', 1, .6)))), g('glowin', at(200, 566, glow(a, 92, '#FFF0B0', .8)), at(200, 700, f'<g transform="scale(1 .34)">{glow(a, 190, "#FFB24A", .55)}</g>'), at(200, 620, murti(a, 98))), on)
    a.add(rail(a, -1, 640), rail(a, 1, 640))
    for t in range(6):                        # diyas along the queue
        q = (t + .5) / 6; y = 664 + 150 * q ** 1.3; dx = 88 + 116 * q ** 1.4
        for s in (-1, 1): a.add(at(200 + s * dx, y, diya(a, 20 + 16 * q), sx=s))
    for x in (60, 340): a.add(at(x, 690, kalash(a, 58)))
    # the entrance gate, close to the guest: cloth-wrapped poles, scalloped valance, and the bell on its beam
    pole = a.lin('#7A0F2A', '#F0476A', '#A3163A', a=0)
    for x in (8, 368): a.add(rect(x, 206, 24, 620, pole), *(line(f'M{x} {y}l24 -18', '#FFD35A', 4) for y in range(250, 830, 46)), at(x + 12, 208, marigold(a, 15)))
    fe = [row(a, 'r4 fe', [[(20, 222), *((20 + 180 * t, 222 + 60 * 4 * t * (1 - t) * .5 + 96 * t) for t in [i / 12 for i in range(1, 13)])], [(380, 222), *((380 - 180 * t, 222 + 60 * 4 * t * (1 - t) * .5 + 96 * t) for t in [i / 12 for i in range(1, 13)])]], 12, (0, 1, 2, 3), 2.2)]
    a.add(fe[0][0], fe[0][1], rect(0, 200, 400, 14, a.lin('#FBE08A', '#A8701A')), *(path(f'M{x} 213h50q-3 24 -25 26q-22 -2 -25 -26Z', a.lin('#E4405F' if i % 2 else '#1BA39B', '#8E1B3E' if i % 2 else '#0A5F62')) + line(f'M{x+1} 215q4 22 24 23q20 -1 24 -23', '#FFD35A', 2) for i, x in enumerate(range(0, 400, 50)) if x not in (175,)))
    a.add(garland(a, 0, 206, 400, 206, 0, 34, lambda i: marigold(a, 6)))
    a.add(g('toll', at(200, 300, *(circ(0, 0, r, 'none', stroke='#FFE9A0', sw=2) for r in (56,)))), g('toll t2', at(200, 300, circ(0, 0, 56, 'none', stroke='#FFE9A0', sw=2))))
    a.add(g('ghanta', at(200, 212, line('M0 0V34', '#A8701A', 5) + line('M0 0V34', '#FBE08A', 1.6, dash='3 3') + at(0, 28, bell(a, 82)) + rect(-23, 68, 46, 4, '#8A5A12', 2, o=.6) + at(0, 54, swastik(6, '#8A3A0A')) + line('M0 106V170', '#C3142E', 4) + line('M0 106V170', '#FFD35A', 1.4, dash='4 5') + path('M-6 168h12l4 20h-20Z', '#F2A71B')), circ(200, 270, 60, '#fff', fo=0), tap=True))
for n, c in (('scene', False), ('cover', True)): a = Art(400, 820); scene(a, c); a.save(OUT + n + '.svg')
a = Art(260, 40); P = [(10 + 20 * i, 8 + 16 * (1 - ((i - 6) / 6) ** 2)) for i in range(13)]; a.add(line('M6 6Q130 44 254 6', '#8F9AD6', 1.6), *(at(x, y + 5, bulb(a, i % 4, 3)) for i, (x, y) in enumerate(P))); a.save(OUT + 'divider.svg')
