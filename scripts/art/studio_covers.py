#!/usr/bin/env python3
"""Catalogue cover pictures (4:5) for the design studio's designs: each shows the design's closed opening, no names.
Writes SVG compositions to OUT_DIR; render them to 800x1000 and convert to public/img/designs/<cover>.webp and -400.webp.
Usage: python3 studio_covers.py <repo> <out_dir>
The Safar board letters need Barlow Condensed Bold (OFL, Google Fonts), given to the renderer as a font file."""
import base64, io, os, sys, re
from PIL import Image
repo, out = sys.argv[1:3]
T = os.path.join(repo, 'public', 'engine', 'templates')
W, H = 800, 1000
def read(p): return open(os.path.join(T, p), encoding='utf-8').read()
def inner(svg):  # an SVG file's viewBox and its children, to nest it
    vb = re.search(r'viewBox=["\']([^"\']+)["\']', svg).group(1)
    body = svg[svg.index('>', svg.index('<svg')) + 1: svg.rindex('</svg>')]
    return vb, body
def nest(svg, x, y, w, h, extra=''):
    vb, body = inner(svg)
    return f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="{vb}" {extra}>{body}</svg>'
def data_png(path, size=None):
    im = Image.open(path).convert('RGB')
    if size: im = im.resize(size)
    b = io.BytesIO(); im.save(b, 'PNG'); return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()
def tile_pattern(pid, svg_text, size):
    vb, body = inner(svg_text)
    return f'<pattern id="{pid}" width="{size}" height="{size}" patternUnits="userSpaceOnUse"><svg width="{size}" height="{size}" viewBox="{vb}">{body}</svg></pattern>'
wrap = lambda defs, body: f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><defs>{defs}</defs>{body}</svg>'
vign = lambda c, a: f'<radialGradient id="vg" cx="50%" cy="48%" r="75%"><stop offset="55%" stop-color="{c}" stop-opacity="0"/><stop offset="100%" stop-color="{c}" stop-opacity="{a}"/></radialGradient>'

# Kantha: the stitched square on cream cotton, the needle resting beside it
cot = read('kantha-baby-001/assets/cotton.svg'); med = read('kantha-baby-001/assets/medallion.svg')
defs = tile_pattern('cot', cot, 200) + vign('#7A5430', .28)
s = 540; x0 = (W - s) / 2; y0 = 220
body = (f'<rect width="{W}" height="{H}" fill="url(#cot)"/><rect width="{W}" height="{H}" fill="url(#vg)"/>'
        f'<rect x="{x0 - 30}" y="{y0 - 30}" width="{s + 60}" height="{s + 60}" rx="14" fill="#FFFBF4" fill-opacity=".78"/>'
        f'<rect x="{x0 - 16}" y="{y0 - 16}" width="{s + 32}" height="{s + 32}" rx="8" fill="none" stroke="#2F3E73" stroke-opacity=".45" stroke-width="3" stroke-dasharray="10 8"/>'
        + nest(med, x0, y0, s, s) +
        f'<g transform="translate(600 820) rotate(-32)"><rect x="-120" y="-4" width="128" height="8" rx="4" fill="#8E939E"/><rect x="-112" y="-1.5" width="18" height="3" rx="1.5" fill="#4B4F5A"/>'
        f'<path d="M-116 0 C-170 10 -200 40 -250 30" fill="none" stroke="#C2473B" stroke-width="3.5" stroke-linecap="round"/></g>')
open(os.path.join(out, 'kantha-baby.svg'), 'w').write(wrap(defs, body))

# Aangan: the finished, lit kolam on the red-earth courtyard floor
floor = data_png(os.path.join(T, 'aangan-kolam-puja-001/assets/floor.webp'))
kol = read('aangan-kolam-puja-001/assets/kolam-lit.svg')
defs = f'<pattern id="fl" width="320" height="320" patternUnits="userSpaceOnUse"><image href="{floor}" width="320" height="320"/></pattern>' + vign('#1E0804', .6) + \
       '<radialGradient id="warm" cx="50%" cy="48%" r="50%"><stop offset="0" stop-color="#FFD6A0" stop-opacity=".18"/><stop offset="1" stop-color="#FFD6A0" stop-opacity="0"/></radialGradient>'
s = 700
body = (f'<rect width="{W}" height="{H}" fill="#7A2E1F"/><rect width="{W}" height="{H}" fill="url(#fl)"/><rect width="{W}" height="{H}" fill="url(#warm)"/>'
        + nest(kol, (W - s) / 2, (H - s) / 2, s, s) + f'<rect width="{W}" height="{H}" fill="url(#vg)"/>')
open(os.path.join(out, 'aangan-kolam.svg'), 'w').write(wrap(defs, body))

# Neel: the closed book, block-printed indigo cloth, a paper label with the stamped house
cloth = read('neel-housewarming-001/assets/cloth.svg'); house = read('neel-housewarming-001/assets/house.svg'); band = read('neel-housewarming-001/assets/band.svg')
defs = tile_pattern('cl', cloth, 150) + vign('#000', .45) + tile_pattern('bd', band, 48).replace('height="48"', 'height="15"', 1).replace('width="48" height="48"', 'width="48" height="15"') + \
       '<linearGradient id="sp" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity=".5"/><stop offset=".55" stop-color="#000" stop-opacity=".1"/><stop offset=".62" stop-color="#fff" stop-opacity=".08"/><stop offset=".7" stop-color="#000" stop-opacity=".25"/><stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient>'
