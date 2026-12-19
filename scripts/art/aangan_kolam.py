#!/usr/bin/env python3
"""Aangan (aangan-kolam-puja-001): original kolam artwork, generated.

A sikku (pulli) kolam is one unbroken line that loops around a grid of dots. This script builds
such lines as "mirror curves": the line travels diagonally between the mid-points of the grid's
cell edges, passes straight through an edge, or bounces off it where a mirror sits. The outer
edge is always a mirror. Mirror sets are searched with four-fold symmetry and kept only when they
give ONE closed line, so every motif here is a genuine single-stroke kolam. Nothing is traced
from an existing drawing.

Outputs (SVG, all original NYOTLY artwork):
  public/engine/templates/aangan-kolam-puja-001/assets/kolam-main.svg    opening + cover motif (diamond)
  public/engine/templates/aangan-kolam-puja-001/assets/kolam-small.svg   section-head motif (diamond)
  public/engine/templates/aangan-kolam-puja-001/assets/braid.svg         divider band
  public/engine/templates/aangan-kolam-puja-001/assets/kolam-main.json   path + dots for the opening (inline SVG)
Preview PNGs (for review only, never deployed) go to the folder given with --preview.

Run:  python3 -I scripts/art/aangan_kolam.py [--preview DIR]
"""
import json, math, os, random, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'public/engine/templates/aangan-kolam-puja-001/assets')


def trace(m, n, mirrors):
    """Return the list of closed curves for an m x n grid. mirrors: set of internal edge midpoints (x, y)
    in doubled coordinates. A point (x, y) with x even is on a vertical edge, with y even on a horizontal edge."""
    W, H = 2 * m, 2 * n
    def is_mirror(x, y):
        if x == 0 or x == W or y == 0 or y == H: return True
        return (x, y) in mirrors
    seen = set(); curves = []
    # every edge midpoint with each of its 4 diagonal directions is a state
    mids = [(x, y) for x in range(W + 1) for y in range(H + 1) if (x + y) % 2 == 1]
    for p0 in mids:
        for d0 in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
            x, y = p0
            nx, ny = x + d0[0], y + d0[1]
            if not (0 < nx < W and 0 < ny < H): continue      # must step into the grid
            if (p0, d0) in seen: continue
            pts = []; p, d = p0, d0
            while True:
                seen.add((p, d)); pts.append(p)
                q = (p[0] + d[0], p[1] + d[1])
                dx, dy = d
                if is_mirror(*q):
                    if q[0] % 2 == 0: dx = -dx      # vertical edge flips x
                    else: dy = -dy                   # horizontal edge flips y
                p, d = q, (dx, dy)
                if (p, d) == (p0, d0): break
            curves.append(pts)
    # each curve is found twice (both directions); keep one copy
    uniq, keys = [], set()
    for c in curves:
        k = frozenset(c)
        if k in keys: continue
        keys.add(k); uniq.append(c)
    return uniq


def symmetric_sets(m, rng, density):
    """Random internal mirrors with four-fold rotational symmetry, as in most single-line kolams.
    (Full mirror symmetry on an odd grid never closes into one line, so rotations only.)"""
    W = 2 * m
    internal = [(x, y) for x in range(1, W) for y in range(1, W) if (x + y) % 2 == 1]
    orbit = lambda x, y: {(x, y), (W - y, x), (W - x, W - y), (y, W - x)}
    done, mirrors = set(), set()
    for p in internal:
        if p in done: continue
        o = orbit(*p); done |= o
        if rng.random() < density: mirrors |= o
    return mirrors


def best_single(m, seed, tries=1500, density=.25):
    rng = random.Random(seed); best = None
    for _ in range(tries):
        mir = symmetric_sets(m, rng, density)
        cs = trace(m, m, mir)
        if len(cs) != 1: continue
        c = cs[0]
        # prefer lines with many turns (more loops) but keep some long straight crossings
        turns = sum(1 for i in range(len(c)) if _turn(c, i))
        score = turns + .4 * len(mir)
        if best is None or score > best[0]: best = (score, mir, c)
    return best


