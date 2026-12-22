"""Client appreciation (client-appreciation-001): a dusty blue gift box from above; the copper ribbon comes undone, the lid lifts off a letterpress card and flowers."""
import os, sys, math; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/client-appreciation-001/assets/')
B, BD, BL, C, CD, CL = '#7F9BB1', '#4F6D85', '#B9CBD8', '#C27A4C', '#8A4A27', '#F0C3A0'
def ranun(a, r, cs, n=5, seed=1):   # ranunculus from above: rings of round petals, tighter and deeper to the middle
    q = random.Random(seed); o = circ(2, 4, r * 1.02, '#22384A', o=.22)
    for k in range(n):
        R0 = r * (1 - k / n * .84); m = 9 - k; f = a.lin(cs[0], cs[1], a=90); off = q.uniform(0, 60)
        o += ''.join(at(*pt(R0 * .52, off + i*360/m), ell(0, 0, R0 * .47, R0 * .52, f, stroke=cs[2], sw=.7, so=.55), r=off + i*360/m + 90) for i in range(m))
    return a.sym(o + circ(0, 0, r * .13, cs[2]) + circ(-r*.03, -r*.03, r * .06, '#8FA45E'))
def anem(a, r, c=('#FFFFFF', '#DDE5EC'), eye='#22384A'):
    o = circ(2, 4, r * .95, '#22384A', o=.2) + ring(6, 0, petal(r, r*.62, a.lin(c[1], c[0], a=270), stroke='#A9B9C6', sw=.7)) + ring(6, 0, petal(r*.82, r*.5, a.lin(c[1], c[0], a=270), stroke='#A9B9C6', sw=.6), 30)
    o += ''.join(line('M%.1f %.1fL%.1f %.1f' % (*pt(r*.16, i*15), *pt(r*.32, i*15)), eye, .8) + circ(*pt(r*.33, i*15), r*.03, eye) for i in range(24))
    return a.sym(o + circ(0, 0, r*.17, eye) + circ(-r*.05, -r*.05, r*.05, '#7F9BB1'))
def euca(a, l, n=7, c=('#A9C0B4', '#6F9186')):   # silver-dollar eucalyptus growing up from (0,0)
    o = line(f'M0 0Q{l*.1} {-l*.5} 0 {-l}', '#7C6A54', 2)
    for i in range(n):
        t = (i + .6) / n; y, x, s = -l * t, l * .2 * t * (1 - t), l * .13 * (1.15 - .55 * t)
        for d in (-1, 1): o += at(x, y, ell(d*s*.95 + 1.5, 3, s, s*.86, '#22384A', o=.13) + ell(d*s*.95, 0, s, s*.86, a.lin(c[0], c[1], a=40 if d > 0 else 140), stroke='#fff', sw=.5, so=.6) + line(f'M0 0L{d*s*1.5} 0', '#E6EFEA', .8, o=.7), r=d*(-24) - 6)
    return a.sym(o + at(0, -l, ell(0, -l*.035, l*.035, l*.05, c[0])))
def berry(a, l=46): return a.sym(''.join(line(f'M0 0Q{x*.3} {-l*.5} {x} {-l*y}', '#7C6A54', 1.2) + circ(x, -l*y, 4.6, a.rad(CL, C, CD, cx=.35, cy=.3)) for x, y in ((-14, .7), (-6, .95), (4, .8), (13, 1), (19, .66))))
def cotton(a, x, y, w, h):   # a thick letterpress card with a pressed copper border
    o = rect(x+3, y+7, w, h, '#22384A', 5, o=.3) + rect(x, y, w, h, a.lin('#FFFFFF', '#F6F1EA', a=60), 4) + rect(x, y, w, h, a.tile(9, 9, circ(2, 3, .6, '#CFC5B8', o=.5) + circ(7, 7, .5, '#CFC5B8', o=.4)), 4)
    for q, sw in ((11, 1.8), (16, .8)): o += rect(x+q, y+q+1, w-2*q, h-2*q, 'none', 2, stroke='#fff', sw=sw) + rect(x+q, y+q, w-2*q, h-2*q, 'none', 2, stroke=C, sw=sw)
    return o
