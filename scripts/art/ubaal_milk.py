"""Ubaal (ubaal-housewarming-001): original artwork for a housewarming told through the first thing done in a new
kitchen: milk is boiled in a new brass pot until it rises and spills over, for plenty in the home (paal kaachal,
doodh ubaalna). Side view: a lime-washed kitchen wall with a mango-leaf toran and a wooden nameplate, a red-oxide tiled
dado, a new clay chulha with turmeric and kumkum marks, the brass pot with mango leaves tied at its neck, and a rice-flour
kolam on the floor. Drawn from scratch for NYOTLY. Writes SVGs to public/engine/templates/ubaal-housewarming-001/assets/.

Every stage layer is 400 x 600 and drawn in its final place. The pot's rim is an ellipse centred (200, 300), rx 50,
ry 9; the chulha top is at y 404 and its fire mouth is x 166..234, y 438..494. The nameplate is x 96..304, y 92..196
(names go on in code). Layer order: wall, fire, milk, pot, foam, spill."""
import math, os, random
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'engine', 'templates', 'ubaal-housewarming-001', 'assets')
os.makedirs(OUT, exist_ok=True)
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
def svg(w, h, body, defs=''):
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}'><defs>{defs}</defs>{body}</svg>"
def stage(body, defs=''): return svg(400, 600, body, defs)
def save(name, s): open(os.path.join(OUT, name), 'w').write(s); print(name, len(s))

LIME, LIME_D, OXIDE, OXIDE_D, CLAY, CLAY_D, TURM, KUM, LEAF, LEAF_D, BRASS, BRASS_D, BRASS_L, MILK, TEAK, TEAK_D, MARI = (
    '#F6EEDD', '#E4D6BC', '#A6402B', '#7E2E1E', '#B8754A', '#8C5232', '#F2B51B', '#C8102E', '#3F8A3A', '#2C6A2A', '#D9A53A', '#9C6E1A', '#F6D27A', '#FFFDF6', '#8A5A34', '#5E3A1E', '#F29A1D')
CX, RY_, RX_, RIM = 200, 9, 50, 300

def mango(x, y, rot, s=1):
    return (f"<g transform='translate({f(x)} {f(y)}) rotate({f(rot)}) scale({s})'><path d='M0 0 C7 8 7 24 0 34 C-7 24 -7 8 0 0Z' fill='{LEAF}'/>"
            f"<path d='M0 2 V32' stroke='{LEAF_D}' stroke-width='.9'/></g>")

def marigold(x, y, r, c=MARI):
    return ''.join(f"<circle cx='{f(x + r * .55 * math.cos(i * math.pi / 4))}' cy='{f(y + r * .55 * math.sin(i * math.pi / 4))}' r='{f(r * .5)}' fill='{c}'/>" for i in range(8)) + f"<circle cx='{f(x)}' cy='{f(y)}' r='{f(r * .4)}' fill='#D9700E'/>"

