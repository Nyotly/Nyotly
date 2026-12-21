"""Khilona (khilona-baby-001): original artwork for a baby's welcome (Naamkaran, Annaprashan, first birthday) built on
lacquered wooden toys in the manner of Channapatna turned-wood toys: a ring-stacking tower and a pull-along elephant.
Drawn from scratch for NYOTLY. Writes SVGs to public/engine/templates/khilona-baby-001/assets/.

Every moving layer is drawn at full stage size (400 x 600) at its FINAL place, so the code only has to move it away and
back. The stacker's base is at x 116..284, y 470..504 with the peg at x 194..206 from y 300; the rings sit on it, widest
first: ring 1 y 436..470 (150 wide), ring 2 y 404..436 (130), ring 3 y 374..404 (110), ring 4 y 346..374 (92), ring 5
y 320..346 (74), and the ball (r 26) at 200, 296. The pull-along elephant stands at x 262..392, y 456..566."""
import os
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'engine', 'templates', 'khilona-baby-001', 'assets')
os.makedirs(OUT, exist_ok=True)
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
def svg(w, h, body, defs=''):
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}'><defs>{defs}</defs>{body}</svg>"
def stage(body, defs=''):
    return svg(400, 600, body, defs)
def save(name, s):
    open(os.path.join(OUT, name), 'w').write(s); print(name, len(s))

RED, SAFFRON, YELLOW, GREEN, BLUE, PINK = '#D7263D', '#F28C1E', '#F6C21C', '#3E9B4F', '#2F6DB5', '#E2557A'
WOOD, WOOD_D, IVORY, INK = '#EBCB97', '#C99A5E', '#FFF8EE', '#2E2420'
def shade(hexc, k):   # darken (k < 1) or lighten (k > 1) a colour
    r, g, b = (int(hexc[i:i + 2], 16) for i in (1, 3, 5))
    if k < 1: r, g, b = (int(c * k) for c in (r, g, b))
    else: r, g, b = (int(c + (255 - c) * (k - 1)) for c in (r, g, b))
    return f'#{r:02X}{g:02X}{b:02X}'
def lacquer(id_, c):   # a turned, lacquered surface: dark edges, a bright band, a white sheen
    return (f"<linearGradient id='{id_}' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{shade(c, 1.35)}'/><stop offset='.28' stop-color='{c}'/>"
            f"<stop offset='.75' stop-color='{shade(c, .82)}'/><stop offset='1' stop-color='{shade(c, .62)}'/></linearGradient>")

def ring(n, cx, y0, w, h, c):   # one stacking ring seen from the side: a fat rounded band with a painted stripe and a sheen
    gid = f'r{n}'
    d = lacquer(gid, c)
    x0 = cx - w / 2
    body = (f"<rect x='{f(x0)}' y='{f(y0)}' width='{f(w)}' height='{f(h)}' rx='{f(h / 2)}' fill='url(#{gid})'/>"
            f"<rect x='{f(x0 + h * .3)}' y='{f(y0 + h * .42)}' width='{f(w - h * .6)}' height='{f(h * .14)}' rx='{f(h * .07)}' fill='{IVORY}' opacity='.85'/>"
            f"<rect x='{f(x0 + h * .45)}' y='{f(y0 + h * .14)}' width='{f(w * .5)}' height='{f(h * .12)}' rx='{f(h * .06)}' fill='#FFFFFF' opacity='.55'/>")
    return stage(body, d)

RINGS = [(1, 436, 150, 34, RED), (2, 404, 130, 32, SAFFRON), (3, 374, 110, 30, YELLOW), (4, 346, 92, 28, GREEN), (5, 320, 74, 26, BLUE)]

def ball():
    d = ("<radialGradient id='bl' cx='.36' cy='.32' r='.75'><stop offset='0' stop-color='#FF9DB4'/><stop offset='.45' stop-color='" + PINK + "'/><stop offset='1' stop-color='#9E2147'/></radialGradient>")
    return stage("<circle cx='200' cy='296' r='26' fill='url(#bl)'/><path d='M176 300 Q200 310 224 300' stroke='" + IVORY + "' stroke-width='3' fill='none' opacity='.85'/>"
                 "<ellipse cx='190' cy='284' rx='8' ry='5' fill='#FFF' opacity='.6'/>", d)

