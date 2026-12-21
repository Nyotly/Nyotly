"""Tulsi (tulsi-puja-001): original artwork for a puja at the tulsi in the courtyard at sunrise: a painted tulsi
vrindavan (the stepped terracotta planter) with its plant, a clay diya on its step, a kolam on the red-oxide floor, a
lime-washed wall, and a hand with bangles holding a copper lota to pour water (arghya). Drawn from scratch for NYOTLY.
Writes SVGs to public/engine/templates/tulsi-puja-001/assets/.

Every stage layer is 400 x 600, drawn in its final place. Pivots the code uses:
  sun centre (200, 232), hidden behind the wall top (y 300) when moved down 132 units (22%);
  plant base (200, 346); diya flame (200, 497);
  lota grip G (printed below); the lota is drawn tipped to pour and is rotated back upright in the closed state;
  the plaque on the vrindavan's face: x 132..268, y 370..480 (text is laid over it in code)."""
import math, os, random
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'engine', 'templates', 'tulsi-puja-001', 'assets')
os.makedirs(OUT, exist_ok=True)
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
def svg(w, h, body, defs=''):
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}'><defs>{defs}</defs>{body}</svg>"
def stage(body, defs=''): return svg(400, 600, body, defs)
def save(name, s): open(os.path.join(OUT, name), 'w').write(s); print(name, len(s))

TERRA, TERRA_D, CHUNA, SINDOOR, LEAF, LEAF_D, COPPER, CREAM, INK = '#C4532E', '#94381C', '#FFF7EA', '#D6342A', '#3D7A3A', '#2A5A2C', '#B5652B', '#FFF4E2', '#3A2418'

def sky(warm):
    if warm: stops = [('0', '#EE9A62'), ('.45', '#F9C98E'), ('1', '#FFF0D2')]
    else: stops = [('0', '#36406E'), ('.55', '#8C7BA8'), ('1', '#D9AFB6')]
    d = "<linearGradient id='sk' x1='0' y1='0' x2='0' y2='1'>" + ''.join(f"<stop offset='{o}' stop-color='{c}'/>" for o, c in stops) + "</linearGradient>"
    b = "<rect width='400' height='310' fill='url(#sk)'/>"
    if not warm:
        rnd = random.Random(3)
        b += ''.join(f"<circle cx='{f(rnd.uniform(10, 390))}' cy='{f(rnd.uniform(8, 150))}' r='{f(rnd.uniform(.6, 1.3))}' fill='#FFF6E0' opacity='{f(rnd.uniform(.4, .9))}'/>" for _ in range(30))
    else:   # a few soft clouds lit from below
        for (x, y, w) in [(70, 120, 70), (330, 90, 60), (300, 160, 44)]:
            b += f"<ellipse cx='{x}' cy='{y}' rx='{w}' ry='{w * .16:.1f}' fill='#FFE7C4' opacity='.8'/><ellipse cx='{x + w * .2:.1f}' cy='{y - w * .1:.1f}' rx='{w * .5:.1f}' ry='{w * .14:.1f}' fill='#FFF3DE' opacity='.8'/>"
    return stage(b, d)

def sun():
    d = ("<radialGradient id='sn' cx='.5' cy='.5' r='.5'><stop offset='0' stop-color='#FFF6C8'/><stop offset='.6' stop-color='#FFD45C'/><stop offset='1' stop-color='#F6A23A'/></radialGradient>"
         "<radialGradient id='sh' cx='.5' cy='.5' r='.5'><stop offset='0' stop-color='#FFE29A' stop-opacity='.75'/><stop offset='1' stop-color='#FFE29A' stop-opacity='0'/></radialGradient>")
    rays = ''.join(f"<path d='M{f(200 + 60 * math.cos(a))} {f(232 + 60 * math.sin(a))} L{f(200 + 92 * math.cos(a + .05))} {f(232 + 92 * math.sin(a + .05))} L{f(200 + 92 * math.cos(a - .05))} {f(232 + 92 * math.sin(a - .05))}Z' fill='#FFD86E' opacity='.55'/>"
                   for a in [i * math.pi / 8 for i in range(16)])
    return stage(f"<circle cx='200' cy='232' r='120' fill='url(#sh)'/>{rays}<circle cx='200' cy='232' r='50' fill='url(#sn)'/>", d)