PK, WH, BU = ('#FBE3D6', '#EDB79C', '#C27A4C'), ('#FFFFFF', '#E6E1DA', '#B9A998'), ('#C7D6E2', '#8BA6BB', '#4F6D85')
def posy(a, seed=1):   # a corner cluster, middle at (0,0)
    return at(-6, 6, euca(a, 104), r=-68) + at(6, -4, euca(a, 108), r=24) + at(4, 6, euca(a, 84), r=98) + at(-8, -6, berry(a), r=-22) + at(12, 10, berry(a), r=150) + at(-26, 18, ranun(a, 24, BU, seed=seed)) + at(28, -14, ranun(a, 23, PK, seed=seed+1)) + at(4, -34, ranun(a, 17, WH, seed=seed+2)) + at(-2, 4, anem(a, 32)) + at(30, 24, ranun(a, 15, WH, 4, seed+3))
def linen(a, w, h): return rect(0, 0, w, h, a.lin('#E3EAEF', '#CBD7E0', a=60)) + rect(0, 0, w, h, a.tile(5, 5, line('M0 1H5', '#fff', .8, o=.4) + line('M1 0V5', '#7F9BB1', .6, o=.22)))
def scene():
    a = Art(400, 820, 4); a.add(linen(a, 400, 820)); X, Y, W, H = 38, 314, 324, 338; cx, cy = X + W/2, Y + H/2
    a.add(at(-4, 296, euca(a, 150, 8), r=38), at(20, 268, euca(a, 128), r=-3), at(406, 292, euca(a, 146, 8), r=-36), at(384, 256, euca(a, 118), r=5), at(18, 268, ranun(a, 27, PK, seed=5)), at(378, 262, anem(a, 34)), at(350, 288, ranun(a, 16, BU, seed=6)), at(48, 292, ranun(a, 14, WH, 4, 7)))
    # box, tissue, card, flowers
    a.add(rect(X+8, Y+16, W, H, '#22384A', 8, o=.32), rect(X, Y, W, H, a.lin(B, BD, a=60), 6), rect(X+9, Y+9, W-18, H-18, '#3B566B', 3), rect(X+9, Y+9, W-18, 16, '#22384A', o=.35))
    r = a.rng
    for i in range(9): x0, y0 = X+9 + r.uniform(0, 200), Y+9 + r.uniform(0, 210); a.add(path('M%.0f %.0fl%.0f %.0fl%.0f %.0fl%.0f %.0fZ' % (x0, y0, r.uniform(50, 104), r.uniform(-4, 14), r.uniform(-20, 0), r.uniform(50, 98), r.uniform(-70, -30), r.uniform(-8, 6)), r.choice(('#FFFFFF', '#F1F5F8', '#E3EBF1')), o=.92))
    a.add(rect(X+9, Y+9, W-18, H-18, '#F4F7F9', 3, o=.55), cotton(a, 66, 356, 268, 254))
    a.add(g('caBloom', at(84, 352, posy(a, 11), s=.78)), g('caBloom caB2', at(322, 622, posy(a, 21), s=.8, r=180)))
    # things on the table
    a.add(at(52, 742, euca(a, 120), r=74), at(360, 738, rect(-52, -26, 104, 60, '#22384A', 3, o=.2) + rect(-56, -32, 104, 60, '#F6F1EA', 3) + path('M-56 -32L-4 4L48 -32', 'none', stroke='#C9BCAB', sw=1.4) + circ(-4, 0, 11, a.rad(CL, C, CD, cx=.35, cy=.3)) + circ(-4, 0, 7, 'none', stroke=CD, sw=1, so=.7), r=-9), at(30, 726, ranun(a, 22, PK, seed=8)))
    # lid with its ribbon
    rb = a.lin(CD, C, CL, C, CD, a=0); rh = a.lin(CD, C, CL, C, CD)
    lid = rect(X-1, Y+8, W+10, H+10, '#22384A', 8, o=.3) + rect(X-5, Y-5, W+10, H+10, a.lin('#A9BFCF', B, '#67869E', a=55), 7) + rect(X-5, Y-5, W+10, H+10, a.tile(26, 26, line('M13 4V22M4 13H22', '#fff', .7, o=.24) + circ(13, 13, 2.2, 'none', stroke='#fff', sw=.7, so=.4)), 7) + rect(X-5, Y-5, W+10, H+10, 'none', 7, stroke='#fff', sw=1.4, so=.45)
    a.add(g('caLid', lid, g('caRv', rect(cx-15, Y-5, 30, H+10, rb)), g('caRh', rect(X-5, cy-15, W+10, 30, rh)),
        g('caTail caT0', path(f'M{cx-6} {cy+4}Q{cx-40} {cy+44} {cx-64} {cy+98}L{cx-44} {cy+92}L{cx-34} {cy+108}Q{cx-14} {cy+54} {cx+8} {cy+14}Z', a.lin(C, CD))), g('caTail caT1', path(f'M{cx+6} {cy+4}Q{cx+46} {cy+36} {cx+72} {cy+86}L{cx+52} {cy+86}L{cx+42} {cy+102}Q{cx+18} {cy+54} {cx-8} {cy+14}Z', a.lin(CL, C, CD))),
        *(g(f'caLoop caL{i}', at(cx, cy, path('M0 0C-20 -46 -92 -66 -96 -22C-98 16 -34 22 0 0Z', a.lin(CD, C, CL, C, a=30)) + path('M-12 -5C-34 -30 -74 -40 -78 -18C-78 2 -40 8 -12 -5Z', CD, o=.75) + path('M-90 -30Q-60 -58 -14 -18', 'none', stroke='#FBE3D0', sw=1.6, so=.7), sx=(1, -1)[i])) for i in (0, 1)),
        g('caKnot', at(cx, cy, rect(-15, -15, 30, 28, a.lin(CD, CL, CD, a=0), 9) + line('M-6 -12Q-3 0 -6 11M5 -12Q3 0 6 11', CD, 1, o=.6)))))
    a.save(OUT + 'scene.svg')
