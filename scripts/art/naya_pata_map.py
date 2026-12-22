"""Naya Pata (naya-pata-housewarming-001): original artwork for a housewarming told as a new address on a hand-drawn
city map. A folded paper map with blocks, roads, a river with a bridge, a park, a temple, a school, a market and a
compass; a little moving truck at the old place. Tapped, the truck drives to the new home along the roads, leaving a
dotted trail, and a red pin with a house in it drops on the new address. Drawn from scratch for NYOTLY.
Writes SVGs to public/engine/templates/naya-pata-housewarming-001/assets/.

Every stage layer is 400 x 600 and drawn in its final place. Roads run along y 130, 260, 390 and x 80, 210, 320. The
route goes (40, 390) → (210, 390) → (210, 260) → (320, 260) → (320, 150); the pin's point is on (320, 150). The truck is
drawn at the start, facing right, centred on (40, 390). The address card in code sits at x 50..350, y 440..560."""
import math, os, random
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'engine', 'templates', 'naya-pata-housewarming-001', 'assets')
os.makedirs(OUT, exist_ok=True)
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
def svg(w, h, body, defs=''):
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}'><defs>{defs}</defs>{body}</svg>"
def stage(body, defs=''): return svg(400, 600, body, defs)
def save(name, s): open(os.path.join(OUT, name), 'w').write(s); print(name, len(s))

PAPER, PAPER_D, BLOCK, BLOCK2, PARK, PARK_D, RIVER, ROAD, ROAD_E, INK, CORAL, CORAL_D, MUST = '#FBF4E4', '#EADBBE', '#F2E3C7', '#EFD6C4', '#CFE3B9', '#7FA66A', '#9CCBDC', '#FFFFFF', '#D8C7A6', '#3A3346', '#E4573D', '#A8341F', '#E9B949'
HR, VR = (130, 260, 390), (80, 210, 320)

def tree(x, y, r=7):
    return f"<circle cx='{f(x + 1.5)}' cy='{f(y + 2)}' r='{r}' fill='#4E7A40' fill-opacity='.35'/><circle cx='{f(x)}' cy='{f(y)}' r='{r}' fill='{PARK_D}'/><circle cx='{f(x - r * .3)}' cy='{f(y - r * .3)}' r='{f(r * .45)}' fill='#A6C98E'/>"

def building(x, y, w, h, c, roof=None):
    x, y, w, h = (round(v, 1) for v in (x, y, w, h))
    o = f"<rect x='{x + 2}' y='{y + 3}' width='{w}' height='{h}' rx='2' fill='#C9B48E' fill-opacity='.6'/><rect x='{x}' y='{y}' width='{w}' height='{h}' rx='2' fill='{c}' stroke='#CDB792' stroke-width='.8'/>"
    if roof: o += f"<rect x='{x + 3}' y='{y + 3}' width='{w - 6}' height='{h - 6}' rx='1' fill='none' stroke='{roof}' stroke-width='.8' stroke-opacity='.7'/>"
    return o

