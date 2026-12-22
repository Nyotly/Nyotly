"""Kanjak (kanjak-puja-001): original artwork for a Kanya Pujan, the Ashtami or Navami puja of Navratri at which nine
little girls are welcomed as the Devi, their feet washed, a red thread tied and puri, chana and halwa served on leaf
plates. Seen from above: a red chunri cloth with gold dots and a gota border, eight empty sal-leaf pattals round a brass
thali with a diya, kumkum, rice and marigolds. Tapped, the diya lights and the plates are served one after another:
puri, halwa and kala chana, a coin and a red thread on each. Drawn from scratch for NYOTLY. Writes SVGs to
public/engine/templates/kanjak-puja-001/assets/.

The stage is 400 x 600. The plates sit on a 3 x 3 grid with centres x 85, 200, 315 and y 112, 232, 352; the middle one
is the brass thali (radius 52). food.svg is one serving drawn in a 100 x 100 box centred on its plate; the code places
it on each plate in turn. The diya's flame is flame.svg, a 40 x 60 box whose base is the wick at (200, 236) on the stage.
The card in code sits at x 40..360, y 438..570."""
import math, os, random
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'engine', 'templates', 'kanjak-puja-001', 'assets')
os.makedirs(OUT, exist_ok=True)
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
def svg(w, h, body, defs='', vb=None):
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='{vb or f'0 0 {w} {h}'}'><defs>{defs}</defs>{body}</svg>"
def save(name, s): open(os.path.join(OUT, name), 'w').write(s); print(name, len(s))

RED, RED_D, RED_L, GOLD, GOLD_D, LEAF, LEAF_D, LEAF_L, TWIG = '#C1121F', '#8E0B16', '#DA2C35', '#E8B23A', '#A97A18', '#7E9B45', '#56702C', '#A3BA66', '#8A6A3A'
BRASS, BRASS_D, BRASS_L, KUMKUM, MARI, MARI_D, RICE = '#D3A13A', '#8F6716', '#F4D27E', '#C8102E', '#F39C1D', '#C9690C', '#FFF7E6'
CX, CY = (85, 200, 315), (112, 232, 352)
ORDER = [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2), (1, 2), (0, 2), (0, 1)]

def mat():
    d = (f"<pattern id='bj' width='16' height='16' patternUnits='userSpaceOnUse'>"
         f"<circle cx='4' cy='4' r='1.5' fill='{GOLD}' fill-opacity='.55'/><circle cx='12' cy='12' r='1.5' fill='{GOLD}' fill-opacity='.55'/>"
         f"<circle cx='12' cy='4' r='.8' fill='#FFFFFF' fill-opacity='.35'/><circle cx='4' cy='12' r='.8' fill='#FFFFFF' fill-opacity='.35'/></pattern>"
         f"<radialGradient id='vg' cx='.5' cy='.42' r='.75'><stop offset='.55' stop-color='#000000' stop-opacity='0'/><stop offset='1' stop-color='#3A0006' stop-opacity='.45'/></radialGradient>")
    o = [f"<rect width='400' height='600' fill='{RED}'/><rect width='400' height='600' fill='url(#bj)'/>"]
    # folds of the cloth
    for (x1, y1, x2, y2) in [(0, 180, 400, 150), (0, 300, 400, 330), (140, 0, 120, 600)]:
        o.append(f"<path d='M{x1} {y1} Q200 {(y1 + y2) / 2 + 20} {x2} {y2}' stroke='{RED_D}' stroke-width='14' stroke-opacity='.18' fill='none'/>")
    # gota border
    for inset in (10, 22):
        o.append(f"<rect x='{inset}' y='{inset}' width='{400 - 2 * inset}' height='{600 - 2 * inset}' rx='4' fill='none' stroke='{GOLD}' stroke-width='{3 if inset == 10 else 1.4}'/>")
    for k in range(0, 25):
        x = 16 + k * 15.3
        o.append(f"<path d='M{f(x)} 16 l4 -3 l4 3 l-4 3z M{f(x)} 584 l4 -3 l4 3 l-4 3z' fill='{GOLD}'/>")
    for k in range(0, 38):
        y = 22 + k * 15
        o.append(f"<path d='M16 {f(y)} l-3 4 l3 4 l3 -4z M384 {f(y)} l-3 4 l3 4 l3 -4z' fill='{GOLD}'/>")
    o.append("<rect width='400' height='600' fill='url(#vg)'/>")
    for gy, row in enumerate(CY):
        for gx, x in enumerate(CX):
            o.append(thali(x, row) if (gx, gy) == (1, 1) else pattal(x, row, random.Random(gx * 7 + gy)))
    return svg(400, 600, ''.join(o), d)

