"""Mohar (mohar-wedding-001): original artwork for a wedding invitation that opens like a letter on handmade paper and
reads like a watercolour book. Drawn and painted from scratch for NYOTLY. Writes to
public/engine/templates/mohar-wedding-001/assets/:

  opening (vector, 400 x 600 stage, every layer drawn in its final place):
    env-back.svg     the inside of the envelope, a red-and-gold lehariya lining
    env-pocket.webp  the envelope's front: left, right and bottom flaps of handmade cotton paper with deckled edges
    env-flap.webp    the top flap, its point on (200, 354), hinged along y 18
    env-flapin.webp  the top flap seen from inside (the lining), drawn upside down so it reads right once turned
    card.webp        the card inside: cream paper with a painted mandap at the top (names come from the page)
    seal-l.svg, seal-r.svg   the two halves of the vermilion wax seal on (200, 330), split along a jagged crack
  page (painted, webp, transparent edges; each also as -800):
    hero.webp        a watercolour mandap with marigold strings, brass lamps, banana plants, steps and rangoli
    ev-haldi, ev-mehendi, ev-sangeet, ev-phere, ev-reception   a painted still life for each function
    garland.webp     a swag of marigold strings for the top of a part
  ornaments (vector): seal.svg (the seal alone, for the cover and the RSVP), band.svg (divider), edge.svg (a torn
  paper edge, used as a mask between the parts).
Painting is done with SVG filters (displacement for the wobbling edge, a low-frequency wash for blooms, a darker rim
where the pigment pools, a fine grain), rendered by resvg (node /tmp/fc/rr.mjs) and saved with Pillow."""
import math, os, random, subprocess, sys
from PIL import Image
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'public', 'engine', 'templates', 'mohar-wedding-001', 'assets')
TMP = '/tmp/mohar-art'
os.makedirs(OUT, exist_ok=True); os.makedirs(TMP, exist_ok=True)
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
def svg(w, h, body, defs='', vb=None):
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='{vb or f'0 0 {w} {h}'}'><defs>{defs}</defs>{body}</svg>"
def stage(body, defs=''): return svg(400, 600, body, defs)
def save(name, s): open(os.path.join(OUT, name), 'w').write(s); print(name, len(s))

# palette
PAPER, PAPER_D, PAPER_L, FIBRE = '#F6EFE3', '#E4D7C2', '#FCF8F1', '#D8C8AE'
VERM, VERM_D, VERM_L = '#B3122B', '#7A0A1C', '#D8354A'
GOLD, GOLD_D, GOLD_L = '#C9973A', '#8A6118', '#F0D58A'
MARI, MARI_D, MARI_Y, ROSE, LEAF, LEAF_D, SKY, BLUSH, TERRA, STONE = '#EF8F1E', '#C4600C', '#F6B926', '#D6475E', '#6E9A48', '#4B7332', '#CFE1E6', '#F2CDBF', '#C9785A', '#E9DCC8'

# ── watercolour filters ──
def wc(id, seed, scale=6, freq=.03, rim=.55):
    return (f"<filter id='{id}' x='-15%' y='-15%' width='130%' height='130%' color-interpolation-filters='sRGB'>"
            f"<feTurbulence type='fractalNoise' baseFrequency='{freq}' numOctaves='3' seed='{seed}' result='n'/>"
            f"<feDisplacementMap in='SourceGraphic' in2='n' scale='{scale}' xChannelSelector='R' yChannelSelector='G' result='d'/>"
            f"<feTurbulence type='fractalNoise' baseFrequency='.018' numOctaves='2' seed='{seed + 7}' result='b'/>"
            f"<feColorMatrix in='b' type='matrix' values='0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 1.3 .3' result='ba'/>"
            f"<feComposite in='d' in2='ba' operator='in' result='bloom'/>"
            f"<feMorphology in='d' operator='erode' radius='2' result='e'/>"
            f"<feComposite in='d' in2='e' operator='out' result='rim'/>"
            f"<feGaussianBlur in='rim' stdDeviation='.7' result='rimb'/>"
            f"<feColorMatrix in='rimb' type='matrix' values='.66 0 0 0 0  0 .62 0 0 0  0 0 .64 0 0  0 0 0 {rim} 0' result='rimd'/>"
            f"<feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='1' seed='{seed + 2}' result='g'/>"
            f"<feColorMatrix in='g' type='matrix' values='0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .28 .82' result='ga'/>"
            f"<feMerge result='m'><feMergeNode in='bloom'/><feMergeNode in='rimd'/></feMerge>"
            f"<feComposite in='m' in2='ga' operator='in'/></filter>")
def fade(id, cx=.5, cy=.5, r=.5):   # a soft vignette so a painting melts into the page
    return (f"<radialGradient id='{id}g' cx='{cx}' cy='{cy}' r='{r}'><stop offset='.66' stop-color='#fff'/><stop offset='1' stop-color='#000'/></radialGradient>"
            f"<mask id='{id}'><rect x='0' y='0' width='100%' height='100%' fill='url(#{id}g)'/></mask>")