def mapbase():
    d = ("<radialGradient id='pv' cx='.5' cy='.45' r='.75'><stop offset='.6' stop-color='#000000' stop-opacity='0'/><stop offset='1' stop-color='#6B4A1E' stop-opacity='.16'/></radialGradient>"
         "<pattern id='grain' width='6' height='6' patternUnits='userSpaceOnUse'><circle cx='1' cy='1' r='.5' fill='#C9B48E' opacity='.25'/></pattern>")
    o = [f"<rect width='400' height='600' fill='{PAPER}'/><rect width='400' height='600' fill='url(#grain)'/>"]
    rnd = random.Random(7)
    # blocks between the roads, each filled with little buildings
    xs = [0] + list(VR) + [400]; ys = [0] + list(HR) + [600]
    for i in range(len(xs) - 1):
        for j in range(len(ys) - 1):
            x0, x1, y0, y1 = xs[i] + 12, xs[i + 1] - 12, ys[j] + 12, ys[j + 1] - 12
            if x1 - x0 < 20 or y1 - y0 < 20: continue
            key = (i, j)
            if key == (1, 1):   # the park, with a pond and trees
                o.append(f"<rect x='{x0}' y='{y0}' width='{x1 - x0}' height='{y1 - y0}' rx='8' fill='{PARK}'/>")
                o.append(f"<ellipse cx='{(x0 + x1) / 2 + 8}' cy='{(y0 + y1) / 2 + 6}' rx='22' ry='12' fill='{RIVER}'/>")
                for _ in range(9):
                    tx, ty = rnd.uniform(x0 + 10, x1 - 10), rnd.uniform(y0 + 10, y1 - 10)
                    if abs(tx - (x0 + x1) / 2 - 8) > 26 or abs(ty - (y0 + y1) / 2 - 6) > 16: o.append(tree(tx, ty, rnd.uniform(6, 9)))
                o.append(f"<path d='M{x0 + 8} {y1 - 10} Q{(x0 + x1) / 2} {y0 + 20} {x1 - 8} {y0 + 12}' stroke='#E9D9B4' stroke-width='3' fill='none' stroke-dasharray='1 4' stroke-linecap='round'/>")
                continue
            o.append(f"<rect x='{x0}' y='{y0}' width='{x1 - x0}' height='{y1 - y0}' rx='5' fill='{BLOCK if (i + j) % 2 else BLOCK2}'/>")
            bx = x0 + 5
            while bx < x1 - 16:
                w = rnd.uniform(14, 28); w = min(w, x1 - 5 - bx)
                h = rnd.uniform(14, min(30, (y1 - y0) / 2 - 6))
                o.append(building(bx, y0 + 5, w, h, rnd.choice(['#FFFFFF', '#FBEFD8', '#F6E2CF']), '#D8C3A0'))
                if y1 - y0 > 60: o.append(building(bx, y1 - 5 - h, w, h, rnd.choice(['#FFFFFF', '#FBEFD8', '#F6E2CF']), '#D8C3A0'))
                bx += w + 4
    # the river across the top-left with a bridge where the road crosses it
    o.append(f"<path d='M-10 40 C60 70 120 20 190 50 S300 70 410 30' stroke='{RIVER}' stroke-width='26' fill='none'/>")
    o.append(f"<path d='M-10 40 C60 70 120 20 190 50 S300 70 410 30' stroke='#C4E1EA' stroke-width='2' fill='none' stroke-dasharray='8 10' transform='translate(0 -4)'/>")
    # roads, with a pale edge and a dashed middle line
    for y in HR:
        o.append(f"<path d='M0 {y} H400' stroke='{ROAD_E}' stroke-width='16'/><path d='M0 {y} H400' stroke='{ROAD}' stroke-width='13'/><path d='M0 {y} H400' stroke='#E5D7BA' stroke-width='1' stroke-dasharray='5 6'/>")
    for x in VR:
        o.append(f"<path d='M{x} 0 V600' stroke='{ROAD_E}' stroke-width='16'/><path d='M{x} 0 V600' stroke='{ROAD}' stroke-width='13'/><path d='M{x} 0 V600' stroke='#E5D7BA' stroke-width='1' stroke-dasharray='5 6'/>")
    for x in VR:   # little bridges over the river
        yy = 40 + 12 * math.sin(x / 60)
        o.append(f"<rect x='{x - 9}' y='{f(yy - 14)}' width='18' height='28' fill='{ROAD}' stroke='#B9A47E' stroke-width='1.4'/>")
    # landmarks: a temple, a school with a flag, a market with awnings
    tx, ty = 268, 196
    o.append(f"<rect x='{tx - 14}' y='{ty - 2}' width='28' height='20' fill='#F6C9A0' stroke='#C9895A' stroke-width='1'/><path d='M{tx - 10} {ty - 2} Q{tx} {ty - 26} {tx + 10} {ty - 2}Z' fill='#F29A1D'/><path d='M{tx} {ty - 26} v-8' stroke='{CORAL_D}' stroke-width='1.4'/><path d='M{tx} {ty - 34} l8 3 l-8 3Z' fill='{CORAL}'/>")
    sx, sy = 140, 320
    o.append(f"<rect x='{sx - 24}' y='{sy - 14}' width='48' height='28' fill='#D7E6F2' stroke='#7FA0BD' stroke-width='1'/><path d='M{sx - 20} {sy - 6} H{sx + 20} M{sx - 20} {sy + 4} H{sx + 20}' stroke='#7FA0BD' stroke-width='.8'/><path d='M{sx + 18} {sy - 14} V{sy - 30}' stroke='{INK}' stroke-width='1.2'/><path d='M{sx + 18} {sy - 30} h10 v6 h-10Z' fill='{MUST}'/>")
    mx, my = 362, 330
    for k in range(3):
        o.append(f"<rect x='{mx - 26 + k * 18}' y='{my - 6}' width='16' height='14' fill='#FFFFFF' stroke='#CDB792' stroke-width='.8'/><path d='M{mx - 26 + k * 18} {my - 6} l4 -7 h8 l4 7Z' fill='{[CORAL, MUST, PARK_D][k]}'/>")
    # the compass rose
    cx, cy = 372, 574
    o.append(f"<circle cx='{cx}' cy='{cy}' r='20' fill='{PAPER}' stroke='{INK}' stroke-width='1'/><path d='M{cx} {cy - 18} L{cx + 5} {cy} L{cx} {cy + 18} L{cx - 5} {cy}Z' fill='{INK}'/><path d='M{cx} {cy - 18} L{cx + 5} {cy} L{cx - 5} {cy}Z' fill='{CORAL}'/>")
    # the old place: a grey ring where the truck starts
    o.append(f"<circle cx='40' cy='390' r='13' fill='none' stroke='#9A8F86' stroke-width='2' stroke-dasharray='3 3'/>")
    # paper folds
    for x in (133, 267): o.append(f"<path d='M{x} 0 V600' stroke='#000000' stroke-width='2' stroke-opacity='.05'/><path d='M{x + 2} 0 V600' stroke='#FFFFFF' stroke-width='1.5' stroke-opacity='.5'/>")
    for y in (200, 400): o.append(f"<path d='M0 {y} H400' stroke='#000000' stroke-width='2' stroke-opacity='.05'/><path d='M0 {y + 2} H400' stroke='#FFFFFF' stroke-width='1.5' stroke-opacity='.5'/>")
    o.append("<rect width='400' height='600' fill='url(#pv)'/>")
    return stage(''.join(o), d)