def pattal(cx, cy, rnd, r=52):
    o = [f"<ellipse cx='{cx + 3}' cy='{cy + 5}' rx='{r}' ry='{r}' fill='#3A0006' fill-opacity='.35'/>"]
    # overlapping sal leaves round the edge, then the inner ring and the middle
    n = 11
    for k in range(n):
        a = k * 2 * math.pi / n + rnd.uniform(-.1, .1)
        lx, ly = cx + (r - 18) * math.cos(a), cy + (r - 18) * math.sin(a)
        rot = math.degrees(a) + 90
        c = [LEAF, LEAF_D, '#8AA650'][k % 3]
        o.append(f"<ellipse cx='{f(lx)}' cy='{f(ly)}' rx='20' ry='26' fill='{c}' transform='rotate({f(rot)} {f(lx)} {f(ly)})'/>")
        o.append(f"<path d='M{f(lx + 14 * math.cos(a))} {f(ly + 14 * math.sin(a))} L{f(lx - 18 * math.cos(a))} {f(ly - 18 * math.sin(a))}' stroke='{LEAF_L}' stroke-width='.9' stroke-opacity='.8'/>")
    o.append(f"<circle cx='{cx}' cy='{cy}' r='{r - 14}' fill='#8FAA55'/>")
    for k in range(6):
        a = k * math.pi / 3 + .3
        o.append(f"<ellipse cx='{f(cx + 16 * math.cos(a))}' cy='{f(cy + 16 * math.sin(a))}' rx='14' ry='19' fill='{['#9CB660', '#86A04C'][k % 2]}' transform='rotate({f(math.degrees(a) + 90)} {f(cx + 16 * math.cos(a))} {f(cy + 16 * math.sin(a))})'/>")
    o.append(f"<circle cx='{cx}' cy='{cy}' r='{r - 14}' fill='none' stroke='{LEAF_D}' stroke-width='1' stroke-opacity='.6'/>")
    # little twig stitches
    for k in range(8):
        a = k * math.pi / 4 + .2
        x, y = cx + (r - 10) * math.cos(a), cy + (r - 10) * math.sin(a)
        o.append(f"<path d='M{f(x - 4 * math.sin(a))} {f(y + 4 * math.cos(a))} L{f(x + 4 * math.sin(a))} {f(y - 4 * math.cos(a))}' stroke='{TWIG}' stroke-width='1.4' stroke-linecap='round'/>")
    return ''.join(o)

def marigold(x, y, r=7, c=MARI):
    o = [f"<circle cx='{f(x)}' cy='{f(y)}' r='{r}' fill='{MARI_D}'/>"]
    for k in range(10):
        a = k * math.pi / 5
        o.append(f"<circle cx='{f(x + r * .55 * math.cos(a))}' cy='{f(y + r * .55 * math.sin(a))}' r='{f(r * .5)}' fill='{c}'/>")
    o.append(f"<circle cx='{f(x)}' cy='{f(y)}' r='{f(r * .35)}' fill='#F7C04A'/>")
    return ''.join(o)

