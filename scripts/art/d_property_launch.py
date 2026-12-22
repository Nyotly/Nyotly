"""Property launch (property-launch-001): an architect's white paper model on contour-cut layers; floors rise while the guest holds."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/property-launch-001/assets/')
B = '#2456A6'; C30, S30 = math.cos(math.radians(30)), .5
def iso(x, y, z=0): return (x - y) * C30, (x + y) * S30 - z     # x runs down-right, y down-left, z up
def poly(pts, f, **k): return path('M' + 'L'.join('%.1f %.1f' % p for p in pts) + 'Z', f, **k)
def box(x0, y0, x1, y1, z0, z1, top, left, right, e='#B9B4A8'):   # the faces we see: top, left (+y side) and right (+x side)
    k = dict(stroke=e, sw=.6, join='round')
    return poly([iso(x0, y1, z0), iso(x1, y1, z0), iso(x1, y1, z1), iso(x0, y1, z1)], left, **k) + poly([iso(x1, y0, z0), iso(x1, y1, z0), iso(x1, y1, z1), iso(x1, y0, z1)], right, **k) + poly([iso(x0, y0, z1), iso(x1, y0, z1), iso(x1, y1, z1), iso(x0, y1, z1)], top, **k)
def contour(k, s, seed=0):   # one contour-cut sheet: a soft irregular outline seen in the same view
    pts = []
    for i in range(48):
        t = i * math.pi * 2 / 48; r = s * (1 + .10 * math.sin(2 * t + .6 + k * .10) + .07 * math.sin(3 * t + 1.9 + k * .16) + .03 * math.sin(5 * t + k * .2)); pts.append((math.cos(t) * r * 1.05, math.sin(t) * r * .60))
    d = 'M%.1f %.1f' % ((pts[-1][0] + pts[0][0]) / 2, (pts[-1][1] + pts[0][1]) / 2)
    return d + ''.join('Q%.1f %.1f %.1f %.1f' % (*p, (p[0] + pts[(i + 1) % 48][0]) / 2, (p[1] + pts[(i + 1) % 48][1]) / 2) for i, p in enumerate(pts)) + 'Z'
def hill(a, sizes, th=8, cls=None):
    o = ''
    for i, s in enumerate(sizes):
        d = contour(i, s); y = -i * th; t = ('#EFECE4', '#F3F1EA', '#F7F5F0', '#FBFAF7', '#FFFFFF')[min(4, i)]
        o += at(0, y, at(5, 11, path(d, '#5E6470', o=.16)) + at(0, th, path(d, a.lin('#D5CFC2', '#BDB6A7', a=0))) + path(d, t, stroke='#C6C0B2', sw=.7) + (path(contour(i + .4, s * .965), 'none', stroke=B, sw=.7, so=.38, dash='5 4') if i < len(sizes) - 1 else ''))
    return o
def floor(a, i, h, cover=False):   # one storey, drawn at its final height; terraces step back and turn as the hill does
    x0, y0, x1, y1 = ((-66, -54, 66, 54), (-66, -54, 42, 34), (-66, -54, 18, 14))[i // 3]; z = i * h
    L, Rr = a.lin('#FAF9F5', '#EDEAE2', a=0), a.lin('#D9D7D2', '#C9C7C3', a=0); o = box(x0, y0, x1, y1, z, z + h - 4, '#F5F3EE', L, Rr)
    w = lambda p, q, r, t, f, c='': (poly([p, q, r, t], f) + (g('lamp1', poly([p, q, r, t], '#FFC86B')) if c else ''))
    n = max(3, int((x1 - x0) / 17)); step = (x1 - x0 - 8) / n
    for k in range(n): u = x0 + 5 + k * step; o += w(iso(u, y1, z + 4), iso(u + step - 3, y1, z + 4), iso(u + step - 3, y1, z + h - 8), iso(u, y1, z + h - 8), '#8FA6C6' if (k + i) % 3 else '#B9C8DD', (k * 2 + i) % 5 in (0, 2) and 'x')
    n = max(3, int((y1 - y0) / 17)); step = (y1 - y0 - 8) / n
    for k in range(n): u = y0 + 5 + k * step; o += w(iso(x1, u, z + 4), iso(x1, u + step - 3, z + 4), iso(x1, u + step - 3, z + h - 8), iso(x1, u, z + h - 8), '#6F87AB' if (k + i) % 2 else '#7F97BA', (k + i) % 4 == 1 and 'x')
    o += box(x0 - 1, y0 - 1, x1 + 2.5, y1 + 2.5, z + h - 4, z + h, '#FFFFFF', '#FDFCFA', '#DEDCD7')   # the slab, a thin sheet of card
    if i in (2, 5):   # planted terraces with a low parapet
        for k in range(5): px, py = iso(x0 + 14 + k * (x1 - x0 - 22) / 4.4, y1 - 8, z + h); o += at(px, py, ell(1, 0, 5, 1.6, '#4A5260', o=.2) + circ(0, -4, 4.6, '#93A886') + circ(-1.2, -5.6, 2.8, '#B9C9AB'))
        for k in range(4): px, py = iso(x1 - 8, y0 + 12 + k * (y1 - y0 - 24) / 3.4, z + h); o += at(px, py, ell(1, 0, 5, 1.6, '#4A5260', o=.2) + circ(0, -4, 4.4, '#7F9674') + circ(-1.2, -5.4, 2.6, '#A5B897'))
        o += box(x0, y1 + 1, x1 + 2, y1 + 2.5, z + h, z + h + 5, '#FFF', '#F7F5F0', '#D8D5CE') + box(x1 + 1, y0, x1 + 2.5, y1 + 2.5, z + h, z + h + 5, '#FFF', '#F7F5F0', '#D8D5CE')
    return o
def roof(a, z): o = box(-52, -44, -26, -20, z, z + 9, '#FFFFFF', '#F2F0EA', '#CFCDC8'); return o + ''.join(poly([iso(-16 + k * 9, -40, z + 1), iso(-10 + k * 9, -40, z + 1), iso(-10 + k * 9, -4, z + 1), iso(-16 + k * 9, -4, z + 1)], '#C9D3E2') for k in range(3))
def ptree(a, h=30, c=('#FDFCF9', '#D2CEC5')):   # a paper tree: two slotted discs on a pin
    return ell(h * .22, 1, h * .34, h * .09, '#5E6470', o=.22) + line(f'M0 0V{-h*.6}', '#A49C8C', 1.4) + circ(0, -h * .68, h * .3, a.lin(c[0], c[1], a=0), stroke='#BDB7AA', sw=.6) + path(f'M0 {-h*.98}Q{h*.14} {-h*.68} 0 {-h*.38}Q{-h*.14} {-h*.68} 0 {-h*.98}Z', '#fff', stroke='#BDB7AA', sw=.5)
def folk(c='#6E7787'): return ell(3, 0, 5, 1.4, '#5E6470', o=.25) + circ(0, -11.6, 1.8, c) + path('M-2.4 -9.4H2.4L1.7 -4.6L1.4 0H.2L0 -4L-.2 0H-1.4L-1.7 -4.6Z', c)
def scene(a):
    grid = a.tile(20, 20, path('M20 0H0V20', 'none', stroke=B, sw=.5, so=.13)); H = 27
    a.add(rect(0, 0, 400, 820, a.lin('#F4F2EC', '#E9E5DB', '#DAD4C6')), rect(0, 0, 400, 820, grid))
    # the drawing pinned under the model
    a.add(g('plan', *(at(200, 604, path(contour(-1 - i * .6, 196 + i * 26), 'none', stroke=B, sw=.9, so=.42 - i * .07)) for i in range(5)), svg_origin=True))
    a.add(at(212, 640, ell(0, 0, 196, 74, a.rad(('#4A5260', 0, .36), ('#4A5260', .7, .14), ('#4A5260', 1, 0)))), at(200, 612, hill(a, (178, 158, 138, 118, 101))))
    base = 612 - 4 * 8
    a.add(g('longshade', at(200, base, poly([iso(62, -46), iso(62, 50), iso(-20, 50), (118, 66), (176, 28)], '#4A5260', o=.17)), svg_origin=True))
    a.add(at(68, 592, ptree(a, 34)), at(94, 577, ptree(a, 26)))
    ghost = ''   # the building as a line drawing, until the paper floors reach it
    for (x0, y0, x1, y1), k in (((-66, -54, 66, 54), 0), ((-66, -54, 42, 34), 3), ((-66, -54, 18, 14), 6)):
        z0, z1 = max(k, 1) * H, (k + 3) * H; q = [iso(x0, y1, z1), iso(x0, y0, z1), iso(x1, y0, z1), iso(x1, y1, z1)]
        ghost += poly(q, 'none', stroke=B, sw=1, dash='5 4') + line(''.join('M%.1f %.1fL%.1f %.1f' % (*iso(x, y, z1), *iso(x, y, z0)) for x, y in ((x0, y1), (x1, y1), (x1, y0))), B, 1, dash='5 4') + line(''.join('M%.1f %.1fL%.1f %.1fL%.1f %.1f' % (*iso(x0, y1, z), *iso(x1, y1, z), *iso(x1, y0, z)) for z in range(z0, z1, H)), B, .7, o=.55)
    a.add(g('ghost', at(200, base, ghost)))
    for i in range(9): a.add(g(f'fl f{i}', at(200, base, floor(a, i, H)), st=f'--i:{i}'))
    a.add(g('fl rf', at(200, base, roof(a, 9 * H)), st='--i:9'))
    a.add(g('dim', line(f'M336 {base+6}V{base-9*H-18}M330 {base+6}H342M330 {base-9*H-18}H342', B, 1.3), *(line(f'M333 {base+6-(9*H+24)*k/9:.1f}H339', B, 1) for k in range(1, 9)), svg_origin=True))
    a.add(g('pop', at(118, 652, ptree(a, 38)), at(146, 668, ptree(a, 28)), at(282, 650, ptree(a, 34)), at(316, 624, ptree(a, 27)), at(92, 632, ptree(a, 28)), at(190, 660, folk()), at(203, 664, folk(B)), at(246, 658, folk())))
    # the maker's tools
    a.add(at(60, 730, rect(-90, 0, 190, 26, a.lin('#F6E3A8', '#E3C678'), 2) + ''.join(line(f'M{-86+i*7} 0V{10 if i%5==0 else 6}', '#7A6227', .9) for i in range(27)), r=-9))
    a.add(at(330, 716, rect(-46, -6, 92, 12, a.lin('#E7E9EE', '#8E96A5', '#C9CED8'), 5) + path('M46 -6L74 5L46 6Z', '#C7CDD8', stroke='#8E96A5', sw=.6) + rect(-34, -6, 36, 12, B, 2), r=-24))
def cover(a):   # evening in the model room: the lamps inside are on
    H = 26.5
    a.add(rect(0, 0, 400, 480, a.lin('#DCE4F0', '#EDEAE2', '#F7F5F0')), rect(0, 0, 400, 480, a.tile(20, 20, path('M20 0H0V20', 'none', stroke=B, sw=.5, so=.14))))
    a.add(circ(334, 78, 40, a.rad(('#FFFFFF', 0), ('#FFF6DE', 1)), stroke='#D9D3C5', sw=.8), at(196, 402, ell(8, 26, 230, 80, a.rad(('#4A5260', 0, .32), ('#4A5260', .7, .12), ('#4A5260', 1, 0)))), at(196, 384, hill(a, (212, 184, 158, 134, 118))))
    a.add(at(196, 352, poly([iso(66, -46), iso(66, 54), iso(-20, 54), (150, 78), (206, 26)], '#4A5260', o=.16)), at(56, 366, ptree(a, 44)), at(88, 348, ptree(a, 32)))
    for i in range(9): a.add(at(196, 352, floor(a, i, H), s=1.08))
    a.add(at(196, 352, roof(a, 9 * H), s=1.08), at(196, 240, glow(a, 170, '#FFD48A', .2)))
    a.add(at(110, 434, ptree(a, 50)), at(146, 452, ptree(a, 34)), at(306, 432, ptree(a, 46)), at(344, 400, ptree(a, 34)), at(196, 444, folk()), at(210, 449, folk(B)), at(262, 440, folk()))
a = Art(); scene(a); a.save(OUT + 'scene.svg'); a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
a = Art(240, 40); a.add(*(at(120, 20, path(contour(i, 104 - i * 22, 0), 'none', stroke=B, sw=1.1, so=.35 + i * .14), s=1) for i in range(5))); a.body = [f'<g transform="translate(0 13.5) scale(1 .325)">{"".join(a.body)}</g>']; a.save(OUT + 'divider.svg')