def courtyard():
    d = ("<linearGradient id='wl' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#F3DFC6'/><stop offset='1' stop-color='#E8CDB0'/></linearGradient>"
         "<linearGradient id='fl' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#9E3F29'/><stop offset='1' stop-color='#7E2E1E'/></linearGradient>"
         "<linearGradient id='tc' x1='0' x2='1'><stop offset='0' stop-color='#B04A28'/><stop offset='.5' stop-color='#D0603A'/><stop offset='1' stop-color='#A2401F'/></linearGradient>")
    o = []
    # lime-washed wall with a tiled coping
    o.append("<rect x='0' y='300' width='400' height='170' fill='url(#wl)'/>")
    rnd = random.Random(9)
    o += [f"<ellipse cx='{f(rnd.uniform(0, 400))}' cy='{f(rnd.uniform(312, 460))}' rx='{f(rnd.uniform(8, 30))}' ry='{f(rnd.uniform(3, 8))}' fill='#D9B998' opacity='.18'/>" for _ in range(22)]
    o.append("<rect x='-4' y='290' width='408' height='14' rx='3' fill='#9C4126'/>")
    o += [f"<path d='M{x} 292 q8 -8 16 0' fill='#C25A35' stroke='#8C371F' stroke-width='1'/>" for x in range(-8, 404, 16)]
    # painted border along the wall's foot (red and white bands)
    o.append(f"<rect x='0' y='452' width='400' height='6' fill='{SINDOOR}' opacity='.75'/><rect x='0' y='458' width='400' height='4' fill='{CHUNA}'/><rect x='0' y='462' width='400' height='8' fill='#B87B4E' opacity='.6'/>")
    # small wall niches with a brass bell and a tiny diya, left and right
    for (x, item) in [(46, 'bell'), (354, 'lamp')]:
        o.append(f"<path d='M{x - 18} 400 V368 Q{x} 346 {x + 18} 368 V400Z' fill='#C9A887'/><path d='M{x - 18} 400 V368 Q{x} 346 {x + 18} 368 V400' fill='none' stroke='{CHUNA}' stroke-width='3'/>")
        if item == 'bell':
            o.append(f"<path d='M{x} 360 V368' stroke='#7A5A2A' stroke-width='1.5'/><path d='M{x - 8} 388 Q{x - 8} 370 {x} 368 Q{x + 8} 370 {x + 8} 388Z' fill='#D9A63A'/><circle cx='{x}' cy='390' r='2.4' fill='#9C7426'/>")
        else:
            o.append(f"<path d='M{x - 9} 392 Q{x} 402 {x + 9} 392Z' fill='#B5582E'/><path d='M{x} 391 Q{x - 3} 384 {x} 378 Q{x + 3} 384 {x} 391Z' fill='#FFC24A' opacity='.9'/>")
    # red-oxide floor and a white kolam round the vrindavan
    o.append("<rect x='0' y='470' width='400' height='130' fill='url(#fl)'/>")
    o.append(f"<ellipse cx='200' cy='566' rx='176' ry='26' fill='none' stroke='{CHUNA}' stroke-width='2.4' opacity='.85'/>")
    o.append(f"<ellipse cx='200' cy='566' rx='160' ry='20' fill='none' stroke='{CHUNA}' stroke-width='1.2' stroke-dasharray='2 6' stroke-linecap='round' opacity='.85'/>")
    for i in range(18):
        a = i / 18 * 2 * math.pi
        x, y = 200 + 176 * math.cos(a), 566 + 26 * math.sin(a)
        if 528 < y:
            o.append(f"<path d='M{f(x)} {f(y - 6)} q5 6 0 12 q-5 -6 0 -12Z' fill='{CHUNA}' opacity='.9'/>")
    for x in (34, 366):
        o.append(f"<circle cx='{x}' cy='560' r='3' fill='{SINDOOR}'/><circle cx='{x}' cy='560' r='8' fill='none' stroke='{CHUNA}' stroke-width='1.6'/>")
    # shadow
    o.append("<ellipse cx='200' cy='562' rx='112' ry='9' fill='#4A1A10' opacity='.4'/>")
    # the vrindavan: two steps, the body with a plaque on its face, the rim with four corner horns
    o.append(f"<rect x='92' y='528' width='216' height='32' rx='3' fill='url(#tc)'/><rect x='92' y='528' width='216' height='5' fill='{CHUNA}' opacity='.9'/>")
    o.append(f"<rect x='108' y='500' width='184' height='30' rx='3' fill='url(#tc)'/><rect x='108' y='500' width='184' height='5' fill='{CHUNA}' opacity='.9'/>")
    o.append(f"<path d='M120 500 V356 H280 V500Z' fill='url(#tc)'/>")
    o.append(f"<path d='M120 356 H280' stroke='{TERRA_D}' stroke-width='2'/><path d='M124 360 V496 M276 360 V496' stroke='{CHUNA}' stroke-width='2.5' stroke-dasharray='5 4'/>")
    # plaque: lime-washed panel with a sindoor and white frame (the text is laid over it in code)
    o.append(f"<rect x='132' y='370' width='136' height='110' rx='6' fill='{CREAM}'/><rect x='136' y='374' width='128' height='102' rx='4' fill='none' stroke='{SINDOOR}' stroke-width='1.6'/>")
    for (x, y) in [(140, 378), (260, 378), (140, 472), (260, 472)]:
        o.append(f"<circle cx='{x}' cy='{y}' r='2.2' fill='{SINDOOR}'/>")
    # rim and horns
    o.append(f"<rect x='110' y='340' width='180' height='18' rx='3' fill='url(#tc)'/><rect x='110' y='340' width='180' height='4' fill='{CHUNA}'/>")
    for x in (116, 284):
        o.append(f"<path d='M{x - 10} 342 Q{x - 12} 322 {x} 308 Q{x + 12} 322 {x + 10} 342Z' fill='url(#tc)'/><path d='M{x - 6} 334 Q{x} 318 {x + 6} 334' fill='none' stroke='{CHUNA}' stroke-width='2'/>"
                 f"<circle cx='{x}' cy='306' r='4' fill='{TERRA_D}'/>")
    # soil
    o.append("<ellipse cx='200' cy='344' rx='76' ry='6' fill='#4A2A1A'/>")
    # a clay diya on the upper step (the flame is its own layer), marigolds and a few kumkum dots
    o.append("<path d='M184 500 Q200 514 216 500 L214 497 H186Z' fill='#A2482A'/><path d='M186 497 H214' stroke='#7A3018' stroke-width='2'/><ellipse cx='200' cy='497' rx='14' ry='2.4' fill='#5A2A14'/>")
    for (x, y) in [(150, 516), (250, 516), (130, 544), (270, 544)]:
        o.append(f"<circle cx='{x}' cy='{y}' r='7' fill='#F28C1E'/><circle cx='{x}' cy='{y}' r='4' fill='#F7B23A'/><circle cx='{x}' cy='{y}' r='1.6' fill='#C2560E'/>")
    return stage(''.join(o), d)