def room():   # a soft nursery corner: wall with painted stars, a shelf with a rattle and a top, a round rug, the stacker's base and peg
    d = ("<linearGradient id='wl' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#FDF3E6'/><stop offset='1' stop-color='#F6E3CF'/></linearGradient>"
         "<linearGradient id='fl' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#E7C898'/><stop offset='1' stop-color='#D9B27C'/></linearGradient>"
         "<radialGradient id='rug' cx='.5' cy='.5' r='.5'><stop offset='0' stop-color='#F7E7D2'/><stop offset='.7' stop-color='#F2D9BC'/><stop offset='1' stop-color='#E9C9A4'/></radialGradient>"
         + lacquer('bs', WOOD) + lacquer('pg', '#D9B07A'))
    o = ["<rect width='400' height='600' fill='url(#wl)'/>"]
    # little painted stars and dots on the wall, in pale lacquer colours
    import random
    rnd = random.Random(11)
    for _ in range(22):
        x, y = rnd.uniform(14, 386), rnd.uniform(18, 360)
        c = rnd.choice(['#F4C6B8', '#F6DDA0', '#BFDCC4', '#BFD3EC'])
        if rnd.random() < .5:
            r = rnd.uniform(4, 7)
            pts = ' '.join(f"{f(x + (r if i % 2 == 0 else r * .45) * __import__('math').cos(__import__('math').pi / 2 + i * __import__('math').pi / 5))},{f(y - (r if i % 2 == 0 else r * .45) * __import__('math').sin(__import__('math').pi / 2 + i * __import__('math').pi / 5))}" for i in range(10))
            o.append(f"<polygon points='{pts}' fill='{c}'/>")
        else:
            o.append(f"<circle cx='{f(x)}' cy='{f(y)}' r='{f(rnd.uniform(2.5, 4))}' fill='{c}'/>")
    # the shelf on the right with a lacquered rattle and a spinning top, and a little potted plant on the left
    o.append("<rect x='252' y='150' width='136' height='10' rx='3' fill='#C99A5E'/><rect x='262' y='160' width='8' height='16' fill='#B4864C'/><rect x='370' y='160' width='8' height='16' fill='#B4864C'/>")
    o.append(f"<rect x='276' y='128' width='8' height='22' rx='3' fill='{WOOD_D}'/><circle cx='280' cy='118' r='14' fill='{GREEN}'/><circle cx='280' cy='118' r='8' fill='{YELLOW}'/><circle cx='276' cy='113' r='3' fill='#FFF' opacity='.6'/>")
    o.append(f"<path d='M318 150 L304 128 Q318 110 332 128Z' fill='{RED}'/><rect x='300' y='122' width='36' height='6' rx='3' fill='{YELLOW}'/><rect x='316' y='104' width='4' height='12' rx='2' fill='{WOOD_D}'/>")
    o.append(f"<rect x='348' y='120' width='26' height='30' rx='4' fill='{BLUE}'/><rect x='352' y='126' width='18' height='4' rx='2' fill='{IVORY}' opacity='.8'/><rect x='352' y='136' width='18' height='4' rx='2' fill='{SAFFRON}'/>")
    # a garland of lacquered wooden beads swagged across the top of the wall, and the brass hook the name board hangs from
    import math
    o.append("<path d='M-6 24 Q100 92 200 40 Q300 92 406 24' stroke='#B4864C' stroke-width='1.6' fill='none'/>")
    cols = [RED, SAFFRON, YELLOW, GREEN, BLUE, PINK]
    for i in range(23):
        t = i / 22
        if 0.43 < t < 0.57: continue
        half = t < .5; u = t * 2 if half else t * 2 - 1
        x0, x1, cy_ = (-6, 200, 92) if half else (200, 406, 92)   # the two swags are quadratic curves
        y0, y1 = (24, 40) if half else (40, 24)
        x = (1 - u) ** 2 * x0 + 2 * (1 - u) * u * (100 if half else 300) + u ** 2 * x1
        y = (1 - u) ** 2 * y0 + 2 * (1 - u) * u * cy_ + u ** 2 * y1
        r = 5.5 if i % 2 else 4
        o.append(f"<circle cx='{f(x)}' cy='{f(y)}' r='{r}' fill='{cols[i % 6]}'/><circle cx='{f(x - r * .35)}' cy='{f(y - r * .35)}' r='{f(r * .3)}' fill='#FFF' opacity='.55'/>")
    o.append("<circle cx='200' cy='40' r='5' fill='#C9A15C'/><circle cx='199' cy='39' r='1.6' fill='#FFF3CF'/>")
    # floor and rug
    o.append("<rect x='0' y='430' width='400' height='170' fill='url(#fl)'/><path d='M0 430 H400' stroke='#D2AE7C' stroke-width='2'/>")
    o.append("<ellipse cx='200' cy='520' rx='214' ry='70' fill='url(#rug)'/><ellipse cx='200' cy='520' rx='190' ry='58' fill='none' stroke='#E9B9A8' stroke-width='3' stroke-dasharray='2 7' stroke-linecap='round'/>"
             "<ellipse cx='200' cy='520' rx='158' ry='44' fill='none' stroke='#BFD3EC' stroke-width='2.4' opacity='.8'/>")
    # the stacker: shadow, base and peg
    o.append("<ellipse cx='200' cy='506' rx='96' ry='10' fill='#8A6440' opacity='.22'/>")
    o.append("<rect x='194' y='300' width='12' height='176' rx='6' fill='url(#pg)'/>")
    o.append("<rect x='116' y='470' width='168' height='34' rx='12' fill='url(#bs)'/><rect x='130' y='484' width='140' height='4' rx='2' fill='" + RED + "' opacity='.85'/>")
    return stage(''.join(o), d)

