"""Gathri (gathri-birthday-001): original artwork for a birthday told as a gift bundle. A square of red bandhani cloth,
its four corners folded in and knotted in the middle, sits on a woven dhurrie. Untied, the corners fall open one by one
and inside lie a birthday card (the name goes on in code), marigolds, a wooden lattu and a few toffees.
Drawn from scratch for NYOTLY. Writes SVGs to public/engine/templates/gathri-birthday-001/assets/.

Every stage layer is 400 x 600 and drawn in its final place. Folded, the bundle is the square x 100..300, y 200..400;
open, the cloth is the diamond with corners (200, 100), (400, 300), (200, 500), (0, 300). Each folded flap turns open
about its own edge of the square (top y 200, right x 300, bottom y 400, left x 100). The card is x 112..288, y 236..344."""
import math, os, random
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'engine', 'templates', 'gathri-birthday-001', 'assets')
os.makedirs(OUT, exist_ok=True)
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
def svg(w, h, body, defs=''):
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}'><defs>{defs}</defs>{body}</svg>"
def stage(body, defs=''): return svg(400, 600, body, defs)
def save(name, s): open(os.path.join(OUT, name), 'w').write(s); print(name, len(s))

RED, RED_D, RED_U, YEL, YEL_D, DOT, INDIGO, INDIGO_D, CREAM, MARI, LEAF, WOOD = '#C8102E', '#8E0A20', '#D9455B', '#F6C21C', '#C9960E', '#FFF4E0', '#2F3E73', '#1E2A52', '#FFF7EA', '#F29A1D', '#3E7A34', '#B8753A'
CX, CY = 200, 300

def bandhani(pid, base, dot):   # the tie-dye dots: little rings of white with a coloured eye, in clusters of four
    cell = 20
    return (f"<pattern id='{pid}' width='{cell}' height='{cell}' patternUnits='userSpaceOnUse' patternTransform='rotate(45 200 300)'>"
            f"<rect width='{cell}' height='{cell}' fill='{base}'/>"
            + ''.join(f"<circle cx='{x}' cy='{y}' r='2.1' fill='{dot}'/><circle cx='{x}' cy='{y}' r='.8' fill='{base}'/>" for x, y in [(5, 5), (15, 15)])
            + f"<circle cx='15' cy='5' r='1.1' fill='{YEL}' opacity='.9'/></pattern>")

def dhurrie():
    d = (f"<pattern id='dh' width='40' height='40' patternUnits='userSpaceOnUse'><rect width='40' height='40' fill='{INDIGO}'/>"
         f"<path d='M0 10 H40 M0 30 H40' stroke='{INDIGO_D}' stroke-width='6'/><path d='M20 14 l6 6 l-6 6 l-6 -6Z' fill='{CREAM}' opacity='.28'/>"
         f"<path d='M0 20 H40' stroke='#3E4F8A' stroke-width='1.2'/></pattern>")
    o = ["<rect width='400' height='600' fill='url(#dh)'/>"]
    for y in (24, 576): o.append(f"<rect x='0' y='{y - 8}' width='400' height='16' fill='{MARI}' opacity='.85'/><path d='M0 {y} H400' stroke='{CREAM}' stroke-width='1.4' stroke-dasharray='6 6'/>")
    return ''.join(o), d

def diamond_pts(): return [(200, 100), (400, 300), (200, 500), (0, 300)]

def toffee(x, y, c, rot):
    return (f"<g transform='translate({f(x)} {f(y)}) rotate({rot})'><path d='M-14 -6 L-7 -2 L-7 2 L-14 6Z M14 -6 L7 -2 L7 2 L14 6Z' fill='{c}'/>"
            f"<ellipse rx='9' ry='6' fill='{c}'/><ellipse cx='-2' cy='-2' rx='4' ry='1.6' fill='#FFFFFF' opacity='.5'/></g>")

def lattu(x, y):   # a wooden spinning top from above: striped cone with its string
    o = [f"<g transform='translate({f(x)} {f(y)}) rotate(-20)'><circle r='17' fill='#2A1A10' opacity='.3' transform='translate(2 3)'/><circle r='17' fill='{WOOD}'/>"]
    for i, c in enumerate([RED, YEL, LEAF, '#2F6DB5']):
        o.append(f"<circle r='{14 - i * 3.3}' fill='none' stroke='{c}' stroke-width='2.4'/>")
    o.append(f"<circle r='2.4' fill='#5A3A1A'/><path d='M0 0 C10 18 30 14 34 30' stroke='{CREAM}' stroke-width='1.4' fill='none'/></g>")
    return ''.join(o)

