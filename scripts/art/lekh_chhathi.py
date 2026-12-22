"""Lekh (lekh-baby-001): original artwork for a Chhathi, the sixth-night ceremony for a new baby. In many homes in Bihar,
Uttar Pradesh and Mithila a pen, ink and a blank book are left by the baby on the sixth night, so that Vidhata can come
and write the child's fortune. Here a red bahi, the cloth-bound book, rests closed on a carved wooden rehal at night,
with a clay diya on the left and a brass inkpot holding a reed pen on the right, aripan in rice paste on the mud floor
and the crescent moon in the window. Tapped, the book opens, the pen writes four lines of fortune on the left page and
the child's name appears on the right. Drawn from scratch for NYOTLY. Writes SVGs to
public/engine/templates/lekh-baby-001/assets/.

Every stage layer is 400 x 600 and drawn in its final place. The open book: left page x 62..198, right page x 202..338,
both y 292..472; the red boards 6 units larger all round; the spine on x 200. The closed cover lies over the right page.
The pen's tip rests in the inkpot's mouth at (322, 506). The four written lines on the left page run along y 336, 366,
396 and 426 from x 78 to 184 (the last to 150); the page there is flat PAGE so that the code can hide a line under a strip
of the same colour and slide the strip away behind the pen."""
import math, os, random
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'engine', 'templates', 'lekh-baby-001', 'assets')
os.makedirs(OUT, exist_ok=True)
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
def svg(w, h, body, defs='', vb=None):
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='{vb or f'0 0 {w} {h}'}'><defs>{defs}</defs>{body}</svg>"
def stage(body, defs=''): return svg(400, 600, body, defs)
def save(name, s): open(os.path.join(OUT, name), 'w').write(s); print(name, len(s))

NIGHT, NIGHT2, SKY, MOON, FLOOR, FLOOR2, ARIPAN, WOOD, WOOD_D, WOOD_L = '#1D1F3E', '#2A2C55', '#0F1230', '#F7E7B4', '#5B2C20', '#6E3826', '#F4E9D6', '#7A4524', '#4E2914', '#A8673A'
RED, RED_D, RED_L, GOLD, GOLD_D, PAGE, PAGE_D, INK, KUMKUM, BRASS, BRASS_D, BRASS_L = '#B3261E', '#7E1712', '#D2452F', '#E2A42B', '#A9731A', '#F6EAD0', '#E2CFA9', '#2A1F3D', '#C8261C', '#C9932E', '#8A5F16', '#F2CF7A'
L_LINES = [(78, 184, 336), (78, 184, 366), (78, 184, 396), (78, 150, 426)]
TIP = (322, 506)

# ── the room: wall, window with the moon, mango-leaf toran, mud floor with aripan, the rehal, the diya's clay base ──
def toran(y0=14):
    o = [f"<path d='M-5 {y0} Q200 {y0 + 18} 405 {y0}' stroke='#6B4A2A' stroke-width='2' fill='none'/>"]
    for i in range(17):
        x = 6 + i * 24.5; t = x / 400; y = y0 + 18 * 4 * t * (1 - t) * .5 + 2
        c = ['#3F7A3A', '#5C9A45', '#2F6531'][i % 3]
        o.append(f"<path d='M{f(x)} {f(y)} q-7 12 0 30 q7 -18 0 -30z' fill='{c}'/><path d='M{f(x)} {f(y + 2)} v24' stroke='#A9C98A' stroke-width='.7' stroke-opacity='.7'/>")
        if i % 2: o.append(f"<circle cx='{f(x + 12)}' cy='{f(y + 5)}' r='4.2' fill='#F29A1D'/><circle cx='{f(x + 12)}' cy='{f(y + 5)}' r='1.6' fill='#C4610F'/>")
    return ''.join(o)

