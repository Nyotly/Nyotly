#!/usr/bin/env python3
"""Pothi (pothi-path-puja-001) artwork, original, drawn in code. Design studio batch 6, 19 Dec 2026.

A path (a reading of a sacred text at home: Sundarkand, Ramayan, Gita) as a pothi, the palm-leaf manuscript the
text is read from: a stack of long golden leaves between two painted wooden boards, tied with a red cord.
  board.svg   the top board: teak frame, a painted panel in vermilion with a lotus at the centre, vines either side,
              a border of white dots, two brass studs where the cord passes
  leaf.svg    seamless tile: palm leaf, warm gold with long fibres running across
  lotus.svg   a small lotus in red ink and gold, for section heads and the closing
  hole.svg    the string hole every leaf has: a ring drawn in red ink with a small diamond either side
All shapes are computed here; nothing is traced from anyone's work.
"""
import math, os, random
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'engine', 'templates', 'pothi-path-puja-001', 'assets')
TEAK, TEAK_D, TEAK_L = '#6A4024', '#432713', '#8C5A33'
VERM, VERM_D, SAFF, GOLD, GOLD_L, LEAF_G, LEAF_GD, INK, CREAM = '#B8401E', '#8C2C14', '#E39A2E', '#C99A3E', '#EED79A', '#4F7A3A', '#33562A', '#2A1A10', '#F6E9C8'
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
os.makedirs(OUT, exist_ok=True)

def petal(cx, cy, r0, r1, w, ang):
    a = math.radians(ang); ca, sa = math.cos(a), math.sin(a)
    R = lambda u, v: (cx + u * ca - v * sa, cy + u * sa + v * ca)
    p0, p1 = R(r0, 0), R(r1, 0); c1, c2 = R((r0 + r1) * .55, -w), R((r0 + r1) * .55, w)
    return f'M{f(p0[0])} {f(p0[1])}Q{f(c1[0])} {f(c1[1])} {f(p1[0])} {f(p1[1])}Q{f(c2[0])} {f(c2[1])} {f(p0[0])} {f(p0[1])}Z'

def lotus(cx, cy, s, outer=VERM, inner=SAFF, centre=GOLD, line=CREAM):
    """A lotus seen from above: eight outer petals, eight inner ones offset, a seed head."""
    g = ''.join(f'<path d="{petal(cx, cy, s * .18, s, s * .3, a)}" fill="{outer}"/>' for a in range(0, 360, 45))
    g += ''.join(f'<path d="{petal(cx, cy, s * .32, s * .82, s * .08, a)}" fill="none" stroke="{line}" stroke-width="{f(s * .035)}" stroke-opacity=".7"/>' for a in range(0, 360, 45))
    g += ''.join(f'<path d="{petal(cx, cy, s * .12, s * .66, s * .22, a)}" fill="{inner}"/>' for a in range(22, 382, 45))
    g += f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(s * .24)}" fill="{centre}"/>'
    g += ''.join(f'<circle cx="{f(cx + s * .13 * math.cos(math.radians(a)))}" cy="{f(cy + s * .13 * math.sin(math.radians(a)))}" r="{f(s * .035)}" fill="{VERM_D}"/>' for a in range(0, 360, 60))
    g += f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(s * .035)}" fill="{VERM_D}"/>'
    return g

def leafshape(x, y, L, W, rot, fill=LEAF_G, vein=LEAF_GD):
    a = math.radians(rot); ca, sa = math.cos(a), math.sin(a)
    R = lambda u, v: (x + u * ca - v * sa, y + u * sa + v * ca)
    p0, c1, p1, c2, m = R(0, 0), R(L * .5, -W), R(L, 0), R(L * .5, W), R(L * .85, 0)
    return (f'<path d="M{f(p0[0])} {f(p0[1])}Q{f(c1[0])} {f(c1[1])} {f(p1[0])} {f(p1[1])}Q{f(c2[0])} {f(c2[1])} {f(p0[0])} {f(p0[1])}Z" fill="{fill}"/>'
            f'<path d="M{f(p0[0])} {f(p0[1])}L{f(m[0])} {f(m[1])}" stroke="{vein}" stroke-width="1.4"/>')