lw, lh = 420, 360; lx, ly = (W - lw) / 2 + 20, 300
body = (f'<rect width="{W}" height="{H}" fill="#1F2D5A"/><rect width="{W}" height="{H}" fill="url(#cl)"/><rect width="{W}" height="{H}" fill="url(#vg)"/>'
        f'<rect width="80" height="{H}" fill="url(#sp)"/>'
        f'<rect x="{lx - 6}" y="{ly - 6}" width="{lw + 12}" height="{lh + 12}" rx="6" fill="#B4432F"/><rect x="{lx - 5}" y="{ly - 5}" width="{lw + 10}" height="{lh + 10}" rx="5" fill="#F4ECDC"/>'
        f'<rect x="{lx}" y="{ly}" width="{lw}" height="{lh}" rx="4" fill="#FBF5E8" stroke="#B4432F" stroke-opacity=".35"/>'
        + nest(house, lx + lw * .2, ly + 40, lw * .6, lw * .6 * 220 / 240) +
        f'<rect x="{lx + 40}" y="{ly + lh - 62}" width="{lw - 80}" height="15" fill="url(#bd)"/>')
open(os.path.join(out, 'neel-housewarming.svg'), 'w').write(wrap(defs, body))

# Safar: the blank split-flap board on a night platform, its lamp lit amber
rows, cols, cw, ch, gap = 5, 9, 62, 84, 8
# demo words only (a cover shows a sample board, the way the other covers show a sample seal)
BOARD = ['HAPPY', 'BIRTHDAY', '', 'PLATFORM', '1   ']
bw = cols * cw + (cols - 1) * gap + 56; bh = rows * ch + (rows - 1) * 14 + 120; bx, by = (W - bw) / 2, 230
cells = []
for r in range(rows):
    for c in range(cols):
        x = bx + 28 + c * (cw + gap); y = by + 88 + r * (ch + 14)
        if r == 4 and c > 4: continue
        cells.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="5" fill="#1B2326"/>'
                     f'<rect x="{x}" y="{y}" width="{cw}" height="{ch / 2 - 1}" rx="5" fill="#fff" fill-opacity=".03"/>')
        ch_ = BOARD[r][c] if c < len(BOARD[r]) else ' '
        if ch_ != ' ':
            col = '#FFB02E' if r == 1 else '#F3E9D2'
            cells.append(f'<text x="{x + cw / 2}" y="{y + ch * .76}" text-anchor="middle" font-family="Barlow Condensed" font-weight="700" font-size="{ch * .8}" fill="{col}">{ch_}</text>')
        cells.append(f'<rect x="{x}" y="{y + ch / 2 - 1}" width="{cw}" height="2" fill="#0A0F10"/>')
defs = vign('#000', .55) + '<radialGradient id="lamp" cx="50%" cy="0%" r="60%"><stop offset="0" stop-color="#FFCE8C" stop-opacity=".22"/><stop offset="1" stop-color="#FFCE8C" stop-opacity="0"/></radialGradient>' + \
       '<radialGradient id="amb" r="50%"><stop offset="0" stop-color="#FFB02E" stop-opacity=".9"/><stop offset=".4" stop-color="#FFB02E" stop-opacity=".35"/><stop offset="1" stop-color="#FFB02E" stop-opacity="0"/></radialGradient>'
stripes = ''.join(f'<rect x="{i * 96}" y="0" width="1" height="{H}" fill="#fff" fill-opacity=".018"/>' for i in range(10))
lampx = bx + bw - 50; lampy = by + 44
body = (f'<rect width="{W}" height="{H}" fill="#0E1416"/>{stripes}<rect width="{W}" height="{H}" fill="url(#lamp)"/>'
        f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="14" fill="#121A1D" stroke="#2A3336" stroke-width="2"/>'
        f'<rect x="{bx + 28}" y="{by + 30}" width="{bw * .42}" height="26" rx="4" fill="#F3E9D2" fill-opacity=".12"/>'
        f'<circle cx="{lampx}" cy="{lampy}" r="54" fill="url(#amb)"/><circle cx="{lampx}" cy="{lampy}" r="12" fill="#FFB02E"/>'
        + ''.join(cells) +
        f'<rect x="{bx + 40}" y="{by - 70}" width="8" height="70" fill="#1B2326"/><rect x="{bx + bw - 48}" y="{by - 70}" width="8" height="70" fill="#1B2326"/>'
        f'<rect width="{W}" height="{H}" fill="url(#vg)"/>'
        f'<g transform="translate(150 880)"><path d="M0 0H500" stroke="#F3E9D2" stroke-opacity=".5" stroke-width="2"/><path d="M0 12H500" stroke="#F3E9D2" stroke-opacity=".5" stroke-width="2"/>'
        + ''.join(f'<rect x="{i * 25}" y="-4" width="6" height="20" fill="#F3E9D2" fill-opacity=".25"/>' for i in range(21)) + '</g>')
open(os.path.join(out, 'safar-birthday.svg'), 'w').write(wrap(defs, body))
# Patrika: the closed wedding book in red brocade, a paper label with the kalash and a zari line
P = 'patrika-wedding-001/assets/'
defs = tile_pattern('br', read(P + 'brocade.svg'), 130) + vign('#000', .5) + tile_pattern('zr', read(P + 'zari.svg'), 48).replace('width="48" height="48"', 'width="48" height="16"') + \
       '<linearGradient id="sp2" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity=".5"/><stop offset=".55" stop-color="#000" stop-opacity=".1"/><stop offset=".62" stop-color="#fff" stop-opacity=".08"/><stop offset=".7" stop-color="#000" stop-opacity=".25"/><stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient>'
lw, lh = 400, 430; lx, ly = (W - lw) / 2 + 20, 270
body = (f'<rect width="{W}" height="{H}" fill="#8A1C2B"/><rect width="{W}" height="{H}" fill="url(#br)"/><rect width="{W}" height="{H}" fill="url(#vg)"/>'
        f'<rect width="80" height="{H}" fill="url(#sp2)"/>'
        f'<rect x="{lx - 6}" y="{ly - 6}" width="{lw + 12}" height="{lh + 12}" rx="6" fill="#C9A24E"/><rect x="{lx - 5}" y="{ly - 5}" width="{lw + 10}" height="{lh + 10}" rx="5" fill="#FBF4E6"/>'
        f'<rect x="{lx}" y="{ly}" width="{lw}" height="{lh}" rx="4" fill="#FFFAF0" stroke="#C9A24E" stroke-opacity=".5"/>'
        + nest(read(P + 'kalash.svg'), lx + lw * .15, ly + 28, lw * .7, lw * .7 * 260 / 240) +
        f'<rect x="{lx + 40}" y="{ly + lh - 64}" width="{lw - 80}" height="16" fill="url(#zr)"/>')