FILTERS = wc('w1', 1) + wc('w2', 5, 4, .05) + wc('w3', 9, 16, .012, .3) + wc('w4', 13, 3, .07, .7) + wc('w5', 21, 8, .025)
def paint(g, flt='w1', op=1): return f"<g filter='url(#{flt})' opacity='{op}'>{g}</g>"

PAGE = (251, 246, 238)   # the page colour the paintings sit on (theme --milk); they are flattened onto it, which keeps them small
def render(svgtxt, name, w, sizes=(None, 800), flat=True):
    p = f'{TMP}/{name}.svg'; open(p, 'w').write(svgtxt)
    subprocess.run(['node', '/tmp/fc/rr.mjs', p, f'{TMP}/{name}.png'], check=True)
    im = Image.open(f'{TMP}/{name}.png').convert('RGBA')
    if flat:
        bg = Image.new('RGBA', im.size, PAGE + (255,)); bg.alpha_composite(im); im = bg.convert('RGB')
    im.save(os.path.join(OUT, f'{name}.webp'), quality=74, method=6)
    if 800 in sizes:
        im.resize((800, round(800 * im.height / im.width)), Image.LANCZOS).save(os.path.join(OUT, f'{name}-800.webp'), quality=72, method=6)
    print(name, im.size)
    return im.size

# ── marigold strings, flowers and leaves (painted) ──
def marigold(x, y, r, c=MARI):
    return f"<circle cx='{f(x)}' cy='{f(y)}' r='{f(r)}' fill='{c}'/><circle cx='{f(x - r * .25)}' cy='{f(y - r * .25)}' r='{f(r * .5)}' fill='{MARI_Y}' fill-opacity='.7'/>"
def string_v(x, y0, y1, r=7, seed=0, sway=0):
    rnd = random.Random(seed); o = []
    n = int((y1 - y0) / (r * 1.6))
    for k in range(n):
        t = k / max(1, n - 1); yy = y0 + (y1 - y0) * t; xx = x + sway * math.sin(t * math.pi)
        o.append(marigold(xx + rnd.uniform(-1, 1), yy, r * rnd.uniform(.9, 1.1), MARI if k % 5 else ROSE if k % 10 == 0 else MARI_Y))
    return ''.join(o)
def string_swag(x0, x1, y, sag, r=8, seed=0):
    rnd = random.Random(seed); o = []; n = int((x1 - x0) / (r * 1.55))
    for k in range(n + 1):
        t = k / n; xx = x0 + (x1 - x0) * t; yy = y + sag * 4 * t * (1 - t)
        o.append(marigold(xx, yy + rnd.uniform(-1, 1), r * rnd.uniform(.9, 1.1), [MARI, MARI_Y, MARI][k % 3] if k % 9 else ROSE))
    return ''.join(o)
def leaf(x, y, l, a, c=LEAF):
    ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
    tx, ty = x + l * ca, y + l * sa; nx, ny = -sa * l * .28, ca * l * .28
    return f"<path d='M{f(x)} {f(y)} Q{f((x + tx) / 2 + nx)} {f((y + ty) / 2 + ny)} {f(tx)} {f(ty)} Q{f((x + tx) / 2 - nx)} {f((y + ty) / 2 - ny)} {f(x)} {f(y)}Z' fill='{c}'/>"
def banana(x, y, s=1.0, flip=1):
    o = [f"<path d='M{x} {y} q{-4 * flip} {-120 * s} {6 * flip} {-210 * s}' stroke='#7F9A4E' stroke-width='{10 * s}' fill='none'/>"]
    for k, (a, l) in enumerate([(-120, 150), (-75, 170), (-35, 150), (-150, 120), (-10, 120), (-100, 130)]):
        yy = y - (120 + k * 16) * s
        a2 = a if flip > 0 else 180 - a
        o.append(leaf(x + 2 * flip, yy, l * s, a2, [LEAF, '#86AE5A', LEAF_D][k % 3]))
    return ''.join(o)

