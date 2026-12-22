"""Kalire (kalire-wedding-001): original artwork for a Punjabi wedding told through the chooda ceremony. The bride's
maternal uncles give her the chooda, a set of red and ivory bangles, and her friends tie golden kaleere to it; she
shakes them over the heads of the unmarried girls, and whoever a piece falls on is said to marry next. Here a band of
red and ivory bangles runs across the top of a maroon phulkari, three golden kaleere hang from it, and one little
gold leaf hangs loose at the bottom of the middle one. Tapped, the kaleere swing and the leaf falls onto a card: it
fell on you. Drawn from scratch for NYOTLY. Writes SVGs to public/engine/templates/kalire-wedding-001/assets/.

Every stage layer is 400 x 600 and drawn in its final place. The kaleere hang from (96, 78), (200, 78) and (304, 78),
each swinging about that point; the middle one is longest. The loose leaf hangs from the middle kalira with its centre
on (200, 352) and falls to (200, 468) on the card, which the code sits at x 40..360, y 440..572."""
import math, os, random
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'engine', 'templates', 'kalire-wedding-001', 'assets')
os.makedirs(OUT, exist_ok=True)
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
def svg(w, h, body, defs='', vb=None):
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='{vb or f'0 0 {w} {h}'}'><defs>{defs}</defs>{body}</svg>"
def stage(body, defs=''): return svg(400, 600, body, defs)
def save(name, s): open(os.path.join(OUT, name), 'w').write(s); print(name, len(s))

MAROON, MAROON_D, PINK, ORANGE, YELLOW, GOLD, GOLD_D, GOLD_L, RED, RED_D, IVORY, IVORY_D, PEARL = '#5E0F24', '#3D0816', '#E8457A', '#F2862E', '#F6C543', '#D9A63A', '#8C6418', '#FBE39A', '#B4142C', '#7C0B1C', '#F6ECD9', '#CBB89A', '#FFF8EC'
HANGS = [(96, 78, 210), (200, 78, 262), (304, 78, 210)]   # point, length to the tips
LEAF = (200, 352)
GD = (f"<linearGradient id='gd' x1='0' y1='0' x2='1' y2='0'><stop offset='0' stop-color='{GOLD_D}'/><stop offset='.32' stop-color='{GOLD_L}'/>"
      f"<stop offset='.55' stop-color='{GOLD}'/><stop offset='1' stop-color='{GOLD_D}'/></linearGradient>"
      f"<radialGradient id='gb' cx='.35' cy='.3' r='.7'><stop offset='0' stop-color='{GOLD_L}'/><stop offset='.6' stop-color='{GOLD}'/><stop offset='1' stop-color='{GOLD_D}'/></radialGradient>")

def bg():
    # phulkari: a lattice of satin-stitch diamonds, each filled with fine parallel stitches, as one repeating tile
    def dia(cx, cy, c, s=22):
        o = [f"<path d='M{cx} {cy - s} L{cx + s} {cy} L{cx} {cy + s} L{cx - s} {cy} Z' fill='{c}' fill-opacity='.2'/>"]
        o += [f"<path d='M{f(cx - s * (1 - abs(k / 5)))} {f(cy + s * k / 5)} H{f(cx + s * (1 - abs(k / 5)))}' stroke='{c}' stroke-width='1.6' stroke-opacity='.55'/>" for k in range(-4, 5)]
        o.append(f"<path d='M{cx} {cy - 8} L{cx + 8} {cy} L{cx} {cy + 8} L{cx - 8} {cy} Z' fill='{MAROON}' fill-opacity='.85'/><circle cx='{cx}' cy='{cy}' r='2' fill='{c}'/>")
        return ''.join(o)
    tile = ''.join(dia(cx, cy, c) for (cx, cy, c) in [(0, 0, ORANGE), (104, 0, ORANGE), (52, 0, YELLOW), (26, 42, PINK), (78, 42, ORANGE),
                                                    (0, 84, YELLOW), (52, 84, PINK), (104, 84, YELLOW)])
    d = (f"<pattern id='ph' width='104' height='84' patternUnits='userSpaceOnUse' x='0' y='0'>{tile}</pattern>"
         f"<radialGradient id='v' cx='.5' cy='.4' r='.8'><stop offset='.5' stop-color='#000000' stop-opacity='0'/><stop offset='1' stop-color='#1E0007' stop-opacity='.55'/></radialGradient>")
    return stage(f"<rect width='400' height='600' fill='{MAROON}'/><rect width='400' height='600' fill='url(#ph)'/><rect width='400' height='600' fill='url(#v)'/>", d)