def plant():
    rnd = random.Random(21)
    o = []
    o.append(f"<path d='M200 346 C198 320 203 290 199 250 C197 232 201 220 200 204' stroke='#5A3A22' stroke-width='4' fill='none' stroke-linecap='round'/>")
    branches = []
    for i in range(9):
        y0 = 330 - i * 13; side = -1 if i % 2 else 1
        L = 46 - abs(i - 4) * 4
        x1, y1 = 200 + side * L, y0 - 26 - rnd.uniform(0, 8)
        o.append(f"<path d='M200 {y0} Q{200 + side * L * .5:.1f} {y0 - 4} {x1:.1f} {y1:.1f}' stroke='#5E4027' stroke-width='2.2' fill='none' stroke-linecap='round'/>")
        branches.append((x1, y1, side))
    branches.append((200, 204, 0))
    def leaf(x, y, a, s, c):
        return f"<ellipse cx='{f(x)}' cy='{f(y)}' rx='{f(s)}' ry='{f(s * .5)}' fill='{c}' transform='rotate({f(a)} {f(x)} {f(y)})'/>"
    for (bx, by, side) in branches:
        for k in range(14):
            t = rnd.uniform(0, 1)
            x = 200 + (bx - 200) * t + rnd.uniform(-14, 14); y = by + (1 - t) * 26 + rnd.uniform(-14, 10)
            o.append(leaf(x, y, rnd.uniform(-70, 70) + side * 20, rnd.uniform(5, 8.5), rnd.choice([LEAF, LEAF_D, '#4E9147'])))
        # manjari: a purple flower spike at the tip
        for k in range(5):
            o.append(f"<circle cx='{f(bx + side * .6 * k)}' cy='{f(by - 3 - k * 2.6)}' r='{f(2.4 - k * .3)}' fill='{'#7B3F78' if k % 2 else '#9A5A94'}'/>")
    for _ in range(26):
        x, y = rnd.uniform(160, 240), rnd.uniform(214, 300)
        o.append(leaf(x, y, rnd.uniform(-60, 60), rnd.uniform(4.5, 7), rnd.choice(['#5BA453', LEAF])))
    return stage(''.join(o))

