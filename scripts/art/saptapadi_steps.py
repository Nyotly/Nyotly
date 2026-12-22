"""Saptapadi (saptapadi-wedding-001): original artwork for a wedding told through the seven steps (saptapadi), seen from
above: the mandap floor in deep sindoor red with a white rice-flour chowk at its edges, marigold garlands in the corners,
a copper agni kund in the middle with its fire, and a white rice-flour path round the fire on which seven pairs of
kumkum footprints appear one after another. Drawn from scratch for NYOTLY.
Writes SVGs to public/engine/templates/saptapadi-wedding-001/assets/.

Every stage layer is 400 x 600, drawn in its final place. The fire's centre is (200, 250); the path is an ellipse round
it (rx 128, ry 150). Step k (1..7) sits at angle a_k on that path; its pivot is printed below for the CSS. The names
plaque in code sits at x 70..330, y 448..560."""
import math, os, random
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'engine', 'templates', 'saptapadi-wedding-001', 'assets')
os.makedirs(OUT, exist_ok=True)
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
def svg(w, h, body, defs=''):
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}'><defs>{defs}</defs>{body}</svg>"
def stage(body, defs=''): return svg(400, 600, body, defs)
def save(name, s): open(os.path.join(OUT, name), 'w').write(s); print(name, len(s))

RED, RED_D, RICE, KUMKUM, MARI, MARI_D, LEAF, GOLD, COPPER = '#8E1A22', '#6A1018', '#FFF6E6', '#C8102E', '#F29A1D', '#D9700E', '#3E7A34', '#E7B54A', '#B5652B'
CX, CY, RX, RY = 200, 250, 128, 150
# the seven steps go round the fire clockwise, starting at the bottom left (the couple begin west of the fire, facing north)
ANG = [math.radians(a) for a in (118, 160, 202, 244, 286, 328, 10)]

def marigold(x, y, r, c=MARI):
    petals = ''.join(f"<circle cx='{f(x + r * .55 * math.cos(i * math.pi / 4))}' cy='{f(y + r * .55 * math.sin(i * math.pi / 4))}' r='{f(r * .5)}' fill='{c}'/>" for i in range(8))
    return petals + f"<circle cx='{f(x)}' cy='{f(y)}' r='{f(r * .55)}' fill='{MARI_D}'/><circle cx='{f(x)}' cy='{f(y)}' r='{f(r * .22)}' fill='#A84F08'/>"