def wall():
    d = ("<linearGradient id='lw' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#FBF5E8'/><stop offset='1' stop-color='#EFE3CA'/></linearGradient>"
         "<radialGradient id='glow' cx='.5' cy='.78' r='.5'><stop offset='0' stop-color='#FFCF7A' stop-opacity='.28'/><stop offset='1' stop-color='#FFCF7A' stop-opacity='0'/></radialGradient>"
         f"<linearGradient id='fl' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{OXIDE}'/><stop offset='1' stop-color='{OXIDE_D}'/></linearGradient>")
    rnd = random.Random(3)
    o = ["<rect width='400' height='600' fill='url(#lw)'/>"]
    for _ in range(40):   # lime-wash mottling
        o.append(f"<ellipse cx='{rnd.randint(0, 400)}' cy='{rnd.randint(0, 330)}' rx='{rnd.randint(14, 40)}' ry='{rnd.randint(6, 16)}' fill='{LIME_D}' opacity='.25'/>")
    # toran: a string with mango leaves and marigolds across the top
    o.append("<path d='M-4 22 Q200 44 404 22' stroke='#7A4A20' stroke-width='2' fill='none'/>")
    for i in range(13):
        t = i / 12; x = -4 + 408 * t; y = 22 + 22 * 4 * t * (1 - t)
        o.append(mango(x, y, (t - .5) * -16, .95) if i % 2 == 0 else marigold(x, y + 7, 6.5))
    # the wooden nameplate (x 96..304, y 92..196) with brass screws; its words go on in code
    o.append(f"<rect x='100' y='98' width='208' height='104' rx='10' fill='#3A2412' opacity='.18'/><rect x='96' y='92' width='208' height='104' rx='10' fill='{TEAK}'/>"
             f"<rect x='103' y='99' width='194' height='90' rx='6' fill='#A0703F'/><rect x='108' y='104' width='184' height='80' rx='4' fill='#F3E5C6'/>"
             f"<rect x='112' y='108' width='176' height='72' rx='3' fill='none' stroke='{BRASS_D}' stroke-width='1' opacity='.7'/>")
    for (x, y) in [(102, 98), (298, 98), (102, 190), (298, 190)]: o.append(f"<circle cx='{x}' cy='{y}' r='3' fill='{BRASS}'/><path d='M{x - 2} {y} h4' stroke='{BRASS_D}' stroke-width='.8'/>")
    # kumkum swastik and turmeric dots either side of the chulha, on the wall
    for x in (78, 322):
        o.append(f"<g transform='translate({x} 262)' stroke='{KUM}' stroke-width='2.6' fill='none' stroke-linecap='round'><path d='M0 -12 V12 M-12 0 H12 M0 -12 H9 M12 0 V9 M0 12 H-9 M-12 0 V-9'/></g>")
        for dy in (-22, 22): o.append(f"<circle cx='{x - 8}' cy='{262 + dy}' r='2.6' fill='{TURM}'/><circle cx='{x + 8}' cy='{262 + dy}' r='2.6' fill='{KUM}'/>")
    # red-oxide tiled dado and floor
    o.append(f"<rect x='0' y='330' width='400' height='170' fill='{OXIDE}'/>")
    for y in range(330, 500, 34): o.append(f"<path d='M0 {y} H400' stroke='{OXIDE_D}' stroke-width='1'/>")
    for row, y in enumerate(range(330, 500, 34)):
        for x in range(0 if row % 2 else 17, 400, 34): o.append(f"<path d='M{x} {y} V{y + 34}' stroke='{OXIDE_D}' stroke-width='1'/>")
    o.append(f"<rect x='0' y='326' width='400' height='6' fill='#D9C7A6'/>")
    o.append("<rect x='0' y='500' width='400' height='100' fill='url(#fl)'/>")
    o.append("<rect width='400' height='600' fill='url(#glow)'/>")
    # rice-flour kolam on the floor (an ellipse of dots and loops in perspective)
    for i in range(24):
        a = i / 24 * 2 * math.pi
        o.append(f"<circle cx='{f(200 + 150 * math.cos(a))}' cy='{f(552 + 30 * math.sin(a))}' r='2' fill='#FFF6E6'/>")
    for i in range(12):
        a = i / 12 * 2 * math.pi; x, y = 200 + 112 * math.cos(a), 552 + 22 * math.sin(a)
        o.append(f"<ellipse cx='{f(x)}' cy='{f(y)}' rx='12' ry='4' fill='none' stroke='#FFF6E6' stroke-width='1.6'/>")
    o.append("<ellipse cx='200' cy='552' rx='60' ry='11' fill='none' stroke='#FFF6E6' stroke-width='1.8'/>")
    # the clay chulha (x 118..282, y 404..502) with its fire mouth (x 166..234, y 438..494)
    o.append("<ellipse cx='200' cy='504' rx='98' ry='10' fill='#3A1208' opacity='.35'/>")
    o.append(f"<path d='M118 410 Q118 402 128 402 H272 Q282 402 282 410 L288 500 H112Z' fill='{CLAY}'/>")
    o.append(f"<path d='M118 410 Q118 402 128 402 H272 Q282 402 282 410 L283 420 H117Z' fill='{CLAY_D}'/>")
    o.append(f"<path d='M166 494 V456 Q166 438 200 438 Q234 438 234 456 V494Z' fill='#2A0E06'/>")
    o.append(f"<path d='M160 494 V454 Q160 432 200 432 Q240 432 240 454 V494' fill='none' stroke='#E8C58E' stroke-width='3'/>")
    for x in (134, 152, 248, 266):   # turmeric and kumkum dots on the chulha
        o.append(f"<circle cx='{x}' cy='448' r='3.2' fill='{TURM}'/><circle cx='{x}' cy='466' r='3.2' fill='{KUM}'/>")
    # the pot's inside, seen through the rim (the milk and the pot front sit above this)
    o.append(f"<ellipse cx='{CX}' cy='{RIM}' rx='{RX_}' ry='{RY_}' fill='#5A3A10'/>")
    return stage(''.join(o), d)

