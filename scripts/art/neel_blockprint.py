#!/usr/bin/env python3
"""Artwork for the Neel housewarming design (neel-housewarming-001): hand-block-print style, drawn in code.

Everything here is original geometry: an eight-petal rosette, a buti (small sprig), a border band of leaves and dots,
a stamped house for the cover, and an indigo cloth tile for the book's covers. A "stamp" filter (fractal noise that
bites into the edges and the fill) gives each print the slightly broken edge of a wooden block pressed by hand.
Usage: python3 -I scripts/art/neel_blockprint.py      (writes into public/engine/templates/neel-housewarming-001/assets)
"""
import math, os

OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'engine', 'templates', 'neel-housewarming-001', 'assets')
INDIGO, INDIGO_DEEP, CREAM, MADDER, MUSTARD = '#1F2D5A', '#141D3B', '#F4ECDC', '#B4432F', '#D8A23E'


def stamp_filter(fid, seed, bite=.42, scale=1.6, freq=.9, blot=.05):
    """Mostly solid ink with a slightly broken edge and a few pale bites, like a hand-pressed wooden block.
    Fine noise roughens the edge (displacement); coarse noise takes out the odd patch where the block printed light."""
    t = .8 - bite * .12                     # noise above t prints light; steep, so the bites are crisp and few
    return (f'<filter id="{fid}" x="-5%" y="-5%" width="110%" height="110%">'
            f'<feTurbulence type="fractalNoise" baseFrequency="{freq}" numOctaves="2" seed="{seed}" result="n"/>'
            f'<feDisplacementMap in="SourceGraphic" in2="n" scale="{scale}" xChannelSelector="R" yChannelSelector="G" result="d"/>'
            f'<feTurbulence type="fractalNoise" baseFrequency="{blot}" numOctaves="3" seed="{seed + 50}" result="b"/>'
            f'<feColorMatrix in="b" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -24 {24 * t:.2f}" result="a"/>'
            '<feComposite in="d" in2="a" operator="in"/></filter>')


def petal(cx, cy, r_in, r_out, ang, w):
    """One petal: a pointed almond from r_in to r_out along angle ang, half-width w (in radians of spread)."""
    a = math.radians(ang)
    def P(r, da):
        return cx + r * math.cos(a + da), cy + r * math.sin(a + da)
    x0, y0 = P(r_in, 0); x1, y1 = P(r_out, 0)
    lx, ly = P((r_in + r_out) * .55, w); rx, ry = P((r_in + r_out) * .55, -w)
    return f'M{x0:.2f} {y0:.2f}Q{lx:.2f} {ly:.2f} {x1:.2f} {y1:.2f}Q{rx:.2f} {ry:.2f} {x0:.2f} {y0:.2f}Z'


def rosette(cx, cy, R, fill, ring=None):
    """Eight petals, eight small ones between, a ring of dots and a centre: the commonest block-print flower, drawn fresh."""
    d = ''.join(petal(cx, cy, R * .18, R, k * 45, .5) for k in range(8))
    d2 = ''.join(petal(cx, cy, R * .22, R * .6, k * 45 + 22.5, .62) for k in range(8))
    dots = ''.join(f'<circle cx="{cx + R * .86 * math.cos(math.radians(k * 45 + 22.5)):.2f}" cy="{cy + R * .86 * math.sin(math.radians(k * 45 + 22.5)):.2f}" r="{R * .06:.2f}"/>' for k in range(8))
    centre = f'<circle cx="{cx}" cy="{cy}" r="{R * .17:.2f}"/>'
    out = f'<g fill="{fill}"><path d="{d}"/><path d="{d2}" opacity=".85"/>{dots}{centre}</g>'
    if ring:
        out += f'<circle cx="{cx}" cy="{cy}" r="{R * .1:.2f}" fill="{ring}"/>'
    return out


def buti(cx, cy, s, fill):
    """A small sprig: a seed with two leaves."""
    leaf = lambda ang: petal(cx, cy + s * .1, s * .05, s * .62, ang, .55)
    return (f'<g fill="{fill}"><path d="{leaf(-130)}{leaf(-50)}"/>'
            f'<circle cx="{cx}" cy="{cy + s * .28:.2f}" r="{s * .17:.2f}"/></g>')


