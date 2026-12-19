#!/usr/bin/env python3
"""Patrika (patrika-wedding-001) artwork, original, drawn in code. Design studio batch 5, 19 Dec 2026.

A wedding book bound in red silk brocade woven with gold kairi (mango) buta, the way a Banarasi sari is; a paper
label on the cover carries a kalash with mango leaves and a coconut, the first thing set out at a wedding.
  brocade.svg   seamless tile: deep red silk, gold kairi buta on a half-drop, small gold dots between
  kalash.svg    the cover emblem: a brass kalash, five mango leaves, a coconut, a red-and-gold thread at its neck
  zari.svg      seamless strip: a gold woven border (two fine lines and a chevron) for the head and foot of pages
  kairi.svg     one gold kairi for section heads
All shapes are computed here; nothing is traced from anyone's work.
"""
import math, os
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'engine', 'templates', 'patrika-wedding-001', 'assets')
RED, RED_D, GOLD, GOLD_L, GOLD_D, LEAF, LEAF_D, IVORY = '#8A1C2B', '#6C1220', '#C9A24E', '#E8CD86', '#9C7A2E', '#4E7A3E', '#335A2A', '#FBF4E6'
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')

def kairi_path(cx, cy, s, rot=0):
    """A kairi (mango) buta: a round belly, a tip that curls over. Unit shape scaled by s, rotated by rot degrees."""
    pts = [(0, 1), (.62, .78), (.86, .2), (.7, -.42), (.3, -.86), (-.1, -1.08), (-.42, -1.02), (-.36, -.8), (-.12, -.74),
           (-.1, -.5), (-.42, -.2), (-.74, .28), (-.6, .8), (0, 1)]
    a = math.radians(rot); ca, sa = math.cos(a), math.sin(a)
    P = [(cx + s * (x * ca - y * sa), cy + s * (x * sa + y * ca)) for x, y in pts]
    # smooth closed curve through the points (Catmull-Rom → cubic)
    d = f'M{f(P[0][0])} {f(P[0][1])}'
    n = len(P) - 1
    for i in range(n):
        p0, p1, p2, p3 = P[(i - 1) % n], P[i], P[(i + 1) % n], P[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6); c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f'C{f(c1[0])} {f(c1[1])} {f(c2[0])} {f(c2[1])} {f(p2[0])} {f(p2[1])}'
    return d + 'Z'

def kairi_group(cx, cy, s, rot, fill=GOLD, line=GOLD_L, inner=True):
    g = f'<path d="{kairi_path(cx, cy, s, rot)}" fill="{fill}"/>'
    if inner:
        g += f'<path d="{kairi_path(cx + s * .02, cy + s * .12, s * .55, rot)}" fill="none" stroke="{line}" stroke-width="{f(s * .07)}"/>'
        a = math.radians(rot); g += f'<circle cx="{f(cx + s * .16 * -math.sin(a))}" cy="{f(cy + s * .16 * math.cos(a))}" r="{f(s * .13)}" fill="{RED_D}"/>'
    return g

# brocade tile, 120 square: a buta at (30,30) and a half-drop at (90,90), small dots on the diagonals
T = 120
dots = ''.join(f'<circle cx="{x}" cy="{y}" r="1.6" fill="{GOLD}" fill-opacity=".7"/>' for x, y in [(90, 30), (30, 90), (0, 60), (60, 0), (120, 60), (60, 120), (60, 60)])
# faint woven weft lines
weft = ''.join(f'<rect x="0" y="{y}" width="{T}" height="1" fill="#000" fill-opacity=".06"/>' for y in range(0, T, 4))
brocade = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {T} {T}" width="{T}" height="{T}"><rect width="{T}" height="{T}" fill="{RED}"/>{weft}'
           + kairi_group(30, 30, 15, -20) + kairi_group(90, 90, 15, -20) + dots + '</svg>')