def fire(high):
    rnd = random.Random(11 if high else 10)
    o = []
    if high: o.append("<ellipse cx='200' cy='470' rx='70' ry='40' fill='#FFB547' opacity='.25'/>")
    for (x1, x2) in [(170, 228), (176, 224)]:   # wood
        o.append(f"<path d='M{x1} 492 L{x2} 480' stroke='#4A2410' stroke-width='6' stroke-linecap='round'/>")
    n = 7 if high else 5
    for i in range(n):
        x = 176 + i * (48 / (n - 1)); hh = rnd.uniform(26, 40) * (1.25 if high else .8)
        o.append(f"<path d='M{f(x - 9)} 490 Q{f(x - 10)} {f(490 - hh * .5)} {f(x)} {f(490 - hh)} Q{f(x + 10)} {f(490 - hh * .5)} {f(x + 9)} 490Z' fill='{'#FF8A1E' if i % 2 else '#FFB12E'}'/>")
        o.append(f"<path d='M{f(x - 4)} 490 Q{f(x - 4)} {f(490 - hh * .35)} {f(x)} {f(490 - hh * .6)} Q{f(x + 4)} {f(490 - hh * .35)} {f(x + 4)} 490Z' fill='#FFE7A0'/>")
    # the glow on the pot's base when the fire is high
    if high: o.append("<ellipse cx='200' cy='404' rx='60' ry='8' fill='#FFB547' opacity='.45'/>")
    return stage(''.join(o))

def milk():   # the milk surface inside the rim, at rest
    return stage(f"<ellipse cx='{CX}' cy='{RIM + 2}' rx='{RX_ - 4}' ry='{RY_ - 3}' fill='{MILK}'/><ellipse cx='{CX - 10}' cy='{RIM}' rx='18' ry='2.2' fill='#FFFFFF'/>")

def pot():   # the brass pot from the front: lip, neck, round body, mango leaves tied at the neck, kumkum and turmeric
    d = (f"<linearGradient id='br' x1='0' y1='0' x2='1' y2='0'><stop offset='0' stop-color='{BRASS_D}'/><stop offset='.3' stop-color='{BRASS_L}'/>"
         f"<stop offset='.55' stop-color='{BRASS}'/><stop offset='1' stop-color='#7A520E'/></linearGradient>")
    o = [f"<path d='M{CX - RX_} {RIM} A{RX_} {RY_} 0 0 0 {CX + RX_} {RIM} L{CX + 44} 318 C{CX + 96} 336 {CX + 96} 398 {CX + 46} 406 H{CX - 46} C{CX - 96} 398 {CX - 96} 336 {CX - 44} 318Z' fill='url(#br)'/>",
         f"<path d='M{CX - RX_} {RIM} A{RX_} {RY_} 0 0 0 {CX + RX_} {RIM}' fill='none' stroke='{BRASS_L}' stroke-width='3'/>",
         f"<path d='M{CX - RX_ - 2} {RIM} A{RX_ + 2} {RY_ + 2} 0 0 0 {CX + RX_ + 2} {RIM}' fill='none' stroke='#7A520E' stroke-width='1.2'/>",
         f"<path d='M{CX - 66} 352 Q{CX} 366 {CX + 66} 352' stroke='#7A520E' stroke-width='1' fill='none' opacity='.6'/>",
         f"<ellipse cx='{CX - 34}' cy='358' rx='10' ry='26' fill='#FFF3C4' opacity='.35' transform='rotate(14 {CX - 34} 358)'/>"]
    # the string at the neck and the mango leaves
    o.append(f"<path d='M{CX - 47} 316 Q{CX} 328 {CX + 47} 316' stroke='{KUM}' stroke-width='2.4' fill='none'/><path d='M{CX - 47} 316 Q{CX} 328 {CX + 47} 316' stroke='{TURM}' stroke-width='2.4' fill='none' stroke-dasharray='3 3'/>")
    for i, (x, rot) in enumerate([(CX - 38, 18), (CX - 19, 8), (CX, 0), (CX + 19, -8), (CX + 38, -18)]):
        o.append(mango(x, 320 + 4 * math.cos((x - CX) / 40), rot, .8))
    # turmeric and kumkum marks on the belly
    o.append(f"<circle cx='{CX}' cy='372' r='9' fill='{TURM}'/><circle cx='{CX}' cy='372' r='4.2' fill='{KUM}'/>")
    for dx in (-34, 34): o.append(f"<circle cx='{CX + dx}' cy='378' r='4' fill='{TURM}'/><circle cx='{CX + dx}' cy='378' r='1.8' fill='{KUM}'/>")
    return stage(''.join(o), d)