def write(name, svg):
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, name), 'w').write(svg)
    print(name, len(svg), 'bytes')


def main():
    # 1) the rosette alone (madder red with an indigo heart), for section heads and the RSVP seal
    write('rosette.svg', '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" aria-hidden="true"><defs>' + stamp_filter('s', 11, bite=.4, scale=1.4, blot=.06) +
          f'</defs><g filter="url(#s)">{rosette(60, 60, 54, MADDER, ring=INDIGO)}</g></svg>')

    # 2) indigo cloth: a dabu (resist) print, cream motifs on mottled indigo, half-drop repeat; tiles at 120 px
    T = 120
    cloth = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" width="120" height="120" aria-hidden="true"><defs>',
             stamp_filter('s', 4, bite=.5, scale=1.4, blot=.09),
             '</defs>',
             f'<rect width="{T}" height="{T}" fill="{INDIGO}"/>',
             '<g filter="url(#s)" opacity=".86">']
    for (x, y) in ((0, 0), (T, 0), (0, T), (T, T), (T / 2, T / 2)):
        cloth.append(rosette(x, y, 26, CREAM))
    for (x, y) in ((T / 2, 0), (T / 2, T), (0, T / 2), (T, T / 2)):
        cloth.append(buti(x, y - 4, 14, CREAM))
    cloth.append('</g></svg>')
    write('cloth.svg', ''.join(cloth))

    # 3) border band: leaves along a line, dots between; madder on transparent; repeats every 64 px
    B = 64
    band = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 20" width="64" height="20" aria-hidden="true"><defs>', stamp_filter('s', 7, bite=.4, scale=1.2, blot=.12), '</defs>',
            f'<g filter="url(#s)" fill="{MADDER}"><rect x="0" y="9.2" width="{B}" height="1.6"/>',
            f'<path d="{petal(16, 10, 2, 11, -90, .55)}{petal(16, 10, 2, 11, 90, .55)}{petal(48, 10, 2, 9, -90, .5)}{petal(48, 10, 2, 9, 90, .5)}"/>',
            '<circle cx="32" cy="10" r="2.6"/><circle cx="0" cy="10" r="2.6"/><circle cx="64" cy="10" r="2.6"/></g></svg>']
    write('band.svg', ''.join(band))

    # 4) the stamped house: gabled roof with a kalash, an arched door under a toran, two windows, a step
    house = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 220" aria-hidden="true"><defs>', stamp_filter('s', 21, bite=.45, scale=1.8, blot=.035), '</defs>',
             f'<g filter="url(#s)"><g fill="{INDIGO}">',
             '<path d="M120 22 L214 96 L200 96 L200 188 L40 188 L40 96 L26 96 Z"/>',                         # the house
             '<rect x="22" y="188" width="196" height="12" rx="2"/><rect x="58" y="200" width="124" height="10" rx="2"/>',   # plinth, step
             '</g>',
             f'<g fill="{CREAM}"><path d="M96 188 V136 a24 24 0 0 1 48 0 V188 Z"/>',                               # arched door
             '<rect x="58" y="118" width="26" height="30" rx="3"/><rect x="156" y="118" width="26" height="30" rx="3"/>',   # windows
             '<circle cx="120" cy="78" r="13"/></g>',                                                              # gable round
             f'<g fill="{INDIGO}"><rect x="69.5" y="118" width="3" height="30"/><rect x="58" y="131.5" width="26" height="3"/>',
             '<rect x="167.5" y="118" width="3" height="30"/><rect x="156" y="131.5" width="26" height="3"/></g>',
             rosette(120, 78, 10, MADDER),
             f'<g fill="{MADDER}">' + ''.join(f'<path d="M{92 + k * 8} 112 l4 9 l4 -9 Z"/>' for k in range(7)) + '<rect x="90" y="109" width="60" height="3"/></g>',   # toran
             f'<g fill="{MUSTARD}"><path d="M120 4 c5 4 7 8 7 12 h-14 c0-4 2-8 7-12 Z"/><rect x="111" y="15" width="18" height="5" rx="2"/></g>',              # kalash on the ridge
             '</g></svg>']
    write('house.svg', ''.join(house))


if __name__ == '__main__':
    main()