def chooda():
    # the band of bangles across the top: seen from the side, ring after ring of red and ivory
    d = (f"<linearGradient id='rr' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{RED_D}'/><stop offset='.35' stop-color='#E0364F'/><stop offset='.6' stop-color='{RED}'/><stop offset='1' stop-color='{RED_D}'/></linearGradient>"
         f"<linearGradient id='ii' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{IVORY_D}'/><stop offset='.35' stop-color='#FFFFFF'/><stop offset='.6' stop-color='{IVORY}'/><stop offset='1' stop-color='{IVORY_D}'/></linearGradient>" + GD)
    o = [f"<rect x='-4' y='28' width='408' height='50' rx='6' fill='#000000' fill-opacity='.35' transform='translate(0 5)'/>"]
    x = -6; k = 0
    while x < 406:
        w = 9 if k % 7 != 3 else 6
        fill = 'url(#rr)' if k % 7 not in (3, 5) else ('url(#gd)' if k % 7 == 3 else 'url(#ii)')
        o.append(f"<rect x='{f(x)}' y='26' width='{w}' height='52' rx='{w / 2}' fill='{fill}'/>")
        if fill == 'url(#rr)' and k % 3 == 0:
            o.append(f"<path d='M{f(x + w / 2)} 34 v36' stroke='{GOLD_L}' stroke-width='.8' stroke-dasharray='1.5 3' stroke-opacity='.8'/>")
        x += w + .6; k += 1
    for (hx, hy, _) in HANGS:   # the hooks where each kalira is tied on
        o.append(f"<circle cx='{hx}' cy='{hy - 2}' r='6' fill='none' stroke='url(#gd)' stroke-width='3'/>")
    return stage(''.join(o), d)

def leaf_path(x, y, s=1.0, rot=0):
    return (f"<g transform='translate({f(x)} {f(y)}) rotate({f(rot)}) scale({s})'>"
            f"<path d='M0 -3 C8 2 9 14 0 22 C-9 14 -8 2 0 -3 Z' fill='url(#gd)'/>"
            f"<path d='M0 0 V19 M0 8 L4 5 M0 13 L-4 10' stroke='{GOLD_D}' stroke-width='.7' fill='none'/><circle cx='0' cy='-4' r='2' fill='url(#gb)'/></g>")

