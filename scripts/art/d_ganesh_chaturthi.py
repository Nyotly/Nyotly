"""Ganesh Chaturthi (ganesh-chaturthi-001): Bappa in a flower makhar; the guest offers durva, hibiscus and modak."""
import os, re, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/ganesh-chaturthi-001/assets/')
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
def makhar(a, W, H, cy, mh=372):   # the flower-covered frame behind Bappa, standing on (W/2, cy)
    out = at(W/2, cy, path(cusped(300, mh, 9), a.rad(('#FFF0C9', 0), ('#F9C25C', .55), ('#D9771E', 1), cy=.55, r=.7)))
    r = 150; top = cy - mh + r
    pts = [(W/2 - r, cy - i * 17) for i in range(int((cy - top) / 17) + 1)] + [(W/2 - math.cos(math.pi * i / 22) * r, top - math.sin(math.pi * i / 22) * r * 1.12) for i in range(23)] + [(W/2 + r, top + i * 17) for i in range(int((cy - top) / 17) + 1)]
    for i, (x, y) in enumerate(pts): out += at(x, y, a.sym(leaf(24, 7)), r=(i * 137) % 360)
    for i, (x, y) in enumerate(pts): out += at(x, y, marigold(a, 12 if i % 2 else 10, ('#FFC83A', '#F08A14', '#C9560C') if i % 3 else ('#FFF6DC', '#F4DDA6', '#D8B25E')))
    return out
def durva(): return ''.join(line(f'M0 0Q{x*.4} {-20} {x} {-34+abs(x)*.5}', c, 2.4) for x, c in ((-16, '#4E9A4A'), (-10, '#77B255'), (-4, '#3E8E41'), (2, '#77B255'), (8, '#3E8E41'), (15, '#4E9A4A'))) + rect(-4, -9, 8, 5, '#C3272B', 2)
def scene(a, cover=False):
    W, H, cy = 400, 480 if cover else 820, 452 if cover else 584
    if cover: a.add(rect(0, 0, W, H, a.rad(('#FFE7B5', 0), ('#FFF4DF', 1), cy=.6, r=.8)))
    else:
        wall = a.tile(40, 40, circ(20, 20, 1.6, '#FFC24A', o=.28) + at(20, 20, ring(4, 5, petal(6, 2, '#FFC24A', o=.16))))
        a.add(rect(0, 0, W, H, a.lin('#5A0F2B', '#8E1B3E', '#6B1232')), rect(0, 0, W, 586, wall), rect(0, 584, W, 240, a.lin('#4A0C22', '#2E0615')))
        a.add(at(200, 655, g('rangoli', at(0, 0, f'<g transform="scale(1 .3)">{mandala(a, 176, ("#D8436E", "#F2A71B", "#7A1B42", "#FFF1D0"))}</g>'))))
    a.add(makhar(a, W, H, cy, 372 if cover else 338)); a.add(g('lit', at(200, cy - 150, glow(a, 240, '#FFE08A', .9))))
    a.add(rect(96, cy - 26, 208, 26, a.lin('#D4384F', '#8E1B2E'), 4), rect(96, cy - 30, 208, 7, '#F2B632', 3), rect(112, cy, 14, 16, '#7A3414'), rect(274, cy, 14, 16, '#7A3414'))
    a.add(g('bappa', at(200, cy - 28, murti(a, 262 if cover else 238))))
    for x in (74, 326): a.add(at(x, cy + (6 if cover else 30), lamp_samai(a, 170 if not cover else 150)))
    if cover:
        a.add(*(at(200 + x, cy + 6, hibiscus(a, 13)) for x in (-62, 62)), *(at(200 + x, cy + 12, modak(a, 26)) for x in (-28, 0, 28)))
        return
    a.add(at(200, 616, ell(0, 0, 92, 18, a.lin('#F6D36B', '#A8701A')) + ell(0, -3, 82, 14, '#C98B22')))
    for i, (x, art) in enumerate(((82, at(0, 2, durva(), s=1.25)), (200, at(0, -17, hibiscus(a, 26))), (318, at(-14, 0, modak(a, 27)) + at(14, 0, modak(a, 27)) + at(0, 6, modak(a, 29))))):
        a.add(at(x, 706, ell(0, 4, 42, 12, '#1a0410', o=.45) + path('M-44 0Q-20 -17 0 -12Q24 -18 46 -1Q22 16 0 12Q-24 16 -44 0Z', a.lin('#4E9A4A', '#2F7034')) + line('M-42 0Q0 -4 44 -1', '#B7DB8A', 1.2)), g(f'offer o{i}', at(x, 706, circ(0, -14, 40, '#fff', fo=0) + art), tap=True))
    a.add(toran(a, 400, 14, 11, 16))
for n, c in (('scene', False), ('cover', True)): a = Art(400, 480 if c else 820); scene(a, c); a.save(OUT + n + '.svg')
a = Art(240, 40); a.add(line('M10 20H88M152 20H230', '#C9560C', 1.6), *(at(x, 20, marigold(a, r)) for x, r in ((60, 6), (80, 8), (160, 8), (180, 6))), at(120, 34, modak(a, 27))); a.save(OUT + 'divider.svg')