def flame():
    d = "<radialGradient id='fg' cx='.5' cy='.5' r='.5'><stop offset='0' stop-color='#FFD777' stop-opacity='.8'/><stop offset='1' stop-color='#FFB347' stop-opacity='0'/></radialGradient>"
    return stage("<circle cx='200' cy='490' r='34' fill='url(#fg)'/><path d='M200 497 Q190 488 196 476 Q200 468 200 460 Q206 472 206 480 Q210 490 200 497Z' fill='#FFB12E'/>"
                 "<path d='M200 495 Q195 488 199 480 Q201 474 201 470 Q204 480 204 486 Q205 492 200 495Z' fill='#FFF0B0'/>", d)

# the copper lota in its own frame (upright, body centred on 0,0), and the hand that holds it
G = (288, 96)                 # where the hand grips the lota, on the stage
GRIP = (18, 4)                # the same point on the upright lota
TIP = -100                    # the lota is drawn tipped this far (degrees, negative = anticlockwise) to pour
def lota_local():
    d = ("<radialGradient id='cu' cx='.35' cy='.35' r='.7'><stop offset='0' stop-color='#F2B07A'/><stop offset='.5' stop-color='#C46A30'/><stop offset='1' stop-color='#7E3A16'/></radialGradient>")
    b = ("<path d='M-8 -20 Q-9 -28 -14 -33 H14 Q9 -28 8 -20Z' fill='url(#cu)'/><ellipse cx='0' cy='-34' rx='15' ry='3.6' fill='#D8894E'/><ellipse cx='0' cy='-34' rx='11' ry='2.4' fill='#5A2A10'/>"
         "<circle cx='0' cy='0' r='24' fill='url(#cu)'/><path d='M-22 -6 Q0 -2 22 -6' stroke='#E9A26A' stroke-width='1.6' fill='none'/><path d='M-20 8 Q0 12 20 8' stroke='#8C4420' stroke-width='1.2' fill='none'/>"
         "<ellipse cx='-9' cy='-8' rx='5' ry='9' fill='#FFE2C0' opacity='.45' transform='rotate(25 -9 -8)'/><rect x='-11' y='22' width='22' height='5' rx='2' fill='#9C4E22'/>")
    return d, b
def lota():
    d, b = lota_local()
    return stage(f"<g transform='translate({G[0]} {G[1]}) rotate({TIP}) translate({-GRIP[0]} {-GRIP[1]})'>{b}</g>", d)
def mouth():
    a = math.radians(TIP); vx, vy = 0 - GRIP[0], -36 - GRIP[1]
    return (G[0] + vx * math.cos(a) - vy * math.sin(a), G[1] + vx * math.sin(a) + vy * math.cos(a))