def truck():   # a little moving truck from above, facing right, centred on (40, 390)
    x, y = 40, 390
    return stage(f"<g transform='translate({x} {y}) scale(1.3)'><rect x='-15' y='-8' width='34' height='18' rx='3' fill='#000000' opacity='.25' transform='translate(2 2)'/>"
                 f"<rect x='-15' y='-9' width='22' height='18' rx='2' fill='{MUST}' stroke='#B8862B' stroke-width='1'/>"
                 f"<path d='M-12 -5 h16 M-12 0 h16 M-12 5 h16' stroke='#C9962E' stroke-width='.8'/>"
                 f"<rect x='8' y='-8' width='11' height='16' rx='3' fill='{CORAL}' stroke='{CORAL_D}' stroke-width='1'/><rect x='14' y='-6' width='4' height='12' rx='1' fill='#BFE3F2'/>"
                 f"<rect x='-11' y='-11' width='6' height='3' rx='1' fill='{INK}'/><rect x='9' y='-11' width='6' height='3' rx='1' fill='{INK}'/><rect x='-11' y='8' width='6' height='3' rx='1' fill='{INK}'/><rect x='9' y='8' width='6' height='3' rx='1' fill='{INK}'/></g>")

def pin():   # the red pin with a little house in it, its point on (320, 150)
    x, y = 320, 150
    return stage(f"<ellipse cx='{x}' cy='{y + 2}' rx='12' ry='4' fill='#000000' opacity='.25'/>"
                 f"<path d='M{x} {y} C{x - 6} {y - 18} {x - 26} {y - 30} {x - 26} {y - 52} A26 26 0 1 1 {x + 26} {y - 52} C{x + 26} {y - 30} {x + 6} {y - 18} {x} {y}Z' fill='{CORAL}' stroke='{CORAL_D}' stroke-width='1.6'/>"
                 f"<circle cx='{x}' cy='{y - 54}' r='17' fill='#FFFFFF'/>"
                 f"<path d='M{x - 10} {y - 52} L{x} {y - 62} L{x + 10} {y - 52} V{y - 43} H{x - 10}Z' fill='{CORAL}'/><rect x='{x - 3}' y='{y - 50}' width='6' height='7' fill='#FFFFFF'/>"
                 f"<ellipse cx='{x - 12}' cy='{y - 64}' rx='6' ry='3' fill='#FFFFFF' opacity='.4' transform='rotate(-30 {x - 12} {y - 64})'/>")