# ── the hero: the mandap ──
def hero():
    W, H = 1000, 1150
    d = FILTERS + fade('hf', .5, .52, .56)
    back = (f"<ellipse cx='500' cy='520' rx='470' ry='470' fill='{BLUSH}'/>"
            f"<path d='M200 760 V360 Q200 170 500 120 Q800 170 800 360 V760Z' fill='#F4E2CF'/>")
    arch = (f"<path d='M260 760 V390 Q260 230 500 190 Q740 230 740 390 V760Z' fill='{SKY}' fill-opacity='.7'/>")
    pillars = ''
    for x in (300, 700):   # front pillars
        pillars += (f"<rect x='{x - 22}' y='330' width='44' height='430' rx='8' fill='#E4B072'/>"
                    f"<rect x='{x - 30}' y='320' width='60' height='22' rx='6' fill='{GOLD}'/><rect x='{x - 32}' y='740' width='64' height='30' rx='6' fill='{GOLD}'/>")
    for x in (380, 620):   # back pillars, paler
        pillars += f"<rect x='{x - 14}' y='360' width='28' height='380' rx='6' fill='#EBC79A'/>"
    canopy = (f"<path d='M236 352 Q250 210 380 160 Q500 70 620 160 Q750 210 764 352Z' fill='{VERM}'/>"
              f"<path d='M290 330 Q300 220 400 180 Q500 110 600 180 Q700 220 710 330 Q500 250 290 330Z' fill='{VERM_L}' fill-opacity='.8'/>"
              f"<path d='M226 336 H774 V362 H226Z' fill='{GOLD}'/>"
              + ''.join(f"<path d='M{x} 362 q10 16 20 0z' fill='{GOLD_D}'/>" for x in range(226, 774, 20))
              + f"<path d='M486 112 q14 -34 28 0z' fill='{GOLD}'/><circle cx='500' cy='82' r='13' fill='{GOLD}'/><path d='M494 70 q6 -22 12 0z' fill='{LEAF}'/>")
    drapes = ''.join(f"<path d='M{x0} 360 Q{(x0 + x1) / 2 + dx} {470} {x1} 560 L{x1 + w} 560 Q{(x0 + x1) / 2 + dx + w} {470} {x0 + w * 2} 360Z' fill='#FBEFEA' fill-opacity='.75'/>"
                     f"<circle cx='{x1 + w / 2}' cy='560' r='9' fill='{ROSE}'/>" for x0, x1, dx, w in [(232, 280, -30, 20), (728, 700, 30, 20)])
    spirals = ''.join(string_v(x, 380, 730, 7, 50 + i, 0) for i, x in enumerate((300, 700)))
    urns = ''.join(f"<path d='M{x - 30} 700 h60 l-8 48 h-44z' fill='{GOLD}'/>" + ''.join(marigold(x - 22 + k * 11, 694 - 8 * math.sin(k / 4 * math.pi), 10, [MARI, ROSE, MARI_Y][k % 3]) for k in range(5)) for x in (250, 750))
    bells = ''.join(f"<path d='M{x} 400 v14' stroke='{GOLD_D}' stroke-width='2'/><path d='M{x - 7} 426 q7 -18 14 0z' fill='{GOLD}'/>" for x in range(330, 680, 70))
    hangs = ''.join(string_v(x, 345 + 40 * (1 - ((x - 500) / 260) ** 2) * -1 + 10, 345 + 150 - 30 * abs(x - 500) / 260, 8, i) for i, x in enumerate(range(270, 740, 38)))
    swag = string_swag(250, 750, 350, 70, 10, 3)
    seats = (f"<rect x='400' y='640' width='80' height='42' rx='8' fill='{VERM}'/><rect x='520' y='640' width='80' height='42' rx='8' fill='{VERM}'/>"
             f"<rect x='395' y='630' width='90' height='16' rx='8' fill='{GOLD_L}'/><rect x='515' y='630' width='90' height='16' rx='8' fill='{GOLD_L}'/>")
    kund = (f"<path d='M455 720 h90 l-10 40 h-70z' fill='{TERRA}'/><path d='M478 716 q22 -60 10 -86 q30 30 30 60 q0 20 -14 26z' fill='{MARI_Y}'/><path d='M490 712 q10 -30 4 -44 q14 16 12 34z' fill='#FFE9A8'/>")
    lamps = ''
    for x in (215, 785):
        lamps += (f"<rect x='{x - 6}' y='610' width='12' height='160' fill='{GOLD}'/><ellipse cx='{x}' cy='770' rx='34' ry='10' fill='{GOLD_D}'/>"
                  f"<ellipse cx='{x}' cy='610' rx='26' ry='8' fill='{GOLD}'/><path d='M{x} 600 q-8 -14 0 -30 q8 16 0 30z' fill='{MARI_Y}'/>")
    steps = (f"<path d='M180 770 H820 L860 830 H140Z' fill='{STONE}'/><path d='M140 830 H860 L900 890 H100Z' fill='#E2D2BA'/>")
    rangoli = (f"<ellipse cx='500' cy='960' rx='200' ry='56' fill='{MARI}' fill-opacity='.55'/><ellipse cx='500' cy='960' rx='150' ry='40' fill='{ROSE}' fill-opacity='.5'/>"
               f"<ellipse cx='500' cy='960' rx='90' ry='24' fill='{MARI_Y}' fill-opacity='.8'/><ellipse cx='500' cy='960' rx='34' ry='9' fill='{VERM}' fill-opacity='.7'/>")
    petals = ''.join(f"<ellipse cx='{random.Random(k).uniform(160, 840):.0f}' cy='{random.Random(k + 50).uniform(860, 1030):.0f}' rx='6' ry='3.4' fill='{[MARI, ROSE, MARI_Y][k % 3]}' transform='rotate({k * 37} {random.Random(k).uniform(160, 840):.0f} {random.Random(k + 50).uniform(860, 1030):.0f})'/>" for k in range(40))
    plants = banana(120, 900, 1.25, 1) + banana(880, 900, 1.25, -1)
    pots = (f"<path d='M80 880 h80 l-10 60 h-60z' fill='{TERRA}'/><path d='M840 880 h80 l-10 60 h-60z' fill='{TERRA}'/>")
    body = ("<g mask='url(#hf)'>"
            + paint(back, 'w3', .7) + paint(arch, 'w3', .8) + paint(steps, 'w1', .85) + paint(rangoli, 'w5', .9)
            + paint(pillars, 'w1', .95) + paint(spirals, 'w4') + paint(drapes, 'w3', .9) + paint(seats, 'w1') + paint(kund, 'w2') + paint(canopy, 'w1') + paint(hangs, 'w4') + paint(swag, 'w4')
            + paint(bells, 'w2') + paint(urns, 'w1') + paint(lamps, 'w1') + paint(plants, 'w5', .92) + paint(pots, 'w1') + paint(petals, 'w4') + "</g>")
    return render(svg(W, H, body, d), 'hero', W)

