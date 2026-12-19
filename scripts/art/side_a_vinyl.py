#!/usr/bin/env python3
"""Side A (side-a-birthday-001) artwork, original, drawn in code. Design studio batch 7, 19 Dec 2026.

A milestone birthday as a long-playing record from the years the birthday star grew up in.
  sleeve.svg   the record sleeve, 800 square: a sunburst rising from the lower left in tangerine, mustard, berry and
               teal, a teal sun with rings, small stars, the pale ring a record wears into a sleeve, worn corners
  record.svg   the disc, 800 square: black vinyl with grooves and the lead-out, a tangerine label with a mustard ring
  arm.svg      the tonearm, 200 x 560: a pivot, a silver tube and the headshell
  star.svg     a small retro starburst for section heads
All shapes are computed here; nothing is traced from anyone's work.
"""
import math, os, random
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'engine', 'templates', 'side-a-birthday-001', 'assets')
CREAM, CREAM_D, TANG, MUST, BERRY, TEAL, TEAL_D, INK = '#F3E4C4', '#E3CFA6', '#E2612C', '#E5A93B', '#A8325E', '#16706D', '#0E4F4D', '#2B1B17'
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
os.makedirs(OUT, exist_ok=True)

def star(cx, cy, r, n=8, inner=.42, fill=MUST, rot=0):
    pts = []
    for i in range(n * 2):
        a = math.radians(rot + i * 180 / n - 90); rr = r if i % 2 == 0 else r * inner
        pts.append(f'{f(cx + rr * math.cos(a))},{f(cy + rr * math.sin(a))}')
    return f'<polygon points="{" ".join(pts)}" fill="{fill}"/>'

# ---- sleeve.svg
S = 800; ox, oy = 0, S   # the burst rises from the lower left corner
cols = [TANG, MUST, BERRY, MUST, TEAL, TANG, MUST, BERRY, TANG, MUST, TEAL, MUST]
rays = ''
n = len(cols); a0, a1 = -92, 2
for i, c in enumerate(cols):
    t0 = math.radians(a0 + (a1 - a0) * i / n); t1 = math.radians(a0 + (a1 - a0) * (i + .62) / n)
    R = 1300
    rays += f'<path d="M{ox} {oy}L{f(ox + R * math.cos(t0))} {f(oy + R * math.sin(t0))}L{f(ox + R * math.cos(t1))} {f(oy + R * math.sin(t1))}Z" fill="{c}"/>'
arcs = ''.join(f'<circle cx="{ox}" cy="{oy}" r="{r}" fill="none" stroke="{CREAM}" stroke-width="{w}"/>' for r, w in ((210, 26), (330, 10), (520, 6)))
sun = (f'<circle cx="600" cy="210" r="132" fill="{TEAL}"/>' + ''.join(f'<circle cx="600" cy="210" r="{r}" fill="none" stroke="{CREAM}" stroke-width="5" stroke-opacity=".9"/>' for r in (100, 70, 40))
       + f'<circle cx="600" cy="210" r="16" fill="{MUST}"/>')
random.seed(5)
stars = ''.join(star(x, y, r, fill=c, rot=random.uniform(0, 45)) for x, y, r, c in ((430, 110, 22, MUST), (735, 395, 16, BERRY), (470, 330, 12, TEAL), (300, 70, 10, TANG), (760, 70, 12, MUST)))
band = f'<rect x="0" y="560" width="{S}" height="240" fill="{CREAM}"/><rect x="0" y="560" width="{S}" height="10" fill="{TEAL}"/><rect x="0" y="578" width="{S}" height="4" fill="{TANG}"/>'
wear = f'<circle cx="400" cy="400" r="372" fill="none" stroke="#fff" stroke-opacity=".16" stroke-width="16"/><circle cx="400" cy="400" r="132" fill="none" stroke="#fff" stroke-opacity=".1" stroke-width="8"/>'
grain = ''.join(f'<rect x="0" y="{y}" width="{S}" height="1" fill="#000" fill-opacity=".035"/>' for y in range(0, S, 3))
sleeve = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{S}" height="{S}">'
          f'<defs><radialGradient id="v" cx="50%" cy="45%" r="75%"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#3A2410" stop-opacity=".35"/></radialGradient></defs>'
          f'<rect width="{S}" height="{S}" fill="{CREAM}"/>{rays}{arcs}{sun}{stars}{band}{wear}{grain}<rect width="{S}" height="{S}" fill="url(#v)"/>'
          f'<rect x="3" y="3" width="{S - 6}" height="{S - 6}" fill="none" stroke="#3A2410" stroke-opacity=".25" stroke-width="6"/></svg>')