def card():   # the address card laid on the map (x 50..350, y 440..560), lettered in code
    return stage("<rect x='65' y='446' width='280' height='120' rx='10' fill='#6B4A1E' opacity='.22'/>"
                 f"<rect x='60' y='440' width='280' height='120' rx='10' fill='#FFFFFF'/><rect x='60' y='440' width='280' height='10' rx='5' fill='{CORAL}'/>"
                 f"<rect x='68' y='456' width='264' height='96' rx='6' fill='none' stroke='#EADBBE' stroke-width='1.2' stroke-dasharray='4 4'/>")

def band():   # page divider: a dotted route between two pins (240 x 36)
    def p(x, c): return f"<path d='M{x} 30 C{x - 3} 22 {x - 10} 18 {x - 10} 12 A10 10 0 1 1 {x + 10} 12 C{x + 10} 18 {x + 3} 22 {x} 30Z' fill='{c}'/><circle cx='{x}' cy='12' r='4' fill='#FFFFFF'/>"
    dots = ''.join(f"<circle cx='{x}' cy='{f(24 - 8 * math.sin((x - 30) / 180 * math.pi))}' r='1.8' fill='{CORAL}'/>" for x in range(36, 206, 9))
    return svg(240, 36, dots + p(22, '#9A8F86') + p(218, CORAL))

def emblem():   # a corner of the map with the pin on the new home (cover and closing), 240 x 240
    m = mapbase(); defs = m[m.index('<defs>') + 6:m.index('</defs>')]
    body = m[m.index('</defs>') + 7:-6] + pin()[pin().index('</defs>') + 7:-6]
    dots = ''.join(f"<circle cx='{f(x)}' cy='{f(y)}' r='2.4' fill='{CORAL}'/>" for x, y in route_dots())
    return svg(240, 240, f"<rect x='4' y='4' width='232' height='232' rx='18' fill='{PAPER}'/><svg x='10' y='10' width='220' height='220' viewBox='170 60 220 220'>{body}{dots}</svg>"
               f"<rect x='4' y='4' width='232' height='232' rx='18' fill='none' stroke='{INK}' stroke-width='3'/><rect x='10' y='10' width='220' height='220' rx='13' fill='none' stroke='{CORAL}' stroke-width='1.4' stroke-dasharray='3 4'/>", defs)

ROUTE = [(40, 390), (210, 390), (210, 260), (320, 260), (320, 150)]
def route_dots(step=13):
    pts = []
    for (x0, y0), (x1, y1) in zip(ROUTE, ROUTE[1:]):
        L = math.hypot(x1 - x0, y1 - y0); n = int(L // step)
        for k in range(n): pts.append((x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n))
    return pts[1:]

save('map.svg', mapbase()); save('truck.svg', truck()); save('pin.svg', pin()); save('card.svg', card())
save('band.svg', band()); save('emblem.svg', emblem())
print('route dots', len(route_dots()))
