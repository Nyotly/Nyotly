"""Bulbule (bulbule-baby-001): original artwork for a baby's welcome built on bath-time bubbles: a pastel bathroom, a
clawfoot tub full of foam and a rubber duck. The bubbles that spell the baby's name are drawn in code; this script draws
the room, the tub, the foam in front of the duck, the duck and a few loose bubbles. Drawn from scratch for NYOTLY.
Writes SVGs to public/engine/templates/bulbule-baby-001/assets/.

Every layer is full stage size (400 x 600). The tub's rim is at y 392 from x 64 to 336; the foam rises above it to about
y 352; the duck floats at x 236..300, y 330..392 and bobs about its own centre."""
import math, os, random
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'engine', 'templates', 'bulbule-baby-001', 'assets')
os.makedirs(OUT, exist_ok=True)
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
def svg(w, h, body, defs=''):
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}'><defs>{defs}</defs>{body}</svg>"
def stage(body, defs=''):
    return svg(400, 600, body, defs)
def save(name, s):
    open(os.path.join(OUT, name), 'w').write(s); print(name, len(s))

AQUA, PINK, BUTTER, LILAC, INK = '#8FD3E8', '#F7B6C8', '#FFE08A', '#CDB8F0', '#2D3A5A'
BUBBLE = ("<radialGradient id='bb' cx='.35' cy='.32' r='.7'><stop offset='0' stop-color='#FFFFFF' stop-opacity='.95'/><stop offset='.3' stop-color='#FFFFFF' stop-opacity='.25'/>"
          "<stop offset='.8' stop-color='#BFE6F5' stop-opacity='.18'/><stop offset='1' stop-color='#9FD6F0' stop-opacity='.6'/></radialGradient>")

def bubble(x, y, r):
    return (f"<circle cx='{f(x)}' cy='{f(y)}' r='{f(r)}' fill='url(#bb)'/><circle cx='{f(x)}' cy='{f(y)}' r='{f(r)}' fill='none' stroke='#7FBFD8' stroke-width='{f(max(.6, r * .045))}' opacity='.6'/>"
            f"<path d='M{f(x - r * .55)} {f(y - r * .1)} A{f(r * .6)} {f(r * .6)} 0 0 1 {f(x - r * .1)} {f(y - r * .55)}' stroke='#FFFFFF' stroke-width='{f(max(.8, r * .12))}' fill='none' stroke-linecap='round' opacity='.9'/>")

def outline(puffs):   # a soft blue-grey edge round a heap of foam: wider circles drawn behind the white ones
    return ''.join(f"<circle cx='{x}' cy='{y}' r='{r + 1.6:.1f}' fill='#CFE3EC'/>" for (x, y, r) in puffs)