# kalash emblem, 240 x 260
def leaf(x, y, L, W, rot):
    a = math.radians(rot); ca, sa = math.cos(a), math.sin(a)
    R = lambda u, v: (x + u * ca - v * sa, y + u * sa + v * ca)
    p0, c1, p1, c2 = R(0, 0), R(L * .5, -W), R(L, 0), R(L * .5, W)
    m1 = R(L * .9, 0)
    return (f'<path d="M{f(p0[0])} {f(p0[1])}Q{f(c1[0])} {f(c1[1])} {f(p1[0])} {f(p1[1])}Q{f(c2[0])} {f(c2[1])} {f(p0[0])} {f(p0[1])}Z" fill="{LEAF}"/>'
            f'<path d="M{f(p0[0])} {f(p0[1])}L{f(m1[0])} {f(m1[1])}" stroke="{LEAF_D}" stroke-width="1.6"/>')
cx = 120
leaves = ''.join(leaf(cx, 106, 84, 17, r) for r in (-172, -146, -120, -60, -34, -8))
coconut = (f'<ellipse cx="{cx}" cy="80" rx="24" ry="29" fill="#8C5A2B"/><ellipse cx="{cx - 7}" cy="70" rx="10" ry="16" fill="#A8733B" fill-opacity=".7"/>'
           f'<path d="M{cx - 6} 46 Q{cx} 34 {cx + 8} 40" stroke="#6B4320" stroke-width="5" fill="none" stroke-linecap="round"/>')
pot = (f'<path d="M{cx - 30} 112 H{cx + 30} L{cx + 24} 128 C{cx + 76} 146 {cx + 74} 222 {cx} 232 C{cx - 74} 222 {cx - 76} 146 {cx - 24} 128 Z" fill="{GOLD}"/>'
       f'<path d="M{cx - 34} 106 H{cx + 34} V116 H{cx - 34}Z" fill="{GOLD_D}"/>'
       f'<path d="M{cx - 52} 170 C{cx - 20} 182 {cx + 20} 182 {cx + 52} 170" stroke="{RED}" stroke-width="7" fill="none"/>'
       f'<path d="M{cx - 54} 160 C{cx - 20} 172 {cx + 20} 172 {cx + 54} 160" stroke="{GOLD_L}" stroke-width="2" fill="none"/>'
       f'<path d="M{cx - 30} 140 C{cx - 50} 160 {cx - 52} 200 {cx - 22} 222" stroke="{GOLD_L}" stroke-width="3" fill="none" stroke-opacity=".7"/>'
       + ''.join(f'<circle cx="{f(cx + 40 * math.cos(math.radians(a)))}" cy="{f(200 + 10 * math.sin(math.radians(a)))}" r="3" fill="{RED}"/>' for a in range(200, 341, 28))
       + f'<path d="M{cx - 6} 138 L{cx} 128 L{cx + 6} 138 L{cx} 148Z" fill="{RED}"/>'
       + f'<ellipse cx="{cx}" cy="238" rx="46" ry="7" fill="{GOLD_D}" fill-opacity=".35"/>')
kalash = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 260" width="240" height="260">{leaves}{coconut}{pot}</svg>'

# zari strip, 48 x 16: two fine lines, a gold chevron between, small dots
zari = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 16" width="48" height="16">'
        f'<rect x="0" y="1" width="48" height="1.6" fill="{GOLD}"/><rect x="0" y="13.4" width="48" height="1.6" fill="{GOLD}"/>'
        f'<path d="M0 11 L12 5 L24 11 L36 5 L48 11" stroke="{GOLD}" stroke-width="2" fill="none"/>'
        f'<circle cx="12" cy="10" r="1.4" fill="{RED}"/><circle cx="36" cy="10" r="1.4" fill="{RED}"/></svg>')

kairi = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 60" width="60" height="60">{kairi_group(30, 31, 24, -20)}</svg>'

os.makedirs(OUT, exist_ok=True)
for n, s in [('brocade', brocade), ('kalash', kalash), ('zari', zari), ('kairi', kairi)]:
    open(os.path.join(OUT, n + '.svg'), 'w').write(s)
print('ok')