open(os.path.join(out, 'patrika-wedding.svg'), 'w').write(wrap(defs, body))
# Pothi: the palm-leaf pothi tied with its red cord, lying on a red puja cloth, a lotus above it
P = 'pothi-path-puja-001/assets/'
weave = ''.join(f'<rect x="0" y="{y}" width="{W}" height="1" fill="#000" fill-opacity=".08"/>' for y in range(0, H, 3))
defs = vign('#2A0503', .6) + '<radialGradient id="glow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#FFBE78" stop-opacity=".22"/><stop offset="1" stop-color="#FFBE78" stop-opacity="0"/></radialGradient>'
bw = 720; bx = (W - bw) / 2; by = 420; k = bw / 1000   # the bundle in its own 1000 x 400 units
U = lambda x, y: (bx + x * k, by + y * k)
cord = ''
for x0 in (262, 700):
    for i in range(3):
        x = x0 + i * 17
        a, b = U(x, 14), U(x + 10, 396); c1, c2 = U(x + 3, 120), U(x + 6, 280)
        for col, wdt in (('#6E3F0A', 13 * k), ('#E8A33A', 9 * k)):
            cord += f'<path d="M{a[0]:.1f} {a[1]:.1f}C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {b[0]:.1f} {b[1]:.1f}" fill="none" stroke="{col}" stroke-width="{wdt:.1f}" stroke-linecap="round"/>'
for d in (((734, 210), (760, 250), (770, 320), (752, 420)), ((734, 210), (716, 262), (700, 330), (712, 430))):
    P0, P1, P2, P3 = [U(*q) for q in d]
    for col, wdt, da in (('#6E3F0A', 13 * k, ''), ('#E8A33A', 9 * k, ''), ('#C0281C', 9 * k, f' stroke-dasharray="{5 * k:.1f} {8 * k:.1f}"')):
        cord += f'<path d="M{P0[0]:.1f} {P0[1]:.1f}C{P1[0]:.1f} {P1[1]:.1f} {P2[0]:.1f} {P2[1]:.1f} {P3[0]:.1f} {P3[1]:.1f}" fill="none" stroke="{col}" stroke-width="{wdt:.1f}"{da}/>'
    tx, ty = P3
    cord += f'<rect x="{tx - 8 * k:.1f}" y="{ty - 6 * k:.1f}" width="{16 * k:.1f}" height="{12 * k:.1f}" rx="2" fill="#E8C77A"/><path d="M{tx - 9 * k:.1f} {ty + 4 * k:.1f}L{tx - 13 * k:.1f} {ty + 44 * k:.1f}L{tx + 13 * k:.1f} {ty + 44 * k:.1f}L{tx + 9 * k:.1f} {ty + 4 * k:.1f}Z" fill="#C0281C"/>'
kx, ky = U(734, 210)
cord += f'<ellipse cx="{kx:.1f}" cy="{ky:.1f}" rx="{22 * k:.1f}" ry="{17 * k:.1f}" fill="#C0281C" stroke="#6E3F0A" stroke-width="3"/>'
lv = ''.join(f'<rect x="{bx + 12 * k:.1f}" y="{by + 288 * k + i * 3.2 * k:.1f}" width="{976 * k:.1f}" height="1" fill="#5A3C14" fill-opacity=".3"/>' for i in range(24))
body = (f'<rect width="{W}" height="{H}" fill="#7E1E16"/>{weave}<rect width="{W}" height="{H}" fill="url(#glow)"/><rect width="{W}" height="{H}" fill="url(#vg)"/>'
        + nest(read(P + 'lotus.svg'), W / 2 - 75, 190, 150, 150) +
        f'<path d="M260 380H540" stroke="#E8C77A" stroke-opacity=".5" stroke-width="2"/>' +
        f'<rect x="{bx}" y="{by + 352 * k:.1f}" width="{bw}" height="{40 * k:.1f}" rx="8" fill="#432713"/>'
        f'<rect x="{bx + 12 * k:.1f}" y="{by + 288 * k:.1f}" width="{976 * k:.1f}" height="{76 * k:.1f}" rx="5" fill="#DDBE7E"/>{lv}'
        + nest(read(P + 'board.svg'), bx, by + 20 * k, bw, 300 * k) + cord +
        f'<path d="M250 760H550" stroke="#E8C77A" stroke-opacity=".55" stroke-width="2"/><path d="M290 770H510" stroke="#E8C77A" stroke-opacity=".35" stroke-width="1.5"/>')
open(os.path.join(out, 'pothi-path.svg'), 'w').write(wrap(defs, body))
# Side A: the record sleeve on a walnut table, the record half out of it
P = 'side-a-birthday-001/assets/'
wood = ''.join(f'<rect x="0" y="{y}" width="{W}" height="{(y * 7) % 5 + 1}" fill="#000" fill-opacity="{.05 + (y % 3) * .02:.2f}"/>' for y in range(0, H, 9))
defs = vign('#120803', .55) + '<linearGradient id="wd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5A341E"/><stop offset="1" stop-color="#2E180B"/></linearGradient>' + \
       '<radialGradient id="glow2" cx="50%" cy="45%" r="55%"><stop offset="0" stop-color="#FFC88C" stop-opacity=".2"/><stop offset="1" stop-color="#FFC88C" stop-opacity="0"/></radialGradient>'
