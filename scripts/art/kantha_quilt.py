#!/usr/bin/env python3
"""Kantha (kantha-baby-001) artwork, original, drawn in code. Design studio batch 4, 19 Dec 2026.

A kantha is the quilt a grandmother stitches for a newborn from soft old saris, in rows of running stitch.
This script draws:
  motif.json      the medallion's stitch line for the opening (one path per thread colour, same viewBox)
  medallion.svg   the finished medallion (cover, closing), running stitch in four thread colours
  fish.svg        one small stitched fish (section heads)
  cotton.svg      a seamless cream cotton tile with faint rows of kantha fill stitch
  border.svg      a seamless strip of two rows of running stitch (section dividers)
The medallion: an outer ring, two fish circling nose to tail (an old sign of good fortune), a lotus at the heart,
a ring of seed stitches between them. All geometry is computed here; nothing is traced from anyone's work.
"""
import json, math, random, os

OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'engine', 'templates', 'kantha-baby-001', 'assets')
S = 400; C = S / 2
INDIGO, MADDER, MARIGOLD, LEAF, BLUSH = '#2F3E73', '#C2473B', '#E2A23B', '#5E8A5A', '#E7A9A0'

f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
def pt(r, a): return (C + r * math.cos(a), C + r * math.sin(a))

def circle(r, start=-math.pi / 2):
    # a circle as four cubic arcs, starting at the top, clockwise
    k = 0.5523 * r; d = []
    pts = [pt(r, start + i * math.pi / 2) for i in range(5)]
    d.append(f'M{f(pts[0][0])} {f(pts[0][1])}')
    for i in range(4):
        a0 = start + i * math.pi / 2; a1 = a0 + math.pi / 2
        p0, p1 = pts[i], pts[i + 1]
        c0 = (p0[0] - k * math.sin(a0), p0[1] + k * math.cos(a0))
        c1 = (p1[0] + k * math.sin(a1), p1[1] - k * math.cos(a1))
        d.append(f'C{f(c0[0])} {f(c0[1])} {f(c1[0])} {f(c1[1])} {f(p1[0])} {f(p1[1])}')
    return ''.join(d)

def fish(a_head, span=1.5, r=118, w=30):
    """One fish swimming clockwise along a circle of radius r: a rounded head at angle a_head, the body bending back
    along the circle for `span` radians, then a forked tail. Returns the outline, a gill, a spine, and the eye point."""
    n = 30; top = []; bot = []
    prof = lambda t: math.sqrt(min(1, t / .25)) * (1 - .82 * max(0, (t - .25) / .75) ** 1.2)
    for i in range(n + 1):
        t = i / n; a = a_head - t * span; wt = w * prof(t)
        top.append(pt(r + wt, a)); bot.append(pt(r - wt, a))
    tail_a = a_head - span
    t1 = pt(r + w * .95, tail_a - .3); notch = pt(r, tail_a - .13); t2 = pt(r - w * .95, tail_a - .3)
    seq = top + [t1, notch, t2] + bot[::-1]
    d = f'M{f(seq[0][0])} {f(seq[0][1])}' + ''.join(f'L{f(x)} {f(y)}' for x, y in seq[1:])
    ga = a_head - .27 * span
    gill = [pt(r + w * .78, ga + .02), pt(r, ga - .07), pt(r - w * .78, ga + .02)]
    d += f'M{f(gill[0][0])} {f(gill[0][1])}Q{f(gill[1][0])} {f(gill[1][1])} {f(gill[2][0])} {f(gill[2][1])}'
    # scales: three short arcs along the back half
    for k in range(3):
        sa = a_head - (.45 + k * .14) * span
        q0, q1, q2 = pt(r + w * .45, sa), pt(r, sa - .09), pt(r - w * .45, sa)
        d += f'M{f(q0[0])} {f(q0[1])}Q{f(q1[0])} {f(q1[1])} {f(q2[0])} {f(q2[1])}'
    eye = pt(r + w * .22, a_head - .11 * span)
    return d, eye