def aripan(cx, cy, s=1.0):
    st = f"stroke='{ARIPAN}' stroke-width='{f(2.4 * s)}' fill='none' stroke-linecap='round'"
    o = [f"<g transform='translate({cx} {cy}) scale({s} {s * .36})'>"]
    o.append(f"<circle r='26' {st}/><circle r='9' fill='{ARIPAN}'/>")
    for k in range(8):
        a = k * math.pi / 4
        x1, y1 = 30 * math.cos(a), 30 * math.sin(a); x2, y2 = 62 * math.cos(a), 62 * math.sin(a)
        nx, ny = -math.sin(a), math.cos(a)
        o.append(f"<path d='M{f(x1)} {f(y1)} Q{f((x1 + x2) / 2 + nx * 16)} {f((y1 + y2) / 2 + ny * 16)} {f(x2)} {f(y2)} Q{f((x1 + x2) / 2 - nx * 16)} {f((y1 + y2) / 2 - ny * 16)} {f(x1)} {f(y1)}' {st}/>")
        o.append(f"<circle cx='{f(74 * math.cos(a))}' cy='{f(74 * math.sin(a))}' r='3.4' fill='{ARIPAN}'/>")
    for k in range(24):
        a = k * math.pi / 12
        o.append(f"<circle cx='{f(88 * math.cos(a))}' cy='{f(88 * math.sin(a))}' r='1.8' fill='{ARIPAN}'/>")
    o.append('</g>')
    return ''.join(o)

def rehal():
    o = []
    # two crossing legs, then the carved board the book sits on
    for sx in (-1, 1):
        x0 = 200 + sx * 40; x1 = 200 - sx * 112
        o.append(f"<path d='M{x0 - 10} 470 L{x0 + 10} 470 L{x1 + 12 * sx * -1 + 6} 566 L{x1 - 6} 566 Z' fill='{WOOD_D if sx > 0 else WOOD}'/>")
    o.append(f"<path d='M62 468 H338 L328 494 H72 Z' fill='{WOOD}'/><path d='M62 468 H338 L336 474 H64 Z' fill='{WOOD_L}'/>")
    for i in range(9):
        x = 86 + i * 29
        o.append(f"<path d='M{x} 478 q6 -6 12 0 q-6 10 -12 0z' fill='{WOOD_D}'/><circle cx='{x + 6}' cy='{f(487)}' r='1.6' fill='{WOOD_D}'/>")
    o.append(f"<ellipse cx='200' cy='566' rx='130' ry='6' fill='#000000' fill-opacity='.25'/>")
    return ''.join(o)

def diya_base(cx=74, cy=528):
    return (f"<ellipse cx='{cx}' cy='{cy + 14}' rx='34' ry='6' fill='#000000' fill-opacity='.3'/>"
            f"<path d='M{cx - 32} {cy} Q{cx} {cy + 28} {cx + 32} {cy} Q{cx + 40} {cy - 4} {cx + 46} {cy - 9} Q{cx + 30} {cy - 2} {cx + 24} {cy - 4} Z' fill='#B5552B'/>"
            f"<path d='M{cx - 32} {cy} Q{cx} {cy + 8} {cx + 30} {cy - 2}' stroke='#E08A4E' stroke-width='2' fill='none'/>"
            f"<ellipse cx='{cx - 2}' cy='{cy - 1}' rx='29' ry='5' fill='#6E2D14'/><ellipse cx='{cx - 2}' cy='{cy}' rx='24' ry='3.4' fill='#D8A64A'/>"
            f"<path d='M{cx + 30} {cy - 4} q4 -4 8 -12' stroke='#F4E9D6' stroke-width='2.4' stroke-linecap='round' fill='none'/>"
            + ''.join(f"<circle cx='{f(cx - 22 + k * 9)}' cy='{f(cy + 9 + (2 if k in (1, 4) else 4))}' r='1.4' fill='#F4E9D6' fill-opacity='.8'/>" for k in range(6)))

def fish(x, y, s, flip=False):
    st = f"stroke='{ARIPAN}' stroke-width='1.4' fill='none' stroke-linecap='round' stroke-linejoin='round'"
    o = [f"<g transform='translate({x} {y}) scale({-s if flip else s} {s})' opacity='.9'>"]
    o.append(f"<path d='M-30 0 Q-6 -18 22 0 Q-6 18 -30 0 Z' {st}/><path d='M22 0 L36 -11 L32 0 L36 11 Z' fill='{KUMKUM}' stroke='{ARIPAN}' stroke-width='1.2'/>")
    o.append(f"<circle cx='-20' cy='-2' r='3.4' fill='{ARIPAN}'/><circle cx='-20' cy='-2' r='1.4' fill='{NIGHT}'/>")
    o.append(f"<path d='M-14 -9 Q-10 0 -14 9 M-8 -11 Q-4 0 -8 11' {st}/>")
    for k in range(5):
        o.append(f"<path d='M{-2 + k * 4.4} {-9 + k * 1.5} V{9 - k * 1.5}' stroke='{KUMKUM}' stroke-width='1.6'/>")
    o.append('</g>')
    return ''.join(o)

