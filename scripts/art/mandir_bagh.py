"""Original NYOTLY artwork for the 'Mandir Bagh' template — layered scenes for parallax.

Every layer is drawn in code (SVG) and rasterised to WebP by render.cjs. Layers share
a 1600×1000 canvas; key subjects sit in the central 560 px so portrait phones keep them.
Usage: python3 scripts/art/mandir_bagh.py <out_dir>
"""
import math, random, sys, os
R = random.Random(21)
W, H = 1600, 1000
CX = W / 2

def svg(body, defs='', w=W, h=H):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            f'<defs>{defs}'
            '<filter id="b2"><feGaussianBlur stdDeviation="2"/></filter><filter id="b6"><feGaussianBlur stdDeviation="6"/></filter>'
            '<filter id="b16"><feGaussianBlur stdDeviation="16"/></filter><filter id="b40"><feGaussianBlur stdDeviation="40"/></filter>'
            '<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2" seed="4"/>'
            '<feColorMatrix values="0 0 0 0 .3  0 0 0 0 .2  0 0 0 0 .1  0 0 0 .07 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>'
            f'</defs>{body}</svg>')

SAND = '''<linearGradient id="sand" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#B9672A"/><stop offset=".35" stop-color="#E9A956"/><stop offset=".55" stop-color="#F6CB7C"/><stop offset="1" stop-color="#C07433"/></linearGradient>
<linearGradient id="sandV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F7C978"/><stop offset="1" stop-color="#C77A36"/></linearGradient>
<linearGradient id="shade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7A3A12" stop-opacity=".35"/><stop offset=".5" stop-color="#7A3A12" stop-opacity="0"/><stop offset="1" stop-color="#7A3A12" stop-opacity=".45"/></linearGradient>'''

def shikhara(cx, base, w, h, tiers=7):
    """Nagara-style curvilinear tower made of stacked, narrowing courses with miniature spires."""
    o = []
    path = f'M{cx - w / 2:.1f} {base} '
    pts = []
    for i in range(41):
        t = i / 40; y = base - h * t
        half = w / 2 * math.cos(t * math.pi / 2) ** .85 * (1 + .06 * math.sin(t * math.pi))
        pts.append((cx - half, y))
    path += ' '.join(f'L{x:.1f} {y:.1f}' for x, y in pts) + ' ' + ' '.join(f'L{2 * cx - x:.1f} {y:.1f}' for x, y in reversed(pts)) + 'Z'
    o.append(f'<path d="{path}" fill="url(#sand)"/>')
    for i in range(1, tiers * 3):                              # horizontal courses
        t = i / (tiers * 3); y = base - h * t; half = w / 2 * math.cos(t * math.pi / 2) ** .85 * (1 + .06 * math.sin(t * math.pi))
        o.append(f'<path d="M{cx - half:.1f} {y:.1f} L{cx + half:.1f} {y:.1f}" stroke="#8A4718" stroke-opacity=".38" stroke-width="{1.6 if i % 3 else 3:.1f}"/>')
        if i % 3 == 0: o.append(f'<path d="M{cx - half * .9:.1f} {y - 3:.1f} L{cx + half * .9:.1f} {y - 3:.1f}" stroke="#FFE2A6" stroke-opacity=".45" stroke-width="1.5"/>')
    for k in (-.55, -.28, 0, .28, .55):                         # vertical ribs
        o.append('<path d="' + ' '.join(f'{"M" if i == 0 else "L"}{cx + k * w / 2 * math.cos(i / 40 * math.pi / 2) ** .85:.1f} {base - h * i / 40:.1f}' for i in range(0, 37)) + f'" stroke="#8A4718" stroke-opacity="{.25 if k else .4}" stroke-width="2" fill="none"/>')
    o.append(f'<path d="{path}" fill="url(#shade)"/>')
    # amalaka + kalash + flag
    top = base - h
    o.append(f'<ellipse cx="{cx}" cy="{top + 6}" rx="{w * .09:.1f}" ry="{w * .03:.1f}" fill="#D99442" stroke="#8A4718" stroke-width="2"/>')
    o.append(f'<path d="M{cx - 9} {top} q9 -34 18 0z" fill="#F2C35E"/><rect x="{cx - 1.5}" y="{top - 120}" width="3" height="110" fill="#5A2E10"/>')
    o.append(f'<path d="M{cx + 1.5} {top - 118} q40 6 70 -6 q-14 16 2 34 q-36 -10 -72 6z" fill="#F26A1B"/><path d="M{cx + 1.5} {top - 118} q40 6 70 -6" stroke="#C4400C" stroke-width="2" fill="none"/>')
    return ''.join(o)