def thali(cx, cy, r=52):
    o = [f"<ellipse cx='{cx + 3}' cy='{cy + 5}' rx='{r}' ry='{r}' fill='#3A0006' fill-opacity='.4'/>",
         f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='{BRASS_D}'/><circle cx='{cx}' cy='{cy}' r='{r - 3}' fill='{BRASS}'/>",
         f"<circle cx='{cx}' cy='{cy}' r='{r - 9}' fill='none' stroke='{BRASS_L}' stroke-width='1.2' stroke-dasharray='2 3'/>",
         f"<path d='M{cx - r + 10} {cy - 18} A{r - 6} {r - 6} 0 0 1 {cx - 10} {cy - r + 8}' stroke='{BRASS_L}' stroke-width='3' stroke-linecap='round' fill='none' stroke-opacity='.7'/>"]
    # rice heap, kumkum bowl, haldi bowl, kalawa, marigolds
    rnd = random.Random(3)
    for _ in range(40):
        a, rr = rnd.uniform(0, 2 * math.pi), rnd.uniform(0, 9)
        o.append(f"<ellipse cx='{f(cx - 24 + rr * math.cos(a))}' cy='{f(cy + 18 + rr * math.sin(a))}' rx='1.8' ry='1' fill='{RICE}' transform='rotate({rnd.randint(0, 180)} {f(cx - 24 + rr * math.cos(a))} {f(cy + 18 + rr * math.sin(a))})'/>")
    for (bx, by, c) in [(cx + 24, cy + 18, KUMKUM), (cx + 26, cy - 14, '#F2B705')]:
        o.append(f"<circle cx='{bx}' cy='{by}' r='9' fill='{BRASS_D}'/><circle cx='{bx}' cy='{by}' r='7' fill='{c}'/><circle cx='{bx - 2}' cy='{by - 2}' r='2' fill='#FFFFFF' fill-opacity='.25'/>")
    o.append(f"<path d='M{cx - 30} {cy - 12} q6 -10 14 -4 q6 6 -2 10 q-8 3 -12 -6' stroke='{KUMKUM}' stroke-width='2' fill='none'/><path d='M{cx - 30} {cy - 10} q6 -8 13 -3' stroke='#F2B705' stroke-width='1.2' fill='none'/>")
    o.append(marigold(cx - 4, cy - 34, 6) + marigold(cx + 8, cy + 36, 6, '#F6B21B') + marigold(cx - 38, cy + 2, 5))
    # the diya in the middle, its wick on (200, 236)
    o.append(f"<ellipse cx='{cx}' cy='{cy + 7}' rx='15' ry='10' fill='#7A2E12'/><ellipse cx='{cx}' cy='{cy + 5}' rx='14' ry='9' fill='#B5552B'/>"
             f"<ellipse cx='{cx}' cy='{cy + 4}' rx='10' ry='6' fill='#D9A441'/><path d='M{cx} {cy + 4} l0 -2' stroke='#FFF2D6' stroke-width='2' stroke-linecap='round'/>")
    return ''.join(o)

def food():
    # one serving in a 100 x 100 box: two puris, halwa, kala chana, a coin and a red thread
    rnd = random.Random(11)
    o = []
    for (px, py, pr) in [(-14, -10, 20), (6, -16, 19)]:
        o.append(f"<circle cx='{px + 1}' cy='{py + 2}' r='{pr}' fill='#7A4A10' fill-opacity='.35'/><circle cx='{px}' cy='{py}' r='{pr}' fill='#E3A243'/>"
                 f"<circle cx='{px - 3}' cy='{py - 3}' r='{pr - 5}' fill='#F2C46A'/>")
        for _ in range(7):
            a, rr = rnd.uniform(0, 6.28), rnd.uniform(3, pr - 4)
            o.append(f"<circle cx='{f(px + rr * math.cos(a))}' cy='{f(py + rr * math.sin(a))}' r='{f(rnd.uniform(1, 2.2))}' fill='#B9701E' fill-opacity='.7'/>")
        o.append(f"<path d='M{px - pr + 6} {py - 6} q{pr - 6} -{pr - 8} {pr * 1.4 - 6} -2' stroke='#FFF2CC' stroke-width='1.6' stroke-opacity='.6' fill='none' stroke-linecap='round'/>")
    # halwa
    o.append(f"<path d='M-26 14 Q-30 4 -20 -1 Q-10 -6 0 0 Q8 4 4 16 Q-4 26 -16 24 Q-26 22 -26 14 Z' fill='#C9711F'/>"
             f"<path d='M-22 12 Q-24 4 -16 2 Q-8 0 -2 6' stroke='#E9A24A' stroke-width='3' fill='none' stroke-linecap='round'/>")
    for (x, y, r_) in [(-16, 8, 0), (-8, 14, 40), (-20, 16, 70)]:
        o.append(f"<ellipse cx='{x}' cy='{y}' rx='3.4' ry='1.6' fill='#F4E0B5' transform='rotate({r_} {x} {y})'/>")
    o.append(f"<circle cx='-10' cy='6' r='1.6' fill='#7BA23F'/><circle cx='-4' cy='18' r='1.4' fill='#7BA23F'/>")
    # kala chana
    o.append(f"<ellipse cx='20' cy='16' rx='18' ry='14' fill='#5A2E10' fill-opacity='.25'/>")
    for _ in range(34):
        a, rr = rnd.uniform(0, 6.28), rnd.uniform(0, 12)
        x, y = 19 + rr * math.cos(a), 14 + rr * .8 * math.sin(a)
        o.append(f"<circle cx='{f(x)}' cy='{f(y)}' r='{f(rnd.uniform(2.2, 3))}' fill='{rnd.choice(['#5B2D14', '#6E3A18', '#4A2410'])}'/><circle cx='{f(x - .8)}' cy='{f(y - .8)}' r='.8' fill='#B47A4A' fill-opacity='.6'/>")
    for _ in range(5):
        x, y = rnd.uniform(10, 30), rnd.uniform(6, 24)
        o.append(f"<path d='M{f(x)} {f(y)} q2 -3 4 0 q-2 3 -4 0z' fill='#6FA236'/>")
    # a coin and a red thread
    o.append(f"<circle cx='-2' cy='32' r='6.4' fill='{GOLD_D}'/><circle cx='-2' cy='32' r='5.2' fill='{GOLD}'/><circle cx='-2' cy='32' r='2.6' fill='none' stroke='{GOLD_D}' stroke-width='.8'/>")
    o.append(f"<path d='M10 34 q8 -8 16 -2 q6 6 -2 10 q-8 4 -12 -4' stroke='{KUMKUM}' stroke-width='1.8' fill='none'/><path d='M10 36 q8 -7 15 -2' stroke='#F2B705' stroke-width='1' fill='none'/>")
    return svg(100, 100, ''.join(o), '', '-50 -50 100 100')