def elephant():   # the pull-along elephant on four wheels with its string
    d = lacquer('el', BLUE) + lacquer('wh', RED)
    o = ["<ellipse cx='326' cy='566' rx='62' ry='6' fill='#8A6440' opacity='.22'/>",
         "<path d='M262 500 Q240 520 252 548 Q246 560 236 566' stroke='#C25B3A' stroke-width='2' fill='none'/>",   # the pull string
         f"<rect x='274' y='538' width='112' height='14' rx='4' fill='{WOOD_D}'/>",                                   # the trolley
         "<path d='M286 538 Q282 494 316 482 Q356 470 380 494 Q392 512 386 538Z' fill='url(#el)'/>",                 # body
         "<path d='M302 492 Q284 478 280 456 Q282 434 302 430 Q326 428 330 452 Q332 474 318 490Z' fill='url(#el)'/>",  # head
         "<path d='M286 466 Q266 478 266 500 Q266 512 274 512 Q276 500 282 488' stroke='" + shade(BLUE, .8) + "' stroke-width='10' fill='none' stroke-linecap='round'/>",   # trunk
         f"<path d='M306 444 Q326 430 338 452 Q340 476 320 482 Q306 474 306 444Z' fill='{PINK}'/>",                 # ear
         "<circle cx='294' cy='452' r='3' fill='" + INK + "'/>",
         f"<path d='M300 508 H382 M300 520 H384' stroke='{YELLOW}' stroke-width='4' stroke-linecap='round'/>",        # painted bands
         "<ellipse cx='340' cy='490' rx='18' ry='6' fill='#FFF' opacity='.35'/>",
         f"<path d='M372 492 q14 -4 16 8' stroke='{shade(BLUE, .7)}' stroke-width='3' fill='none' stroke-linecap='round'/>"]   # tail
    for x in (292, 368):
        o.append(f"<circle cx='{x}' cy='556' r='11' fill='url(#wh)'/><circle cx='{x}' cy='556' r='4' fill='{YELLOW}'/>")
    return stage(''.join(o), d)

def band():   # page divider: turned-wood rings in a row, like the side of a lacquered toy (240 x 30)
    cols = [RED, SAFFRON, YELLOW, GREEN, BLUE, PINK]
    o = [f"<rect x='4' y='12' width='232' height='6' rx='3' fill='{WOOD}'/>"]
    for i in range(7):
        c = cols[i % 6]; x = 16 + i * 34; r = 9 if i == 3 else 7
        o.append(f"<ellipse cx='{x}' cy='15' rx='{r + 3}' ry='{r}' fill='{c}'/><ellipse cx='{x - 2}' cy='{15 - r * .45:.1f}' rx='{r * .55:.1f}' ry='{r * .2:.1f}' fill='#FFF' opacity='.5'/>")
    return svg(240, 30, ''.join(o))

def stacker():   # the finished stacker alone for the cover and the closing (200 x 260)
    defs = ''; body = "<ellipse cx='100' cy='246' rx='86' ry='8' fill='#8A6440' opacity='.2'/>"
    defs += lacquer('sb', WOOD)
    body += "<rect x='96' y='40' width='8' height='190' rx='4' fill='#D9B07A'/><rect x='24' y='212' width='152' height='32' rx='11' fill='url(#sb)'/>"
    y = 212
    for n, (k, yy, w, h, c) in enumerate(RINGS):
        w *= .92; h *= .92; y -= h
        defs += lacquer(f's{n}', c)
        body += (f"<rect x='{f(100 - w / 2)}' y='{f(y)}' width='{f(w)}' height='{f(h)}' rx='{f(h / 2)}' fill='url(#s{n})'/>"
                 f"<rect x='{f(100 - w / 2 + h * .3)}' y='{f(y + h * .42)}' width='{f(w - h * .6)}' height='{f(h * .14)}' rx='2' fill='{IVORY}' opacity='.85'/>")
    defs += "<radialGradient id='sbl' cx='.36' cy='.32' r='.75'><stop offset='0' stop-color='#FF9DB4'/><stop offset='.45' stop-color='" + PINK + "'/><stop offset='1' stop-color='#9E2147'/></radialGradient>"
    body += f"<circle cx='100' cy='{f(y - 22)}' r='24' fill='url(#sbl)'/><ellipse cx='91' cy='{f(y - 33)}' rx='7' ry='4.5' fill='#FFF' opacity='.6'/>"
    return svg(200, 260, body, defs)

def hanger():   # the two cords from the brass hook (200, 40) down to the name board's corners (x 110 and 290, y 100)
    return stage("<path d='M200 40 L110 102 M200 40 L290 102' stroke='#B0563A' stroke-width='2' fill='none' stroke-linecap='round'/>"
                 "<circle cx='110' cy='102' r='3.4' fill='#C9A15C'/><circle cx='290' cy='102' r='3.4' fill='#C9A15C'/>")

save('room.svg', room()); save('hanger.svg', hanger())
for k, y0, w, h, c in RINGS: save(f'ring{k}.svg', ring(k, 200, y0, w, h, c))
save('ball.svg', ball()); save('elephant.svg', elephant()); save('band.svg', band()); save('stacker.svg', stacker())