def _turn(c, i):
    a, b, d = c[i - 1], c[i], c[(i + 1) % len(c)]
    return (b[0] - a[0], b[1] - a[1]) != (d[0] - b[0], d[1] - b[1])


def path_d(c, s, off=(0, 0)):
    """Smooth path: straight through crossings, rounded at every bounce (quadratic through segment centres)."""
    ox, oy = off
    P = lambda p: (ox + p[0] * s, oy + p[1] * s)
    mid = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    n = len(c)
    start = mid(P(c[0]), P(c[1]))
    d = [f'M{start[0]:.2f} {start[1]:.2f}']
    for i in range(1, n + 1):
        a, b, e = P(c[i % n]), P(c[(i + 1) % n]), None
        e = mid(a, b)
        d.append(f'Q{a[0]:.2f} {a[1]:.2f} {e[0]:.2f} {e[1]:.2f}')
    return ''.join(d) + 'Z'


def sample(c, s, off=(0, 0), k=10):
    """Points along the same path, for the PNG preview."""
    ox, oy = off
    P = lambda p: (ox + p[0] * s, oy + p[1] * s)
    mid = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    n = len(c); pts = []
    cur = mid(P(c[0]), P(c[1]))
    for i in range(1, n + 1):
        a = P(c[i % n]); e = mid(a, P(c[(i + 1) % n]))
        for t in range(1, k + 1):
            t /= k
            pts.append(((1 - t) ** 2 * cur[0] + 2 * (1 - t) * t * a[0] + t * t * e[0], (1 - t) ** 2 * cur[1] + 2 * (1 - t) * t * a[1] + t * t * e[1]))
        cur = e
    return pts


RICE = '#F6EEDD'


def diya(x, y, w, uid, lit=True):
    """A small clay diya with a lit wick (side view), centred on (x, y). Original drawing."""
    h = w * .5
    return (f'<g transform="translate({x - w / 2:.2f} {y - h / 2:.2f})">'
            f'<defs><radialGradient id="g{uid}" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE7A6" stop-opacity=".85"/>'
            f'<stop offset=".45" stop-color="#F5A524" stop-opacity=".28"/><stop offset="1" stop-color="#F5A524" stop-opacity="0"/></radialGradient>'
            f'<linearGradient id="b{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C8683A"/><stop offset="1" stop-color="#7E3518"/></linearGradient>'
            f'<linearGradient id="f{uid}" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#E9682A"/><stop offset=".5" stop-color="#FFC44D"/><stop offset="1" stop-color="#FFF6D8"/></linearGradient></defs>'
            + (f'<circle cx="{w * .62:.2f}" cy="{-h * .55:.2f}" r="{w * .9:.2f}" fill="url(#g{uid})"/>' if lit else '') +
            f'<path d="M0 {h * .18:.2f} Q{w * .5:.2f} {h * 1.55:.2f} {w:.2f} {h * .18:.2f} Q{w * .86:.2f} {h * .02:.2f} {w * .74:.2f} {-h * .02:.2f} L{w * .26:.2f} {-h * .02:.2f} Q{w * .1:.2f} {h * .02:.2f} 0 {h * .18:.2f}Z" fill="url(#b{uid})"/>'
            f'<path d="M{w * .08:.2f} {h * .16:.2f} Q{w * .5:.2f} {h * .42:.2f} {w * .92:.2f} {h * .16:.2f}" fill="none" stroke="#E9B062" stroke-width="{w * .035:.2f}" stroke-linecap="round"/>'
            f'<circle cx="{w * .5:.2f}" cy="{h * .78:.2f}" r="{w * .04:.2f}" fill="#E9B062"/>'
            + (f'<path d="M{w * .62:.2f} {h * .04:.2f} C{w * .5:.2f} {-h * .4:.2f} {w * .58:.2f} {-h * .9:.2f} {w * .64:.2f} {-h * 1.25:.2f} C{w * .72:.2f} {-h * .9:.2f} {w * .8:.2f} {-h * .4:.2f} {w * .66:.2f} {h * .04:.2f}Z" fill="url(#f{uid})"/>' if lit else f'<path d="M{w * .64:.2f} {h * .05:.2f} l{w * .012:.2f} {-h * .2:.2f}" stroke="#3A1A0E" stroke-width="{w * .03:.2f}" stroke-linecap="round"/>') +
            '</g>')