# ── the events: a painted still life for each ──
def vignette(name, objects, k=1.35):
    W, H = 800, 600
    d = FILTERS + fade('vf', .5, .5, .55)
    wash = paint(f"<ellipse cx='380' cy='320' rx='280' ry='190' fill='{BLUSH}'/><ellipse cx='470' cy='360' rx='230' ry='160' fill='#F6DCCF'/>", 'w3', .5)
    wash += paint(f"<ellipse cx='300' cy='260' rx='120' ry='80' fill='{SKY}'/>", 'w3', .35)
    render(svg(W, H, f"<g mask='url(#vf)'>{wash}<g transform='translate(400 330) scale({k}) translate(-400 -390)'>{objects}</g></g>", d), name, W)

def petals(n, box, seed):
    x0, y0, x1, y1 = box; r = random.Random(seed)
    o = []
    for k in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        o.append(f"<ellipse cx='{x:.0f}' cy='{y:.0f}' rx='5' ry='3' fill='{[MARI, ROSE, MARI_Y][k % 3]}' transform='rotate({k * 41} {x:.0f} {y:.0f})'/>")
    return ''.join(o)

def ev_haldi():
    urli = (f"<ellipse cx='400' cy='420' rx='210' ry='58' fill='{GOLD_D}'/><path d='M190 400 Q400 560 610 400Z' fill='{GOLD}'/>"
            f"<ellipse cx='400' cy='400' rx='210' ry='52' fill='{GOLD_L}'/><ellipse cx='400' cy='402' rx='180' ry='40' fill='#F2C230'/>")
    flowers = ''.join(marigold(260 + k * 34, 396 + 8 * math.sin(k), 15, [MARI, MARI_Y][k % 2]) for k in range(9))
    leaves = leaf(220, 380, 110, 200) + leaf(580, 380, 110, -20) + leaf(250, 360, 90, 230, LEAF_D) + leaf(560, 360, 90, -50, LEAF_D)
    lota = (f"<path d='M560 300 q-40 10 -40 60 q0 50 50 54 q50 -4 50 -54 q0 -50 -40 -60z' fill='{GOLD}'/><rect x='552' y='270' width='36' height='34' rx='6' fill='{GOLD_L}'/>")
    vignette('ev-haldi', paint(petals(26, (180, 450, 640, 520), 3), 'w4') + paint(leaves, 'w1') + paint(urli, 'w1') + paint(flowers, 'w4') + paint(lota, 'w1', .9), 1.12)

def ev_mehendi():
    bowl = (f"<path d='M280 400 Q380 500 480 400Z' fill='{TERRA}'/><ellipse cx='380' cy='400' rx='100' ry='26' fill='#5C7A2E'/><ellipse cx='380' cy='398' rx='80' ry='18' fill='#4A6224'/>")
    cones = ''.join(f"<g transform='rotate({a} {x} {y})'><path d='M{x - 16} {y} L{x + 16} {y} L{x} {y + 120} Z' fill='{c}'/><path d='M{x - 16} {y} q16 -14 32 0' fill='{GOLD_L}'/>"
                    f"<path d='M{x - 10} {y + 20} L{x + 2} {y + 100}' stroke='#FFFFFF' stroke-opacity='.35' stroke-width='3'/></g>" for x, y, a, c in [(530, 300, -32, '#7A9B3A'), (580, 318, -18, '#8FB04A')])
    bangles = ''.join(f"<ellipse cx='{220 + k * 4}' cy='{440 - k * 6}' rx='70' ry='22' fill='none' stroke='{[VERM, GOLD, VERM_L, '#2E8B57', GOLD][k % 5]}' stroke-width='8'/>" for k in range(6))
    leaves = leaf(420, 450, 140, -10) + leaf(420, 450, 120, 20, LEAF_D) + leaf(300, 300, 90, 230) + ''.join(marigold(470 + k * 26, 470, 11, ROSE) for k in range(3))
    vignette('ev-mehendi', paint(petals(18, (200, 470, 620, 520), 4), 'w4') + paint(leaves, 'w1') + paint(bangles, 'w2') + paint(bowl, 'w1') + paint(cones, 'w1'), 1.15)