def lotus(x, y, s):
    st = f"stroke='{ARIPAN}' stroke-width='1.4' fill='none' stroke-linecap='round'"
    o = [f"<g transform='translate({x} {y}) scale({s})' opacity='.9'>"]
    o.append(f"<path d='M0 0 Q-9 -18 0 -36 Q9 -18 0 0Z' fill='{KUMKUM}' stroke='{ARIPAN}' stroke-width='1.3'/>")
    o.append(f"<path d='M-2 0 Q-22 -6 -26 -26 Q-10 -20 -2 0 M2 0 Q22 -6 26 -26 Q10 -20 2 0' {st}/>")
    o.append(f"<path d='M-4 2 Q-30 4 -38 -10 Q-18 -10 -4 2 M4 2 Q30 4 38 -10 Q18 -10 4 2' {st}/>")
    o.append(f"<path d='M0 2 V40 M0 22 q-12 -4 -18 4 q10 6 18 -4' {st}/><path d='M-40 42 H40' {st}/>")
    for k in range(9): o.append(f"<circle cx='{-32 + k * 8}' cy='48' r='1.6' fill='{ARIPAN}'/>")
    o.append('</g>')
    return ''.join(o)

def wallband(y):
    o = [f"<path d='M0 {y} H400 M0 {y + 14} H400' stroke='{ARIPAN}' stroke-width='1.1' stroke-opacity='.75'/>"]
    for k in range(25):
        x = k * 16 + 4
        o.append(f"<path d='M{x} {y + 13} L{x + 6} {y + 2} L{x + 12} {y + 13}' fill='{KUMKUM if k % 2 else GOLD}' fill-opacity='.85'/>")
    return ''.join(o)

def room():
    d = (f"<linearGradient id='wall' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{NIGHT}'/><stop offset='1' stop-color='{NIGHT2}'/></linearGradient>"
         f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{SKY}'/><stop offset='1' stop-color='#26305E'/></linearGradient>"
         f"<linearGradient id='fl' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{FLOOR}'/><stop offset='1' stop-color='{FLOOR2}'/></linearGradient>"
         "<pattern id='lime' width='9' height='9' patternUnits='userSpaceOnUse'><circle cx='2' cy='3' r='.7' fill='#FFFFFF' fill-opacity='.05'/><circle cx='7' cy='7' r='.5' fill='#000000' fill-opacity='.12'/></pattern>")
    o = [f"<rect width='400' height='600' fill='url(#wall)'/><rect width='400' height='262' fill='url(#lime)'/>"]
    # the window: an arch with the crescent moon, stars and two bars
    o.append(f"<path d='M136 236 V118 A64 64 0 0 1 264 118 V236 Z' fill='#3A2A20'/><path d='M146 230 V120 A54 54 0 0 1 254 120 V230 Z' fill='url(#sky)'/>")
    rnd = random.Random(6)
    for _ in range(22):
        x, y = rnd.uniform(152, 248), rnd.uniform(86, 224)
        if (x - 200) ** 2 + (y - 120) ** 2 > 52 ** 2 and y < 120: continue
        o.append(f"<circle cx='{f(x)}' cy='{f(y)}' r='{f(rnd.uniform(.6, 1.6))}' fill='#FFF4D6' fill-opacity='{f(rnd.uniform(.5, 1))}'/>")
    o.append(f"<circle cx='222' cy='122' r='19' fill='{MOON}'/><circle cx='230' cy='116' r='17' fill='#121633'/>")
    o.append(f"<circle cx='222' cy='122' r='34' fill='{MOON}' fill-opacity='.06'/>")
    for x in (182, 218): o.append(f"<rect x='{x - 2}' y='70' width='4' height='160' fill='#3A2A20'/>")
    o.append(f"<rect x='128' y='234' width='144' height='10' rx='2' fill='#4A3426'/>")
    o.append(fish(70, 150, 1.1) + fish(70, 188, 1.1, True) + lotus(332, 160, 1.05))
    o.append(wallband(244))
    o.append(toran())
    # the mud floor with aripan
    o.append(f"<rect y='262' width='400' height='338' fill='url(#fl)'/><rect y='262' width='400' height='4' fill='#3E1C12'/>")
    o.append(f"<rect y='262' width='400' height='338' fill='url(#lime)'/>")
    o.append(aripan(200, 588, 1.55))
    for x in (28, 372):
        o.append(f"<g opacity='.85'>" + ''.join(f"<circle cx='{x}' cy='{300 + k * 26}' r='2.2' fill='{ARIPAN}'/>" for k in range(10)) + "</g>")
    o.append(rehal())
    o.append(diya_base())
    return stage(''.join(o), d)