def arm():   # a forearm with bangles reaching in from the right edge; the hand wraps the lota at G
    gx, gy = G
    o = (f"<path d='M420 40 L420 92 Q360 112 {gx + 22} {gy + 12} L{gx + 12} {gy - 10} Q356 66 420 40Z' fill='#C98A5E'/>"
         f"<path d='M420 30 L420 70 Q392 74 372 82 L366 58 Q392 44 420 30Z' fill='#2E7D6A'/><path d='M366 58 L372 82' stroke='#E3B23C' stroke-width='3'/>")
    for i, c in enumerate([SINDOOR, '#E3B23C', SINDOOR, '#2E7D6A']):
        x = 344 - i * 7
        o += f"<ellipse cx='{x}' cy='{gy - 4 + i * 2.2:.1f}' rx='3.2' ry='13' fill='{c}' transform='rotate(-24 {x} {gy - 4 + i * 2.2:.1f})'/>"
    # the hand round the lota: palm and fingers
    o += (f"<path d='M{gx + 16} {gy - 12} Q{gx - 2} {gy - 16} {gx - 8} {gy - 4} Q{gx - 10} {gy + 10} {gx + 4} {gy + 16} Q{gx + 20} {gy + 14} {gx + 24} {gy + 6}Z' fill='#C98A5E'/>"
          f"<path d='M{gx - 6} {gy - 2} q8 2 14 0 M{gx - 5} {gy + 5} q8 2 14 0 M{gx - 2} {gy + 11} q7 2 12 0' stroke='#A86C44' stroke-width='1.2' fill='none'/>")
    return stage(o)

def fingers():   # the fingers in front of the lota, wrapped round it at G (static; the lota turns under them)
    gx, gy = G
    o = ''.join(f"<path d='M{gx + 14} {gy + dy} q-12 -4 -20 {2 + dy * .1:.1f} q-4 3 0 6 q10 -2 20 0Z' fill='#C98A5E' stroke='#A86C44' stroke-width='.8'/>" for dy in (-9, -2, 5))
    o += f"<path d='M{gx + 8} {gy + 12} q-8 4 -12 0 q4 -6 12 -4Z' fill='#C98A5E' stroke='#A86C44' stroke-width='.8'/>"
    return stage(o)

def band():   # page divider: a mango-leaf toran with marigolds (240 x 30)
    o = ["<path d='M4 6 Q120 16 236 6' stroke='#7A4A22' stroke-width='1.6' fill='none'/>"]
    for i in range(11):
        x = 12 + i * 21.6; y = 6 + 10 * (1 - ((x - 120) / 116) ** 2) * .9
        if i % 2: o.append(f"<path d='M{f(x)} {f(y)} q-5 10 0 20 q5 -10 0 -20Z' fill='{LEAF}'/>")
        else: o.append(f"<circle cx='{f(x)}' cy='{f(y + 4)}' r='5' fill='#F28C1E'/><circle cx='{f(x)}' cy='{f(y + 4)}' r='2.6' fill='#F7B23A'/>")
    return svg(240, 30, ''.join(o))

def emblem():   # the vrindavan with its plant and the lit diya, for the cover and the closing (240 x 300)
    parts = [courtyard(), plant(), flame()]
    defs = ''.join(p[p.index('<defs>') + 6:p.index('</defs>')] for p in parts)
    c = parts[0][parts[0].index('</defs>') + 7:-6]
    c = c[c.index("<ellipse cx='200' cy='562' rx='112'"):]
    rest = ''.join(p[p.index('</defs>') + 7:-6] for p in parts[1:])
    return svg(240, 300, f"<svg x='-32' y='-126' width='304' height='456' viewBox='0 0 400 600'>{c}{rest}</svg>", defs)

save('sky-cool.svg', sky(False)); save('sky-warm.svg', sky(True)); save('sun.svg', sun()); save('courtyard.svg', courtyard())
save('plant.svg', plant()); save('flame.svg', flame()); save('lota.svg', lota()); save('arm.svg', arm()); save('fingers.svg', fingers()); save('band.svg', band()); save('emblem.svg', emblem())
print('grip', G, 'mouth', tuple(round(v, 1) for v in mouth()))