def ev_sangeet():
    dhol = (f"<path d='M230 300 Q200 380 230 460 H570 Q600 380 570 300Z' fill='{VERM}'/><ellipse cx='230' cy='380' rx='30' ry='80' fill='{STONE}'/><ellipse cx='570' cy='380' rx='30' ry='80' fill='#EFE4D2'/>")
    ropes = ''.join(f"<path d='M{230 + k * 34} {300 + 4 * (k % 2)} L{247 + k * 34} 460' stroke='{GOLD_L}' stroke-width='4'/>" for k in range(10))
    garl = string_swag(240, 560, 470, 60, 12, 5)
    ghung = ''.join(f"<circle cx='{300 + k * 24}' cy='{540 + 6 * math.sin(k)}' r='9' fill='{GOLD}'/>" for k in range(9)) + f"<path d='M290 540 Q400 560 510 540' stroke='{VERM_D}' stroke-width='6' fill='none'/>"
    vignette('ev-sangeet', paint(f"<path d='M250 220 L560 520' stroke='{GOLD}' stroke-width='12' stroke-linecap='round'/><path d='M560 220 L250 520' stroke='{VERM_L}' stroke-width='12' stroke-linecap='round'/>", 'w1', .9) + paint(dhol, 'w1') + paint(ropes, 'w2') + paint(garl, 'w4') + paint(ghung, 'w2'))

def ev_phere():
    kund = (f"<path d='M280 440 h240 l-24 70 h-192z' fill='{TERRA}'/><path d='M280 440 h240 v-20 h-240z' fill='#D99070'/>"
            f"<path d='M360 430 q40 -130 20 -190 q70 70 64 130 q-4 50 -30 60z' fill='{MARI}'/><path d='M390 426 q20 -70 10 -100 q36 36 30 76 q-4 20 -14 24z' fill='{MARI_Y}'/><path d='M404 420 q8 -30 4 -50 q14 20 10 40z' fill='#FFF1C2'/>")
    kalash = (f"<path d='M580 420 q-50 0 -50 50 q0 46 50 46 q50 0 50 -46 q0 -50 -50 -50z' fill='{GOLD}'/><rect x='560' y='380' width='40' height='40' rx='6' fill='{GOLD_L}'/>"
              f"<ellipse cx='580' cy='350' rx='24' ry='30' fill='#9B6B3A'/>" + leaf(580, 380, 60, -150) + leaf(580, 380, 60, -30) + leaf(580, 380, 50, -110, LEAF_D) + leaf(580, 380, 50, -70, LEAF_D))
    rice = ''.join(f"<circle cx='{random.Random(k).uniform(200, 640):.0f}' cy='{random.Random(k + 9).uniform(500, 540):.0f}' r='3' fill='{PAPER_L}'/>" for k in range(30))
    garl = string_swag(170, 330, 500, 30, 9, 7)
    vignette('ev-phere', paint(kund, 'w1') + paint(kalash, 'w1') + paint(garl, 'w4') + paint(rice, 'w4'), 1.2)

def ev_reception():
    # an evening of lanterns: a string of lights, two brass lanterns glowing and roses in a brass vase
    lights = "<path d='M80 170 Q400 300 720 170' stroke='#8A7A6A' stroke-width='2' fill='none'/>" + ''.join(
        f"<circle cx='{80 + k * 32}' cy='{170 + 130 * 4 * (k / 20) * (1 - k / 20) * .9:.0f}' r='9' fill='{GOLD_L}'/>" for k in range(21))
    glow = ''.join(f"<circle cx='{x}' cy='{y + 50}' r='70' fill='#FFE2A0' fill-opacity='.6'/>" for x, y in [(250, 360), (550, 360)])
    lantern = ''.join(f"<path d='M{x - 34} {y + 16} h68 v94 h-68z' fill='{GOLD}'/><path d='M{x - 24} {y + 26} h48 v74 h-48z' fill='#FFE7A0'/>"
                      f"<path d='M{x - 40} {y + 16} L{x} {y - 14} L{x + 40} {y + 16}z' fill='{GOLD_D}'/><circle cx='{x}' cy='{y - 22}' r='8' fill='none' stroke='{GOLD_D}' stroke-width='3'/>"
                      f"<path d='M{x} {y + 50} q-8 -14 0 -28 q8 14 0 28z' fill='{MARI}'/><rect x='{x - 40}' y='{y + 108}' width='80' height='10' rx='3' fill='{GOLD_D}'/>" for x, y in [(250, 360), (550, 360)])
    vase = (f"<path d='M380 470 q-34 -40 0 -80 h40 q34 40 0 80z' fill='{GOLD}'/><rect x='378' y='378' width='44' height='14' rx='4' fill='{GOLD_L}'/>"
            + ''.join(leaf(400, 380, 70, a, [LEAF, LEAF_D][k % 2]) for k, a in enumerate((-150, -120, -60, -30)))
            + ''.join(f"<circle cx='{400 + 36 * math.cos(a)}' cy='{330 + 30 * math.sin(a)}' r='17' fill='{[ROSE, VERM_L, '#F29BAA'][k % 3]}'/>" for k, a in enumerate([i * 1.05 for i in range(6)]))
            + f"<circle cx='400' cy='326' r='18' fill='{ROSE}'/>")
    vignette('ev-reception', paint(lights, 'w2') + paint(glow, 'w3', .7) + paint(lantern, 'w1') + paint(vase, 'w2') + paint(petals(20, (200, 480, 600, 520), 5), 'w4'))