def cover():
    a = Art(400, 480, 6); a.add(linen(a, 400, 480))
    a.add(path('M-10 96C70 40 120 150 210 96S330 10 420 70V104C330 46 300 138 214 130S80 78 -10 132Z', a.lin(CD, C, CL, C, CD, a=20)), path('M-10 100C70 46 120 154 210 100S330 16 420 74', 'none', stroke='#FBE3D0', sw=1.4, so=.8))
    a.add(at(200, 250, cotton(a, -118, -150, 236, 316), r=-6))
    a.add(at(192, 262, circ(0, 0, 58, 'none', stroke=C, sw=1.4) + ''.join(at(*pt(58, i*30), leaf(17, 5, CL, C), r=i*30 + 150) for i in range(12)) + path('M0 24C-34 2 -22 -26 0 -10C22 -26 34 2 0 24Z', C) + path('M0 24C-34 2 -22 -26 0 -10', 'none', stroke='#fff', sw=1, so=.5), r=-6))
    a.add(at(70, 96, posy(a, 31), s=1.35), at(342, 404, posy(a, 41), s=1.6, r=176), at(52, 440, euca(a, 150), r=60), at(30, 440, ranun(a, 34, PK, seed=9)))
    a.save(OUT + 'cover.svg')
scene(); cover()
a = Art(240, 44); a.add(path('M6 20H98V26H6L12 23ZM234 20H142V26H234L228 23Z', a.lin(CD, CL, C, CD, a=0)), at(120, 23, ''.join(path('M0 0C-6 -14 -28 -20 -29 -6C-30 6 -10 7 0 0Z', a.lin(CD, C, CL), t=f'scale({s} 1)') for s in (1, -1)) + path('M-2 2L-12 18L-4 16L2 4ZM2 2L12 18L4 16L-2 4Z', C) + rect(-5, -5, 10, 9, CD, 3))); a.save(OUT + 'divider.svg')