# ── the book: two open pages on red boards, the closed cover, the cover's gold work ──
def boards(side):
    x = 56 if side == 'L' else 200
    return (f"<rect x='{x}' y='286' width='144' height='192' rx='4' fill='{RED_D}'/>"
            f"<rect x='{x}' y='286' width='144' height='192' rx='4' fill='none' stroke='{GOLD_D}' stroke-width='1' stroke-opacity='.6'/>")

def page(side):
    x0, x1 = (62, 198) if side == 'L' else (202, 338)
    d = (f"<linearGradient id='sp{side}' x1='{0 if side == 'R' else 1}' y1='0' x2='{1 if side == 'R' else 0}' y2='0'>"
         f"<stop offset='0' stop-color='#BFA47A' stop-opacity='.55'/><stop offset='.09' stop-color='{PAGE}' stop-opacity='0'/></linearGradient>")
    o = [boards(side)]
    # a few page edges under the top page
    for k in (3, 2, 1):
        o.append(f"<rect x='{x0 - (k if side == 'L' else -k) * .0}' y='{292 + k * 1.2}' width='136' height='180' fill='{PAGE_D}' transform='translate({-k * 1.3 if side == 'L' else k * 1.3} 0)'/>")
    o.append(f"<rect x='{x0}' y='292' width='136' height='180' fill='{PAGE}'/>")
    o.append(f"<rect x='{x0}' y='292' width='136' height='180' fill='url(#sp{side})'/>")
    # the bahi's red folds: two red rules down the outer margin, a red line under the top
    if side == 'L':
        o.append(f"<path d='M70 300 V464 M74 300 V464' stroke='{KUMKUM}' stroke-width='.9' stroke-opacity='.6'/><path d='M66 316 H194' stroke='{KUMKUM}' stroke-width='.9' stroke-opacity='.55'/>")
        o.append(f"<path d='M130 304 l4 -5 l4 5 l-4 5z' fill='{KUMKUM}'/>")
    else:
        o.append(f"<path d='M330 300 V464 M326 300 V464' stroke='{KUMKUM}' stroke-width='.9' stroke-opacity='.6'/><path d='M206 316 H334' stroke='{KUMKUM}' stroke-width='.9' stroke-opacity='.55'/>")
        o.append(f"<path d='M270 304 l4 -5 l4 5 l-4 5z' fill='{KUMKUM}'/>")
        # a small kumkum lotus at the foot of the page
        o.append(f"<g transform='translate(270 456)' fill='none' stroke='{KUMKUM}' stroke-width='1.3' stroke-linecap='round'>"
                 "<path d='M0 0 q-6 -8 0 -16 q6 8 0 16z'/><path d='M-2 0 q-10 -2 -14 -10 q8 0 14 8'/><path d='M2 0 q10 -2 14 -10 q-8 0 -14 8'/><path d='M-20 2 H20'/></g>")
    return stage(''.join(o), d)