sz = 500; sx, sy = 110, 250
body = (f'<rect width="{W}" height="{H}" fill="url(#wd)"/>{wood}<rect width="{W}" height="{H}" fill="url(#glow2)"/>'
        + nest(read(P + 'record.svg'), sx + 175, sy + 15, sz - 30, sz - 30) +
        f'<rect x="{sx + 6}" y="{sy + 14}" width="{sz}" height="{sz}" fill="#000" fill-opacity=".35" filter="none"/>'
        + nest(read(P + 'sleeve.svg'), sx, sy, sz, sz) +
        f'<rect width="{W}" height="{H}" fill="url(#vg)"/>')
open(os.path.join(out, 'side-a-birthday.svg'), 'w').write(wrap(defs, body))
# Barkat: the brass pot on a lit stove against the red-oxide tile wall, its milk boiled over, a toran above
P = 'barkat-housewarming-001/assets/'
defs = vign('#0E0603', .95) + tile_pattern('tl', read(P + 'tile.svg'), 70) + \
       '<radialGradient id="warm" cx="50%" cy="60%" r="50%"><stop offset="0" stop-color="#FFB870" stop-opacity=".28"/><stop offset="1" stop-color="#FFB870" stop-opacity="0"/></radialGradient>' + \
       '<linearGradient id="slab" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3B342F"/><stop offset=".2" stop-color="#2A2522"/><stop offset="1" stop-color="#120F0D"/></linearGradient>'
tor = ''.join(nest(read(P + 'toran.svg'), x, 0, 100, 57.5) for x in range(0, W, 100))
px, py, pw = 110, 430, 580; k = pw / 400
body = (f'<rect width="{W}" height="{H}" fill="#1E0E08"/><rect width="{W}" height="{H}" fill="url(#tl)" opacity=".38"/>'
        f'<rect width="{W}" height="{H}" fill="url(#warm)"/><rect y="{py + 300 * k}" width="{W}" height="{H}" fill="url(#slab)"/>'
        + nest(read(P + 'stove.svg'), px - 30, py + 220 * k, pw + 60, 120 * (pw + 60) / 400)
        + nest(read(P + 'flame.svg'), px, py + 226 * k, pw, 80 * k)
        + nest(read(P + 'pot-whole.svg'), px, py - 24 * k, pw, 300 * k)
        + f'<rect width="{W}" height="{H}" fill="url(#vg)"/>' + tor)
open(os.path.join(out, 'barkat-housewarming.svg'), 'w').write(wrap(defs, body))
# Akshar: the brass thali of rice on red silk, the gold ring resting on the rice, kumkum, marigolds and a diya
P = 'akshar-baby-001/assets/'
defs = vign('#2A0202', .8) + tile_pattern('sk', read(P + 'silk.svg'), 60).replace('width="60" height="60"', 'width="60" height="30"', 1) + \
       '<radialGradient id="akcl" cx="50%" cy="46%" r="70%"><stop offset="0" stop-color="#B32A24"/><stop offset=".7" stop-color="#7E1515"/><stop offset="1" stop-color="#4A0909"/></radialGradient>'
body = (f'<rect width="{W}" height="{H}" fill="url(#akcl)"/>'
        + nest(read(P + 'thali.svg'), 100, 230, 600, 600)
        + nest(read(P + 'ring.svg'), 410, 470, 150, 137)
        + nest(read(P + 'bowl.svg'), 70, 170, 130, 130)
        + nest(read(P + 'marigold.svg'), 590, 180, 100, 100) + nest(read(P + 'marigold.svg'), 60, 760, 96, 96) + nest(read(P + 'marigold.svg'), 140, 820, 70, 70)
        + nest(read(P + 'diya.svg'), 520, 760, 240, 180)
        + f'<rect width="{W}" height="{H}" fill="url(#vg)"/>'
        + ''.join(nest(read(P + 'silk.svg'), x, y, 60, 30) for x in range(0, W, 60) for y in (0, H - 30)))
open(os.path.join(out, 'akshar-baby.svg'), 'w').write(wrap(defs, body))
# Hatheli: the palm with its finished mehndi on henna-green, the cone resting beside it, henna sprigs around
P = 'hatheli-wedding-001/assets/'
defs = vign('#0A1406', .85) + \
       '<radialGradient id="hgr" cx="50%" cy="48%" r="72%"><stop offset="0" stop-color="#41622F"/><stop offset=".55" stop-color="#2F4A23"/><stop offset="1" stop-color="#14200F"/></radialGradient>'