def kalira(px, py, L, seed, loose=False):
    rnd = random.Random(seed)
    o = [f"<path d='M{px} {py} V{py + 18}' stroke='url(#gd)' stroke-width='2.4'/>"]
    # the dome: a chhatri of embossed gold rings with a pearl fringe
    top, dw, dh = py + 16, 40, 46
    o.append(f"<path d='M{px} {top} C{px + 6} {top + 6} {px + dw * .55} {top + dh * .4} {px + dw} {top + dh} L{px - dw} {top + dh} C{px - dw * .55} {top + dh * .4} {px - 6} {top + 6} {px} {top} Z' fill='url(#gd)'/>")
    for k in range(1, 5):
        t = k / 5; yy = top + dh * t; ww = dw * (t ** .8)
        o.append(f"<path d='M{f(px - ww)} {f(yy)} Q{px} {f(yy + 5 * t)} {f(px + ww)} {f(yy)}' stroke='{GOLD_D}' stroke-width='1' fill='none' stroke-opacity='.8'/>")
        for m in range(-k * 2, k * 2 + 1, 2):
            o.append(f"<circle cx='{f(px + ww * m / (k * 2 + .5))}' cy='{f(yy + 2.5 * t - 2)}' r='1' fill='{GOLD_L}'/>")
    o.append(f"<circle cx='{px}' cy='{top + 2}' r='5' fill='url(#gb)'/><path d='M{px - dw} {top + dh} Q{px} {top + dh + 9} {px + dw} {top + dh}' stroke='{GOLD_D}' stroke-width='2.4' fill='none'/>")
    for m in range(13):
        x = px - dw + m * (2 * dw / 12)
        o.append(f"<circle cx='{f(x)}' cy='{f(top + dh + 3 + 3 * (1 - ((x - px) / dw) ** 2))}' r='2.3' fill='{PEARL}' stroke='{IVORY_D}' stroke-width='.5'/>")
    # the dangling strings: chains with leaves, bells, cowries and coloured beads, ending in tassels
    base = top + dh + 6
    n = 9
    for s in range(n):
        x0 = px - dw * .85 + s * (2 * dw * .85 / (n - 1))
        ln = (L - (base - py)) * (.62 + .38 * math.sin(math.pi * s / (n - 1))) * rnd.uniform(.92, 1.02)
        x1 = x0 + (x0 - px) * .12
        o.append(f"<path d='M{f(x0)} {f(base)} L{f(x1)} {f(base + ln)}' stroke='{GOLD}' stroke-width='1' stroke-dasharray='2 1'/>")
        k = 0; yy = base + 10
        while yy < base + ln - 8:
            xx = x0 + (x1 - x0) * (yy - base) / ln
            kind = (s + k) % 4
            if kind == 0: o.append(leaf_path(xx, yy, .5, rnd.uniform(-8, 8)))
            elif kind == 1: o.append(f"<circle cx='{f(xx)}' cy='{f(yy + 3)}' r='2.6' fill='{rnd.choice([PINK, '#2FA56A', RED, '#3A6FD8'])}'/>")
            elif kind == 2: o.append(f"<path d='M{f(xx - 3)} {f(yy + 6)} Q{f(xx)} {f(yy - 2)} {f(xx + 3)} {f(yy + 6)} Z' fill='url(#gb)'/><circle cx='{f(xx)}' cy='{f(yy + 6.5)}' r='1' fill='{GOLD_D}'/>")
            else: o.append(f"<ellipse cx='{f(xx)}' cy='{f(yy + 3)}' rx='2.4' ry='3.6' fill='{IVORY}' stroke='{IVORY_D}' stroke-width='.5'/><path d='M{f(xx)} {f(yy + 1)} v4' stroke='{IVORY_D}' stroke-width='.6'/>")
            yy += 13 + rnd.uniform(-2, 3); k += 1
        tx, ty = x1, base + ln
        if not (loose and s == n // 2):
            o.append(f"<path d='M{f(tx)} {f(ty - 3)} l-3 9 h6 z' fill='{rnd.choice([RED, PINK, ORANGE])}'/><circle cx='{f(tx)}' cy='{f(ty - 3)}' r='2' fill='url(#gb)'/>")
    return ''.join(o)

def kalire_layers():
    out = {}
    for i, (px, py, L) in enumerate(HANGS):
        out[i] = stage(kalira(px, py, L, 10 + i, loose=(i == 1)), GD)
    return out

def leaf():
    # the loose leaf, larger: a pipal leaf of gold with a bell, hanging by a ring from the middle kalira
    x, y = LEAF
    body = (f"<circle cx='{x}' cy='{y - 18}' r='3.4' fill='none' stroke='url(#gd)' stroke-width='1.6'/>"
            f"<g transform='translate({x} {y - 14}) scale(1.6)'><path d='M0 0 C10 6 12 18 0 30 C-12 18 -10 6 0 0 Z' fill='url(#gd)' stroke='{GOLD_D}' stroke-width='.6'/>"
            f"<path d='M0 3 V27 M0 10 L5 7 M0 16 L-5 12 M0 21 L4 18' stroke='{GOLD_D}' stroke-width='.7' fill='none'/>"
            f"<path d='M-1.5 6 C-6 10 -7 15 -4 20' stroke='{GOLD_L}' stroke-width='1' fill='none' stroke-opacity='.9'/></g>")
    return stage(body, GD)

def band():
    o = [f"<path d='M10 6 H230' stroke='{RED}' stroke-width='5'/><path d='M10 6 H230' stroke='{GOLD}' stroke-width='1' stroke-dasharray='2 4'/>"]
    for i, x in enumerate((70, 120, 170)):
        o.append(f"<path d='M{x} 6 V10' stroke='{GOLD}' stroke-width='1.2'/><g transform='translate({x} 9) scale(.38)'>" + kalira(0, 0, 60, 40 + i).replace("stroke-dasharray='2 1'", "") + "</g>")
    return svg(240, 40, ''.join(o), GD)

def emblem():
    body = (f"<circle cx='200' cy='200' r='118' fill='{MAROON}'/><circle cx='200' cy='200' r='110' fill='none' stroke='{GOLD}' stroke-width='2' stroke-dasharray='3 4'/>"
            f"<clipPath id='ec'><circle cx='200' cy='200' r='108'/></clipPath>"
            f"<g clip-path='url(#ec)'><g transform='translate(200 128) scale(.82) translate(-200 -52)'>" + chooda().split('</defs>', 1)[1].rsplit('</svg>', 1)[0]
            + ''.join(kalira(px, py, L * .8, 10 + i) for i, (px, py, L) in enumerate(HANGS)) + "</g></g>")
    d = chooda().split('<defs>', 1)[1].split('</defs>', 1)[0]
    return svg(240, 240, body, d, '80 80 240 240')

save('bg.svg', bg())
save('chooda.svg', chooda())
for i, s in kalire_layers().items(): save(f'kalira-{"lcr"[i]}.svg', s)
save('leaf.svg', leaf())
save('band.svg', band())
save('emblem.svg', emblem())