def cover():
    d = (f"<linearGradient id='cv' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='{RED_L}'/><stop offset='1' stop-color='{RED}'/></linearGradient>"
         "<pattern id='weave' width='4' height='4' patternUnits='userSpaceOnUse'><path d='M0 0 L4 4 M4 0 L0 4' stroke='#000000' stroke-opacity='.08' stroke-width='.6'/></pattern>")
    o = [f"<rect x='200' y='286' width='144' height='192' rx='4' fill='url(#cv)'/><rect x='200' y='286' width='144' height='192' rx='4' fill='url(#weave)'/>"]
    o.append(f"<rect x='208' y='294' width='128' height='176' rx='2' fill='none' stroke='{GOLD}' stroke-width='1.6'/><rect x='213' y='299' width='118' height='166' rx='1' fill='none' stroke='{GOLD}' stroke-width='.7' stroke-dasharray='2 2.4'/>")
    # a gold kalash in the middle: a round pot with a neck, five mango leaves and a coconut
    cx, cy = 272, 384
    o.append(f"<g fill='{GOLD}'>"
             + ''.join(f"<path d='M{cx} {cy - 14} q-6 -13 0 -27 q6 14 0 27z' transform='rotate({a} {cx} {cy - 14})'/>" for a in (-62, -31, 0, 31, 62))
             + f"<path d='M{cx - 8} {cy - 14} Q{cx - 9} {cy - 28} {cx} {cy - 30} Q{cx + 9} {cy - 28} {cx + 8} {cy - 14} Z' fill='{GOLD_D}'/>"
             + f"<rect x='{cx - 13}' y='{cy - 16}' width='26' height='5' rx='2'/><rect x='{cx - 7}' y='{cy - 12}' width='14' height='6'/>"
             + f"<circle cx='{cx}' cy='{cy + 12}' r='19'/><rect x='{cx - 11}' y='{cy + 28}' width='22' height='4' rx='1.5'/></g>")
    o.append(f"<path d='M{cx - 17} {cy + 6} H{cx + 17}' stroke='{RED_D}' stroke-width='1.3'/><path d='M{cx - 15} {cy + 18} H{cx + 15}' stroke='{RED_D}' stroke-width='1.3'/>")
    o.append(f"<path d='M{cx - 6} {cy + 9} l3 -3 l3 3 l3 -3 l3 3 l3 -3' stroke='{RED_D}' stroke-width='1' fill='none'/><circle cx='{cx}' cy='{cy + 13}' r='1.8' fill='{RED_D}'/>")
    for (x, y) in [(220, 306), (324, 306), (220, 458), (324, 458)]:
        o.append(f"<path d='M{x} {y - 5} l5 5 l-5 5 l-5 -5z' fill='{GOLD}'/>")
    # the cord that ties it, wound round a button on the edge
    o.append(f"<path d='M344 382 C360 384 362 396 350 404 C340 410 352 424 364 428' stroke='{GOLD}' stroke-width='2.2' fill='none' stroke-linecap='round'/><circle cx='338' cy='382' r='4' fill='{GOLD_D}'/>")
    o.append(f"<path d='M200 286 V478' stroke='{RED_D}' stroke-width='3'/>")
    return stage(''.join(o), d)

# ── the four lines of fortune: handwriting with a headline, like a hand writing Devanagari ──
def script():
    rnd = random.Random(26)
    o = []
    for (x0, x1, y) in L_LINES:
        x = x0
        while x < x1 - 8:
            w = min(rnd.uniform(14, 30), x1 - x)
            o.append(f"<path d='M{f(x)} {f(y - 6)} Q{f(x + w / 2)} {f(y - 6 + rnd.uniform(-.9, .9))} {f(x + w)} {f(y - 6 + rnd.uniform(-.5, .5))}' stroke='{INK}' stroke-width='1.35' stroke-linecap='round' fill='none'/>")
            gx = x + 2
            while gx < x + w - 3:
                kind = rnd.random(); g = rnd.uniform(4, 6.4)
                if kind < .35:   # a bowl and a stem
                    o.append(f"<path d='M{f(gx)} {f(y - 6)} q-3 5 1 8 q4 2 5 -3 M{f(gx + g)} {f(y - 6)} V{f(y + 3)}' stroke='{INK}' stroke-width='1.05' fill='none' stroke-linecap='round' stroke-linejoin='round'/>")
                elif kind < .6:   # a loop
                    o.append(f"<path d='M{f(gx + 1)} {f(y - 6)} q-2 4 2 6 q4 1 3 -3 q-1 -2 -3 0 q-2 3 1 6' stroke='{INK}' stroke-width='1.05' fill='none' stroke-linecap='round' stroke-linejoin='round'/>")
                elif kind < .8:   # a hook
                    o.append(f"<path d='M{f(gx)} {f(y - 6)} v4 q0 4 4 4 q3 0 3 -4 M{f(gx + g - .5)} {f(y - 6)} V{f(y + 2)}' stroke='{INK}' stroke-width='1.05' fill='none' stroke-linecap='round' stroke-linejoin='round'/>")
                else:   # a matra over the line
                    o.append(f"<path d='M{f(gx + 2)} {f(y - 6)} q2 -5 6 -4 M{f(gx + 1)} {f(y - 6)} V{f(y + 2)}' stroke='{INK}' stroke-width='1.05' fill='none' stroke-linecap='round' stroke-linejoin='round'/>")
                gx += g
            x += w + rnd.uniform(4, 7)
    return stage(''.join(o))