TURMERIC = '#F0B743'
KUMKUM = '#D2453A'


def diamond_svg(m, mir, c, size, stroke, dots_r, with_diyas=False, bindu=True, fit=.7):
    """Square kolam rotated 45 deg into a diamond (rows of dots 1, 2, 3 … m … 3, 2, 1)."""
    s = size * fit / (math.sqrt(2) * 2 * m)   # cell scale so the rotated square (diagonal) fits with a margin
    span = 2 * m * s
    off = ((size - span) / 2, (size - span) / 2)
    dots = [(off[0] + (2 * i + 1) * s, off[1] + (2 * j + 1) * s) for i in range(m) for j in range(m)]
    d = path_d(c, s, off)
    cx = cy = size / 2
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" aria-hidden="true">',
             '<defs><filter id="chalk" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="1.1" numOctaves="2" seed="7" result="n"/>'
             '<feDisplacementMap in="SourceGraphic" in2="n" scale="2.2" xChannelSelector="R" yChannelSelector="G" result="d"/>'
             '<feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -1.6 1.45" result="a"/>'
             '<feComposite in="d" in2="a" operator="in"/></filter></defs>',
             f'<g transform="rotate(45 {cx} {cy})" filter="url(#chalk)">',
             f'<path d="{d}" fill="none" stroke="{RICE}" stroke-opacity=".28" stroke-width="{stroke * 2.6:.2f}" stroke-linecap="round" stroke-linejoin="round"/>',
             f'<path d="{d}" fill="none" stroke="{RICE}" stroke-width="{stroke:.2f}" stroke-linecap="round" stroke-linejoin="round"/>',
             ''.join(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{dots_r:.2f}" fill="{RICE}"/>' for x, y in dots),
             '</g>']
    if with_diyas:
        tip = size * fit / 2 + size * .05
        for i, (dx, dy) in enumerate(((0, -1), (1, 0), (0, 1), (-1, 0))):
            parts.append(diya(cx + dx * tip, cy + dy * tip, size * .1, f'd{i}'))
    if bindu:
        parts.append(f'<circle cx="{cx}" cy="{cy}" r="{dots_r * 1.9:.2f}" fill="{KUMKUM}"/>')
    parts.append('</svg>')
    return '\n'.join(parts), {'size': size, 'cell': s, 'offset': off, 'dots': [(round(x, 2), round(y, 2)) for x, y in dots], 'd': d}


def braid_svg(m, n, h_px):
    """A long, low band: m x n grid without inner mirrors (gcd(m, n) == 1 gives one line)."""
    assert math.gcd(m, n) == 1
    c = trace(m, n, set())
    assert len(c) == 1
    s = h_px / (2 * n)
    w = 2 * m * s
    d = path_d(c[0], s)
    dots = ''.join(f'<circle cx="{(2 * i + 1) * s:.2f}" cy="{(2 * j + 1) * s:.2f}" r="{s * .16:.2f}" fill="{RICE}"/>' for i in range(m) for j in range(n))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.2f} {h_px:.2f}" aria-hidden="true">'
            f'<path d="{d}" fill="none" stroke="{RICE}" stroke-width="{s * .14:.2f}" stroke-linecap="round" stroke-linejoin="round"/>{dots}</svg>'), c[0], s, w