def garland():
    W, H = 1200, 260
    body = paint(string_swag(-20, 620, 30, 150, 13, 11) + string_swag(580, 1220, 30, 150, 13, 12) + ''.join(string_v(x, 40, 110 + (k % 2) * 30, 9, 30 + k) for k, x in enumerate((0, 600, 1200))), 'w4')
    body += paint(''.join(marigold(x, 30, 18, ROSE) for x in (0, 600, 1200)) + ''.join(leaf(x, 30, 40, a) for x in (0, 600, 1200) for a in (200, -20)), 'w2')
    render(svg(W, H, body, FILTERS), 'garland', W, sizes=(None, 800), flat=False)

# ── the envelope (vector) ──
def deckle(points, seed, amp=2.2, step=3):
    """a polyline of a deckled (torn) paper edge through the given corner points"""
    rnd = random.Random(seed); o = []
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        L = math.hypot(x1 - x0, y1 - y0); n = max(2, int(L / step)); nx, ny = -(y1 - y0) / L, (x1 - x0) / L
        for k in range(n):
            t = k / n; a = rnd.uniform(-amp, amp)
            o.append((x0 + (x1 - x0) * t + nx * a, y0 + (y1 - y0) * t + ny * a))
    o.append(points[-1])
    return 'M' + ' L'.join(f'{f(x)} {f(y)}' for x, y in o) + 'Z'
PAPERDEF = (f"<filter id='pf' x='0' y='0' width='100%' height='100%' color-interpolation-filters='sRGB'><feTurbulence type='fractalNoise' baseFrequency='.7' numOctaves='2' seed='3'/>"
            f"<feColorMatrix type='matrix' values='0 0 0 0 .55  0 0 0 0 .47  0 0 0 0 .37  0 0 0 -1.1 .62'/><feComposite in2='SourceGraphic' operator='in'/></filter>"
            f"<filter id='sh' x='-10%' y='-10%' width='120%' height='130%'><feGaussianBlur in='SourceAlpha' stdDeviation='4'/><feOffset dy='4'/><feComponentTransfer><feFuncA type='linear' slope='.28'/></feComponentTransfer><feMerge><feMergeNode/><feMergeNode in='SourceGraphic'/></feMerge></filter>")
def fibres(seed, n, box, clip=None):
    rnd = random.Random(seed); x0, y0, x1, y1 = box; o = []
    for _ in range(n):
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1); a = rnd.uniform(0, math.pi); l = rnd.uniform(4, 12)
        o.append(f"<path d='M{f(x)} {f(y)} q{f(l * .5 * math.cos(a) + 2)} {f(l * .5 * math.sin(a) - 2)} {f(l * math.cos(a))} {f(l * math.sin(a))}' stroke='{FIBRE}' stroke-width='.6' fill='none' stroke-opacity='.8'/>")
    g = ''.join(o)
    return f"<g clip-path='url(#{clip})'>{g}</g>" if clip else g

def env_back():
    d = (f"<pattern id='lh' width='24' height='24' patternUnits='userSpaceOnUse' patternTransform='rotate(-35)'>"
         f"<rect width='24' height='24' fill='{VERM}'/><path d='M0 6 Q6 2 12 6 T24 6 M0 18 Q6 14 12 18 T24 18' stroke='{GOLD}' stroke-width='2.4' fill='none'/>"
         f"<path d='M0 12 Q6 8 12 12 T24 12' stroke='{VERM_L}' stroke-width='1.6' fill='none'/></pattern>")
    return stage(f"<rect x='14' y='18' width='372' height='560' rx='6' fill='url(#lh)'/><rect x='14' y='18' width='372' height='560' rx='6' fill='#000000' fill-opacity='.12'/>", d)

def card():
    d = PAPERDEF + FILTERS
    edge = deckle([(36, 60), (364, 60), (364, 560), (36, 560), (36, 60)], 7, 1.6)
    body = (f"<g filter='url(#sh)'><path d='{edge}' fill='{PAPER_L}'/></g><path d='{edge}' fill='{PAPER_L}' filter='url(#pf)' opacity='.55'/>"
            f"<path d='M60 92 H340 M60 528 H340' stroke='{GOLD}' stroke-width='.8'/><path d='M200 86 l5 6 l-5 6 l-5 -6z' fill='{VERM}'/>"
            # a little painted mandap at the top of the card
            + paint(f"<path d='M140 210 Q200 140 260 210 L260 218 Q200 162 140 218Z' fill='{VERM}'/><rect x='148' y='214' width='10' height='70' fill='#E4B072'/><rect x='242' y='214' width='10' height='70' fill='#E4B072'/>"
                    f"<path d='M120 290 H280' stroke='{STONE}' stroke-width='8'/>", 'w4')
            + paint(string_swag(150, 250, 216, 22, 4.2, 2) + ''.join(string_v(x, 220, 252, 3.6, x) for x in (164, 184, 216, 236)), 'w4')
            + paint(banana(112, 292, .32, 1) + banana(288, 292, .32, -1), 'w4', .9))
    return stage(body, d)