def floor():
    d = ("<radialGradient id='fl' cx='.5' cy='.42' r='.75'><stop offset='0' stop-color='#A8242C'/><stop offset='.7' stop-color='#8E1A22'/><stop offset='1' stop-color='#5E0E15'/></radialGradient>"
         "<pattern id='tx' width='18' height='18' patternUnits='userSpaceOnUse'><circle cx='4' cy='5' r='.7' fill='#FFFFFF' opacity='.05'/><circle cx='13' cy='12' r='.9' fill='#000000' opacity='.06'/></pattern>")
    o = ["<rect width='400' height='600' fill='url(#fl)'/><rect width='400' height='600' fill='url(#tx)'/>"]
    # rice-flour chowk border: a double line with dots and small lotus corners
    o.append(f"<rect x='14' y='14' width='372' height='572' rx='6' fill='none' stroke='{RICE}' stroke-width='3' opacity='.9'/>"
             f"<rect x='24' y='24' width='352' height='552' rx='4' fill='none' stroke='{RICE}' stroke-width='1.2' opacity='.75'/>")
    for x in range(36, 372, 16):
        o.append(f"<circle cx='{x}' cy='19' r='1.6' fill='{RICE}' opacity='.85'/><circle cx='{x}' cy='581' r='1.6' fill='{RICE}' opacity='.85'/>")
    for y in range(36, 572, 16):
        o.append(f"<circle cx='19' cy='{y}' r='1.6' fill='{RICE}' opacity='.85'/><circle cx='381' cy='{y}' r='1.6' fill='{RICE}' opacity='.85'/>")
    # marigold garlands curling in the four corners
    for (cx, cy, sx, sy) in [(24, 24, 1, 1), (376, 24, -1, 1), (24, 576, 1, -1), (376, 576, -1, -1)]:
        for i in range(9):
            t = i / 8; a = t * math.pi / 2
            x = cx + sx * (10 + 56 * math.sin(a)); y = cy + sy * (10 + 56 * (1 - math.cos(a)))
            if i % 3 == 1: o.append(f"<path d='M{f(x)} {f(y)} q{f(sx * 7)} {f(sy * -3)} {f(sx * 12)} {f(sy * 2)} q{f(sx * -6)} {f(sy * 6)} {f(sx * -12)} {f(sy * -2)}Z' fill='{LEAF}'/>")
            o.append(marigold(x, y, 6.5, MARI if i % 2 else '#F6B73C'))
    # the rice-flour path round the fire: a wide soft band with dotted edges
    o.append(f"<ellipse cx='{CX}' cy='{CY}' rx='{RX}' ry='{RY}' fill='none' stroke='{RICE}' stroke-width='34' opacity='.93'/>")
    o.append(f"<ellipse cx='{CX}' cy='{CY}' rx='{RX + 17}' ry='{RY + 17}' fill='none' stroke='#E9D8BC' stroke-width='1.4' stroke-dasharray='1 6' stroke-linecap='round'/>")
    o.append(f"<ellipse cx='{CX}' cy='{CY}' rx='{RX - 17}' ry='{RY - 17}' fill='none' stroke='#E9D8BC' stroke-width='1.4' stroke-dasharray='1 6' stroke-linecap='round'/>")
    # seven small rice mounds with a betel leaf, one beside each step, on the outer side of the path
    for a in ANG:
        x, y = CX + (RX + 32) * math.cos(a), CY + (RY + 32) * math.sin(a)
        o.append(f"<ellipse cx='{f(x)}' cy='{f(y)}' rx='9' ry='7' fill='{RICE}'/><path d='M{f(x - 6)} {f(y - 2)} q6 -9 12 0 q-6 7 -12 0Z' fill='{LEAF}'/><circle cx='{f(x)}' cy='{f(y + 1)}' r='1.8' fill='{KUMKUM}'/>")
    # the agni kund from above: stepped copper square, mango wood, ash
    o.append("<ellipse cx='200' cy='256' rx='70' ry='66' fill='#3A0508' opacity='.45'/>")
    for k, (s, c) in enumerate([(56, '#8C4A1E'), (46, '#B5652B'), (36, '#D08A4E'), (26, '#5A2E14')]):
        o.append(f"<rect x='{200 - s}' y='{250 - s}' width='{2 * s}' height='{2 * s}' rx='{3 if k < 3 else 2}' fill='{c}'/>")
        if k < 3: o.append(f"<rect x='{200 - s}' y='{250 - s}' width='{2 * s}' height='{2 * s}' rx='3' fill='none' stroke='#E9A86A' stroke-width='1' opacity='.6'/>")
    for (x1, y1, x2, y2) in [(178, 232, 222, 268), (222, 232, 178, 268), (176, 250, 224, 250), (200, 226, 200, 274)]:
        o.append(f"<path d='M{x1} {y1} L{x2} {y2}' stroke='#6B3A1A' stroke-width='7' stroke-linecap='round'/><path d='M{x1} {y1} L{x2} {y2}' stroke='#8A5226' stroke-width='3' stroke-linecap='round'/>")
    # kumkum swastik marks on the kund's four sides and a few scattered rice grains and rose petals
    rnd = random.Random(4)
    for _ in range(70):
        a = rnd.uniform(0, 2 * math.pi); rr = rnd.uniform(70, 230)
        x, y = 200 + rr * math.cos(a) * .9, 250 + rr * math.sin(a) * 1.05
        if 30 < x < 370 and 30 < y < 440 and abs((x - CX) ** 2 / RX ** 2 + (y - CY) ** 2 / RY ** 2 - 1) > .28:
            o.append(f"<ellipse cx='{f(x)}' cy='{f(y)}' rx='1.6' ry='.8' fill='{RICE}' opacity='.8' transform='rotate({rnd.randint(0, 180)} {f(x)} {f(y)})'/>")
    return stage(''.join(o), d)

def fire(bright):   # the fire from above: tongues radiating from the centre
    d = ("<radialGradient id='fg' cx='.5' cy='.5' r='.5'><stop offset='0' stop-color='#FFE9A8' stop-opacity='.95'/><stop offset='.45' stop-color='#FFB547' stop-opacity='.55'/><stop offset='1' stop-color='#FF7A1A' stop-opacity='0'/></radialGradient>")
    rnd = random.Random(8 if bright else 7)
    tongues = ''
    n = 14
    for i in range(n):
        a = i / n * 2 * math.pi + rnd.uniform(-.1, .1); L = rnd.uniform(18, 30) * (1.35 if bright else 1)
        x1, y1 = 200 + L * math.cos(a), 250 + L * math.sin(a)
        w = .28
        tongues += (f"<path d='M200 250 Q{f(200 + L * .5 * math.cos(a - w))} {f(250 + L * .5 * math.sin(a - w))} {f(x1)} {f(y1)} "
                    f"Q{f(200 + L * .5 * math.cos(a + w))} {f(250 + L * .5 * math.sin(a + w))} 200 250Z' fill='{'#FFB12E' if i % 2 else '#FF8A1E'}'/>")
    core = "<circle cx='200' cy='250' r='12' fill='#FFE7A0'/><circle cx='200' cy='250' r='6' fill='#FFF8DC'/>"
    glow = f"<circle cx='200' cy='250' r='{90 if bright else 60}' fill='url(#fg)'/>"
    return stage(glow + tongues + core, d)