def preview_png(path, curve, s, off, size, dots, rotate=True, bg=(122, 46, 31)):
    from PIL import Image, ImageDraw
    k = 3; im = Image.new('RGB', (int(size[0] * k), int(size[1] * k)), bg); dr = ImageDraw.Draw(im)
    cx, cy = size[0] / 2, size[1] / 2
    def R(p):
        x, y = p
        if rotate:
            a = math.radians(45); x -= cx; y -= cy
            x, y = x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a); x += cx; y += cy
        return (x * k, y * k)
    pts = [R(p) for p in sample(curve, s, off)]
    dr.line(pts + [pts[0]], fill=(246, 238, 221), width=max(2, int(s * .2 * k)), joint='curve')
    for p in dots:
        x, y = R(p); r = s * .17 * k
        dr.ellipse((x - r, y - r, x + r, y + r), fill=(246, 238, 221))
    im.save(path)


def floor_tile(path, size=512, seed=11):
    """Seamless red-oxide (geru) floor texture: soft lime-wash mottling plus fine grain. Original, procedural."""
    import numpy as np
    from PIL import Image
    rng = np.random.default_rng(seed)
    def wrapped_noise(scale):
        # band-limited noise made in frequency space, so it tiles without seams
        f = np.fft.fftfreq(size)[:, None] ** 2 + np.fft.fftfreq(size)[None, :] ** 2
        spec = (rng.normal(size=(size, size)) + 1j * rng.normal(size=(size, size))) * np.exp(-f * (scale ** 2))
        n = np.real(np.fft.ifft2(spec)); n -= n.min(); return n / n.max()
    low = wrapped_noise(60) * .65 + wrapped_noise(18) * .35
    grain = rng.random((size, size))
    base = np.array([122, 46, 31], float); light = np.array([150, 66, 44], float); dark = np.array([96, 34, 22], float)
    t = (low - .5)[..., None]
    img = base + np.where(t > 0, (light - base) * t * 1.6, (base - dark) * t * 1.6)
    img += (grain[..., None] - .5) * 10
    Image.fromarray(np.clip(img, 0, 255).astype('uint8')).save(path, 'WEBP', quality=84, method=6)


def main():
    prev = None
    if '--preview' in sys.argv: prev = sys.argv[sys.argv.index('--preview') + 1]; os.makedirs(prev, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    meta = {}
    for name, m, seed, size, lit in (('kolam-main', 7, 7, 1000, False), ('kolam-lit', 7, 7, 1000, True), ('kolam-small', 5, 33, 400, False)):
        score, mir, c = best_single(m, seed)
        svg, info = diamond_svg(m, mir, c, size, stroke=size * (.0058 if m > 5 else .011), dots_r=size * (.0068 if m > 5 else .013), with_diyas=lit, bindu=m > 5)
        open(os.path.join(OUT, f'{name}.svg'), 'w').write(svg)
        meta[name] = {'grid': m, 'seed': seed, 'mirrors': len(mir), 'points': len(c), 'turns': sum(1 for i in range(len(c)) if _turn(c, i))}
        if name == 'kolam-main':
            json.dump({'viewBox': size, 'd': info['d'], 'dots': info['dots']}, open(os.path.join(OUT, 'kolam-main.json'), 'w'), separators=(',', ':'))
        if prev: preview_png(os.path.join(prev, f'{name}.png'), c, info['cell'], info['offset'], (size, size), info['dots'])
    floor_tile(os.path.join(OUT, 'floor.webp'))
    # the opening's diyas: bowl and wick only; the flame and its light are drawn in CSS so they can be lit
    open(os.path.join(OUT, 'diya-unlit.svg'), 'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 60" aria-hidden="true">' + diya(50, 36, 100, 'u', lit=False) + '</svg>')
    svg, c, s, w = braid_svg(13, 2, 60)
    open(os.path.join(OUT, 'braid.svg'), 'w').write(svg)
    if prev: preview_png(os.path.join(prev, 'braid.png'), c, s, (0, 0), (w, 60), [((2 * i + 1) * s, (2 * j + 1) * s) for i in range(13) for j in range(2)], rotate=False)
    print(json.dumps(meta, indent=1))


if __name__ == '__main__':
    main()