def env_pocket():
    d = PAPERDEF + "<clipPath id='pc'><path d='M14 18 L200 330 L386 18 L386 578 L14 578Z'/></clipPath>"
    left = deckle([(14, 22), (206, 356), (14, 578), (14, 22)], 11)
    right = deckle([(386, 22), (194, 356), (386, 578), (386, 22)], 12)
    bottom = deckle([(14, 578), (200, 318), (386, 578), (14, 578)], 13)
    sides = f"<path d='{left}' fill='{PAPER}'/><path d='{right}' fill='{PAPER}'/>"
    body = (f"<g filter='url(#sh)'>{sides}</g><g filter='url(#pf)' opacity='.6'>{sides}</g>"
            
            f"<g filter='url(#sh)'><path d='{bottom}' fill='{PAPER_L}'/></g><path d='{bottom}' fill='{PAPER_L}' filter='url(#pf)' opacity='.6'/>"
            + fibres(21, 120, (14, 320, 386, 578)) + fibres(22, 60, (14, 40, 120, 500)) + fibres(23, 60, (280, 40, 386, 500)))
    return stage(body, d)

def env_flap(inside=False):
    d = PAPERDEF
    pts = [(8, 18), (392, 18), (200, 354), (8, 18)]
    edge = deckle(pts, 14, 2.4)
    if not inside:
        body = (f"<g filter='url(#sh)'><path d='{edge}' fill='{PAPER_L}'/></g><path d='{edge}' fill='{PAPER_L}' filter='url(#pf)' opacity='.6'/>"
                + fibres(24, 90, (60, 20, 340, 280)) + f"<path d='M10 18 H390' stroke='{PAPER_D}' stroke-width='1.4'/>")
        return stage(body, d)
    # the inside: the same outline, lined in lehariya; the code turns it about the vertical so it shows once the flap is open
    d += (f"<pattern id='lh2' width='24' height='24' patternUnits='userSpaceOnUse' patternTransform='rotate(35)'>"
          f"<rect width='24' height='24' fill='{VERM}'/><path d='M0 6 Q6 2 12 6 T24 6 M0 18 Q6 14 12 18 T24 18' stroke='{GOLD}' stroke-width='2.4' fill='none'/></pattern>")
    body = f"<path d='{edge}' fill='{PAPER}'/><path d='M24 26 L376 26 L200 320Z' fill='url(#lh2)'/>"
    return stage(body, d)

def seal_shape(cx, cy, r, seed):
    rnd = random.Random(seed); pts = []
    for k in range(48):
        a = k / 48 * 2 * math.pi; rr = r * (1 + .07 * math.sin(a * 5 + 1) + rnd.uniform(-.03, .03))
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return 'M' + ' L'.join(f'{f(x)} {f(y)}' for x, y in pts) + 'Z'
def seal_art(cx, cy, r):
    d = (f"<radialGradient id='sg' cx='.38' cy='.32' r='.75'><stop offset='0' stop-color='{VERM_L}'/><stop offset='.6' stop-color='{VERM}'/><stop offset='1' stop-color='{VERM_D}'/></radialGradient>")
    lotus = (f"<g transform='translate({cx} {cy}) scale({r / 34})' fill='none' stroke='{VERM_D}' stroke-width='1.8' stroke-linecap='round'>"
             "<path d='M0 8 Q-7 -2 0 -16 Q7 -2 0 8Z'/><path d='M-2 8 Q-16 4 -18 -8 Q-8 -6 -2 6'/><path d='M2 8 Q16 4 18 -8 Q8 -6 2 6'/>"
             "<path d='M-4 10 Q-22 12 -24 2 M4 10 Q22 12 24 2'/><path d='M-14 15 H14'/></g>"
             f"<g transform='translate({cx} {cy}) scale({r / 34})' fill='none' stroke='{VERM_L}' stroke-width='1' stroke-opacity='.7'>"
             "<path d='M-.6 7 Q-7 -2 -.6 -15'/><path d='M-3 7 Q-15 3 -17 -7'/></g>")
    ring = f"<circle cx='{cx}' cy='{cy}' r='{r * .78}' fill='none' stroke='{VERM_D}' stroke-width='1.4' stroke-dasharray='1 2.4'/>"
    body = (f"<path d='{seal_shape(cx, cy + 3, r, 4)}' fill='#000000' fill-opacity='.25'/>"
            f"<path d='{seal_shape(cx, cy, r, 4)}' fill='url(#sg)'/><circle cx='{cx}' cy='{cy}' r='{r * .7}' fill='{VERM}'/>" + ring + lotus
            + f"<path d='M{cx - r * .55} {cy - r * .5} Q{cx - r * .2} {cy - r * .78} {cx + r * .25} {cy - r * .68}' stroke='#FFFFFF' stroke-opacity='.35' stroke-width='3' fill='none' stroke-linecap='round'/>")
    return body, d