def flame():
    d = ("<radialGradient id='fl' cx='.5' cy='.8' r='.75'><stop offset='0' stop-color='#FFFBE6'/><stop offset='.4' stop-color='#FFD866'/><stop offset='1' stop-color='#F08A1C'/></radialGradient>"
         "<radialGradient id='gl' cx='.5' cy='.62' r='.5'><stop offset='0' stop-color='#FFD07A' stop-opacity='.6'/><stop offset='1' stop-color='#FFB040' stop-opacity='0'/></radialGradient>")
    return svg(40, 60, "<circle cx='20' cy='38' r='20' fill='url(#gl)'/><path d='M20 56 q-8 -9 -2 -22 q3 -6 2 -14 q9 10 8 22 q-1 11 -8 14z' fill='url(#fl)'/><path d='M20 54 q-4 -5 -1 -12 q4 5 1 12z' fill='#FFFFFF' fill-opacity='.85'/>", d)

def band():
    o = []
    for k in range(9):
        x = 20 + k * 25
        o.append(f"<circle cx='{x}' cy='16' r='9' fill='{LEAF}'/><circle cx='{x}' cy='16' r='5.5' fill='#E3A243'/>" if k != 4 else f"<circle cx='{x}' cy='16' r='10' fill='{BRASS}'/><path d='M{x} 18 q-4 -5 0 -11 q4 6 0 11z' fill='#F7A825'/>")
    return svg(240, 32, ''.join(o))

def emblem():
    body = (f"<circle cx='0' cy='0' r='118' fill='{RED}'/><circle cx='0' cy='0' r='118' fill='url(#bj2)'/><circle cx='0' cy='0' r='110' fill='none' stroke='{GOLD}' stroke-width='3'/>")
    for k in range(8):
        a = k * math.pi / 4 - math.pi / 2
        x, y = 72 * math.cos(a), 72 * math.sin(a)
        body += f"<g transform='translate({f(x)} {f(y)}) scale(.5)'>" + pattal(0, 0, random.Random(k)) + "</g>"
        body += f"<g transform='translate({f(x)} {f(y)}) scale(.44)'>" + food().split('</defs>', 1)[1].rsplit('</svg>', 1)[0] + "</g>"
    body += "<g transform='scale(.62)'>" + thali(0, 0) + "</g>"
    body += f"<g transform='translate(-11 -28.3) scale(.55)'>" + flame().split('</defs>', 1)[1].rsplit('</svg>', 1)[0].replace('url(#fl)', '#FFC24A').replace('url(#gl)', '#FFD07A') + "</g>"
    d = f"<pattern id='bj2' width='14' height='14' patternUnits='userSpaceOnUse'><circle cx='3' cy='3' r='1.3' fill='{GOLD}' fill-opacity='.5'/><circle cx='10' cy='10' r='1.3' fill='{GOLD}' fill-opacity='.5'/></pattern>"
    return svg(240, 240, body, d, '-120 -120 240 240')

save('mat.svg', mat())
save('food.svg', food())
save('flame.svg', flame())
save('band.svg', band())
save('emblem.svg', emblem())