open(os.path.join(OUT, 'sleeve.svg'), 'w').write(sleeve)

# ---- record.svg
C = 400
grooves = ''
random.seed(9)
r = 150
while r < 384:
    grooves += f'<circle cx="{C}" cy="{C}" r="{f(r)}" fill="none" stroke="#fff" stroke-opacity="{f(random.uniform(.03, .09))}" stroke-width="{f(random.uniform(.6, 1.4))}"/>'
    r += random.uniform(2.4, 4.2)
tracks = ''.join(f'<circle cx="{C}" cy="{C}" r="{rr}" fill="none" stroke="#000" stroke-width="5"/>' for rr in (215, 268, 322))   # gaps between tracks
label = (f'<circle cx="{C}" cy="{C}" r="132" fill="{TANG}"/><circle cx="{C}" cy="{C}" r="118" fill="none" stroke="{MUST}" stroke-width="6"/>'
         f'<circle cx="{C}" cy="{C}" r="104" fill="none" stroke="{CREAM}" stroke-opacity=".6" stroke-width="1.5"/>'
         + ''.join(star(C + 82 * math.cos(math.radians(a)), C + 82 * math.sin(math.radians(a)), 7, fill=CREAM) for a in (200, 340)) +
         f'<circle cx="{C}" cy="{C}" r="11" fill="#1A1210"/><circle cx="{C}" cy="{C}" r="11" fill="none" stroke="{CREAM}" stroke-opacity=".5" stroke-width="2"/>')
record = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800" width="800" height="800">'
          f'<defs><radialGradient id="d" cx="50%" cy="50%" r="50%"><stop offset=".3" stop-color="#1D1D1F"/><stop offset=".97" stop-color="#121213"/><stop offset="1" stop-color="#2A2A2C"/></radialGradient></defs>'
          f'<circle cx="{C}" cy="{C}" r="396" fill="url(#d)"/>{grooves}{tracks}'
          f'<circle cx="{C}" cy="{C}" r="392" fill="none" stroke="#3A3A3C" stroke-width="3"/>{label}</svg>')
open(os.path.join(OUT, 'record.svg'), 'w').write(record)

# ---- arm.svg, 200 x 560: pivot at (100, 90); the arm runs down to the headshell at the bottom left
arm = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 560" width="200" height="560">'
       f'<defs><linearGradient id="m" x1="0" x2="1"><stop offset="0" stop-color="#8E959C"/><stop offset=".45" stop-color="#F2F4F6"/><stop offset="1" stop-color="#7C838A"/></linearGradient></defs>'
       f'<circle cx="100" cy="90" r="62" fill="#1E2224"/><circle cx="100" cy="90" r="46" fill="url(#m)"/><circle cx="100" cy="90" r="18" fill="#2B3033"/>'
       f'<rect x="88" y="10" width="24" height="44" rx="6" fill="#3A4044"/>'
       f'<path d="M100 96 L100 400 Q100 440 76 470" fill="none" stroke="#5E656B" stroke-width="16" stroke-linecap="round"/>'
       f'<path d="M100 96 L100 400 Q100 440 76 470" fill="none" stroke="url(#m)" stroke-width="10" stroke-linecap="round"/>'
       f'<g transform="rotate(32 72 490)"><rect x="50" y="460" width="44" height="66" rx="6" fill="#2B3033"/><rect x="56" y="466" width="32" height="20" rx="3" fill="{TANG}"/>'
       f'<rect x="68" y="524" width="8" height="14" fill="#C9CED2"/></g></svg>')
open(os.path.join(OUT, 'arm.svg'), 'w').write(arm)

open(os.path.join(OUT, 'star.svg'), 'w').write(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">{star(50, 50, 48, n=12, inner=.5, fill=TANG)}{star(50, 50, 26, n=8, inner=.45, fill=MUST, rot=22)}<circle cx="50" cy="50" r="7" fill="{TEAL}"/></svg>')
print('ok')