def foot(x, y, rot, s, left):   # a kumkum footprint (sole and five toes), pointing up before rotation
    m = -1 if left else 1
    sole = (f"<path d='M0 -14 C{6 * m} -14 {8 * m} -6 {7 * m} 2 C{6 * m} 9 {4 * m} 14 0 15 C{-4 * m} 15 {-5 * m} 9 {-4 * m} 3 C{-3 * m} -4 {-5 * m} -14 0 -14Z' fill='{KUMKUM}'/>"
            f"<ellipse cx='{-.2 * m}' cy='2' rx='{2.4}' ry='4' fill='#E0414F' opacity='.55'/>")
    toes = ''.join(f"<ellipse cx='{f((tx) * m)}' cy='{f(ty)}' rx='{f(tr)}' ry='{f(tr * 1.15)}' fill='{KUMKUM}'/>" for tx, ty, tr in [(-2.5, -19, 2.6), (1.6, -19.6, 2.1), (4.8, -18, 1.8), (7, -15.6, 1.5), (8.4, -12.6, 1.3)])
    return f"<g transform='translate({f(x)} {f(y)}) rotate({f(rot)}) scale({s})'>{sole}{toes}</g>"

def step(k):   # pair k: two footprints side by side on the path, pointing along it (clockwise)
    a = ANG[k]
    x, y = CX + RX * math.cos(a), CY + RY * math.sin(a)
    tx, ty = -RX * math.sin(a), RY * math.cos(a)          # tangent, clockwise in screen space
    rot = math.degrees(math.atan2(ty, tx)) + 90
    nx, ny = math.cos(a), math.sin(a)                      # outward
    off = 7.5   # walking clockwise, the left foot is on the outer side of the path
    body = foot(x + nx * off, y + ny * off - 0, rot, .9, True) + foot(x - nx * off, y - ny * off, rot, .9, False)
    return stage(body), (x, y)

def plaque_frame():   # the names plaque laid on the floor: rice-flour lotus frame (text goes on in code)
    o = [f"<rect x='70' y='448' width='260' height='112' rx='10' fill='{RICE}'/><rect x='77' y='455' width='246' height='98' rx='7' fill='none' stroke='{KUMKUM}' stroke-width='1.4'/>"]
    for (x, y) in [(84, 462), (316, 462), (84, 546), (316, 546)]:
        o.append(f"<circle cx='{x}' cy='{y}' r='2.4' fill='{KUMKUM}'/>")
    o.append(marigold(200, 448, 9) + marigold(70, 504, 7) + marigold(330, 504, 7))
    return stage(''.join(o))

def band():   # page divider: seven small kumkum footprint pairs in a line (240 x 30)
    o = []
    for i in range(7):
        x = 22 + i * 32.6
        o.append(foot(x - 4, 15, 90, .42, True) + foot(x + 4, 15, 90, .42, False))
    return svg(240, 30, ''.join(o))

def emblem():   # the kund with its fire and the seven steps round it, for the cover and the closing (240 x 260)
    fl = floor(); fi = fire(True)
    defs = fl[fl.index('<defs>') + 6:fl.index('</defs>')] + fi[fi.index('<defs>') + 6:fi.index('</defs>')]
    fb = fl[fl.index('</defs>') + 7:-6]
    fb = fb[fb.index(f"<ellipse cx='{CX}' cy='{CY}' rx='{RX}'"):]
    steps = ''.join(step(k)[0].split('</defs>')[1][:-6] for k in range(7))
    disc = (f"<ellipse cx='{CX}' cy='{CY}' rx='{RX + 44}' ry='{RY + 44}' fill='url(#fl)'/>"
            f"<ellipse cx='{CX}' cy='{CY}' rx='{RX + 44}' ry='{RY + 44}' fill='none' stroke='{MARI}' stroke-width='5'/>"
            f"<ellipse cx='{CX}' cy='{CY}' rx='{RX + 37}' ry='{RY + 37}' fill='none' stroke='{RICE}' stroke-width='1.5' stroke-dasharray='1 6' stroke-linecap='round'/>")
    inner = disc + fb + fi[fi.index('</defs>') + 7:-6] + steps
    return svg(240, 260, f"<svg x='-8' y='-30' width='256' height='384' viewBox='0 0 400 600'>{inner}</svg>", defs)

save('floor.svg', floor()); save('fire.svg', fire(False)); save('fire-high.svg', fire(True))
for k in range(7):
    s, p = step(k); save(f'step{k + 1}.svg', s); print('  pivot', k + 1, round(p[0] / 4, 2), '%', round(p[1] / 6, 2), '%')
save('plaque.svg', plaque_frame()); save('band.svg', band()); save('emblem.svg', emblem())