def seal_halves():
    cx, cy, r = 200, 330, 36
    body, d = seal_art(cx, cy, r)
    rnd = random.Random(8); crack = [(cx + 2, cy - r - 8)]
    for k in range(1, 9): crack.append((cx + rnd.uniform(-6, 6), cy - r - 8 + k * (2 * r + 16) / 8))
    cl = 'M0 0 L' + ' L'.join(f'{f(x)} {f(y)}' for x, y in crack) + ' L0 600Z'
    cr = 'M400 0 L' + ' L'.join(f'{f(x)} {f(y)}' for x, y in crack) + ' L400 600Z'
    for side, path in (('l', cl), ('r', cr)):
        save(f'seal-{side}.svg', stage(f"<clipPath id='c{side}'><path d='{path}'/></clipPath><g clip-path='url(#c{side})'>{body}</g>"
                                         , d))
    b2, d2 = seal_art(60, 60, 50)
    save('seal.svg', svg(120, 120, b2, d2))

def thread():
    # a red silk thread wound across the envelope and held under the seal; it falls when the seal breaks
    o = []
    for dy, c in ((-5, VERM_D), (4, VERM)):
        o.append(f"<path d='M-4 {330 + dy} C80 {326 + dy} 140 {334 + dy} 200 {330 + dy} S320 {326 + dy} 404 {331 + dy}' stroke='{c}' stroke-width='2.6' fill='none'/>")
        o.append(f"<path d='M-4 {330 + dy} C80 {326 + dy} 140 {334 + dy} 200 {330 + dy} S320 {326 + dy} 404 {331 + dy}' stroke='{VERM_L}' stroke-width='.8' fill='none' stroke-dasharray='3 3' stroke-opacity='.7'/>")
    o.append(f"<path d='M186 344 q-10 30 -4 58 M214 344 q12 26 8 52' stroke='{VERM}' stroke-width='2.4' fill='none' stroke-linecap='round'/>")
    o.append(f"<path d='M182 402 l-4 10 h8z M222 396 l-2 11 h8z' fill='{GOLD}'/>")
    return stage(''.join(o), '')

def band():
    b, dd = seal_art(120, 16, 11)
    o = f"<path d='M10 16 H100 M140 16 H230' stroke='{GOLD}' stroke-width='1'/>" + ''.join(f"<circle cx='{x}' cy='16' r='3.2' fill='{[MARI, ROSE, MARI_Y][k % 3]}'/>" for k, x in enumerate((24, 44, 64, 84, 156, 176, 196, 216)))
    return svg(240, 32, o + b, dd)

def edge():
    # a torn paper edge 1200 wide, 40 high: white below the tear, clear above (used as a CSS mask)
    rnd = random.Random(31); pts = [(0, 40), (0, 22)]
    x = 0
    while x < 1200:
        x += rnd.uniform(6, 16); pts.append((min(x, 1200), 22 + rnd.uniform(-10, 10) + 6 * math.sin(x / 90)))
    pts += [(1200, 40)]
    return svg(1200, 40, f"<path d='M{' L'.join(f'{f(a)} {f(b)}' for a, b in pts)}Z' fill='#000'/><rect y='38' width='1200' height='2' fill='#000'/>")

if __name__ == '__main__':
    which = sys.argv[1:] or ['vector', 'hero', 'events', 'garland']
    if 'vector' in which:
        save('env-back.svg', env_back()); save('thread.svg', thread()); save('band.svg', band())   # the seal halves come from mohar_real.py; save('edge.svg', edge())
        # the paper layers are painted with filters, which phones (iPhone Safari above all) paint very slowly, so they ship
        # as ready-made pictures: 600 x 900 for the envelope, 800 x 1200 for the card that carries the names
        for name, art, scale, q in (('env-pocket', env_pocket(), 1.5, 70), ('env-flap', env_flap(), 1.5, 72), ('env-flapin', env_flap(True), 1.5, 70), ('card', card(), 2, 74)):
            src = f'{TMP}/{name}.svg'; open(src, 'w').write(art.replace("width='400' height='600'", f"width='{int(400 * scale)}' height='{int(600 * scale)}'", 1))
            subprocess.run(['node', '/tmp/fc/rr.mjs', src, f'{TMP}/{name}.png'], check=True)
            Image.open(f'{TMP}/{name}.png').convert('RGBA').save(os.path.join(OUT, f'{name}.webp'), quality=q, method=6)
            print(name, os.path.getsize(os.path.join(OUT, f'{name}.webp')))
    if 'hero' in which: hero()
    if 'events' in which: ev_haldi(); ev_mehendi(); ev_sangeet(); ev_phere(); ev_reception()
    if 'garland' in which: garland()