def subspire(cx, base, w, h):
    t = shikhara(cx, base, w, h, 4)
    return t[:t.index('<rect x="' + f'{cx - 1.5}')] if f'<rect x="{cx - 1.5}"' in t else t

def dome(cx, base, w):
    h = w * .55
    return (f'<path d="M{cx - w / 2} {base} C{cx - w / 2} {base - h} {cx + w / 2} {base - h} {cx + w / 2} {base}Z" fill="url(#sandV)" stroke="#8A4718" stroke-opacity=".5" stroke-width="2"/>'
            f'<path d="M{cx} {base - h * .78} v-{w * .25:.0f}" stroke="#8A4718" stroke-width="3"/><circle cx="{cx}" cy="{base - h * .78 - w * .27:.0f}" r="{w * .04:.1f}" fill="#E9A956"/>')

def colonnade(x0, x1, base, h, n):
    o = [f'<rect x="{x0}" y="{base - h}" width="{x1 - x0}" height="{h}" fill="url(#sandV)"/>',
         f'<rect x="{x0 - 8}" y="{base - h - 14}" width="{x1 - x0 + 16}" height="16" fill="#D8964A" stroke="#8A4718" stroke-opacity=".5"/>']
    step = (x1 - x0) / n
    for i in range(n):
        ax = x0 + i * step + step * .18; aw = step * .64
        o.append(f'<path d="M{ax:.1f} {base} v-{h * .55:.1f} q{aw / 2:.1f} -{h * .38:.1f} {aw:.1f} 0 v{h * .55:.1f}z" fill="#7A3A12" fill-opacity=".55"/>')
    o.append(f'<rect x="{x0}" y="{base - h}" width="{x1 - x0}" height="{h}" fill="url(#shade)"/>')
    return ''.join(o)

def temple(cx, base, s=1.0):
    o = []
    o.append(f'<rect x="{cx - 420 * s}" y="{base - 30 * s}" width="{840 * s}" height="{30 * s}" fill="#C27634"/>')     # plinth
    o.append(f'<rect x="{cx - 400 * s}" y="{base - 52 * s}" width="{800 * s}" height="{24 * s}" fill="#E1A052"/>')
    o.append(colonnade(cx - 380 * s, cx + 380 * s, base - 52 * s, 110 * s, 13))
    for dx in (-300, -170, 170, 300): o.append(subspire(cx + dx * s, base - 160 * s, 120 * s, 150 * s))
    for dx in (-240, 240): o.append(dome(cx + dx * s, base - 175 * s, 110 * s))
    o.append(subspire(cx, base - 160 * s, 330 * s, 230 * s))
    o.append(shikhara(cx, base - 175 * s, 250 * s, 430 * s))
    o.append(f'<path d="M{cx - 50 * s} {base - 52 * s} v-{70 * s} q{50 * s} -{60 * s} {100 * s} 0 v{70 * s}z" fill="#4A1E08"/>')     # sanctum door
    o.append(f'<path d="M{cx - 38 * s} {base - 52 * s} v-{60 * s} q{38 * s} -{46 * s} {76 * s} 0 v{60 * s}z" fill="#FFD27A" opacity=".55" filter="url(#b6)"/>')
    for i in range(9):                                                                                                       # steps
        y = base + i * 9 * s
        o.append(f'<rect x="{cx - (110 + i * 22) * s}" y="{y}" width="{(220 + i * 44) * s}" height="{9 * s}" fill="{"#E9B067" if i % 2 else "#D18D45"}"/>')
    return ''.join(o)

def hills():
    o = []
    for i, (y, col, amp, op) in enumerate([(560, '#C9B8A6', 60, .75), (620, '#B7B09A', 46, .85), (680, '#9EA88C', 36, .95)]):
        pts = [f'M0 {H}', f'L0 {y}']
        x = 0
        while x <= W:
            pts.append(f'Q{x + 60} {y - amp * R.uniform(.4, 1.2):.0f} {x + 120} {y - amp * R.uniform(-.2, .6):.0f}'); x += 120
        pts.append(f'L{W} {H}Z')
        o.append(f'<path d="{" ".join(pts)}" fill="{col}" opacity="{op}"/>')
        o.append(f'<rect y="{y - 40}" width="{W}" height="80" fill="#F6EAD8" opacity=".35" filter="url(#b16)"/>')
    return ''.join(o)