def marigold(x, y, r, c=MARI):
    return ''.join(f"<circle cx='{f(x + r * .55 * math.cos(i * math.pi / 4))}' cy='{f(y + r * .55 * math.sin(i * math.pi / 4))}' r='{f(r * .5)}' fill='{c}'/>" for i in range(8)) + f"<circle cx='{f(x)}' cy='{f(y)}' r='{f(r * .4)}' fill='#D9700E'/>"

def base():   # the dhurrie, the open cloth (top side) and what lies inside
    db, dd = dhurrie()
    d = dd + bandhani('bt', RED, DOT) + (f"<linearGradient id='cardg' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#FFFDF7'/><stop offset='1' stop-color='{CREAM}'/></linearGradient>")
    pts = ' '.join(f"{a},{b}" for a, b in diamond_pts())
    o = [db, f"<polygon points='{pts}' fill='#0A0F24' opacity='.35' transform='translate(5 7)'/>",
         f"<polygon points='{pts}' fill='url(#bt)'/>"]
    # a yellow border along the four edges of the cloth, and a tassel at each corner
    inner = [(200, 116), (384, 300), (200, 484), (16, 300)]
    o.append(f"<polygon points='{' '.join(f'{a},{b}' for a, b in diamond_pts())}' fill='none' stroke='{YEL}' stroke-width='8'/>")
    o.append(f"<polygon points='{' '.join(f'{a},{b}' for a, b in inner)}' fill='none' stroke='{YEL}' stroke-width='1.4' stroke-dasharray='3 4'/>")
    for (x, y), (dx, dy) in zip(diamond_pts(), [(0, -1), (1, 0), (0, 1), (-1, 0)]):
        o.append(f"<path d='M{x} {y} l{dx * 10} {dy * 10}' stroke='{YEL_D}' stroke-width='2'/><circle cx='{x + dx * 13}' cy='{y + dy * 13}' r='5' fill='{YEL}'/>")
    # the folded square stays a little darker where it was gathered
    o.append("<rect x='100' y='200' width='200' height='200' fill='#000000' opacity='.06'/>")
    # what lies inside: marigolds above the card, the card, a lattu and toffees below
    for i, x in enumerate((118, 142, 166, 234, 258, 282)):
        o.append(marigold(x, 218 + (i % 2) * 4, 8, MARI if i % 2 else '#F6B73C'))
    o.append("<path d='M180 222 q20 -14 40 0' stroke='#3E7A34' stroke-width='3' fill='none'/>")
    o.append("<rect x='115' y='240' width='176' height='108' rx='5' fill='#3A1A10' opacity='.3'/>")
    o.append(f"<rect x='112' y='236' width='176' height='108' rx='5' fill='url(#cardg)'/><rect x='118' y='242' width='164' height='96' rx='3' fill='none' stroke='{RED}' stroke-width='1.2'/>")
    for (x, y) in [(124, 248), (276, 248), (124, 332), (276, 332)]: o.append(f"<circle cx='{x}' cy='{y}' r='2' fill='{YEL_D}'/>")
    o.append(lattu(142, 372))
    for (x, y, c, r) in [(188, 368, '#2F6DB5', 20), (214, 384, RED, -30), (242, 366, LEAF, 10), (270, 382, '#8A3FB5', -15)]:
        o.append(toffee(x, y, c, r))
    return stage(''.join(o), d)