def foam():   # the milk rising over the rim: a foamy dome, wider than the rim, its base hidden inside the pot
    rnd = random.Random(5)
    o = [f"<path d='M{CX - 56} 304 C{CX - 60} 278 {CX - 40} 254 {CX} 252 C{CX + 40} 254 {CX + 60} 278 {CX + 56} 304 Q{CX} 320 {CX - 56} 304Z' fill='{MILK}'/>"]
    for _ in range(26):
        a = rnd.uniform(math.pi * 1.05, math.pi * 1.95); r = rnd.uniform(.55, .95)
        x, y = CX + 54 * r * math.cos(a), 300 + 46 * r * math.sin(a)
        rr = rnd.uniform(5, 11)
        o.append(f"<circle cx='{f(x)}' cy='{f(y)}' r='{f(rr)}' fill='#FFFFFF'/><circle cx='{f(x)}' cy='{f(y)}' r='{f(rr)}' fill='none' stroke='#EDE3CF' stroke-width='.8'/>")
    o.append(f"<ellipse cx='{CX - 16}' cy='266' rx='14' ry='5' fill='#FFFFFF'/>")
    return stage(''.join(o))

def spill():   # milk running over the lip and down the pot (drawn over the pot): a wavy sheet under the lip and tapering drips
    rnd = random.Random(9)
    lip = lambda x: 300 + 10 * (1 - ((x - CX) / 54) ** 2)
    pts = [(x, lip(x) + 7 + rnd.uniform(-2, 3)) for x in range(CX - 54, CX + 55, 6)]
    sheet = f"M{CX - 55} {f(lip(CX - 55) - 4)} " + ' '.join(f"L{f(x)} {f(lip(x) - 5)}" for x in range(CX - 54, CX + 55, 6)) + ' ' + ' '.join(f"L{f(x)} {f(y)}" for x, y in reversed(pts)) + 'Z'
    o = [f"<path d='{sheet}' fill='{MILK}'/>"]
    for (x, L, w) in [(CX - 42, 48, 9), (CX - 16, 26, 7), (CX + 10, 62, 10), (CX + 34, 38, 8), (CX - 52, 18, 6), (CX + 50, 22, 6)]:
        y0 = lip(x) + 4; yd = y0 + L; r = w * .62
        o.append(f"<path d='M{f(x - w / 2)} {f(y0)} C{f(x - w / 2)} {f(y0 + L * .45)} {f(x - w * .28)} {f(y0 + L * .55)} {f(x - r)} {f(yd)} "
                 f"A{f(r)} {f(r)} 0 1 0 {f(x + r)} {f(yd)} C{f(x + w * .28)} {f(y0 + L * .55)} {f(x + w / 2)} {f(y0 + L * .45)} {f(x + w / 2)} {f(y0)}Z' fill='{MILK}'/>"
                 f"<path d='M{f(x + r * .9)} {f(yd)} A{f(r)} {f(r)} 0 0 1 {f(x - r * .3)} {f(yd + r * .95)}' stroke='#E5D8BE' stroke-width='1.2' fill='none'/>"
                 f"<circle cx='{f(x - r * .35)}' cy='{f(yd - r * .2)}' r='{f(r * .28)}' fill='#FFFFFF'/>")
    return stage(''.join(o))

def band():   # page divider: a mango-leaf toran (240 x 34)
    o = ["<path d='M4 6 Q120 16 236 6' stroke='#7A4A20' stroke-width='1.6' fill='none'/>"]
    for i in range(11):
        t = i / 10; x = 4 + 232 * t; y = 6 + 10 * 4 * t * (1 - t)
        o.append(mango(x, y, (t - .5) * -14, .62) if i % 2 == 0 else marigold(x, y + 5, 4.6))
    return svg(240, 34, ''.join(o))

def emblem():   # the brass pot on the chulha with the milk spilling over (cover and closing), 240 x 260
    parts = [fire(True), pot(), foam(), spill()]
    defs = ''.join(p[p.index('<defs>') + 6:p.index('</defs>')] for p in parts)
    w = wall(); defs += w[w.index('<defs>') + 6:w.index('</defs>')]
    wb = w[w.index('</defs>') + 7:-6]
    chulha = wb[wb.index("<ellipse cx='200' cy='504'"):]
    body = chulha + ''.join(p[p.index('</defs>') + 7:-6] for p in parts)
    return svg(240, 260, f"<svg x='-52' y='-200' width='344' height='516' viewBox='0 0 400 600'>{body}</svg>", defs)

save('wall.svg', wall()); save('fire.svg', fire(False)); save('fire-high.svg', fire(True)); save('milk.svg', milk())
save('pot.svg', pot()); save('foam.svg', foam()); save('spill.svg', spill()); save('band.svg', band()); save('emblem.svg', emblem())