def lotus(r=46, n=8):
    d = []
    for i in range(n):
        a = -math.pi / 2 + i * 2 * math.pi / n
        base1 = pt(r * .28, a - .32); base2 = pt(r * .28, a + .32); tip = pt(r, a)
        c1 = pt(r * .95, a - .42); c2 = pt(r * .95, a + .42)
        d.append(f'M{f(base1[0])} {f(base1[1])}Q{f(c1[0])} {f(c1[1])} {f(tip[0])} {f(tip[1])}Q{f(c2[0])} {f(c2[1])} {f(base2[0])} {f(base2[1])}')
    d.append(circle(r * .2))
    return ''.join(d)

def seeds(r=78, n=24):
    # short seed stitches around a ring, each a tiny tick across the ring
    d = []
    for i in range(n):
        a = i * 2 * math.pi / n
        p, q = pt(r - 4, a), pt(r + 4, a)
        d.append(f'M{f(p[0])} {f(p[1])}L{f(q[0])} {f(q[1])}')
    return ''.join(d)

def sun_moon(r=122):
    """A small sun (upper right) and a crescent moon (lower left) in the two spaces the fish leave."""
    sx, sy = pt(r, -.32); d = []
    k = 13
    d.append(f'M{f(sx)} {f(sy - k)}' + ''.join(f'L{f(sx + k * math.sin(i * math.pi / 14))} {f(sy - k * math.cos(i * math.pi / 14))}' for i in range(1, 29)))
    for i in range(8):
        a = i * math.pi / 4
        d.append(f'M{f(sx + 19 * math.cos(a))} {f(sy + 19 * math.sin(a))}L{f(sx + 27 * math.cos(a))} {f(sy + 27 * math.sin(a))}')
    mx, my = pt(r, math.pi - .32); R = 19; ix, iy, IR = mx + 9, my - 7, 17
    ins_i = lambda x, y: (x - ix) ** 2 + (y - iy) ** 2 < IR ** 2
    ang = [math.radians(x) for x in range(0, 360, 6)]
    # outer arc: the part of the moon's circle outside the bite, walked from one horn to the other
    out = [a for a in ang if not ins_i(mx + R * math.cos(a), my + R * math.sin(a))]
    k = next(i for i in range(len(out)) if (out[i] - out[i - 1]) % (2 * math.pi) > math.radians(7)); out = out[k:] + out[:k]
    o = [(mx + R * math.cos(a), my + R * math.sin(a)) for a in out]
    inn = [a for a in ang if (ix + IR * math.cos(a) - mx) ** 2 + (iy + IR * math.sin(a) - my) ** 2 < R ** 2]
    k = next((i for i in range(len(inn)) if (inn[i] - inn[i - 1]) % (2 * math.pi) > math.radians(7)), 0); inn = inn[k:] + inn[:k]
    inner = [(ix + IR * math.cos(a), iy + IR * math.sin(a)) for a in inn][::-1]
    seq = o + inner + [o[0]]
    d.append(f'M{f(seq[0][0])} {f(seq[0][1])}' + ''.join(f'L{f(x)} {f(y)}' for x, y in seq[1:]))
    return ''.join(d)

ring_outer = circle(184) + circle(172, -math.pi / 2 + .02)
f1, e1 = fish(-math.pi / 2 + .25)
f2, e2 = fish(math.pi / 2 + .25)
lot = lotus()
sd = seeds()

threads = [  # drawn in this order in the opening: the ring, the fish, the seeds, the lotus
    {'id': 'ring', 'colour': INDIGO, 'd': ring_outer},
    {'id': 'fish', 'colour': MADDER, 'd': f1 + f2},
    {'id': 'seeds', 'colour': LEAF, 'd': sd},
    {'id': 'lotus', 'colour': MARIGOLD, 'd': lot},
    {'id': 'sky', 'colour': INDIGO, 'd': sun_moon()},
]
eyes = [[round(e1[0], 1), round(e1[1], 1)], [round(e2[0], 1), round(e2[1], 1)]]