def room():
    d = ("<linearGradient id='wl' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#E9F6FA'/><stop offset='1' stop-color='#D6EEF5'/></linearGradient>"
         "<linearGradient id='fl' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#F9E3EA'/><stop offset='1' stop-color='#F2CFDB'/></linearGradient>"
         "<linearGradient id='tb' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#FFFFFF'/><stop offset='1' stop-color='#E3ECF2'/></linearGradient>"
         "<clipPath id='fcb'><rect width='400' height='392'/></clipPath><linearGradient id='gl' x1='0' x2='1'><stop offset='0' stop-color='#E7C46A'/><stop offset='1' stop-color='#C99A3A'/></linearGradient>" + BUBBLE)
    o = ["<rect width='400' height='600' fill='url(#wl)'/>"]
    # tiles on the lower wall, plain above with a dado line
    for y in range(250, 470, 26):
        for x in range((y // 26 % 2) * 13 - 13, 410, 26):
            o.append(f"<rect x='{x + 1}' y='{y + 1}' width='24' height='24' rx='3' fill='#FFFFFF' opacity='.55'/>")
    o.append("<rect x='0' y='244' width='400' height='8' fill='" + PINK + "'/><rect x='0' y='252' width='400' height='2' fill='#E89CB2'/>")
    # little decals: stars and clouds high on the wall
    rnd = random.Random(6)
    for _ in range(14):
        x, y = rnd.uniform(16, 384), rnd.uniform(70, 230)
        if 104 < y < 214 and 40 < x < 360: continue
        c = rnd.choice([BUTTER, LILAC, PINK, AQUA])
        r = rnd.uniform(4, 7)
        pts = ' '.join(f"{f(x + (r if i % 2 == 0 else r * .45) * math.cos(math.pi / 2 + i * math.pi / 5))},{f(y - (r if i % 2 == 0 else r * .45) * math.sin(math.pi / 2 + i * math.pi / 5))}" for i in range(10))
        o.append(f"<polygon points='{pts}' fill='{c}' opacity='.75'/>")
    # a bunting of little pastel flags across the top of the wall, clear of the name row
    o.append("<path d='M-4 22 Q200 70 404 22' stroke='#9FB3C8' stroke-width='1.6' fill='none'/>")
    for i in range(13):
        t = (i + .5) / 13; x = -4 + 408 * t; y = (1 - t) ** 2 * 22 + 2 * (1 - t) * t * 70 + t * t * 22
        c = [PINK, AQUA, BUTTER, LILAC][i % 4]
        o.append(f"<path d='M{f(x - 11)} {f(y - 1)} L{f(x + 11)} {f(y - 1)} L{f(x)} {f(y + 22)}Z' fill='{c}'/><circle cx='{f(x)}' cy='{f(y + 6)}' r='2.2' fill='#FFFFFF' opacity='.8'/>")
    # a towel on a brass rail at the right and a shelf with bottles at the left, both low on the tiles, clear of the name row
    o.append("<g transform='translate(0 62)'><rect x='300' y='200' width='84' height='5' rx='2.5' fill='url(#gl)'/><path d='M310 205 H374 V290 Q342 302 310 290Z' fill='" + PINK + "'/>"
             "<path d='M310 270 H374 M310 278 H374' stroke='#FFFFFF' stroke-width='3' opacity='.8'/></g>")
    o.append("<g transform='translate(0 100)'><rect x='22' y='196' width='86' height='7' rx='3' fill='#FFFFFF'/><rect x='22' y='203' width='86' height='3' fill='#D9E6EC'/>"
             f"<rect x='32' y='166' width='18' height='30' rx='5' fill='{LILAC}'/><rect x='37' y='158' width='8' height='9' rx='2' fill='#9C86DC'/>"
             f"<rect x='58' y='174' width='20' height='22' rx='6' fill='{BUTTER}'/><circle cx='92' cy='186' r='10' fill='{AQUA}'/><rect x='88' y='170' width='8' height='8' rx='2' fill='#5FB8D2'/></g>")
    # floor with a round bath mat
    o.append("<rect x='0' y='470' width='400' height='130' fill='url(#fl)'/><path d='M0 470 H400' stroke='#E9B6C6' stroke-width='2'/>")
    o.append("<ellipse cx='200' cy='540' rx='150' ry='30' fill='#FFFFFF' opacity='.7'/><ellipse cx='200' cy='540' rx='130' ry='22' fill='none' stroke='" + AQUA + "' stroke-width='3' stroke-dasharray='1 9' stroke-linecap='round'/>")
    # the clawfoot tub: body, rim, feet
    o.append("<ellipse cx='200' cy='500' rx='130' ry='8' fill='#9CB8C8' opacity='.35'/>")
    for x in (92, 308):
        o.append(f"<path d='M{x - 10} 470 Q{x} 500 {x + 12} 496 Q{x + 2} 486 {x + 6} 470Z' fill='url(#gl)'/>")
    o.append("<path d='M64 392 H336 Q338 470 270 482 H130 Q62 470 64 392Z' fill='url(#tb)'/>")
    o.append("<path d='M84 420 Q200 438 316 420' stroke='" + PINK + "' stroke-width='4' fill='none' opacity='.8'/>")
    # the foam behind the duck: a heap of soft white puffs above the rim
    puffs = [(92, 380, 22), (124, 366, 28), (160, 358, 30), (196, 354, 30), (232, 360, 28), (268, 366, 26), (300, 374, 22), (330, 384, 16), (72, 388, 14)]
    o.append("<g clip-path='url(#fcb)'>" + outline(puffs))
    for (x, y, r) in puffs:
        o.append(f"<circle cx='{x}' cy='{y}' r='{r}' fill='#FFFFFF'/><circle cx='{x - r * .3}' cy='{y - r * .3}' r='{r * .35:.1f}' fill='#F3FAFD'/>")
    o.append("</g>")
    o.append("<rect x='58' y='386' width='284' height='10' rx='5' fill='#FFFFFF'/><path d='M58 392 H342' stroke='#D9E6EC' stroke-width='2'/>")
    # a few loose bubbles in the air (the tub icon stops before them)
    o.append('<!--air-->')
    for (x, y, r) in [(54, 300, 8), (346, 326, 10), (110, 270, 5), (300, 250, 6)]:
        o.append(bubble(x, y, r))
    return stage(''.join(o), d)

def duck():   # a yellow rubber duck floating in the foam (it bobs in the code)
    o = ["<ellipse cx='268' cy='378' rx='32' ry='16' fill='" + BUTTER + "'/><path d='M240 372 Q236 356 248 356 Q256 360 254 372Z' fill='#FFD45E'/>",
         "<circle cx='282' cy='348' r='17' fill='" + BUTTER + "'/><path d='M296 346 Q310 348 304 356 Q298 360 292 354Z' fill='#F28C1E'/>",
         "<circle cx='286' cy='343' r='3' fill='" + INK + "'/><circle cx='287' cy='342' r='1' fill='#FFFFFF'/>",
         "<path d='M256 376 Q268 384 282 374' stroke='#F2C24A' stroke-width='3' fill='none' stroke-linecap='round'/><ellipse cx='276' cy='338' rx='5' ry='3' fill='#FFFFFF' opacity='.6'/>"]
    return stage(''.join(o))

def foam():   # the foam in front of the duck's body, at the rim
    o = []
    puffs = [(232, 386, 14), (258, 390, 16), (286, 388, 14), (310, 390, 12), (210, 390, 12), (120, 390, 12), (150, 392, 10)]
    o.append("<g clip-path='url(#fcf)'>" + outline(puffs))
    for (x, y, r) in puffs:
        o.append(f"<circle cx='{x}' cy='{y}' r='{r}' fill='#FFFFFF'/>")
    o.append("</g>")
    o.append("<rect x='58' y='386' width='284' height='10' rx='5' fill='#FFFFFF'/><path d='M58 392 H342' stroke='#D9E6EC' stroke-width='2'/>")
    return stage(''.join(o), "<clipPath id='fcf'><rect width='400' height='392'/></clipPath>")

def bubble_one():   # a single bubble (100 x 100) for the name bubbles and the page details
    return svg(100, 100, bubble(50, 50, 46), BUBBLE)

def band():   # page divider: a row of bubbles of different sizes (240 x 30)
    o = [bubble(x, 15 + dy, r) for x, dy, r in [(40, 2, 6), (66, -2, 9), (96, 3, 5), (120, 0, 12), (146, 3, 5), (174, -2, 9), (200, 2, 6)]]
    return svg(240, 30, ''.join(o), BUBBLE)

def tub_icon():   # the tub with its foam and the duck for the cover and the closing (240 x 180)
    r = room(); dk = duck(); fm = foam()
    rest = r[r.index('</defs>') + 7:-6]
    i = rest.index("<ellipse cx='200' cy='500' rx='130' ry='8'")
    tub = rest[i:rest.index('<!--air-->')]
    defs = r[r.index('<defs>') + 6:r.index('</defs>')]
    return svg(240, 180, f"<svg x='-33.8' y='-225' width='307.7' height='461.5' viewBox='0 0 400 600'>{tub}{dk[dk.index('</defs>') + 7:-6]}{fm[fm.index('</defs>') + 7:-6]}</svg>", defs)

save('room.svg', room()); save('duck.svg', duck()); save('foam.svg', foam()); save('bubble.svg', bubble_one()); save('band.svg', band()); save('tub.svg', tub_icon())