def bud(x, y, s, rot):
    a = math.radians(rot); ca, sa = math.cos(a), math.sin(a)
    R = lambda u, v: (x + u * ca - v * sa, y + u * sa + v * ca)
    p0, c1, p1, c2 = R(0, 0), R(s * .5, -s * .55), R(s, 0), R(s * .5, s * .55)
    return (f'<path d="M{f(p0[0])} {f(p0[1])}Q{f(c1[0])} {f(c1[1])} {f(p1[0])} {f(p1[1])}Q{f(c2[0])} {f(c2[1])} {f(p0[0])} {f(p0[1])}Z" fill="{SAFF}"/>'
            f'<path d="M{f(R(s*.2,0)[0])} {f(R(s*.2,0)[1])}L{f(R(s*.85,0)[0])} {f(R(s*.85,0)[1])}" stroke="{VERM}" stroke-width="1.6"/>')

def vine(x0, x1, cy, amp, side):
    """A wavy creeper from x0 to x1: a leaf pair and a bud on each wave, a gold dot where waves meet."""
    n = 3; d = f'M{f(x0)} {f(cy)}'; parts = ''
    step = (x1 - x0) / n; dirn = 1 if x1 > x0 else -1
    for i in range(n):
        xa, xb = x0 + i * step, x0 + (i + 1) * step
        s = 1 if i % 2 == 0 else -1
        d += f'C{f(xa + step * .35)} {f(cy - s * amp)} {f(xb - step * .35)} {f(cy - s * amp)} {f(xb)} {f(cy)}'
        mx = (xa + xb) / 2; my = cy - s * amp * .75
        base = 0 if dirn > 0 else 180
        parts += leafshape(mx - 12, my, 44, 13, -s * 150)
        parts += leafshape(mx + 12, my, 44, 13, -s * 30)
        parts += bud(mx, my, 34, -s * 90)
        parts += f'<circle cx="{f(xb)}" cy="{f(cy)}" r="4" fill="{GOLD_L}"/>'
    return f'<path d="{d}" fill="none" stroke="{GOLD_L}" stroke-width="3.6" stroke-linecap="round"/>' + parts

# ---- board.svg, 1000 x 300
W, H = 1000, 300
random.seed(7)
grain = ''
for i in range(34):
    y = random.uniform(6, H - 6); amp = random.uniform(1, 5); ph = random.uniform(0, 6.28)
    pts = ' '.join(f'{f(x)},{f(y + amp * math.sin(x / random.uniform(60, 140) + ph))}' for x in range(0, W + 1, 25))
    grain += f'<polyline points="{pts}" fill="none" stroke="{TEAK_D if i % 3 else TEAK_L}" stroke-opacity="{f(random.uniform(.15, .35))}" stroke-width="{f(random.uniform(.8, 2.2))}"/>'
px, py, pw, ph_ = 70, 46, 860, 208
dots = ''
for k in range(0, 87):
    x = px + 10 + k * (pw - 20) / 86
    dots += f'<circle cx="{f(x)}" cy="{py + 10}" r="2.6" fill="{CREAM}"/><circle cx="{f(x)}" cy="{py + ph_ - 10}" r="2.6" fill="{CREAM}"/>'
for k in range(0, 19):
    y = py + 10 + k * (ph_ - 20) / 18
    dots += f'<circle cx="{px + 10}" cy="{f(y)}" r="2.6" fill="{CREAM}"/><circle cx="{px + pw - 10}" cy="{f(y)}" r="2.6" fill="{CREAM}"/>'