# ── the pen, the inkpot and the diya's flame and glow ──
def pen():
    tx, ty = TIP
    ang = math.radians(-62)   # the pen leans up and to the right from its tip
    L = 120; ex, ey = tx + L * math.cos(ang), ty + L * math.sin(ang)
    nx, ny = -math.sin(ang), math.cos(ang)
    pt = lambda t, w: (tx + (ex - tx) * t + nx * w, ty + (ey - ty) * t + ny * w)
    def quad(t0, t1, w0, w1, c):
        a, b, c2, d2 = pt(t0, -w0), pt(t1, -w1), pt(t1, w1), pt(t0, w0)
        return f"<path d='M{f(a[0])} {f(a[1])} L{f(b[0])} {f(b[1])} L{f(c2[0])} {f(c2[1])} L{f(d2[0])} {f(d2[1])} Z' fill='{c}'/>"
    o = [quad(0, .07, .3, 2.6, '#2A1F1A'), quad(.07, .2, 2.6, 3.4, '#C9A46A'), quad(.2, 1, 3.4, 3.6, '#D8B77A')]
    for t in (.32, .5, .68, .86):   # nodes of the reed
        a, b = pt(t, -3.8), pt(t, 3.8)
        o.append(f"<path d='M{f(a[0])} {f(a[1])} L{f(b[0])} {f(b[1])}' stroke='#9A7440' stroke-width='1.6'/>")
    a, b = pt(.2, -1), pt(1, -1)
    o.append(f"<path d='M{f(a[0])} {f(a[1])} L{f(b[0])} {f(b[1])}' stroke='#F1D9A6' stroke-width='1' stroke-opacity='.8'/>")
    a = pt(1, 0); o.append(f"<circle cx='{f(a[0])}' cy='{f(a[1])}' r='3.6' fill='#C9A46A'/>")
    a, b = pt(.07, 0), pt(.02, 0); o.append(f"<path d='M{f(a[0])} {f(a[1])} L{f(b[0])} {f(b[1])}' stroke='#7A5A33' stroke-width='.7'/>")
    return stage(''.join(o))

def inkpot(cx=324, cy=530):
    d = (f"<linearGradient id='br' x1='0' y1='0' x2='1' y2='0'><stop offset='0' stop-color='{BRASS_D}'/><stop offset='.35' stop-color='{BRASS_L}'/><stop offset='.6' stop-color='{BRASS}'/><stop offset='1' stop-color='{BRASS_D}'/></linearGradient>")
    o = [f"<ellipse cx='{cx}' cy='{cy + 22}' rx='34' ry='6' fill='#000000' fill-opacity='.3'/>",
         f"<path d='M{cx - 28} {cy + 18} Q{cx - 34} {cy - 2} {cx - 18} {cy - 14} H{cx + 18} Q{cx + 34} {cy - 2} {cx + 28} {cy + 18} Q{cx} {cy + 26} {cx - 28} {cy + 18} Z' fill='url(#br)'/>",
         f"<path d='M{cx - 24} {cy + 4} Q{cx} {cy + 10} {cx + 24} {cy + 4}' stroke='{BRASS_D}' stroke-width='1.4' fill='none'/>",
         f"<path d='M{cx - 26} {cy + 10} Q{cx} {cy + 16} {cx + 26} {cy + 10}' stroke='{BRASS_L}' stroke-width='.9' fill='none' stroke-opacity='.8'/>",
         f"<path d='M{cx - 12} {cy - 14} V{cy - 22} H{cx + 12} V{cy - 14}' fill='url(#br)'/><ellipse cx='{cx}' cy='{cy - 22}' rx='14' ry='4' fill='{BRASS}'/><ellipse cx='{cx}' cy='{cy - 22}' rx='9' ry='2.6' fill='#140C10'/>"]
    for k in range(5):
        o.append(f"<circle cx='{cx - 16 + k * 8}' cy='{cy - 4}' r='1.3' fill='{BRASS_D}'/>")
    return stage(''.join(o), d)