sprigs = ''.join(nest(read(P + 'leaf.svg'), x, y, 160, 64, f'opacity=".35" transform="rotate(-12 {x + 80} {y + 32})"') for y in range(-20, H, 90) for x in range(-60 + (y // 90 % 2) * 80, W, 160))
body = (f'<rect width="{W}" height="{H}" fill="url(#hgr)"/>{sprigs}'
        + nest(read(P + 'palm.svg'), 90, 210, 620, 620)
        + f'<g transform="rotate(28 650 330)">' + nest(read(P + 'cone.svg'), 600, 200, 92, 176) + '</g>'
        + f'<rect width="{W}" height="{H}" fill="url(#vg)"/>')
open(os.path.join(out, 'hatheli-wedding.svg'), 'w').write(wrap(defs, body))
# Purna: the finished kalash on its red-draped chowki between two lit diyas, on saffron silk, mango leaves strung across the top
P = 'purna-kalash-puja-001/assets/'
defs = vign('#3C1200', .8) + tile_pattern('pc', read(P + 'cloth.svg'), 80) + \
       '<radialGradient id="pglow" cx="50%" cy="52%" r="46%"><stop offset="0" stop-color="#FFC45A" stop-opacity=".38"/><stop offset="1" stop-color="#FFC45A" stop-opacity="0"/></radialGradient>'
body = (f'<rect width="{W}" height="{H}" fill="#C9780E"/><rect width="{W}" height="{H}" fill="url(#pc)"/><rect width="{W}" height="{H}" fill="url(#pglow)"/>'
        + nest(read(P + 'chowki.svg'), 20, 700, 760, 228)
        + nest(read(P + 'kalash-whole.svg'), 190, 186, 420, 588)
        + nest(read(P + 'diya.svg'), 40, 610, 170, 156) + f'<g transform="translate({W} 0) scale(-1 1)">' + nest(read(P + 'diya.svg'), 40, 610, 170, 156) + '</g>'
        + nest(read(P + 'flame.svg'), 152, 566, 80, 107) + nest(read(P + 'flame.svg'), W - 237, 566, 80, 107)
        + f'<rect width="{W}" height="{H}" fill="url(#vg)"/>'
        + ''.join(nest(read(P + 'band.svg'), x, 0, 240, 36) for x in range(0, W, 240)))
open(os.path.join(out, 'purna-kalash.svg'), 'w').write(wrap(defs, body))
# Patang: a kite high over the rooftops on a clear afternoon, a tail of paper flags, two friends' kites, the terrace below
P = 'patang-birthday-001/assets/'
defs = ('<linearGradient id="psky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5CB6E8"/><stop offset=".45" stop-color="#A9DDF4"/>'
        '<stop offset=".7" stop-color="#E4F3F6"/><stop offset=".86" stop-color="#FFE6C2"/><stop offset="1" stop-color="#F6D2A4"/></linearGradient>'
        '<radialGradient id="psun" cx="78%" cy="12%" r="30%"><stop offset="0" stop-color="#FFF6D6" stop-opacity=".95"/><stop offset=".2" stop-color="#FFECB4" stop-opacity=".5"/><stop offset="1" stop-color="#FFECB4" stop-opacity="0"/></radialGradient>')
flag_cols = ['#E8457A', '#F2B705', '#3E8FD8', '#5BB36A', '#F07A2A', '#9A5BD6']
tx, ty = 418, 452
tail = f'M{tx} {ty}'; flags = ''
for i in range(6):
    fx = tx - (i + 1) * 9 + 6 * __import__('math').sin(i * .8); fy = ty + (i + 1) * 40
    tail += f' L{fx:.1f} {fy:.1f}'
    flags += f'<path d="M{fx - 18:.1f} {fy:.1f} L{fx + 18:.1f} {fy:.1f} L{fx:.1f} {fy + 37:.1f} Z" fill="{flag_cols[i]}"/>'
body = (f'<rect width="{W}" height="{H}" fill="url(#psky)"/><rect width="{W}" height="{H}" fill="url(#psun)"/>'
        + nest(read(P + 'cloud.svg'), -40, 250, 330, 121) + nest(read(P + 'cloud.svg'), 470, 120, 280, 103)
        + nest(read(P + 'skyline.svg'), -200, 640, 1200, 360)
        + f'<path d="M150 214 Q90 600 -20 1010" fill="none" stroke="#fff" stroke-width="1.6" opacity=".8"/><path d="M676 170 Q740 560 820 1010" fill="none" stroke="#fff" stroke-width="1.6" opacity=".8"/>'
        + nest(read(P + 'kite-green.svg'), 110, 120, 80, 96) + nest(read(P + 'kite-blue.svg'), 646, 100, 60, 72)
        + f'<path d="{tail}" fill="none" stroke="#5A3A1A" stroke-width="1.6" opacity=".7"/>{flags}'
        + f'<path d="M418 452 Q520 900 560 905" fill="none" stroke="#E8457A" stroke-width="2.2"/>'
        + f'<g transform="rotate(8 410 340)">' + nest(read(P + 'kite.svg'), 310, 220, 200, 240) + '</g>'
        + nest(read(P + 'parapet.svg'), -40, 820, 880, 319) + nest(read(P + 'charkhi.svg'), 470, 840, 200, 150))
open(os.path.join(out, 'patang-birthday.svg'), 'w').write(wrap(defs, body))
# Gathbandhan: the bride's chunri and the groom's patka tied in the knot on maroon silk, a gold medallion hanging below
P = 'gathbandhan-wedding-001/assets/'
defs = tile_pattern('gj', read(P + 'jaal.svg'), 120) + vign('#140004', .8) + \
       '<radialGradient id="gglow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#FFE296" stop-opacity=".5"/><stop offset="1" stop-color="#FFE296" stop-opacity="0"/></radialGradient>' + \
       '<radialGradient id="gdisc" cx="35%" cy="30%" r="80%"><stop offset="0" stop-color="#FFF1B8"/><stop offset=".45" stop-color="#E2B04A"/><stop offset="1" stop-color="#8A5A14"/></radialGradient>'
body = (f'<rect width="{W}" height="{H}" fill="url(#gj)"/><circle cx="400" cy="430" r="300" fill="url(#gglow)"/>'
        '<g transform="translate(0 -50) scale(2)">'
        + f'<g transform="rotate(-40 200 240)">' + nest(read(P + 'chunri.svg'), -320, 184.3, 520, 111.4) + '</g>'
        + f'<g transform="rotate(40 200 240)">' + nest(read(P + 'patka.svg'), 200, 184.3, 520, 111.4) + '</g>'
        + '<line x1="200" y1="300" x2="200" y2="362" stroke="#C21A34" stroke-width="2"/>'
          '<circle cx="200" cy="404" r="46" fill="url(#gdisc)"/><circle cx="200" cy="404" r="27" fill="#8E0A1E"/>'
          '<path d="M200 418 C186 408 182 398 189 392 C194 388 199 391 200 395 C201 391 206 388 211 392 C218 398 214 408 200 418Z" fill="#FFE9A8"/>'
        + nest(read(P + 'knot.svg'), 100, 148.5, 200, 183) + '</g>'
        + f'<rect width="{W}" height="{H}" fill="url(#vg)"/>')
open(os.path.join(out, 'gathbandhan-wedding.svg'), 'w').write(wrap(defs, body))
# Khidki: the tower at dusk with the lights on, the family's window glowing with its toran, the city and the trees below
P = 'khidki-housewarming-001/assets/'
LIT = 'aacbb.c.aabbb.a.a.aacabacbca.b.b.bcba.a'   # the same pattern as the opening
defs = vign('#070B22', .7) + \
       '<radialGradient id="ka" cx=".5" cy=".2" r=".9"><stop offset="0" stop-color="#FFE2A4"/><stop offset="1" stop-color="#F6AE52"/></radialGradient>' + \
       '<radialGradient id="kb" cx=".5" cy=".2" r=".9"><stop offset="0" stop-color="#FFF1CC"/><stop offset="1" stop-color="#FFD27E"/></radialGradient>' + \
       '<linearGradient id="kc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F4F7EE"/><stop offset="1" stop-color="#DCE6DC"/></linearGradient>' + \
       '<radialGradient id="kh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFC86E" stop-opacity=".8"/><stop offset="1" stop-color="#FFC86E" stop-opacity="0"/></radialGradient>'
wins, k = '', 0
for r in range(10):
    for c in range(4):
        if (c, r) == (2, 5): continue
        t = LIT[k]; k += 1
        if t in 'abc':
            x, y = 101 + 54*c, 136 + 40*r
            wins += f'<rect x="{x}" y="{y}" width="36" height="22" fill="url(#k{t})" opacity=".95"/><path d="M{x + 18} {y} V{y + 22} M{x} {y + 7} H{x + 36}" stroke="#3A3560" stroke-width="1.4"/>'
mine = ('<ellipse cx="227" cy="347" rx="56" ry="48" fill="url(#kh)"/>' + nest(read(P + 'home.svg'), 209, 336, 36, 22)
        + nest(read(P + 'toran.svg'), 197, 330, 60, 18) + nest(read(P + 'diya.svg'), 215, 352, 12, 11))
body = ('<g transform="translate(400 500) scale(2) translate(-200 -310)">'
        + nest(read(P + 'sky.svg'), 0, 0, 400, 600) + nest(read(P + 'city.svg'), 0, 300, 400, 300)
        + nest(read(P + 'tower.svg'), 80, 80, 240, 480) + wins + mine + nest(read(P + 'trees.svg'), 0, 470, 400, 130) + '</g>'
        + f'<rect width="{W}" height="{H}" fill="url(#vg)"/>')
open(os.path.join(out, 'khidki-housewarming.svg'), 'w').write(wrap(defs, body))
# Jhoola: the courtyard with the swing dressed in flowers, the swag across the top, petals on the floor
P = 'jhoola-baby-001/assets/'
defs = vign('#5A2034', .45)
defs += '<linearGradient id="jw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F1B9A8"/><stop offset="1" stop-color="#E59B8E"/></linearGradient>'
body = (f'<rect width="{W}" height="{H}" fill="url(#jw)"/><rect y="882" width="{W}" height="{H - 882}" fill="#B9A688"/><rect y="882" width="{W}" height="4" fill="#8E7B62"/>'
        '<g transform="translate(400 500) scale(1.66) translate(-200 -300)">'
        + nest(read(P + 'wall.svg'), 0, 0, 400, 600)
        + nest(read(P + 'swing.svg'), 0, 0, 400, 600)
        + nest(read(P + 'garland.svg'), 98, 0, 24, 404) + nest(read(P + 'garland.svg'), 278, 0, 24, 404)
        + nest(read(P + 'swag.svg'), 0, 0, 400, 70)
        + '<rect x="146" y="381" width="108" height="16" rx="4" fill="#FFF1E6"/><path d="M193 388 C193 384 198 383 200 386.5 C202 383 207 384 207 388 C207 392 203 394 200 396.5 C197 394 193 392 193 388Z" fill="#C2405A"/>'
        + ''.join(f'<circle cx="{x}" cy="{y}" r="3.4" fill="{c}"/>' for x, y, c in ((150, 548, "#F39A1C"), (246, 552, "#E0567A"), (280, 544, "#F39A1C"), (120, 556, "#E0567A"), (212, 540, "#FFFDF4")))
        + '</g>' + f'<rect width="{W}" height="{H}" fill="url(#vg)"/>')
open(os.path.join(out, 'jhoola-baby.svg'), 'w').write(wrap(defs, body))
# Deepdaan: the river at dusk, the far ghats on the horizon, seven lit donas floating out from the steps
P = 'deepdaan-puja-001/assets/'
defs = vign('#040814', .55)
BOATS = [(170, 478, 62, -186, .42), (60, 560, 40, -250, .5), (300, 560, -40, -230, .46), (120, 600, -30, -230, .62), (250, 600, 40, -200, .7), (10, 600, 70, -180, .78), (330, 600, -10, -160, .85)]
boats = ''
for (x, y, dx, dy, k) in sorted(BOATS, key=lambda b: b[1] + b[3]):
    boats += (f'<g transform="translate({x + dx + 30} {y + dy + 20}) scale({k}) translate(-30 -20)"><ellipse cx="30" cy="46" rx="4.5" ry="18" fill="#F2A93B" opacity=".38"/>'
              + nest(read(P + 'boat.svg'), 0, 0, 60, 40) + nest(read(P + 'flame.svg'), 10, -12, 40, 40) + '</g>')
body = ('<g transform="translate(400 520) scale(2) translate(-200 -330)">'
        + nest(read(P + 'scene.svg'), 0, 0, 400, 600) + nest(read(P + 'bank.svg'), 0, 196, 400, 70) + nest(read(P + 'steps.svg'), 0, 490, 400, 110) + boats + '</g>'
        + f'<rect width="{W}" height="{H}" fill="url(#vg)"/>')
open(os.path.join(out, 'deepdaan-puja.svg'), 'w').write(wrap(defs, body))
# Thapa: the lime-washed wall with the toran, the kumkum swastik, four turmeric handprints and the brass urli of haldi
P = 'thapa-haldi-wedding-001/assets/'
defs = vign('#6E4A10', .35)
prints = ''.join(f'<g transform="rotate({r} {x + 45} {y + 55})">' + nest(read(P + f'hand{n}.svg'), x, y, 90, 110) + '</g>'
                 for n, x, y, r in ((1, 40, 150, -14), (2, 270, 150, 14), (4, 62, 350, -7), (5, 248, 350, 8)))
body = ('<g transform="translate(400 500) scale(2) translate(-200 -330)">'
        + nest(read(P + 'wall.svg'), 0, 0, 400, 600) + nest(read(P + 'toran.svg'), 0, 70, 400, 90) + nest(read(P + 'swastik.svg'), 172, 228, 56, 56)
        + prints + nest(read(P + 'urli.svg'), 100, 474, 200, 90) + '</g>'
        + f'<rect width="{W}" height="{H}" fill="url(#vg)"/>')
open(os.path.join(out, 'thapa-haldi.svg'), 'w').write(wrap(defs, body))
# ── Inaam (birthday): the claw machine lit up in a violet arcade, capsules on the floor ──
P = 'inaam-birthday-001/assets/'
defs = ('<radialGradient id="iabg" cx="50%" cy="40%" r="75%"><stop offset="0" stop-color="#8A72F6"/><stop offset=".55" stop-color="#4B37B4"/><stop offset="1" stop-color="#22185E"/></radialGradient>'
        '<radialGradient id="iaglow" cx="50%" cy="46%" r="42%"><stop offset="0" stop-color="#FFD6E8" stop-opacity=".55"/><stop offset="1" stop-color="#FFD6E8" stop-opacity="0"/></radialGradient>'
        '<linearGradient id="iafl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3A2A8A"/><stop offset="1" stop-color="#1C1450"/></linearGradient>')
import random as _r; _r.seed(21)
dots = ''.join(f'<circle cx="{_r.randint(0, W)}" cy="{_r.randint(0, 760)}" r="{_r.choice([1.5, 2, 2.6])}" fill="#FFF3C4" opacity="{_r.choice([.35, .5, .7])}"/>' for _ in range(46))
caps = ''   # candy capsules spilled on the floor, two of them the gold prize
for (cx, cy, s, rot, col) in [(90, 930, 92, -18, 'gold'), (200, 962, 70, 22, '#FF5D8F'), (648, 940, 92, 14, '#3CC8B4'), (742, 902, 64, -26, '#6B4CE6'), (548, 980, 58, 40, 'gold'), (300, 990, 50, -8, '#FFC93C')]:
    if col == 'gold':
        caps += f'<g transform="rotate({rot} {cx} {cy})">' + nest(read(P + 'capsule.svg'), cx - s / 2, cy - s / 2, s, s) + '</g>'
    else:
        r = s * .455
        caps += (f'<g transform="rotate({rot} {cx} {cy})"><circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="#F4F1FF"/><path d="M{cx - r:.1f} {cy} A{r:.1f} {r:.1f} 0 0 1 {cx + r:.1f} {cy}Z" fill="{col}"/>'
                 f'<path d="M{cx - r:.1f} {cy} H{cx + r:.1f}" stroke="#2A1E4A" stroke-opacity=".2" stroke-width="1.4"/><ellipse cx="{cx - r * .42:.1f}" cy="{cy - r * .52:.1f}" rx="{r * .2:.1f}" ry="{r * .12:.1f}" fill="#fff" opacity=".55"/></g>')
body = (f'<rect width="{W}" height="{H}" fill="url(#iabg)"/>{dots}<rect width="{W}" height="{H}" fill="url(#iaglow)"/>'
        + f'<path d="M0 860 Q400 820 800 860 L800 1000 L0 1000Z" fill="url(#iafl)"/>'
        + nest(read(P + 'band.svg'), 0, 34, 400, 50) + nest(read(P + 'band.svg'), 400, 34, 400, 50)
        + f'<ellipse cx="400" cy="866" rx="262" ry="20" fill="#120C38" opacity=".55"/>'
        + nest(read(P + 'machine.svg'), 150, 118, 500, 750) + caps)
open(os.path.join(out, 'inaam-birthday.svg'), 'w').write(wrap(defs, body))
# ── Saamaan (housewarming): the room with the first box open, the cat looking out and the fairy lights on ──
P = 'saamaan-housewarming-001/assets/'
defs = ''
layers = ['room.svg', 'boxb-back.svg', 'boxb-flaps.svg', 'boxb-front.svg', 'boxb-flap.svg', 'cat.svg', 'boxc-front.svg', 'lights-wire.svg', 'lights-glow.svg']
body = ''
for L_ in layers:
    dy = -58 if L_ == 'cat.svg' else 0
    body += nest(read(P + L_), 0, -100 + dy * 2, 800, 1200)
open(os.path.join(out, 'saamaan-housewarming.svg'), 'w').write(wrap(defs, body))
# ── Khilona (baby): the nursery with the rings stacked, the ball on top and the elephant on the rug ──
P = 'khilona-baby-001/assets/'
defs = ''
body = ''
for L_ in ['room.svg', 'ring1.svg', 'ring2.svg', 'ring3.svg', 'ring4.svg', 'ring5.svg', 'ball.svg']:
    body += nest(read(P + L_), 0, -96, 800, 1200)
body += nest(read(P + 'elephant.svg'), 18, -132, 800, 1200)
open(os.path.join(out, 'khilona-baby.svg'), 'w').write(wrap(defs, body))
# ── Havan (puja): the courtyard with the fire lit in the copper kund ──
P = 'havan-puja-001/assets/'
defs = ''
body = ''
for L_ in ['scene.svg', 'glow.svg', 'smoke.svg', 'flame-back.svg', 'flame-mid.svg', 'flame-core.svg', 'kund-front.svg']:
    body += nest(read(P + L_), 0, -56, 800, 1200)
open(os.path.join(out, 'havan-puja.svg'), 'w').write(wrap(defs, body))
# ── Mandap (wedding): the mandap dressed with its marigold strings and its lanterns lit ──
P = 'mandap-wedding-001/assets/'
defs = ''
body = ''
for L_ in ['scene.svg'] + [f'string{n}.svg' for n in range(1, 10)] + ['glow.svg']:
    body += nest(read(P + L_), 0, 0, 800, 1200)
open(os.path.join(out, 'mandap-wedding.svg'), 'w').write(wrap(defs, body))
# ── Tasveer (birthday): the camera with a developed party print lying in front of it ──
P = 'tasveer-birthday-001/assets/'
defs = ''
body = nest(read(P + 'scene.svg'), 0, -60, 800, 1200) + nest(read(P + 'body.svg'), -40, -100, 800, 1200)
body += ('<g transform="rotate(-6 470 620)"><rect x="330" y="430" width="300" height="364" rx="4" fill="#FFFFFF" stroke="#EADBCF" stroke-width="2"/>'
         + nest(read(P + 'photo.svg'), 347, 447, 266, 266)
         + '<path d="M392 750 q28 -16 56 0 t56 0 t56 0" stroke="#2B2B3A" stroke-width="4" fill="none" stroke-linecap="round" opacity=".55"/></g>')
open(os.path.join(out, 'tasveer-birthday.svg'), 'w').write(wrap(defs, body))
# ── Dehleez (housewarming): the front door open, the diyas lit and the guests' shoes outside ──
P = 'dehleez-housewarming-001/assets/'
defs = ''
body = nest(read(P + 'scene.svg'), 0, -200, 800, 1200) + nest(read(P + 'interior.svg'), 0, -200, 800, 1200)
body += '<g transform="translate(248 0) scale(.35 1) translate(-248 0)">' + nest(read(P + 'door.svg'), 0, -200, 800, 1200) + '</g>'
for L_ in ['toran.svg', 'spill.svg', 'flames.svg'] + [f'shoes{n}.svg' for n in range(1, 7)]:
    body += nest(read(P + L_), 0, -200, 800, 1200)
open(os.path.join(out, 'dehleez-housewarming.svg'), 'w').write(wrap(defs, body))
# ── Bulbule (baby): the pastel bathroom, the tub heaped with foam, the duck and bubbles drifting up ──
P = 'bulbule-baby-001/assets/'
defs = ''
body = ''
for L_ in ['room.svg', 'duck.svg', 'foam.svg']:
    body += nest(read(P + L_), 0, -100, 800, 1200)
for (bx, by, bs) in [(120, 360, 92), (250, 250, 64), (420, 300, 118), (560, 200, 72), (640, 380, 54), (330, 120, 44), (470, 470, 40), (180, 520, 36)]:
    body += nest(read(P + 'bubble.svg'), bx, by, bs, bs)
open(os.path.join(out, 'bulbule-baby.svg'), 'w').write(wrap(defs, body))
# ── Tulsi (puja): the courtyard at sunrise, the vrindavan with its plant, the diya lit and water pouring from the lota ──
P = 'tulsi-puja-001/assets/'
defs = ''
body = ''
for L_ in ['sky-warm.svg', 'sun.svg', 'courtyard.svg', 'plant.svg', 'flame.svg', 'arm.svg', 'lota.svg', 'fingers.svg']:
    body += nest(read(P + L_), 0, -110, 800, 1200)
sw = ("<g transform='translate(200 425)' stroke='#D6342A' stroke-width='4.5' fill='none' stroke-linecap='round' stroke-linejoin='round'>"
      "<path d='M0 -22 V22 M-22 0 H22 M0 -22 H16 M22 0 V16 M0 22 H-16 M-22 0 V-16'/></g>"
      + ''.join(f"<circle cx='{200 + dx}' cy='{425 + dy}' r='2.6' fill='#D6342A'/>" for dx, dy in [(-10, -10), (10, -10), (-10, 10), (10, 10)]))
body += nest("<svg xmlns='http://www.w3.org/2000/svg' width='400' height='600' viewBox='0 0 400 600'>" + sw + "</svg>", 0, -110, 800, 1200)
for i in range(7):
    body += f"<ellipse cx='{502 - i * 1.2:.1f}' cy='{150 + i * 26}' rx='3.4' ry='7' fill='#DDF1FF' opacity='.9'/>"
open(os.path.join(out, 'tulsi-puja.svg'), 'w').write(wrap(defs, body))
# Ubaal: the kitchen on the first morning, the fire high, steam rising and the milk spilling over the brass pot (no nameplate)
P = 'ubaal-housewarming-001/assets/'
defs = '<radialGradient id="stm" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFFFFF" stop-opacity=".95"/><stop offset=".6" stop-color="#FFFFFF" stop-opacity=".45"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></radialGradient>'
wall_ = read(P + 'wall.svg')
wall_ = re.sub(r"<rect x='100' y='98'.*?(?=<g transform='translate\(78 262\))", '', wall_, flags=re.S)   # no empty nameplate on the cover
body = nest(wall_, -40, -300, 880, 1320)
for L_ in ['fire-high.svg', 'pot.svg', 'foam.svg', 'spill.svg']:
    body += nest(read(P + L_), -40, -300, 880, 1320)
for (x, y, r) in [(360, 250, 70), (450, 190, 90), (395, 110, 80), (480, 60, 70), (330, 160, 55)]:
    body += f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#stm)"/>'
open(os.path.join(out, 'ubaal-housewarming.svg'), 'w').write(wrap(defs, body))
print('ok')