def flap(k):   # flap k (0 top, 1 right, 2 bottom, 3 left), folded in: the corner of the cloth turned over that edge of the square to the centre
    tri = [[(100, 200), (300, 200), (200, 300)], [(300, 200), (300, 400), (200, 300)], [(300, 400), (100, 400), (200, 300)], [(100, 400), (100, 200), (200, 300)]][k]
    pts = ' '.join(f"{a},{b}" for a, b in tri)
    d = bandhani(f'bu{k}', RED, DOT) + (f"<linearGradient id='fs{k}' gradientUnits='userSpaceOnUse' x1='{(tri[0][0] + tri[1][0]) / 2}' y1='{(tri[0][1] + tri[1][1]) / 2}' x2='200' y2='300'>"
                                        f"<stop offset='0' stop-color='#000000' stop-opacity='.22'/><stop offset='.35' stop-color='#000000' stop-opacity='0'/><stop offset='1' stop-color='#FFFFFF' stop-opacity='.1'/></linearGradient>")
    (x1, y1), (x2, y2), _ = tri
    shade = f"<polygon points='{pts}' fill='url(#fs{k})'/><polygon points='{pts}' fill='#000000' opacity='{[.0, .05, .1, .03][k]}'/>"
    border = f"<path d='M{x1} {y1} L200 300 L{x2} {y2}' fill='none' stroke='{YEL}' stroke-width='7' stroke-linejoin='round'/>"
    border += f"<path d='M{x1} {y1} L200 300 L{x2} {y2}' fill='none' stroke='{YEL_D}' stroke-width='1' stroke-dasharray='3 4' transform='translate({(200 - (x1 + x2) / 2) * .06:.1f} {(300 - (y1 + y2) / 2) * .06:.1f})'/>"
    fold = f"<path d='M{x1} {y1} L{x2} {y2}' stroke='{RED_D}' stroke-width='2' opacity='.7'/>"
    return stage(f"<polygon points='{pts}' fill='url(#bu{k})'/>{shade}{fold}{border}", d)

def knot():   # the four corners gathered and tied in the middle
    d = bandhani('bk', RED, DOT)
    o = ["<g transform='translate(200 300) scale(1.35) translate(-200 -300)'><ellipse cx='203' cy='308' rx='40' ry='30' fill='#000000' opacity='.3'/>"]
    for a in (-60, 30, 120, 210):   # the four ears of cloth
        o.append(f"<path d='M200 300 q-14 -40 4 -56 q22 6 14 52Z' fill='url(#bk)' stroke='{YEL}' stroke-width='2.4' transform='rotate({a} 200 300)'/>")
        o.append(f"<path d='M204 246 l6 -8' stroke='{YEL_D}' stroke-width='2' transform='rotate({a} 200 300)'/><circle cx='211' cy='236' r='4' fill='{YEL}' transform='rotate({a} 200 300)'/>")
    o.append(f"<ellipse cx='200' cy='300' rx='22' ry='18' fill='url(#bk)' stroke='{RED_D}' stroke-width='1.4'/>")
    o.append(f"<path d='M184 296 q16 10 32 0 M186 306 q14 8 28 0' stroke='{RED_D}' stroke-width='1.2' fill='none'/>")
    o.append(f"<ellipse cx='194' cy='292' rx='8' ry='4' fill='#FFFFFF' opacity='.18'/></g>")
    return stage(''.join(o), d)

def band():   # page divider: a small bandhani diamond with a yellow border between two lines of dots (240 x 36)
    d = bandhani('bb', RED, DOT)
    dots = ''.join(f"<circle cx='{x}' cy='18' r='2.2' fill='{RED}'/><circle cx='{x}' cy='18' r='.8' fill='#FFFFFF'/>" for x in list(range(14, 98, 10)) + list(range(146, 230, 10)))
    gem = f"<path d='M120 2 L136 18 L120 34 L104 18Z' fill='url(#bb)' stroke='{YEL}' stroke-width='3'/><circle cx='120' cy='18' r='3' fill='{YEL}'/>"
    return svg(240, 36, dots + gem, d)

def emblem():   # the knotted bundle on its open corners (cover and closing), 240 x 240
    parts = [base()] + [flap(i) for i in range(4)] + [knot()]
    defs = ''.join(p[p.index('<defs>') + 6:p.index('</defs>')] for p in parts)
    b = parts[0][parts[0].index('</defs>') + 7:-6]
    body = b[b.index("<polygon points='200,100"):] + ''.join(p[p.index('</defs>') + 7:-6] for p in parts[1:])
    return svg(240, 240, f"<svg x='0' y='0' width='240' height='240' viewBox='-6 94 412 412'>{body}</svg>", defs)

save('base.svg', base())
for k, n in enumerate(['top', 'right', 'bottom', 'left']): save(f'flap-{n}.svg', flap(k))
save('knot.svg', knot()); save('band.svg', band()); save('emblem.svg', emblem())