def tree(x, y, s, col='#4C6E33', col2='#7E9F52'):
    o = [f'<path d="M{x} {y} q-{6 * s} -{40 * s} -{2 * s} -{80 * s} l{6 * s} 0 q{2 * s} {40 * s} {6 * s} {80 * s}z" fill="#4A2E14"/>']
    for layer, (c, n, rr, dy) in enumerate([('#2F4A22', 14, 1.0, 0), (col, 16, .85, -6), (col2, 12, .6, -14), ('#A9C276', 7, .35, -22)]):
        for k in range(n):
            a = R.uniform(0, math.tau); r = R.uniform(18, 52) * s * rr
            cx2 = x + math.cos(a) * r + (8 * s if layer > 1 else 0); cy2 = y - 100 * s + math.sin(a) * r * .7 + dy * s
            o.append(f'<circle cx="{cx2:.0f}" cy="{cy2:.0f}" r="{R.uniform(14, 26) * s * (1.1 - layer * .15):.0f}" fill="{c}"/>')
    return f'<g>{"".join(o)}</g>'

def bush(x, y, w, h, flowers=('#F28AA0', '#FFFFFF', '#F2B84B')):
    o = [f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{h}" fill="#4F7A3A"/>', f'<ellipse cx="{x - w * .2}" cy="{y - h * .3}" rx="{w * .7}" ry="{h * .7}" fill="#6B9447"/>']
    for _ in range(int(w / 6)):
        fx = x + R.uniform(-w * .85, w * .85); fy = y - R.uniform(0, h * .9) + abs(fx - x) / w * h * .6
        o.append(f'<circle cx="{fx:.0f}" cy="{fy:.0f}" r="{R.uniform(3, 6):.1f}" fill="{R.choice(flowers)}"/>')
    return ''.join(o)

# ─────────── layers ───────────
def dawn_sky():
    d = '''<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#EAD7C9"/><stop offset=".45" stop-color="#F8E6CF"/><stop offset=".75" stop-color="#FBEBD3"/><stop offset="1" stop-color="#F4DDBA"/></linearGradient>
<radialGradient id="sun" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFF6DE"/><stop offset=".4" stop-color="#FFE4AE" stop-opacity=".8"/><stop offset="1" stop-color="#FFE4AE" stop-opacity="0"/></radialGradient>'''
    b = f'<rect width="{W}" height="{H}" fill="url(#sky)"/><circle cx="{CX}" cy="430" r="360" fill="url(#sun)"/>'
    for _ in range(26):
        x, y = R.uniform(-100, W + 100), R.uniform(60, 420)
        b += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{R.uniform(120, 300):.0f}" ry="{R.uniform(22, 50):.0f}" fill="#FFFFFF" opacity="{R.uniform(.25, .55):.2f}" filter="url(#b16)"/>'
    return svg(b, d)

def dawn_hills():
    trees = ''.join(f'<ellipse cx="{x}" cy="{720 + R.uniform(-10, 10):.0f}" rx="{R.uniform(30, 60):.0f}" ry="{R.uniform(26, 44):.0f}" fill="#8E9C74" opacity=".8"/>' for x in range(0, W + 60, 45))
    return svg(hills() + trees + f'<rect y="690" width="{W}" height="80" fill="#F6EAD8" opacity=".35" filter="url(#b16)"/>')

def dawn_temple(): return svg(temple(CX, 760, 1.0), SAND)

def dawn_front():
    b = ''
    for x, y, s in [(90, 900, 1.6), (230, 950, 1.3), (1510, 900, 1.6), (1370, 950, 1.3), (40, 760, 1.2), (1560, 760, 1.2)]: b += tree(x, y, s)
    for x, y, w in [(330, 960, 170), (560, 990, 140), (1270, 960, 170), (1040, 990, 140), (150, 1000, 200), (1450, 1000, 200)]: b += bush(x, y, w, 60)
    return svg(b)

def garland_corner():
    """Marigold strings and brass bells for a top corner (440×520)."""
    o = []
    for i in range(6):
        x = 40 + i * 62; L = 160 + (i % 3) * 90 + R.randint(-20, 20)
        for k in range(0, L, 14):
            c = '#F59E0B' if (k // 14 + i) % 3 else '#E4572E'
            o.append(f'<circle cx="{x + math.sin(k / 40) * 3:.1f}" cy="{k}" r="9" fill="{c}"/><circle cx="{x - 2:.1f}" cy="{k - 3}" r="3" fill="#FFE08A" opacity=".7"/>')
        o.append(f'<path d="M{x - 12} {L + 8} q12 -22 24 0 l-3 26 h-18z" fill="#C99A48" stroke="#7A5520" stroke-width="2"/><circle cx="{x}" cy="{L + 40}" r="4" fill="#7A5520"/>')
    for i in range(14):                                                                                           # leafy toran along the top
        x = i * 34
        o.append(f'<path d="M{x} 0 q14 34 6 64 q-16 -26 -6 -64z" fill="{"#4E7A3E" if i % 2 else "#6B9447"}"/>')
    return svg(''.join(o), w=440, h=520)

def door_leaf(side):
    """One leaf of a carved haveli door (360×800). side='l' or 'r' (mirrored)."""
    d = '''<linearGradient id="wood" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5A1F14"/><stop offset=".5" stop-color="#7E2E1C"/><stop offset="1" stop-color="#4A180F"/></linearGradient>
<radialGradient id="stud"><stop offset="0" stop-color="#FFF1C0"/><stop offset=".5" stop-color="#D9AE5E"/><stop offset="1" stop-color="#7A5520"/></radialGradient>'''
    o = ['<rect width="360" height="800" fill="url(#wood)"/>']
    for y0, h in [(40, 300), (380, 380)]:                                                                          # recessed panels
        o.append(f'<rect x="40" y="{y0}" width="280" height="{h}" rx="6" fill="#3E140C" stroke="#C99A48" stroke-width="3"/>')
        o.append(f'<rect x="56" y="{y0 + 16}" width="248" height="{h - 32}" rx="4" fill="none" stroke="#9C6E2A" stroke-width="1.5"/>')
        cy = y0 + h / 2
        for k in range(8):                                                                                         # carved rosette
            a = k * math.pi / 4
            o.append(f'<ellipse cx="{180 + math.cos(a) * 34:.1f}" cy="{cy + math.sin(a) * 34:.1f}" rx="26" ry="11" transform="rotate({k * 45} {180 + math.cos(a) * 34:.1f} {cy + math.sin(a) * 34:.1f})" fill="#6E2617" stroke="#C99A48" stroke-width="1.5"/>')
        o.append(f'<circle cx="180" cy="{cy}" r="16" fill="url(#stud)"/>')
        for x, y in [(70, y0 + 30), (290, y0 + 30), (70, y0 + h - 30), (290, y0 + h - 30)]:
            o.append(f'<circle cx="{x}" cy="{y}" r="9" fill="url(#stud)"/>')
    for y in range(20, 800, 60):                                                                                    # edge studs
        o.append(f'<circle cx="18" cy="{y}" r="7" fill="url(#stud)"/><circle cx="342" cy="{y}" r="7" fill="url(#stud)"/>')
    o.append('<rect width="360" height="800" fill="#fff" filter="url(#grain)" opacity=".6"/>')
    body = ''.join(o)
    if side == 'r': body = f'<g transform="translate(360 0) scale(-1 1)">{body}</g>'
    return svg(body, d, 360, 800)

def door_frame():
    """Arched stone frame with a marigold toran, keyhole plate drawn on the right leaf position (900×1100)."""
    d = '''<linearGradient id="stone" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F1D9B0"/><stop offset="1" stop-color="#C99A62"/></linearGradient>'''
    o = ['<path d="M0 1100 V330 Q0 40 450 20 Q900 40 900 330 V1100 H810 V340 Q800 120 450 110 Q100 120 90 340 V1100Z" fill="url(#stone)"/>',
         '<path d="M90 1100 V340 Q100 120 450 110 Q800 120 810 340 V1100" fill="none" stroke="#9C6E2A" stroke-width="6"/>',
         '<path d="M60 1100 V335 Q65 80 450 66 Q835 80 840 335 V1100" fill="none" stroke="#B78A42" stroke-width="2"/>']
    for i in range(28):                                                                                             # toran
        t = i / 27; x = 120 + t * 660; y = 150 + math.sin(t * math.pi) * 40
        o.append(f'<path d="M{x:.0f} {y:.0f} q10 44 0 80 q-10 -36 0 -80z" fill="{"#4E7A3E" if i % 2 else "#6B9447"}"/>')
        o.append(f'<circle cx="{x:.0f}" cy="{y - 2:.0f}" r="10" fill="{"#F59E0B" if i % 3 else "#E4572E"}"/>')
    return svg(''.join(o), d, 900, 1100)

# ─────────── garden scene ───────────
PEA = '''<linearGradient id="peaNeck" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1F5FA8"/><stop offset="1" stop-color="#0D3B6E"/></linearGradient>
<linearGradient id="peaTail" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2E7D4F"/><stop offset="1" stop-color="#1B5A3A"/></linearGradient>'''
def peacock(x, y, s, flip=False):
    """Perched peacock with a long hanging train (body at x,y)."""
    o = []
    # train hanging down
    o.append(f'<path d="M{-10 * s} 0 C{-40 * s} {80 * s} {-30 * s} {220 * s} {10 * s} {300 * s} C{50 * s} {220 * s} {50 * s} {80 * s} {20 * s} 0Z" fill="url(#peaTail)"/>')
    for k in range(9):
        ty = 50 * s + k * 28 * s; tx = 5 * s + math.sin(k * 1.3) * 10 * s
        o.append(f'<ellipse cx="{tx:.1f}" cy="{ty:.1f}" rx="{9 * s:.1f}" ry="{12 * s:.1f}" fill="#C9A43A"/><ellipse cx="{tx:.1f}" cy="{ty + 1:.1f}" rx="{5 * s:.1f}" ry="{7 * s:.1f}" fill="#1F5FA8"/><circle cx="{tx:.1f}" cy="{ty + 2:.1f}" r="{2.4 * s:.1f}" fill="#0A1E3A"/>')
    for k in range(14):
        o.append(f'<path d="M{5 * s} {10 * s} q{(-30 + k * 4.5) * s:.1f} {150 * s} {(-14 + k * 2.2) * s:.1f} {290 * s}" stroke="#7FB069" stroke-opacity=".35" stroke-width="1" fill="none"/>')
    # body + neck + head + crest
    o.append(f'<ellipse cx="0" cy="{-6 * s}" rx="{26 * s}" ry="{18 * s}" fill="url(#peaNeck)"/>')
    o.append(f'<path d="M{8 * s} {-14 * s} C{16 * s} {-40 * s} {6 * s} {-60 * s} {14 * s} {-78 * s} l{10 * s} {4 * s} C{18 * s} {-56 * s} {28 * s} {-40 * s} {22 * s} {-12 * s}Z" fill="url(#peaNeck)"/>')
    o.append(f'<circle cx="{18 * s}" cy="{-80 * s}" r="{8 * s}" fill="#1F5FA8"/><path d="M{24 * s} {-80 * s} l{12 * s} {3 * s} l-{12 * s} {3 * s}z" fill="#C9A43A"/>')
    o.append(f'<circle cx="{20 * s}" cy="{-82 * s}" r="{1.8 * s}" fill="#fff"/>')
    for k in range(5): o.append(f'<path d="M{16 * s} {-88 * s} l{(-6 + k * 3) * s:.1f} -{14 * s}" stroke="#1F5FA8" stroke-width="{1.4 * s:.1f}"/><circle cx="{(10 + k * 3) * s:.1f}" cy="{-103 * s}" r="{2.2 * s:.1f}" fill="#2E7D4F"/>')
    o.append(f'<path d="M{-22 * s} {-4 * s} q{-20 * s} {10 * s} {-30 * s} {30 * s}" stroke="#8C6A3A" stroke-width="{6 * s}" fill="none" stroke-linecap="round"/>')  # wing
    g = ''.join(o)
    return f'<g transform="translate({x} {y}) {"scale(-1 1)" if flip else ""}">{g}</g>'

def chhatri(cx, base, w):
    h = w * 1.3
    o = [f'<rect x="{cx - w * .55:.0f}" y="{base - 16}" width="{w * 1.1:.0f}" height="16" fill="#C98A48"/>']
    for k in (-.4, -.13, .13, .4): o.append(f'<rect x="{cx + k * w - 5:.0f}" y="{base - h * .55:.0f}" width="10" height="{h * .55 - 16:.0f}" fill="#E7B06A" stroke="#9C5F25" stroke-width="1"/>')
    o.append(f'<path d="M{cx - w * .62:.0f} {base - h * .55:.0f} h{w * 1.24:.0f} l-{w * .08:.0f} -{h * .06:.0f} h-{w * 1.08:.0f}z" fill="#D8964A"/>')
    o.append(dome(cx, base - h * .61, w * 1.0))
    return ''.join(o)

def garden_back():
    d = '''<linearGradient id="gsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F6EFE0"/><stop offset="1" stop-color="#EAE3C8"/></linearGradient>'''
    b = f'<rect width="{W}" height="{H}" fill="url(#gsky)"/>'
    for x in range(-40, W + 80, 70): b += f'<ellipse cx="{x}" cy="{560 + R.uniform(-30, 20):.0f}" rx="{R.uniform(60, 110):.0f}" ry="{R.uniform(120, 200):.0f}" fill="#7F9B5A" opacity=".55"/>'
    for x in range(-20, W + 80, 55): b += f'<ellipse cx="{x}" cy="{640 + R.uniform(-20, 20):.0f}" rx="{R.uniform(50, 80):.0f}" ry="{R.uniform(90, 140):.0f}" fill="#5F7F40" opacity=".85"/>'
    b += chhatri(430, 600, 130) + chhatri(1170, 600, 130)
    # stone bridge with jaali railing
    b += f'<path d="M420 700 Q800 520 1180 700 L1180 740 Q800 590 420 740Z" fill="#E1A967"/>'
    b += f'<path d="M420 700 Q800 520 1180 700" fill="none" stroke="#9C5F25" stroke-width="3"/>'
    for i in range(24):
        t = i / 23; x = 420 + t * 760; y = 700 - math.sin(t * math.pi) * 150
        b += f'<rect x="{x - 3:.0f}" y="{y - 46:.0f}" width="6" height="46" fill="#C98A48"/>'
    b += '<path d="M420 654 Q800 474 1180 654" fill="none" stroke="#C98A48" stroke-width="8"/>'
    return svg(b, d + SAND)

def garden_front():
    b = peacock(470, 575, 1.1) + peacock(1130, 575, 1.1, flip=True)
    for x, y, w in [(140, 980, 260), (420, 1010, 200), (1180, 1010, 200), (1460, 980, 260), (800, 1040, 260)]: b += bush(x, y, w, 90)
    for x, y, s in [(60, 960, 2.2), (1540, 960, 2.2)]: b += tree(x, y, s)
    return svg(b, PEA)

# ─────────── mandap ───────────
def mandap():
    d = '''<linearGradient id="curt" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#9E1B32"/><stop offset=".5" stop-color="#D9405A"/><stop offset="1" stop-color="#8A1328"/></linearGradient>
<linearGradient id="gold2" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#9C6E2A"/><stop offset=".5" stop-color="#F3D58C"/><stop offset="1" stop-color="#9C6E2A"/></linearGradient>'''
    b = '<ellipse cx="800" cy="930" rx="560" ry="60" fill="#E8D3B5"/><ellipse cx="800" cy="920" rx="520" ry="46" fill="#F6E8D2"/>'
    for r, c in [(180, '#E4572E'), (140, '#F59E0B'), (100, '#F2B84B'), (60, '#FFFFFF')]: b += f'<ellipse cx="800" cy="920" rx="{r * 1.6}" ry="{r * .22}" fill="none" stroke="{c}" stroke-width="5" opacity=".8"/>'
    b += '<path d="M400 360 Q800 120 1200 360Z" fill="url(#gold2)"/><path d="M380 360 h840 v24 h-840z" fill="#C99A48"/>'
    for x in (430, 620, 980, 1170):
        b += f'<rect x="{x - 14}" y="384" width="28" height="520" fill="url(#gold2)"/><rect x="{x - 22}" y="880" width="44" height="30" fill="#9C6E2A"/>'
        for y in range(400, 900, 26): b += f'<circle cx="{x}" cy="{y}" r="6" fill="#E4572E"/><circle cx="{x}" cy="{y + 13}" r="5" fill="#F59E0B"/>'
    for x0, x1 in [(444, 606), (994, 1156)]:
        b += f'<path d="M{x0} 384 Q{(x0 + x1) / 2} 560 {x1} 384 L{x1} 860 Q{x1 - 30} 700 {x1 - 50} 904 H{x0 + 50} Q{x0 + 30} 700 {x0} 860Z" fill="url(#curt)" opacity=".92"/>'
    for i in range(34):                                                                                              # garland swag across the top
        t = i / 33; x = 400 + t * 800; y = 384 + math.sin(t * math.pi) * 70
        b += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="12" fill="{"#F2F2F2" if i % 4 == 0 else "#F28AA0"}"/>'
    b += '<rect x="700" y="760" width="200" height="90" rx="14" fill="#B3263E"/><rect x="690" y="740" width="220" height="40" rx="12" fill="#C99A48"/>'  # seat
    b += '<path d="M770 760 h60 l-6 -40 h-48z" fill="#E7B06A"/>'
    b += bush(380, 920, 120, 60, ('#F28AA0', '#FFFFFF', '#E4572E')) + bush(1220, 920, 120, 60, ('#F28AA0', '#FFFFFF', '#E4572E'))
    return svg(b, d)

# ─────────── lotus pond with elephant ───────────
def elephant(x, y, s):
    """Decorated elephant facing left, trunk raised holding a lotus."""
    o = []
    g = '#8C8A8E'; gd = '#6E6C72'
    o.append(f'<path d="M{60 * s} {-120 * s} C{150 * s} {-150 * s} {250 * s} {-120 * s} {260 * s} {-40 * s} L{262 * s} {70 * s} l-{34 * s} 0 l-{4 * s} -{60 * s} C{200 * s} {-10 * s} {120 * s} {-10 * s} {90 * s} {0} L{86 * s} {70 * s} l-{34 * s} 0 L{48 * s} {-10 * s}Z" fill="{g}"/>')   # body+legs
    o.append(f'<path d="M{170 * s} {-20 * s} l0 {90 * s} l-{30 * s} 0 l0 -{80 * s}z M{120 * s} {-14 * s} l0 {84 * s} l-{30 * s} 0 l0 -{80 * s}z" fill="{gd}"/>')
    o.append(f'<path d="M{60 * s} {-120 * s} C{10 * s} {-150 * s} -{40 * s} {-120 * s} -{46 * s} {-70 * s} C-{50 * s} {-30 * s} -{40 * s} {0} -{30 * s} {20 * s} C-{20 * s} {-10 * s} -{14 * s} {-40 * s} {0} {-50 * s} C{20 * s} {-30 * s} {50 * s} {-40 * s} {60 * s} {-60 * s}Z" fill="{g}"/>')  # head
    o.append(f'<path d="M-{40 * s} {-70 * s} C-{80 * s} {-60 * s} -{110 * s} {-110 * s} -{96 * s} {-170 * s} C-{90 * s} {-190 * s} -{70 * s} {-190 * s} -{72 * s} {-172 * s} C-{84 * s} {-130 * s} -{60 * s} {-96 * s} -{26 * s} {-92 * s}Z" fill="{g}"/>')  # raised trunk
    o.append(f'<path d="M{40 * s} {-110 * s} C{90 * s} {-120 * s} {110 * s} {-60 * s} {84 * s} {-20 * s} C{60 * s} {-40 * s} {40 * s} {-60 * s} {40 * s} {-110 * s}Z" fill="{gd}"/>')   # ear
    o.append(f'<circle cx="-{14 * s}" cy="-{86 * s}" r="{4 * s}" fill="#2A2A2E"/><path d="M-{24 * s} -{40 * s} q-{14 * s} {14 * s} -{30 * s} {10 * s}" stroke="#F4EFE6" stroke-width="{6 * s}" stroke-linecap="round" fill="none"/>')  # eye + tusk
    # caparison (jhool) with gold border and tassels
    o.append(f'<path d="M{100 * s} {-128 * s} C{160 * s} {-140 * s} {220 * s} {-130 * s} {240 * s} {-90 * s} L{230 * s} {10 * s} L{110 * s} {14 * s}Z" fill="#B3263E"/>')
    o.append(f'<path d="M{110 * s} {14 * s} L{230 * s} {10 * s}" stroke="#E9C46A" stroke-width="{8 * s}"/>')
    for k in range(7): o.append(f'<circle cx="{(118 + k * 18) * s:.0f}" cy="{22 * s:.0f}" r="{4 * s:.1f}" fill="#E9C46A"/>')
    for k in range(3):
        for j in range(3): o.append(f'<circle cx="{(140 + j * 34) * s:.0f}" cy="{(-90 + k * 32) * s:.0f}" r="{7 * s:.1f}" fill="none" stroke="#E9C46A" stroke-width="{2 * s:.1f}"/>')
    o.append(f'<path d="M-{30 * s} -{118 * s} C0 -{140 * s} {40 * s} -{130 * s} {50 * s} -{100 * s} L{10 * s} -{60 * s} L-{30 * s} -{70 * s}Z" fill="#B3263E" stroke="#E9C46A" stroke-width="{3 * s:.1f}"/>')   # head cloth
    for k in range(9): o.append(f'<circle cx="{(-20 + k * 12) * s:.0f}" cy="{(-60 + math.sin(k / 2) * 6) * s:.0f}" r="{5 * s:.1f}" fill="{"#F59E0B" if k % 2 else "#FFFFFF"}"/>')
    # lotus in trunk
    lx, ly = -82 * s, -190 * s
    for a in range(-60, 61, 30): o.append(f'<ellipse cx="{lx}" cy="{ly - 14 * s}" rx="{7 * s}" ry="{18 * s}" fill="#F28AA0" transform="rotate({a} {lx} {ly})"/>')
    o.append(f'<ellipse cx="{lx}" cy="{ly - 10 * s}" rx="{6 * s}" ry="{14 * s}" fill="#F9C2CE"/>')
    return f'<g transform="translate({x} {y})">{"".join(o)}</g>'

def lotus(x, y, s):
    o = [f'<ellipse cx="{x + 30 * s}" cy="{y + 6 * s}" rx="{46 * s}" ry="{10 * s}" fill="#3F6E3A"/>']
    for a, c in [(-70, '#E86A8E'), (-40, '#F28AA0'), (-15, '#F7A8BB'), (15, '#F7A8BB'), (40, '#F28AA0'), (70, '#E86A8E'), (0, '#FBD3DE')]:
        o.append(f'<ellipse cx="{x}" cy="{y - 16 * s}" rx="{8 * s}" ry="{22 * s}" fill="{c}" transform="rotate({a} {x} {y})"/>')
    return ''.join(o)

def pond():
    d = '''<linearGradient id="psky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F3E6D2"/><stop offset="1" stop-color="#F7EDDF"/></linearGradient>
<linearGradient id="water" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C7D3C6"/><stop offset="1" stop-color="#7E9C94"/></linearGradient>'''
    b = f'<rect width="{W}" height="{H}" fill="url(#psky)"/>'
    b += f'<g opacity=".55">{temple(1000, 560, .42)}</g>'
    b += f'<rect y="560" width="{W}" height="{H - 560}" fill="url(#water)"/>'
    for _ in range(60): b += f'<rect x="{R.uniform(0, W):.0f}" y="{R.uniform(570, H):.0f}" width="{R.uniform(40, 200):.0f}" height="2" fill="#fff" opacity="{R.uniform(.2, .5):.2f}"/>'
    b += chhatri(260, 600, 170)
    for x, y, s in [(70, 640, 2.0), (1540, 640, 2.2)]: b += tree(x, y, s, '#4C6E33', '#E7A1B3')
    b += elephant(980, 760, 1.25)
    b += f'<ellipse cx="1100" cy="855" rx="230" ry="18" fill="#5E7E76" opacity=".5"/>'
    for x, y, s in [(140, 900, 1.6), (420, 960, 2.0), (700, 880, 1.2), (1300, 940, 1.8), (1500, 870, 1.3), (560, 800, 1.0), (1420, 790, .9)]: b += lotus(x, y, s)
    return svg(b, d + SAND)

def branches(flip=False):
    """Flowering branch for framing the countdown (500×900)."""
    o = ['<path d="M-10 900 C120 700 80 500 220 300 C300 190 360 120 470 60" stroke="#5A3A1A" stroke-width="10" fill="none"/>']
    for k in range(60):
        t = k / 59; x = -10 + t * 470 + R.uniform(-60, 60); y = 900 - t * 840 + R.uniform(-60, 60)
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{R.uniform(10, 22):.0f}" fill="{R.choice(["#F7A8BB", "#F28AA0", "#FBD3DE", "#E86A8E"])}" opacity=".95"/>')
    for k in range(40):
        t = k / 39; x = -10 + t * 470 + R.uniform(-40, 40); y = 900 - t * 840 + R.uniform(-40, 40)
        o.append(f'<path d="M{x:.0f} {y:.0f} q14 -22 32 -6 q-16 18 -32 6z" fill="#5E8A44"/>')
    g = ''.join(o)
    if flip: g = f'<g transform="translate(500 0) scale(-1 1)">{g}</g>'
    return svg(g, w=500, h=900)

if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    layers = {'dawn-sky': dawn_sky(), 'dawn-hills': dawn_hills(), 'dawn-temple': dawn_temple(), 'dawn-front': dawn_front(),
              'garland': garland_corner(), 'door-left': door_leaf('l'), 'door-right': door_leaf('r'), 'door-frame': door_frame(),
              'garden-back': garden_back(), 'garden-front': garden_front(), 'mandap': mandap(), 'pond': pond(),
              'branch-left': branches(), 'branch-right': branches(True)}
    for k, v in layers.items(): open(os.path.join(out, k + '.svg'), 'w').write(v)
    print(list(layers))