cy = py + ph_ / 2
panel = (f'<rect x="{px}" y="{py}" width="{pw}" height="{ph_}" rx="6" fill="{VERM}"/>'
         f'<rect x="{px + 20}" y="{py + 20}" width="{pw - 40}" height="{ph_ - 40}" rx="3" fill="none" stroke="{GOLD_L}" stroke-width="2"/>'
         f'<circle cx="500" cy="{f(cy)}" r="86" fill="{VERM_D}"/><circle cx="500" cy="{f(cy)}" r="86" fill="none" stroke="{GOLD_L}" stroke-width="2.4"/>'
         + lotus(500, cy, 72, outer=CREAM, inner=SAFF, centre=GOLD, line=VERM)
         + vine(408, 150, cy, 34, -1) + vine(592, 850, cy, 34, 1) + dots)
studs = ''.join(f'<circle cx="{x}" cy="{f(cy)}" r="17" fill="#B88A3A"/><circle cx="{x}" cy="{f(cy)}" r="17" fill="none" stroke="#7A5A22" stroke-width="3"/><circle cx="{x - 5}" cy="{f(cy - 5)}" r="5" fill="#E9CB82" fill-opacity=".8"/>' for x in (40, 960))
board = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
         f'<defs><linearGradient id="t" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{TEAK_L}"/><stop offset=".5" stop-color="{TEAK}"/><stop offset="1" stop-color="{TEAK_D}"/></linearGradient></defs>'
         f'<rect width="{W}" height="{H}" rx="22" fill="url(#t)"/>{grain}'
         f'<rect x="8" y="8" width="{W - 16}" height="{H - 16}" rx="16" fill="none" stroke="#000" stroke-opacity=".25" stroke-width="4"/>'
         f'{panel}{studs}</svg>')
open(os.path.join(OUT, 'board.svg'), 'w').write(board)

# ---- leaf.svg, seamless 240 square tile
T = 240; random.seed(11)
fib = ''
for i in range(70):
    y = random.uniform(0, T); w = random.uniform(.6, 2.4); o = random.uniform(.04, .16)
    col = '#8A6A2E' if random.random() < .6 else '#FFF6D8'
    x0 = random.uniform(-T, T * .4); L = random.uniform(T * .6, T * 1.8)
    for dx in (0, T, -T):   # wrap so the tile is seamless
        fib += f'<rect x="{f(x0 + dx)}" y="{f(y - w / 2)}" width="{f(L)}" height="{f(w)}" fill="{col}" fill-opacity="{f(o)}"/>'
        if y < 3: fib += f'<rect x="{f(x0 + dx)}" y="{f(y - w / 2 + T)}" width="{f(L)}" height="{f(w)}" fill="{col}" fill-opacity="{f(o)}"/>'
        if y > T - 3: fib += f'<rect x="{f(x0 + dx)}" y="{f(y - w / 2 - T)}" width="{f(L)}" height="{f(w)}" fill="{col}" fill-opacity="{f(o)}"/>'
open(os.path.join(OUT, 'leaf.svg'), 'w').write(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {T} {T}" width="{T}" height="{T}"><rect width="{T}" height="{T}" fill="#E4C88A"/>{fib}</svg>')

# ---- lotus.svg, 120 square
open(os.path.join(OUT, 'lotus.svg'), 'w').write(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" width="120" height="120">{lotus(60, 60, 54, outer=VERM, inner=SAFF, centre=GOLD, line=CREAM)}</svg>')

# ---- hole.svg, 200 x 60: the string hole with its ring of red ink and a diamond either side
dia = lambda x: f'<path d="M{x - 9} 30 L{x} 21 L{x + 9} 30 L{x} 39Z" fill="{VERM}"/>'
open(os.path.join(OUT, 'hole.svg'), 'w').write(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 60" width="200" height="60">'
    f'<circle cx="100" cy="30" r="24" fill="none" stroke="{VERM}" stroke-width="3"/><circle cx="100" cy="30" r="18" fill="none" stroke="{VERM}" stroke-width="1.4"/>'
    f'<circle cx="100" cy="30" r="8" fill="#5A3A1C"/><circle cx="100" cy="30" r="8" fill="none" stroke="#3A2410" stroke-width="1.5"/>'
    f'{dia(52)}{dia(148)}<path d="M8 30H40M160 30H192" stroke="{VERM}" stroke-width="2"/></svg>')
print('ok', os.listdir(OUT))