def flame(cx=112, cy=513):
    d = (f"<radialGradient id='fl1' cx='.5' cy='.75' r='.7'><stop offset='0' stop-color='#FFFBE6'/><stop offset='.4' stop-color='#FFD866'/><stop offset='1' stop-color='#F08A1C'/></radialGradient>")
    return stage(f"<path d='M{cx} {cy} q-9 -10 -2 -24 q3 -6 2 -14 q10 10 9 22 q-1 12 -9 16z' fill='url(#fl1)'/><path d='M{cx} {cy - 2} q-4 -5 -1 -12 q4 5 1 12z' fill='#FFFFFF' fill-opacity='.85'/>", d)

def glow(cx=112, cy=500):
    d = (f"<radialGradient id='g1' cx='{cx / 400}' cy='{cy / 600}' r='.62' gradientTransform='translate({cx / 400} {cy / 600}) scale(1 .667) translate({-cx / 400} {-cy / 600})'>"
         "<stop offset='0' stop-color='#FFC85A' stop-opacity='.5'/><stop offset='.35' stop-color='#FF9F3A' stop-opacity='.18'/><stop offset='1' stop-color='#FF9F3A' stop-opacity='0'/></radialGradient>")
    return stage("<rect width='400' height='600' fill='url(#g1)'/>", d)

# ── the divider and the emblem ──
def band():
    o = []
    for k in range(5):
        x = 30 + k * 13
        o.append(f"<circle cx='{x}' cy='16' r='{1.6 + (k % 2) * .6}' fill='{KUMKUM}' fill-opacity='{.4 + k * .12}'/>")
        o.append(f"<circle cx='{210 - x}' cy='16' r='{1.6 + (k % 2) * .6}' fill='{KUMKUM}' fill-opacity='{.4 + k * .12}'/>")
    o.append(f"<path d='M98 22 l26 -16' stroke='#C9A46A' stroke-width='3.4' stroke-linecap='round'/><path d='M98 22 l3 -1.8' stroke='#2A1F1A' stroke-width='3.4' stroke-linecap='round'/>")
    o.append(f"<path d='M84 22 Q92 24 98 22' stroke='{INK}' stroke-width='1.3' fill='none' stroke-linecap='round'/>")
    return svg(240, 32, ''.join(o))

def emblem():
    # the closed bahi with the pen across it and the diya beside, on a round of aripan
    body = (f"<circle cx='200' cy='380' r='108' fill='{NIGHT}'/><circle cx='200' cy='380' r='100' fill='none' stroke='{GOLD}' stroke-width='1.2' stroke-dasharray='2 4'/>"
            + room_bits())
    return svg(240, 240, body, '', '80 260 240 240')

def room_bits():
    inner = lambda x: x.split('</defs>', 1)[1].rsplit('</svg>', 1)[0]
    cd = cover().split('<defs>', 1)[1].split('</defs>', 1)[0]
    fd = flame().split('<defs>', 1)[1].split('</defs>', 1)[0]
    return (f"<defs>{cd}{fd}</defs>"
            + f"<g transform='translate(192 368) scale(.64) translate(-272 -382)'><rect x='196' y='290' width='152' height='192' rx='5' fill='{RED_D}'/>" + inner(cover()) + "</g>"
            + "<g transform='translate(244 452) scale(.72) translate(-322 -506)'>" + inner(pen()) + "</g>"
            + "<g transform='translate(150 444) scale(.6) translate(-90 -528)'>" + diya_base().replace("fill='#000000' fill-opacity='.3'", "fill='#000000' fill-opacity='0'") + inner(flame()) + "</g>")

save('room.svg', room())
save('page-left.svg', page('L'))
save('page-right.svg', page('R'))
save('cover.svg', cover())
save('script.svg', script())
save('pen.svg', pen())
save('inkpot.svg', inkpot())
save('flame.svg', flame())
save('glow.svg', glow())
save('band.svg', band())
save('emblem.svg', emblem())