os.makedirs(OUT, exist_ok=True)
json.dump({'viewBox': S, 'threads': threads, 'knots': eyes}, open(os.path.join(OUT, 'motif.json'), 'w'), separators=(',', ':'))

STITCH = 'fill="none" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="7 5.5"'
def medallion_svg(size=S, bg=True):
    body = []
    if bg: body.append(f'<circle cx="{C}" cy="{C}" r="192" fill="#FBF4E8"/>')
    for t in threads:
        body.append(f'<path d="{t["d"]}" stroke="{t["colour"]}" {STITCH}/>')
    for x, y in eyes: body.append(f'<circle cx="{x}" cy="{y}" r="4.2" fill="{INDIGO}"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{size}" height="{size}">' + ''.join(body) + '</svg>'
open(os.path.join(OUT, 'medallion.svg'), 'w').write(medallion_svg(bg=False))

# one small fish, horizontal, for section heads
def small_fish():
    W, H = 120, 60; pts_t = []; pts_b = []; n = 20
    for i in range(n + 1):
        t = i / n; x = 104 - t * 78
        w = 17 * (math.sin(math.pi * min(1, t * 1.15)) ** .8) * (1 - .55 * t)
        pts_t.append((x, 30 - w)); pts_b.append((x, 30 + w))
    seq = [(110, 30)] + pts_t[1:] + [(10, 13), (20, 30), (10, 47)] + pts_b[::-1][:-1] + [(110, 30)]
    d = f'M{f(seq[0][0])} {f(seq[0][1])}' + ''.join(f'L{f(x)} {f(y)}' for x, y in seq[1:])
    d2 = 'M86 18Q80 30 86 42' + 'M78 30' + ''.join(f'L{f(78 - i * 5)} 30' for i in range(1, 9))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
            f'<path d="{d}" stroke="{MADDER}" fill="none" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="5 4"/>'
            f'<path d="{d2}" stroke="{MARIGOLD}" fill="none" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="4 3.5"/>'
            f'<circle cx="96" cy="26" r="2.8" fill="{INDIGO}"/></svg>')
open(os.path.join(OUT, 'fish.svg'), 'w').write(small_fish())

# cream cotton: rows of faint fill stitch, slightly wandering, in two near-cream tones (seamless: rows repeat every tile)
random.seed(7)
T = 160; rows = []
for r in range(16):
    y = 5 + r * 10
    off = random.choice([0, 3, 6])
    col = random.choice(['#E9DCC6', '#EADFCB', '#E6D6BD', '#EDE2CF'])
    rows.append(f'<path d="M{-12 + off} {y}H{T + 12}" stroke="{col}" stroke-width="1.6" stroke-dasharray="6 6" stroke-linecap="round"/>')
cotton = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {T} {T}" width="{T}" height="{T}">'
          f'<rect width="{T}" height="{T}" fill="#F7EFE2"/>' + ''.join(rows) + '</svg>')
open(os.path.join(OUT, 'cotton.svg'), 'w').write(cotton)

# border strip: two rows of running stitch, madder over indigo, with marigold cross-ticks between (seamless at 48px)
border = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 20" width="48" height="20">'
          f'<path d="M0 5H48" stroke="{MADDER}" stroke-width="2.4" stroke-dasharray="7 5" stroke-linecap="round"/>'
          f'<path d="M6 15H54M-42 15H6" stroke="{INDIGO}" stroke-width="2.4" stroke-dasharray="7 5" stroke-linecap="round"/>'
          f'<path d="M12 8.5V11.5M36 8.5V11.5" stroke="{MARIGOLD}" stroke-width="2.2" stroke-linecap="round"/></svg>')
open(os.path.join(OUT, 'border.svg'), 'w').write(border)
print('ok', [len(t['d']) for t in threads])
